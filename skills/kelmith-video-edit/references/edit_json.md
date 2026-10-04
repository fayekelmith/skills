# edit.json — the whole edit as data

One file describes every layer. **All times are on the ORIGINAL recording** (what word_timing.py reports);
`timeline.json` (from trim.py) maps them onto the trimmed working copy. Paths are relative to edit.json's folder.
Because every decision is data, the same file renders a low-res preview and the final full-res video.

## Fields
| Field | What it is |
|---|---|
| `working_copy` | trimmed A-roll from trim.py (proxy while iterating; full-res trim of the master for the final) |
| `timeline` | timeline.json from trim.py |
| `output` | final MP4 path (previews get `_preview` added) |
| `tail_hold` | seconds the last frame holds after the last word (0.8) |
| `crossfade` | dissolve length between touching B-roll shots (0.2) |
| `shots` | per jump-cut shot: `start`, `end`, `eye`, `headtop` (fractions of frame height, from inspect_recording.py) |
| `punches` | zooms on Kelmith: `start`, `end` (or "end"), `amount` (0.2 = ×1.2), `tier` (emphasis / punchline / dramatic / creep), optional `ramp` for a slow creep |
| `full` | full-screen B-roll: `clip`, `start`, `end`, `kind` (still / stock_video / third_party / ai_video / ai_still / animation), `source` (same picture = same id) |
| `tops` | top-panel shots during splits (1080×958 clips), same fields as `full` |
| `splits` | windows where Kelmith sits in the bottom half: `start`, `end`, optional `eye_y` override |
| `overlays` | `file`, `start`, `end`, `x`, `y`; `image` for PNGs; `scale_w`, `fade_in`, `png_codec` (older PNG-codec .mov tags); a message frame adds `role: "message"` and `text` (the words it spells out) — QA checks they're spoken in that window |
| `captions_layer` | output of captions.py |
| `captions` | `chunks` [[start, end, text]], `highlight` words, `serif` windows, optional `none` windows |

`kind` and `source` feed the QA (2-second limit, no two crops of the same image back to back, frame 1 not AI).

