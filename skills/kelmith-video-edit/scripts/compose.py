"""Assemble the video from edit.json (see references/edit_json.md for the full format).

  python compose.py work/edit.json                # final render from the working copy named in edit.json
  python compose.py work/edit.json --preview      # fast, low-quality preview (540x960 output)
  python compose.py work/edit.json --preview --range 0 7   # just seconds 0-7 of the trimmed timeline

All times in edit.json are on the ORIGINAL recording; the timeline file maps them onto the trimmed working copy.

What it does, layer by layer:
  1. You (A-roll): every shot scaled/anchored so your eyes sit on the upper third (640 px), with punch-ins
     that multiply the zoom around your eyes (so the eyes never move).
  2. Full-screen B-roll (SHOW beats), each with a 0.2 s dissolve from the shot before it when they touch.
  3. Splits (EXPLAIN beats): you in the bottom half with your eyes on the lower third, pushed down if needed so there
     is always >= 100 px between the top of your head and the split line; the B-roll / animation in the top 958 px.
  4. Overlays (hook title, tags, labels, credits, message frame) and 5. the caption layer.
Audio: your voice only (already limited to -3 dBFS by trim.py) + the tail hold. No music, no effects.
"""
import argparse, json, os, subprocess
from common import Timeline, W, H, FPS, SEAM

