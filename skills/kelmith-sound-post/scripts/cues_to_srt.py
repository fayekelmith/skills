"""Turn a sound cue list into an .srt that Premiere imports as timeline markers (captions track).

  python cues_to_srt.py cues.json --out sound_cues.srt
cues.json: [{"start": 0.0, "end": 1.0, "text": "MUSIC A in - Raag Yeman from 0:00, -26 dB"}, ...]
"""
import argparse, json

def ts(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cues"); ap.add_argument("--out", default="sound_cues.srt"); a = ap.parse_args()
    cues = sorted(json.load(open(a.cues)), key=lambda c: c["start"])
    with open(a.out, "w") as f:
        for i, c in enumerate(cues, 1):
            end = c.get("end", c["start"] + 1.0)
            f.write(f"{i}\n{ts(c['start'])} --> {ts(max(end, c['start'] + 0.3))}\n{c['text']}\n\n")
    print(f"{len(cues)} cues -> {a.out}")
