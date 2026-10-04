"""Shared helpers for the Kelmith edit pipeline: fonts, brand colours, layout constants, timeline mapping, ffmpeg pipes."""
import json, os, subprocess
from PIL import ImageFont

FONT_DIR = os.environ.get("KELMITH_FONTS", "fonts")
INK, BLUE, OFF, GREY, ORANGE, CREAM = (11, 13, 16), (22, 119, 255), (245, 243, 236), (167, 173, 183), (255, 159, 28), (236, 224, 196)
W, H, FPS = 1080, 1920, 30
SEAM = 958                       # split line (the Top/Down Split Screen presets meet here)
CAPTION_Y = 1413                 # Varun's caption line on full-frame shots and B-roll
SAFE = (60, 220, 940, 1470)      # Reels + Shorts safe frame (x0, y0, x1, y1)

def font(name, size, **axes):
    files = {"geist": "Geist[wght].ttf", "inter": "Inter[opsz,wght].ttf", "crimson": "CrimsonPro-Italic[wght].ttf", "elite": "SpecialElite-Regular.ttf"}
    f = ImageFont.truetype(os.path.join(FONT_DIR, files[name]), size)
    if name == "geist": f.set_variation_by_axes([axes.get("wght", 700)])
    if name == "inter": f.set_variation_by_axes([axes.get("opsz", 24), axes.get("wght", 700)])
    if name == "crimson": f.set_variation_by_axes([axes.get("wght", 600)])
    return f

class Timeline:
    """Maps times on the ORIGINAL recording to the trimmed (dead-frames-removed) timeline written by trim.py."""
    def __init__(self, path):
        d = json.load(open(path)); self.keep = [tuple(k) for k in d["keep"]]; self.new_duration = d["new_duration"]
    def new_t(self, old):
        if old in ("end", None): return self.new_duration
        acc = 0.0
        for a, b in self.keep:
            if old < a: return acc
            if old <= b: return acc + (old - a)
            acc += b - a
        return acc

def rgb_writer(path, w, h, alpha=False, crf=17):
    enc = ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le"] if alpha else \
          ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p"]
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba" if alpha else "rgb24",
                             "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", *enc, path], stdin=subprocess.PIPE)

def ff(args): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)
