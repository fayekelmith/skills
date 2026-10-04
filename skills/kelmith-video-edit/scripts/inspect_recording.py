"""Inspect a recording before editing.

Usage:  python inspect_recording.py recording.mp4 --out work/inspect.json [--sheet work/sheet.png]

Reports:
  * duration, resolution, fps
  * jump cuts (scene changes)          -> shot boundaries
  * pauses (silence >= 0.18 s)          -> dead frames to trim, and where sentences break
  * loudness (integrated LUFS, peak)    -> peaks at 0 dB mean the limiter is needed
  * per shot: eye line, top of head, face width (fractions of frame height/width)
"""
import argparse, glob, json, os, re, subprocess, tempfile
import numpy as np

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", path])
    d = json.loads(r.stdout); v = next(s for s in d["streams"] if s["codec_type"] == "video")
    return float(d["format"]["duration"]), v["width"], v["height"], v["r_frame_rate"]

def scene_cuts(path, thr=0.08):
    r = run(["ffmpeg", "-hide_banner", "-i", path, "-vf", f"scale=270:480,select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    return [round(float(x), 2) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]

def pauses(path, noise="-36dB", d=0.18):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r.stderr)]
    return [(round(a, 3), round(b, 3)) for a, b in zip(starts, ends)]

def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    I = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r.stderr); P = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r.stderr)
    return (float(I[-1]) if I else None), (float(P[-1]) if P else None)

def framing(path, cuts, dur):
    """Eye line and top of head per shot (medians), measured on frames sampled 4x per second."""
    import cv2
    tmp = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-vf", "fps=4,scale=540:960", f"{tmp}/f_%04d.png"], check=True)
    fc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    ec = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
    try:
        import mediapipe as mp
        seg = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0)
    except Exception:
        seg = None
    rows = []
    for i, f in enumerate(sorted(glob.glob(f"{tmp}/f_*.png"))):
        t = i / 4; img = cv2.imread(f); g = cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
        faces = fc.detectMultiScale(g, 1.1, 5, minSize=(60, 60))
        if not len(faces): continue
        x, y, w, h = max(faces, key=lambda r: r[2] * r[3])
        eyes = ec.detectMultiScale(g[y:y + int(h * .55), x:x + w], 1.1, 6, minSize=(int(w * .12),) * 2)
        ey = (y + np.mean([e[1] + e[3] / 2 for e in sorted(eyes, key=lambda e: -e[2] * e[3])[:2]])) if len(eyes) >= 2 else y + 0.42 * h
        top = None
        if seg is not None:
            m = seg.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).segmentation_mask
            col = m[:, 180:360]; r_ = np.where(col.max(1) > 0.5)[0]
            if len(r_): top = r_.min() / 960
        if top is None: top = (y - 0.25 * h) / 960
        rows.append((t, ey / 960, top, w / 540))
    bounds = [0.0] + [c for c in cuts if c > 0.3] + [dur]
    shots = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        s = [r for r in rows if a + 0.1 <= r[0] < b - 0.1]
        if not s: continue
        shots.append({"start": round(a, 3), "end": round(b, 3), "eye": round(float(np.median([r[1] for r in s])), 4),
                      "headtop": round(float(np.median([r[2] for r in s])), 4), "face_w": round(float(np.median([r[3] for r in s])), 4)})
    return shots, tmp

def sheet(frames_dir, out, every=4):
    from PIL import Image, ImageDraw
    fs = sorted(glob.glob(f"{frames_dir}/f_*.png"))[::every]; w, h = 180, 320; cols = 11
    rows = (len(fs) + cols - 1) // cols; sh = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), (20, 20, 20))
    for i, f in enumerate(fs):
        im = Image.open(f).resize((w, h)); d = ImageDraw.Draw(im)
        for y in (h // 3, 2 * h // 3):
            for x in range(0, w, 10): d.line([(x, y), (x + 5, y)], fill=(255, 0, 255))
        d.rectangle((0, 0, 30, 12), fill=(0, 0, 0)); d.text((2, 1), f"{i * every / 4:.0f}s", fill=(255, 255, 0))
        sh.paste(im, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
    sh.save(out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--out", default="inspect.json"); ap.add_argument("--sheet")
    a = ap.parse_args()
    dur, w, h, fps = probe(a.video); cuts = scene_cuts(a.video); ps = pauses(a.video); I, P = loudness(a.video)
    shots, tmp = framing(a.video, cuts, dur)
    rep = {"video": a.video, "duration": dur, "width": w, "height": h, "fps": fps, "cuts": cuts, "pauses": ps,
           "loudness_lufs": I, "peak_dbfs": P, "shots": shots,
           "notes": ["eye/headtop are fractions of frame height; upper third = 0.333",
                     "peak_dbfs >= -1 means clipping: the limiter in trim.py fixes it"]}
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True); json.dump(rep, open(a.out, "w"), indent=1)
    if a.sheet: sheet(tmp, a.sheet)
    print(json.dumps({k: rep[k] for k in ("duration", "width", "height", "loudness_lufs", "peak_dbfs")}))
    print(f"{len(cuts)} cuts, {len(ps)} pauses, {len(shots)} shots measured -> {a.out}")
