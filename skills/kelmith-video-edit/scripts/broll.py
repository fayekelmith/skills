"""Build B-roll shots at exact lengths.

  python broll.py still IMAGE --out broll/cut.mp4 --dur 1.4 [--size full|top] [--focus 0.72 0.5] [--push 1.0 1.08]
                               [--credit "Photo: … / Wikimedia Commons · CC BY-SA 4.0 (cropped)"] [--grey 0.0] [--dark 0.0]
  python broll.py video CLIP --out broll/drone.mp4 --start 4.3 --dur 1.9 [--size full|top] [--speed 1.0] [--card]

Rules baked in (moodboard "Edit craft"):
  * Stills fill the frame (full 1080x1920, or the 1080x958 top panel of a split) — no small cards.
  * --card is ONLY for landscape video that would be too soft cropped vertically: rounded card centred on the FRAME
    (x = 540, not the safe-area centre) over a blurred, darkened copy of itself.
  * One continuous move per image. If a beat is long, use a second, different image — never a second crop of the same one.
  * --focus picks the part of the image to keep (0..1 horizontally, vertically): put the subject in the middle.
  * Every shot gets a 0.25 s tail so the next shot can dissolve over it.
  * Stills max 2 s on screen; third-party clips max 2 s (compose/qa flag anything longer).
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
from common import font, rgb_writer, ff, W, H, FPS

SIZES = {"full": (W, H), "top": (W, 958)}
def ease(x): x = max(0, min(1, x)); return 0.5 - 0.5 * np.cos(np.pi * x)

def credit(img, text, y=None, x_right=940):
    if not text: return
    d = ImageDraw.Draw(img); f = font("inter", 22, opsz=14, wght=500); w = d.textlength(text, font=f)
    y = y if y is not None else (img.height - 630 if img.height > 1500 else 24)
    d.text((x_right - w + 1, y + 1), text, font=f, fill=(0, 0, 0)); d.text((x_right - w, y), text, font=f, fill=(225, 225, 225))

def still(path, out, dur, size="full", focus=(0.5, 0.5), push=(1.0, 1.08), credit_text=None, grey=0.0, dark=0.0, tail=0.25):
    sz = SIZES[size]; img = Image.open(path).convert("RGB")
    big = (sz[0] * 2, sz[1] * 2) if min(img.width / sz[0], img.height / sz[1]) >= 2 else sz
    base = ImageOps.fit(img, big, Image.LANCZOS, centering=focus)
    p = rgb_writer(out, *sz); n = int(round((dur + tail) * FPS))
    for i in range(n):
        k = ease(i / max(1, n - 1)); z = push[0] + (push[1] - push[0]) * k
        zw, zh = int(base.width / z), int(base.height / z)
        fr = base.crop(((base.width - zw) // 2, (base.height - zh) // 2, (base.width - zw) // 2 + zw, (base.height - zh) // 2 + zh)).resize(sz, Image.LANCZOS)
        if grey: fr = Image.blend(fr, ImageOps.grayscale(fr).convert("RGB"), grey)
        if dark: fr = ImageEnhance.Brightness(fr).enhance(1 - dark)
        credit(fr, credit_text); p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

def video(path, out, start, dur, size="full", speed=1.0, card=False, tail=0.25):
    w, h = SIZES[size]; d = dur + tail
    if card:   # landscape video only: card centred on the frame, over its own blurred copy
        cw = 1000; ch = int(cw * 9 / 16); y = (h - ch) // 2
        fc = (f"[0:v]setpts=PTS/{speed},fps=30,split[a][b];"
              f"[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=40:2,eq=brightness=-0.18[bg];"
              f"[b]scale={cw}:{ch},format=rgba[fg];[bg][fg]overlay={(w - cw) // 2}:{y},format=yuv420p")
        ff(["-ss", f"{start}", "-t", f"{d * speed + 0.2:.3f}", "-i", path, "-filter_complex", fc, "-t", f"{d:.3f}", "-an", "-c:v", "libx264", "-crf", "17", out])
    else:      # fill the frame, centred (small overscale hides letterbox edges on downloaded clips)
        vf = f"setpts=PTS/{speed},fps=30,scale={int(w * 1.04)}:{int(h * 1.04)}:force_original_aspect_ratio=increase,crop={w}:{h},format=yuv420p"
        ff(["-ss", f"{start}", "-t", f"{d * speed + 0.2:.3f}", "-i", path, "-vf", vf, "-t", f"{d:.3f}", "-an", "-c:v", "libx264", "-crf", "17", out])

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["still", "video"]); ap.add_argument("src"); ap.add_argument("--out", required=True)
    ap.add_argument("--dur", type=float, required=True); ap.add_argument("--size", default="full"); ap.add_argument("--focus", type=float, nargs=2, default=[0.5, 0.5])
    ap.add_argument("--push", type=float, nargs=2, default=[1.0, 1.08]); ap.add_argument("--credit"); ap.add_argument("--grey", type=float, default=0)
    ap.add_argument("--dark", type=float, default=0); ap.add_argument("--start", type=float, default=0); ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--card", action="store_true")
    a = ap.parse_args()
    if a.kind == "still": still(a.src, a.out, a.dur, a.size, tuple(a.focus), tuple(a.push), a.credit, a.grey, a.dark)
    else: video(a.src, a.out, a.start, a.dur, a.size, a.speed, a.card)
    print("->", a.out)
