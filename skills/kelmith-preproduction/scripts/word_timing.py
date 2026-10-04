"""Word timing from the audio — so cuts and captions land on words, never on guesses.

Usage:
  python word_timing.py recording.mp4 --inspect work/inspect.json --out work/words.json
  python word_timing.py recording.mp4 --check 31.4 35.6 "his dedication shortened a fifty five kilometer distance"

What it does:
  1. Splits the speech into chunks at the pauses found by inspect_recording.py.
  2. Runs offline speech recognition (pocketsphinx) on each chunk and records every recognised word with its time.
     The recogniser mishears names and slang, but its word TIMES are reliable — that's what we use.
  3. You (Claude) map the script onto these chunks: which sentence starts in which chunk, where each key word sits.
     Always check the chunk right after every pause: a pause can come BEFORE the end of a sentence
     ("…55 KM distance [pause] to 15 KM") — spreading a sentence evenly across a chunk caused a 1-second drift once.
  --check tests which of your candidate wordings fits a chunk best (grammar-constrained recognition).
"""
import argparse, json, subprocess
import numpy as np

def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16)

def recognise(x, a, b, grammar=None):
    from pocketsphinx import Decoder
    d = Decoder(samprate=16000, loglevel="ERROR")
    if grammar:
        d.add_jsgf_string("g", "#JSGF V1.0;\ngrammar g;\npublic <s> = " + " | ".join(f"( {g} )" for g in grammar) + " ;"); d.activate_search("g")
    d.start_utt(); d.process_raw(x[int(max(0, a - 0.05) * 16000):int((b + 0.05) * 16000)].tobytes(), full_utt=True); d.end_utt()
    h = d.hyp()
    words = [(s.word, round(a + s.start_frame / 100, 2), round(a + s.end_frame / 100, 2)) for s in d.seg()
             if h and not s.word.startswith("<") and s.word not in ("[NOISE]", "<sil>")]
    return (h.hypstr if h else ""), words

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--inspect"); ap.add_argument("--out", default="words.json")
    ap.add_argument("--check", nargs="+", help="start end 'candidate one' 'candidate two' ...")
    a = ap.parse_args(); x = load_audio(a.video)
    if a.check:
        s, e = float(a.check[0]), float(a.check[1]); hyp, _ = recognise(x, s, e, grammar=[c.lower() for c in a.check[2:]])
        print(f"{s}-{e}: best fit -> {hyp or 'none of them (wording differs — listen again)'}"); raise SystemExit
    rep = json.load(open(a.inspect)); dur = rep["duration"]
    bounds, t = [], 0.0
    for p0, p1 in rep["pauses"]:
        if p0 - t > 0.25: bounds.append((t, p0))
        t = p1
    if dur - t > 0.25: bounds.append((t, dur))
    chunks = []
    for s, e in bounds:
        hyp, words = recognise(x, s, e)
        chunks.append({"start": round(s, 3), "end": round(e, 3), "heard": hyp, "words": words})
        print(f"{s:6.2f}-{e:6.2f}  {hyp}")
    json.dump({"chunks": chunks, "cuts": rep.get("cuts", [])}, open(a.out, "w"), indent=1)
    print(f"-> {a.out}  (map your script onto these chunks; note jump cuts {rep.get('cuts', [])})")
