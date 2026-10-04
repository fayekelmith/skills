"""Kelmith's own text elements ("secret sauce"), rendered as transparent overlays.

  python text_overlays.py hook  "22 YEARS." "1 HAMMER." "1 MOUNTAIN." --out ov/hook.mov [--times 0.15 0.45 0.75] [--dur 4.1]
  python text_overlays.py tag   "GEHLAUR, BIHAR" --out ov/tag_gehlaur.mov            (typewriter, types on in ~0.6 s)
  python text_overlays.py label "THE MOUNTAIN MAN" "MANJHI" --out ov/label.png       (kicker + big word)
  python text_overlays.py credit "Video: Abul Ola Vlogs" --out ov/credit.png         (faint vertical side credit)
  python text_overlays.py message "So that no one" "else has to face" "the same fate" "his wife did." \
         --frame still.png --out ov/message_frame.png     (only for a line he SAYS, shown while he says it)

Rules baked in (from the moodboard):
  * Hook title: solid boxes, white text on black, the LAST (payoff) line on blue. No grey, no underlines. Boxes pop in.
  * Tags (Special Elite) are for story facts only: dates, places, names, distances. Never for credits.
  * Credits for other people's footage: small, faint, on the side — noticed only by someone looking for it.
"""
import argparse, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from common import font, rgb_writer, INK, BLUE, OFF, CREAM, GREY, W, H, FPS

S = 2
def ease_back(x, s=1.8):
    x = max(0, min(1, x)) - 1; return x * x * ((s + 1) * x + s) + 1

def hook(lines, out, times=None, dur=4.1, x=60, y0=250):
    times = times or [0.15 + 0.3 * i for i in range(len(lines))]
    f = font("geist", 76 * S, wght=800); p = rgb_writer(out, W, H, alpha=True)
    for i in range(int(dur * FPS)):
        t = i / FPS; im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); y = y0 * S
        for k, (txt, t0) in enumerate(zip(lines, times)):
            bg = BLUE if k == len(lines) - 1 else INK
            tw = ImageDraw.Draw(Image.new("RGBA", (8, 8))).textlength(txt, font=f)
            bw, bh = int(tw + 44 * S), int(106 * S)
            if t >= t0:
                box = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
                bd.rounded_rectangle((0, 0, bw - 1, bh - 1), 14 * S, fill=bg + (240,)); bd.text((22 * S, 8 * S), txt, font=f, fill=(255, 255, 255, 255))
                sc = max(0.01, 0.85 + 0.15 * ease_back((t - t0) / 0.28)); a = min(1, (t - t0) / 0.12)
                box = box.resize((max(1, int(bw * sc)), max(1, int(bh * sc))), Image.LANCZOS)
                if a < 1: box.putalpha(box.getchannel("A").point(lambda v: int(v * a)))
                im.alpha_composite(box, (x * S, int(y + (bh - box.height) / 2)))
            y += bh + 10 * S
        p.stdin.write(im.resize((W, H), Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()

def tag(text, out, size=44, dur=2.8):
    f = font("elite", size * S); full = ImageDraw.Draw(Image.new("RGBA", (8, 8))).textlength(text, font=f)
    cw, ch = int(full + 56 * S + 40), int(size * S + 34 * S + 20)
    p = rgb_writer(out, cw // S * 1, ch // S * 1, alpha=True)
    for i in range(int(dur * FPS)):
        t = i / FPS; n = min(len(text), int(t / (0.6 / max(6, len(text)))) + 1)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        x0, x1 = 10, cw - 10; h = size * S + 34 * S
        d.rounded_rectangle((x0, 10, x1, 10 + h), 12 * S, fill=INK + (255,))
        d.rectangle((x0, 10 + h - 8 * S, x0 + (x1 - x0) * n / len(text), 10 + h), fill=BLUE + (255,))
        d.text((x0 + 28 * S, 10 + 12 * S), text[:n], font=f, fill=CREAM + (255,))
        p.stdin.write(im.resize((cw // S, ch // S), Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()

def label(kicker, word, out, scale=0.75):
    fk = font("geist", 40 * S, wght=600); ft = font("geist", 110 * S, wght=900); d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    padx, pady, dot, gap = 30 * S, 24 * S, 22 * S, 22 * S
    Wd = int(max(d.textlength(kicker, font=fk), dot + gap + d.textlength(word, font=ft)) + 2 * padx); Hd = int(pady + 56 * S + 120 * S + pady)
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, Wd, Hd), 4 * S, fill=INK + (179,)); d.text((padx, pady), kicker, font=fk, fill=OFF + (255,))
    ty = pady + 56 * S; d.ellipse((padx, ty + 60 * S, padx + dot, ty + 60 * S + dot), fill=BLUE + (255,))
    d.text((padx + dot + gap, ty), word, font=ft, fill=(255, 255, 255, 255))
    im.resize((int(Wd / S * scale), int(Hd / S * scale)), Image.LANCZOS).save(out)

def credit(text, out):
    f = font("inter", 22 * 3, opsz=14, wght=450); w = ImageDraw.Draw(Image.new("RGBA", (8, 8))).textlength(text, font=f)
    im = Image.new("RGBA", (int(w + 20), int(22 * 3 * 1.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((12, 6), text, font=f, fill=(0, 0, 0, 70)); d.text((10, 4), text, font=f, fill=(255, 255, 255, 150))
    im.resize((im.width // 3, im.height // 3), Image.LANCZOS).rotate(90, expand=True).save(out)

def message(lines, frame, out, x=84, y=300, size=92, dim=0.45, note=None):
    """The message frame: Kelmith's shot softened and dimmed, the line large in Crimson Pro in the empty space.
    Use it ONLY for a line he actually says, timed to his words (it spells out what he's saying); hide normal captions
    for that line. Never as an unspoken end card. The thumbnail may reuse the central line regardless."""
    fr = Image.open(frame).convert("RGB").resize((W, H))
    fr = ImageEnhance.Brightness(fr.filter(ImageFilter.GaussianBlur(3))).enhance(dim); d = ImageDraw.Draw(fr); f = font("crimson", size, wght=500)
    for ln in lines: d.text((x, y), ln, font=f, fill=OFF); y += int(size * 1.13)
    if note: d.text((x + 2, y + 30), note, font=font("geist", 30, wght=500), fill=GREY)
    fr.save(out)

if __name__ == "__main__":
    kind = sys.argv[1]; ap = argparse.ArgumentParser(); ap.add_argument("kind"); ap.add_argument("text", nargs="+"); ap.add_argument("--out", required=True)
    ap.add_argument("--times", type=float, nargs="*"); ap.add_argument("--dur", type=float, default=4.1); ap.add_argument("--frame")
    a = ap.parse_args()
    if kind == "hook": hook(a.text, a.out, a.times, a.dur)
    elif kind == "tag": tag(" ".join(a.text), a.out)
    elif kind == "label": label(a.text[0], a.text[1], a.out)
    elif kind == "credit": credit(" ".join(a.text), a.out)
    elif kind == "message": message(a.text, a.frame, a.out)
    print("->", a.out)
