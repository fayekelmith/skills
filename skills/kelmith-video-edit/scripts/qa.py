"""Automated QA pass — run on every render before anything is sent to Kelmith.

  python qa.py work/edit.json [--video out/video.mp4] [--out qa/]

Writes qa/qa_report.md (PASS / FLAG per check) plus review sheets:
  qa/sheet_timeline.png     one frame per second, Reels+Shorts safe frame (orange) and thirds lines (magenta)
  qa/sheet_transitions.png  a frame just before and just after every picture change
Automated checks cover what a script can measure. The manual checklist (references/qa_checklist.md) covers the rest —
do both. A FLAG is either fixed or explained to Kelmith; never sent silently.
"""
import argparse, json, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw
from common import Timeline, SEAM, SAFE

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def frame(video, t, path):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0, t):.3f}", "-i", video, "-frames:v", "1", path], check=True)
    return Image.open(path).convert("RGB")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("edit"); ap.add_argument("--video"); ap.add_argument("--out", default="qa")
    a = ap.parse_args(); E = json.load(open(a.edit)); video = os.path.abspath(a.video) if a.video else None; a.out = os.path.abspath(a.out)
    os.chdir(os.path.dirname(os.path.abspath(a.edit))); video = video or os.path.abspath(E["output"]); os.makedirs(a.out, exist_ok=True)
    T = Timeline(E["timeline"]); nt = T.new_t; tail = E.get("tail_hold", 0.8); res = []
    def add(ok, name, detail): res.append(("PASS" if ok else "FLAG", name, detail))

    # 1. technical
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", video]).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video"); has_audio = any(s["codec_type"] == "audio" for s in pr["streams"])
    dur = float(pr["format"]["duration"]); want = T.new_duration + tail; scale = v["width"] / 1080
    add(v["width"] in (1080, 540) and v["height"] == int(1920 * scale) and v["r_frame_rate"] in ("30/1", "30000/1001"), "Format", f"{v['width']}x{v['height']} @ {v['r_frame_rate']}")
    add(abs(dur - want) < 0.25, "Duration", f"{dur:.2f}s (expected {want:.2f}s)")
    add(has_audio, "Audio present", "voice track" if has_audio else "NO AUDIO")
    # 2. loudness: voice only, never in the red
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    I = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", r)[-1]); P = float(re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r)[-1])
    add(True, "Peaks (info)", f"{P:.1f} dBFS - untouched recording; advice goes in the sound map"); add(True, "Loudness (info)", f"{I:.1f} LUFS - untouched recording")
    # 3. pace — counted from the edit itself (dissolves hide changes from scene detection)
    marks = set()
    for lst in ("full", "tops"):
        for c in E.get(lst, []): marks.update([round(nt(c["start"]), 2), round(nt(c["end"]), 2)])
    for s_ in E.get("splits", []): marks.update([round(nt(s_["start"]), 2), round(nt(s_["end"]), 2)])
    for sh in E.get("shots", []): marks.add(round(nt(sh["start"]), 2))
    for p_ in E.get("punches", []): marks.add(round(nt(p_["start"]), 2))
    marks = sorted(m for m in marks if 0.05 < m < T.new_duration - 0.05)
    merged = [m for i, m in enumerate(marks) if i == 0 or m - marks[i - 1] > 0.3]
    avg = dur / (len(merged) + 1)
    sc = run(["ffmpeg", "-hide_banner", "-i", video, "-vf", "scale=270:480,select='gt(scene,0.2)',showinfo", "-an", "-f", "null", "-"]).stderr
    changes = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", sc)]
    add(avg <= 2.0, "Pace", f"{len(merged)} picture changes in the edit, one every {avg:.2f}s (target about 1.5s)")
    # 4. shot lengths
    for lst in ("full", "tops"):
        for c in E.get(lst, []):
            d = nt(c["end"]) - nt(c["start"]); kind = c.get("kind", "still")
            if kind in ("still", "third_party", "ai_still") and d > 2.1:
                add(False, "Shot length", f"{os.path.basename(c['clip'])} ({kind}) holds {d:.2f}s - max 2s")
    # 5. same image back to back
    for lst in ("full", "tops"):
        L = E.get(lst, [])
        for p_, q in zip(L, L[1:]):
            if abs(p_["end"] - q["start"]) < 1e-3 and p_.get("source") and p_.get("source") == q.get("source"):
                add(False, "Repeated image", f"{os.path.basename(p_['clip'])} -> {os.path.basename(q['clip'])} are crops of the same picture")
    # 6. layout switches only between sentences (chunk boundaries = pauses, jump cuts, sentence ends)
    chunks = E.get("captions", {}).get("chunks", []); bounds = sorted({round(c[0], 2) for c in chunks} | {round(c[1], 2) for c in chunks})
    def layout(t):
        if any(s["start"] <= t < s["end"] for s in E.get("splits", [])): return "split"
        if any(c["start"] <= t < c["end"] for c in E.get("full", [])): return "full-broll"
        return "you"
    edges = sorted({x for s in E.get("splits", []) for x in (s["start"], s["end"])} | {x for c in E.get("full", []) for x in (c["start"], c["end"])})
    for x in edges:
        if 0.05 < x < chunks[-1][1] - 0.05 if chunks else False:
            if layout(x - 0.05) != layout(x + 0.05) and bounds and min(abs(x - b) for b in bounds) > 0.35:
                add(False, "Layout switch mid-sentence", f"{layout(x - 0.05)} -> {layout(x + 0.05)} at {nt(x):.2f}s (original {x:.2f}s)")
    # 7. hook rules
    seq = [layout(t / 10) for t in range(0, 50)]; switches = sum(1 for p_, q in zip(seq, seq[1:]) if p_ != q)
    tops0 = [c for c in E.get("tops", []) if c["start"] < 0.05]; full0 = [c for c in E.get("full", []) if c["start"] < 0.05]
    add(switches >= 2, "Hook movement", f"{switches} layout changes (split / full B-roll / you) in the first 5 s - want 2 or more")
    add(layout(0.01) in ("split", "you"), "Frame 1 has your face", f"frame 1 layout: {layout(0.01)}")
    add(not any(c.get("kind", "").startswith("ai") for c in tops0 + full0), "Frame 1 is real", "first shot is not AI")
    # 8. headroom in splits + 9. eye level on full-frame shots (face detection on the render)
    import cv2
    fcas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    ecas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
    for s in E.get("splits", []):
        t = (nt(s["start"]) + nt(s["end"])) / 2; im = np.asarray(frame(video, t, f"{a.out}/_f.png").resize((1080, 1920)))
        panel = cv2.cvtColor(im[SEAM:], cv2.COLOR_RGB2GRAY); faces = fcas.detectMultiScale(panel, 1.1, 5, minSize=(80, 80))
        if len(faces):
            x, y, w, h = max(faces, key=lambda r: r[2] * r[3]); room = y - 0.32 * h
            add(room >= 80, "Headroom in split", f"~{room:.0f}px above your head at {t:.1f}s (want >= 80-100)")
        else: add(False, "Headroom in split", f"no face found at {t:.1f}s - check by eye")
    you = [t / 2 for t in range(0, int(dur * 2)) if layout_at(E, t / 2, nt) == "you"]
    offs = []
    for t in you[::3]:
        im = np.asarray(frame(video, t, f"{a.out}/_f.png").resize((1080, 1920))); g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
        faces = fcas.detectMultiScale(g, 1.1, 5, minSize=(150, 150))
        if not len(faces): continue
        x, y, w, h = max(faces, key=lambda r: r[2] * r[3]); eyes = ecas.detectMultiScale(g[y:y + int(h * .55), x:x + w], 1.1, 6)
        ey = (y + np.mean([e[1] + e[3] / 2 for e in sorted(eyes, key=lambda e: -e[2] * e[3])[:2]])) if len(eyes) >= 2 else y + 0.42 * h
        offs.append((t, ey - 640))
    bad = [f"{t:.1f}s ({o:+.0f}px)" for t, o in offs if abs(o) > 70]
    add(not bad, "Eye level (full frame)", "eyes within 70px of the upper third" if not bad else "off at " + ", ".join(bad))
    # 11. punch-in strengths
    pz = E.get("punches", []); dram = [x for x in pz if x.get("tier") == "dramatic"]
    soft = [f"{x['start']}s x{1 + x['amount']:.2f}" for x in dram if x["amount"] < 0.4]
    add(not soft and len(dram) <= 2, "Punch-in strengths",
        f"{len(dram)} dramatic punch(es)" + (f"; too soft: {', '.join(soft)} (want x1.4-1.6)" if soft else "") + ("; more than 2 dramatic" if len(dram) > 2 else ""))
    weak = [f"{x['start']}s" for x in pz if x.get("tier") == "punchline" and not 0.18 <= x["amount"] <= 0.32]
    if weak: add(False, "Punchline punch-ins", "outside x1.2-1.3 at " + ", ".join(weak))
    # 12. message frames must spell out words he is saying at that moment
    import re as _re
    norm = lambda s: _re.findall(r"[a-z0-9']+", s.lower().replace("\u2019", "'"))
    for o in [o for o in E.get("overlays", []) if o.get("role") == "message"]:
        a_, b_ = o["start"], (o["end"] if o["end"] != "end" else 1e9)
        spoken = norm(" ".join(c[2] for c in chunks if c[0] < b_ and c[1] > a_)); said = norm(o.get("text", ""))
        hit = sum(1 for w in said if w in spoken) / max(1, len(said))
        add(hit >= 0.6, "Message frame spoken", f"'{o.get('text', '')}' at {nt(a_):.1f}s: {hit:.0%} of its words are said in that window (want 60%+)")
    # 10. captions inside the safe frame
    if E.get("captions_layer") and os.path.exists(E["captions_layer"]):
        worst = []
        for t in np.arange(0.5, T.new_duration, 1.0):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-c:v", "png", "-ss", f"{t:.2f}", "-i", E["captions_layer"], "-frames:v", "1", f"{a.out}/_c.png"])
            if os.path.exists(f"{a.out}/_c.png"):
                bb = Image.open(f"{a.out}/_c.png").getchannel("A").getbbox()
                if bb and (bb[0] < SAFE[0] or bb[2] > SAFE[2] + 80 or bb[3] > SAFE[3] + 60): worst.append(f"{t:.1f}s")
        add(not worst, "Captions in safe frame", "all inside" if not worst else "too wide/low at " + ", ".join(worst))
    # sheets for the manual pass
    tl = []
    for t in np.arange(0.2, dur, 1.0):
        im = frame(video, t, f"{a.out}/_f.png").resize((216, 384)); d = ImageDraw.Draw(im); s_ = 216 / 1080
        d.rectangle((SAFE[0] * s_, SAFE[1] * s_, SAFE[2] * s_, SAFE[3] * s_), outline=(255, 159, 28), width=1)
        for yy in (640, 1280): d.line([(0, yy * s_), (216, yy * s_)], fill=(255, 0, 255), width=1)
        d.text((3, 3), f"{t:.1f}s", fill=(255, 255, 0)); tl.append(im)
    sheet(tl, f"{a.out}/sheet_timeline.png", 12)
    tr = []
    for c in (merged or changes):
        for dt in (-0.12, 0.12):
            im = frame(video, c + dt, f"{a.out}/_f.png").resize((162, 288)); ImageDraw.Draw(im).text((3, 3), f"{c + dt:.2f}s", fill=(255, 255, 0)); tr.append(im)
    if tr: sheet(tr, f"{a.out}/sheet_transitions.png", 12)
    # report
    flags = [r_ for r_ in res if r_[0] == "FLAG"]
    with open(f"{a.out}/qa_report.md", "w") as f:
        f.write(f"# QA report — {os.path.basename(video)}\n\n**{len(flags)} flag(s)** out of {len(res)} checks.\n\n| Result | Check | Detail |\n|---|---|---|\n")
        for r_ in res: f.write(f"| {r_[0]} | {r_[1]} | {r_[2]} |\n")
        f.write("\nNext: open sheet_timeline.png and sheet_transitions.png and run the manual checklist in references/qa_checklist.md.\n")
    for r_ in res: print(f"{r_[0]:5s} {r_[1]}: {r_[2]}")
    print(f"-> {a.out}/qa_report.md")

def layout_at(E, t_new, nt):
    for s in E.get("splits", []):
        if nt(s["start"]) <= t_new < nt(s["end"]): return "split"
    for c in E.get("full", []):
        if nt(c["start"]) <= t_new < nt(c["end"]): return "full-broll"
    return "you"

def sheet(ims, path, cols):
    w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (cols * (w + 3), rows * (h + 3)), (15, 15, 15))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * (w + 3), (i // cols) * (h + 3)))
    sh.save(path)

if __name__ == "__main__":
    main()