def probe_size(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    w, h = r.stdout.strip().split(","); return int(w), int(h)

def build(E, preview=False, rng=None):
    T = Timeline(E["timeline"]); nt = T.new_t; tail = E.get("tail_hold", 0.8); XF = E.get("crossfade", 0.2)
    total = T.new_duration + tail; aroll = E["working_copy"]; ww, wh = probe_size(aroll); k = ww / W
    shots = [(nt(s["start"]), nt(s["end"]) if s is not E["shots"][-1] else 999, s["eye"]) for s in E["shots"]]
    def zb(e): return max(1.0, 1 / (3 * e), (2 / 3) / (1 - e)) * 1.006
    zexpr = "+".join(f"gte(it,{a:.3f})*lt(it,{b:.3f})*{zb(e):.4f}" for a, b, e in shots)
    eexpr = "+".join(f"gte(it,{a:.3f})*lt(it,{b:.3f})*{e:.4f}" for a, b, e in shots)
    pun = []
    for p in E.get("punches", []):
        a, b = nt(p["start"]), (999 if p["end"] == "end" else nt(p["end"]))
        v = f"{p['amount']}*(it-{a:.3f})/{(total if b == 999 else b) - a:.3f}" if p.get("ramp") else f"{p['amount']}"
        pun.append(f"gte(it,{a:.3f})*lt(it,{b:.3f})*({v})")
    pexpr = "1+" + ("+".join(pun) if pun else "0")
    inputs = ["-i", aroll]; fc = []; idx = 1
    nsp = len(E.get("splits", []))
    fc.append(f"[0:v]fps={FPS},setsar=1,tpad=stop_mode=clone:stop_duration={tail},split={nsp + 1}[src]" + "".join(f"[sp{i}]" for i in range(nsp)))
    fc.append(f"[src]zoompan=z='({zexpr})*({pexpr})':x='iw/2-(iw/zoom/2)':y='({eexpr})*ih-(ih/zoom/3)':d=1:s={W}x{H}:fps={FPS}[base]")
    state = {"cur": "base", "idx": idx}

    def lay(lst, y):
        for i, c in enumerate(lst):
            t0, t1 = nt(c["start"]), nt(c["end"])
            nxt = i + 1 < len(lst) and abs(lst[i + 1]["start"] - c["end"]) < 1e-3
            prv = i > 0 and abs(lst[i - 1]["end"] - c["start"]) < 1e-3
            inputs.extend(["-i", c["clip"]]); j = state["idx"]
            fade = f",format=rgba,fade=t=in:st=0:d={XF}:alpha=1" if prv else ""
            fc.append(f"[{j}:v]tpad=stop_mode=clone:stop_duration=0.5{fade},setpts=PTS-STARTPTS+{t0:.3f}/TB[b{j}]")
            fc.append(f"[{state['cur']}][b{j}]overlay=0:{y}:enable='between(t,{t0:.3f},{t1 + (XF if nxt else 0) - 0.001:.3f})':eof_action=pass[v{j}]")
            state["cur"] = f"v{j}"; state["idx"] += 1

    lay(E.get("full", []), 0)
    for i, s in enumerate(E.get("splits", [])):       # you in the bottom half
        t0, t1 = nt(s["start"]), nt(s["end"])
        shot = next((x for x in E["shots"] if x["start"] <= s["start"] < x["end"]), E["shots"][0])
        eye_y = max(1280, SEAM + 100 + (shot["eye"] - shot["headtop"]) * H) if "eye_y" not in s else s["eye_y"]
        top = eye_y - shot["eye"] * H; cy = max(0, (SEAM - top) * k)
        fc.append(f"[sp{i}]crop={ww}:{int(962 * k)}:0:{cy:.0f},scale={W}:962[spk{i}]")
        fc.append(f"[{state['cur']}][spk{i}]overlay=0:{SEAM}:enable='between(t,{t0:.3f},{t1 - 0.001:.3f})'[s{i}]"); state["cur"] = f"s{i}"
    lay(E.get("tops", []), 0)
    for o in E.get("overlays", []):
        t0 = nt(o["start"]); t1 = nt(o["end"]) if o.get("end") not in (None, "end") else total; j = state["idx"]
        if o.get("image"): inputs.extend(["-loop", "1", "-t", f"{t1 - t0 + 0.5:.2f}", "-i", o["file"]])
        elif o["file"].endswith(".mov"): inputs.extend(["-c:v", "png", "-i", o["file"]] if o.get("png_codec") else ["-i", o["file"]])
        else: inputs.extend(["-i", o["file"]])
        chain = "format=rgba"
        if o.get("hold", True) and not o.get("image"): chain += ",tpad=stop_mode=clone:stop_duration=6"
        if o.get("scale_w"): chain += f",scale={o['scale_w']}:-1"
        if o.get("fade_in"): chain += f",fade=t=in:st=0:d={o['fade_in']}:alpha=1"
        fc.append(f"[{j}:v]{chain},setpts=PTS-STARTPTS+{t0:.3f}/TB[o{j}]")
        fc.append(f"[{state['cur']}][o{j}]overlay={o.get('x', 0)}:{o.get('y', 0)}:enable='between(t,{t0:.3f},{t1 - 0.001:.3f})':eof_action=pass[v{j}]")
        state["cur"] = f"v{j}"; state["idx"] += 1
    if E.get("captions_layer"):
        inputs.extend(["-c:v", "png", "-i", E["captions_layer"]]); j = state["idx"]
        fc.append(f"[{state['cur']}][{j}:v]overlay=0:0:eof_action=pass[vc]"); state["cur"] = "vc"; state["idx"] += 1
    cur = state["cur"]
    if preview: fc.append(f"[{cur}]scale=540:960[vout]"); cur = "vout"
    fc.append(f"[0:a]apad=pad_dur={tail}[aout]")
    g = os.path.splitext(E["output"])[0] + "_graph.txt"; open(g, "w").write(";\n".join(fc))
    out = E["output"].replace(".mp4", "_preview.mp4") if preview else E["output"]
    tr = ["-ss", f"{rng[0]}", "-t", f"{rng[1] - rng[0]}"] if rng else ["-t", f"{total:.3f}"]
    enc = ["-c:v", "libx264", "-preset", "ultrafast" if preview else "veryfast", "-crf", "26" if preview else "18", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-nostats", *inputs, "-filter_complex_script", g, "-map", f"[{cur}]", "-map", "[aout]",
                    *tr, *enc, out], check=True)
    print("rendered", out); return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("edit"); ap.add_argument("--preview", action="store_true"); ap.add_argument("--range", type=float, nargs=2)
    a = ap.parse_args(); E = json.load(open(a.edit)); os.chdir(os.path.dirname(os.path.abspath(a.edit))); build(E, a.preview, a.range)