## Example — Dashrath Manjhi v3 (captions shortened)
```json
{
 "working_copy": "aroll.mp4",
 "timeline": "timeline.json",
 "output": "out/mountain_man_v3.mp4",
 "tail_hold": 0.8,
 "crossfade": 0.2,
 "shots": [
  {
   "start": 0,
   "end": 4.03,
   "eye": 0.34,
   "headtop": 0.203
  },
  {
   "start": 4.03,
   "end": 6.57,
   "eye": 0.34299999999999997,
   "headtop": 0.24
  },
  {
   "start": 6.57,
   "end": 16.1,
   "eye": 0.34700000000000003,
   "headtop": 0.228
  },
  {
   "start": 16.1,
   "end": 19.83,
   "eye": 0.376,
   "headtop": 0.23
  },
  {
   "start": 19.83,
   "end": 25.3,
   "eye": 0.371,
   "headtop": 0.245
  },
  {
   "start": 25.3,
   "end": 26.7,
   "eye": 0.34600000000000003,
   "headtop": 0.23800000000000002
  },
  {
   "start": 26.7,
   "end": 27.37,
   "eye": 0.35700000000000004,
   "headtop": 0.23
  },
  {
   "start": 27.37,
   "end": 30.3,
   "eye": 0.355,
   "headtop": 0.242
  },
  {
   "start": 30.3,
   "end": 31.43,
   "eye": 0.36700000000000005,
   "headtop": 0.217
  },
  {
   "start": 31.43,
   "end": 37.37,
   "eye": 0.35,
   "headtop": 0.23
  },
  {
   "start": 37.37,
   "end": 40.9,
   "eye": 0.35,
   "headtop": 0.223
  },
  {
   "start": 40.9,
   "end": 43.2,
   "eye": 0.36700000000000005,
   "headtop": 0.212
  }
 ],
 "punches": [
  {
   "start": 15.02,
   "end": 16.1,
   "amount": 0.08
  },
  {
   "start": 26.7,
   "end": 27.37,
   "amount": 0.2
  },
  {
   "start": 30.3,
   "end": 31.43,
   "amount": 0.12
  },
  {
   "start": 38.7,
   "end": "end",
   "amount": 0.08,
   "ramp": true
  }
 ],
 "full": [
  {
   "clip": "broll/wife.mp4",
   "start": 6.57,
   "end": 8.749,
   "kind": "ai_video",
   "source": "ai_wife"
  },
  {
   "clip": "broll/ridge_full.mp4",
   "start": 8.749,
   "end": 11.021,
   "kind": "still",
   "source": "rajgir"
  },
  {
   "clip": "broll/statue_full.mp4",
   "start": 16.1,
   "end": 16.95,
   "kind": "still",
   "source": "R5"
  },
  {
   "clip": "broll/hammer_burst.mp4",
   "start": 16.95,
   "end": 18.553,
   "kind": "ai_video",
   "source": "ai_hammer"
  },
  {
   "clip": "broll/timelapse_full.mp4",
   "start": 19.83,
   "end": 21.2,
   "kind": "stock_video",
   "source": "pexels_tl"
  },
  {
   "clip": "broll/labourer.mp4",
   "start": 21.2,
   "end": 22.588,
   "kind": "ai_still",
   "source": "ai_labourer"
  },
  {
   "clip": "broll/animA.mp4",
   "start": 22.588,
   "end": 25.3,
   "kind": "animation",
   "source": "animA"
  },
  {
   "clip": "broll/r1_full.mp4",
   "start": 25.3,
   "end": 26.7,
   "kind": "still",
   "source": "R1"
  },
  {
   "clip": "broll/benefit_full.mp4",
   "start": 37.37,
   "end": 38.7,
   "kind": "still",
   "source": "R1"
  }
 ],
 "tops": [
  {
   "clip": "broll/drone_top.mp4",
   "start": 0,
   "end": 2.0,
   "kind": "third_party",
   "source": "abul"
  },
  {
   "clip": "broll/r1_top.mp4",
   "start": 2.0,
   "end": 4.03,
   "kind": "still",
   "source": "R1"
  },
  {
   "clip": "broll/stamp_top.mp4",
   "start": 4.03,
   "end": 5.3,
   "kind": "still",
   "source": "stamp"
  },
  {
   "clip": "broll/statue_top.mp4",
   "start": 5.3,
   "end": 6.57,
   "kind": "still",
   "source": "R6"
  },
  {
   "clip": "broll/animB2.mp4",
   "start": 31.43,
   "end": 37.37,
   "kind": "animation",
   "source": "animB"
  }
 ],
 "splits": [
  {
   "start": 0,
   "end": 4.03,
   "eye_y": 1321
  },
  {
   "start": 4.03,
   "end": 6.57
  },
  {
   "start": 31.43,
   "end": 37.37
  }
 ],
 "overlays": [
  {
   "file": "ov/hook_boxes.mov",
   "start": 0,
   "end": 4.03
  },
  {
   "file": "ov/credit_abul_side.png",
   "start": 0,
   "end": 2.0,
   "image": true,
   "x": "W-overlay_w-14",
   "y": "(958-overlay_h)/2"
  },
  {
   "file": "ov/label_manjhi.png",
   "start": 4.06,
   "end": 5.3,
   "image": true,
   "x": 60,
   "y": 240,
   "fade_in": 0.15
  },
  {
   "file": "ov/tag_gehlaur.mov",
   "start": 5.35,
   "end": 6.57,
   "x": 68,
   "y": 700,
   "scale_w": 864,
   "png_codec": true
  },
  {
   "file": "ov/tag_70km.mov",
   "start": 11.25,
   "end": 14.947,
   "x": 68,
   "y": 180,
   "scale_w": 864,
   "png_codec": true
  },
  {
   "file": "ov/tag_years.mov",
   "start": 19.95,
   "end": 21.2,
   "x": 68,
   "y": 450,
   "scale_w": 864,
   "png_codec": true
  }
 ],
 "captions_layer": "captions.mov",
 "captions": {
  "chunks": [
   [
    0.02,
    4.03,
    "This man broke 2 cars' worth of rock a day for 22 years, for revenge."
   ],
   [
    4.03,
    6.57,
    "Manjhi was a hustler from a small village in Bihar."
   ],
   [
    6.57,
    8.528,
    "When his wife came to offer him some food"
   ],
   [
    8.819,
    10.73,
    "she fell on the way, in the mountains;"
   ],
   [
    11.091,
    14.576,
    "with the nearest doctor being 70 KM away,"
   ],
   [
    15.017,
    16.1,
    "she had no chance."
   ],
   [
    "…",
    "…",
    "(one entry per spoken chunk)"
   ]
  ],
  "highlight": [
   "15 KM.",
   "DAMN!",
   "chance.",
   "revenge.",
   "week 1."
  ],
  "serif": [
   [
    37.3,
    40.89
   ]
  ]
 }
}
```
