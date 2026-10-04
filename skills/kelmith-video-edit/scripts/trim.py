"""Remove dead frames and make the working copy.

Usage:
  python trim.py recording.mp4 --inspect work/inspect.json --out work/aroll.mp4 --timeline work/timeline.json \
                 [--proxy]  [--keep-long 42.05]  [--gap 0.14]

  * Every pause >= 0.25 s is cut down to --gap seconds (default 0.14 s). Shorter pauses stay (no micro-cuts).
  * --keep-long T : keep 0.30 s at the pause starting near T (a deliberate dramatic beat, e.g. before the final line).
  * --proxy       : 540x960 low-res working copy for fast previews. Without it: 1620x2880 (1.5x) so punch-ins stay sharp.
                    The final render always re-runs trim WITHOUT --proxy from the 4K master.
  * Audio: cut only, exactly as recorded. No limiter, no gain, no normalising, no music or effects.
    Levels are Kelmith's call; advice goes in the sound map (sound skill).
Writes timeline.json: the kept intervals of the ORIGINAL recording. All edit decisions are written in ORIGINAL times;
common.Timeline maps them onto the trimmed video.
"""
import argparse, json, subprocess

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--inspect", required=True)
    ap.add_argument("--out", default="aroll.mp4"); ap.add_argument("--timeline", default="timeline.json")
    ap.add_argument("--proxy", action="store_true"); ap.add_argument("--keep-long", type=float, nargs="*", default=[])
    ap.add_argument("--gap", type=float, default=0.14)
    a = ap.parse_args(); rep = json.load(open(a.inspect)); dur = rep["duration"]
    remove = []
    for p0, p1 in rep["pauses"]:
        keep = 0.30 if any(abs(p0 - k) < 0.3 for k in a.keep_long) else a.gap
        if p1 - p0 >= 0.25: remove.append((p0 + keep / 2, p1 - keep / 2))
    keep, t = [], 0.0
    for r0, r1 in remove: keep.append((round(t, 3), round(r0, 3))); t = r1
    keep.append((round(t, 3), round(dur, 3)))
    new_dur = sum(b - a_ for a_, b in keep)
    sel = "+".join(f"between(t,{x:.3f},{y:.3f})" for x, y in keep)
    size = "540:960" if a.proxy else "1620:2880"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-threads", "2", "-i", a.video,
                    "-vf", f"select='{sel}',setpts=N/FRAME_RATE/TB,scale={size}:flags=bicubic,fps=30",
                    "-af", f"aselect='{sel}',asetpts=N/SR/TB",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20" if a.proxy else "15", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "256k", a.out], check=True)
    json.dump({"keep": keep, "new_duration": round(new_dur, 3), "proxy": a.proxy, "source": a.video}, open(a.timeline, "w"), indent=1)
    print(f"trimmed {dur:.2f}s -> {new_dur:.2f}s ({len(remove)} pauses tightened) -> {a.out}")
