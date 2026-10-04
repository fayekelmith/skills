"""Caption layer (transparent video) from edit.json.

  python captions.py work/edit.json

edit.json "captions" block (all times on the ORIGINAL recording, from word_timing.py):
  "captions": {
    "chunks":    [[0.02, 4.03, "This man broke 2 cars' worth of rock a day for 22\\u00a0years, for revenge."], ...],
    "highlight": ["revenge.", "DAMN!", "week\\u00a01."],        # a caption containing one of these is ENTIRELY blue
    "serif":     [[37.30, 40.89]],                               # chunks starting here use Crimson Pro (emphasis lines)
    "none":      [[36.2, 38.7]]                                  # e.g. while the message frame shows the line big
  }
Use a non-breaking space (\\u00a0) to keep a number with its unit ("70\\u00a0KM").

Style (Varun's NEW VM SUBTITLE look + our accents):
  * Inter Bold 48, tracking -60, white; solid black rounded box; padding measured around the actual letters (even top/bottom).
  * 2-3 words per caption, max ~18 characters, never crossing a chunk (sentence) boundary.
  * Centred at x 540; y 1413 on full-frame shots and B-roll, on the split line (958) during splits.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
from common import font, Timeline, W, H, FPS, SEAM, CAPTION_Y, BLUE

def groups(chunks):
    out = []
    for a, b, text in chunks:
        words = text.split(" "); wts = [len(w) + 1 for w in words]; tot = sum(wts); t = a; times = []
        for w, wt in zip(words, wts): times.append(t); t += (b - a) * 0.96 * wt / tot
        cur, ct = [], None
        for w, tw in zip(words, times):
            if cur and (len(cur) >= 3 or len(" ".join(cur + [w])) > 18):
                out.append([ct, tw, " ".join(cur), a]); cur, ct = [], None
            if not cur: ct = tw
            cur.append(w)
        if cur: out.append([ct, b + 0.12, " ".join(cur), a])
    for i in range(len(out) - 1): out[i][1] = min(out[i][1], out[i + 1][0])
    return out

def render(text, serif, highlight):
    S3 = 3; f = font("crimson", 58 * S3, wght=600) if serif else font("inter", 48 * S3); tr = 0 if serif else -0.06 * 48 * S3
    words = text.split(" "); blue = (not serif) and any(w in highlight for w in words)
    d = ImageDraw.Draw(Image.new("RGBA", (8, 8))); sp = d.textlength(" ", font=f)
    x = 0.0; placed = []; top, bot, left, right = 1e9, -1e9, 1e9, -1e9
    for w in words:
        for c in w:
            bb = f.getbbox(c)
            if c.strip(): top, bot = min(top, bb[1]), max(bot, bb[3]); left, right = min(left, x + bb[0]), max(right, x + bb[2])
            placed.append((x, c)); x += d.textlength(c, font=f) + tr
        x += sp - tr
    padx, pady = 22 * S3, 15 * S3; Wb, Hb = int(right - left + 2 * padx), int(bot - top + 2 * pady)
    im = Image.new("RGBA", (Wb, Hb), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((0, 0, Wb - 1, Hb - 1), 14 * S3, fill=(BLUE + (255,)) if blue else (0, 0, 0, 255))
    for px, c in placed: dd.text((padx - left + px, pady - top), c, font=f, fill=(255, 255, 255, 255))
    return im.resize((max(1, Wb // S3), max(1, Hb // S3)), Image.LANCZOS)

if __name__ == "__main__":
    E = json.load(open(sys.argv[1])); os.chdir(os.path.dirname(os.path.abspath(sys.argv[1]))); T = Timeline(E["timeline"]); C = E["captions"]; nt = T.new_t
    total = T.new_duration + E.get("tail_hold", 0.8)
    splits = [(nt(s["start"]), nt(s["end"])) for s in E.get("splits", [])]
    none = [(nt(a), nt(b)) for a, b in C.get("none", [])]
    gs = [(nt(s), nt(e), txt, src) for s, e, txt, src in groups(C["chunks"])]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "png", "-pix_fmt", "rgba", E["captions_layer"]], stdin=subprocess.PIPE)
    blank = Image.new("RGBA", (W, H), (0, 0, 0, 0)).tobytes(); cache = {}
    for i in range(int(round(total * FPS))):
        t = i / FPS; cur = next((g for g in gs if g[0] <= t < g[1]), None)
        if t >= T.new_duration and C.get("hide_in_tail"): p.stdin.write(blank); continue
        if cur is None and t >= gs[-1][1] - 0.01: cur = gs[-1]
        if cur is None or any(a <= t < b for a, b in none): p.stdin.write(blank); continue
        s, e, text, src = cur
        serif = any(a <= src < b for a, b in C.get("serif", []))
        y = SEAM if any(a <= s < b for a, b in splits) else CAPTION_Y
        key = (text, serif, y)
        if key not in cache:
            img = render(text, serif, set(C.get("highlight", []))); fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            fr.alpha_composite(img, (W // 2 - img.width // 2, y - img.height // 2)); cache[key] = fr.tobytes()
        p.stdin.write(cache[key])
    p.stdin.close(); p.wait(); print(f"captions: {len(gs)} captions -> {E['captions_layer']}")
