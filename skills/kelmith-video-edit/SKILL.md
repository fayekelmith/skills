---
name: "kelmith-video-edit"
description: "Edit Kelmith's short-form storytelling videos (Instagram Reels + YouTube Shorts, 9:16) from an approved story map into a finished MP4 — Varun Mayya layout (full-screen B-roll, split screens, captions) plus Kelmith's own text elements — and run the detailed QA pass before anything is sent. Use this whenever Kelmith sends a recording or approved story map to edit, asks for a new version or fixes to an edit (\"v2\", \"fix the cut at 12s\", \"make the pacing faster\"), or asks for the final render. Also use it to check an existing render against the channel's rules."
---

# Kelmith video edit

Turns an approved story map and beat board + recording + B-roll into a finished vertical video, then checks it.
The story map comes from the pre-production skill; sound comes afterwards from the sound skill.
Claude never adds music or sound effects — the output carries Kelmith's voice only.

The rules below come from real mistakes on the first two videos (Anandibai Joshi, Dashrath Manjhi).
Each one says why it exists, so apply the reasoning, not just the letter.

## Before you start

- Get the approved story map (beats, layout per beat, assets), its beat board and the trimmed recording. No story map → stop and use the pre-production skill; editing without one produced most of the early rework.
- The look's source of truth is the design system **Kelmith Storytelling** (https://claude.ai/artifact/RDp86dX6jbkFAHLYUvXzSD); its boards are on the Claude Design canvas **Storytelling Boards** (https://claude.ai/artifact/W2X4L2pTpbBkbGGgRz5nfZ).
- Keep the upload untouched as the master. Work on a low-res copy until Kelmith approves; the final render re-runs from the master.
- Fonts: `bash scripts/fetch_fonts.sh work/fonts` then `export KELMITH_FONTS=$PWD/work/fonts`.
- Scripts need: ffmpeg, Pillow, numpy, opencv-python, mediapipe==0.10.14 (older build that ships its own segmentation model), pocketsphinx.

## Pipeline

1. **Inspect** — `python scripts/inspect_recording.py rec.mp4 --out work/inspect.json --sheet work/sheet.png`
   Gives jump cuts, pauses, loudness and per-shot eye line / top of head. Look at the sheet: eyes on the upper third? head inside the safe frame?
2. **Word timings** — `python scripts/word_timing.py rec.mp4 --inspect work/inspect.json --out work/words.json`
   Map every script sentence onto the chunks. Check the chunk after every pause — a pause can sit *before* the end of a sentence. Use `--check start end "wording a" "wording b"` when unsure what was said. Never spread a sentence evenly over a chunk (that caused a 1-second drift and a wrong picture under "to 15 KM").
3. **Trim dead frames** — `python scripts/trim.py rec.mp4 --inspect work/inspect.json --out work/aroll.mp4 --timeline work/timeline.json --proxy`
   Pauses ≥ 0.25 s become 0.14 s; `--keep-long T` keeps one deliberate beat (e.g. before the final question). Audio is only cut — never limited or re-levelled.
4. **Build B-roll and text** — `scripts/broll.py` (stills fill the frame; `--card` only for landscape video), `scripts/text_overlays.py` (hook title, tags, label, side credit, message frame), animations and collage cards from their approved storyboards.
5. **Write edit.json** — every layer with ORIGINAL-recording times. Format and a full example: `references/edit_json.md`.
6. **Captions** — `python scripts/captions.py work/edit.json`
7. **Compose** — `python scripts/compose.py work/edit.json --preview` while iterating (use `--range a b` to check one moment); final: point `working_copy` at a non-proxy trim of the master and run without `--preview`.
8. **QA** — `python scripts/qa.py work/edit.json --out work/qa` then the manual checklist. Details below. Nothing is sent before this passes or every flag is explained.
9. **Send** — the MP4 plus a short note: what changed, what the QA found, anything Kelmith must decide.

## The rules (why they exist)

**Layout has a job.** Full-screen B-roll SHOWS the story. A split EXPLAINS a fact while Kelmith reacts. Kelmith full-frame FEELS: emotion, punchlines, direct questions. Pick the layout from the job of the line, and switch only at a sentence boundary — mid-sentence switches felt like mistakes to viewers.

**The hook (first 3-5 s).** Frame 1 shows Kelmith's face and something real (never an AI clip — an AI first frame reads as "AI video" and people scroll). Within the first 5 s there are at least two layout changes (e.g. full-screen real footage → split → Kelmith full-frame): a static 6-second split lost attention.

**Eye level and headroom.** Full-frame: eyes on the upper third (640 px) — compose.py anchors every shot and every punch-in on the eyes. Splits: eyes drop to the lower third (1280 px) and there is always ≥ 100 px between the top of his head and the split line (958 px); compose pushes him down when needed. Never let the line cut or touch his head.

**Pace.** A new picture about every 1.5 s. Stills and third-party clips are on screen 2 s at most, never 3. Other creators' clips: 1–2 s, muted, faint side credit.

**B-roll craft.**
- Fill the frame, centred on the FRAME (x 540). Small cards looked lost; cards centred on the safe area looked off-centre.
- One continuous move per image. Cutting between two crops of the same picture reads as a glitch — use a different picture.
- Cut his own shots as short sequences, wide → medium → detail, so a 1.5 s pace never repeats a framing.
- Soft 0.2 s dissolve between two B-roll shots; hard cuts only to and from Kelmith.
- Meaning check: the picture must match what the line MEANS. "So that no one else suffers" over his tomb was wrong — it needed the path in use today.

**Text.**
- Captions: Varun's NEW VM SUBTITLE look — Inter Bold, solid black box, even padding around the letters; a caption with a key word is entirely blue (never a blue word inside a black box); Crimson Pro for lines that need weight. 2–3 words, y 1413, on the split line during splits.
- Tracking is pinned on every style: captions −0.06 em (Premiere −60), everything else 0.
- Hook title: solid boxes, white on black, the payoff line on blue. No grey, no underlines.
- Typewriter tags (Special Elite) carry story facts only — dates, places, names, distances. Credits are never tags.
- Message frame: only on a line Kelmith actually says, at the moment he says it — the big Crimson Pro text spells out his words while his shot is dimmed behind it (2–3 s), and normal captions hide for that line. Never put a line he doesn't say on screen this way (an end-card message nobody speaks felt tacked on). If the central line isn't in the script, it can still be the thumbnail.

**History videos need receipts.** Two or three on-screen research assets — a Wikipedia line with a blue highlight sweep, a real map, a 1–2 s credible clip. Credibility is the product. A receipt may be a collage piece (the source on paper, torn and taped) as long as the key line still sweeps blue and the credit stays under it.

**Punch-ins have three strengths.** Emphasis ×1.08–1.12 on a key word; punchline ×1.2–1.3, hard cut in and out;
dramatic reaction ("DAMN!") ×1.4–1.6 as a zoom cut on the exact frame of the word, held 0.5–0.8 s, then a hard cut out —
1–2 per video at most, or none of them land. All anchored on the eyes. A 1.2× punch on "DAMN!" felt too soft to viewers.
Mark each punch with its `tier` in edit.json; the sound skill puts a hit on the dramatic frame.

**Animation is the minimum necessary.** Only if footage can't show it, it explains one thing, and it's simple — 1–2 per video (Bauhaus and collage together), storyboarded and approved first, then timed to the exact words (the map's "15 KM" must land on "fifteen"). Build it in three layers: background, characters & objects, motion.

**Collage cards** (only from an approved storyboard). A place or person intro after the hook, never frame 1: full frame, or the split's top panel while he reacts. Real photos only, each credited. Pieces get a 10–14 px white or torn paper edge, a 2–4 px soft shadow and a 2–3° turn; 3–5 per card, one hero piece. One giant Geist Black word (white, ink or cream) on one flat palette colour. Captions stay on their line; letters and pieces stay inside the safe frame, and only the ground and loose paper bleed off the edges. Motion: the word slides in first, pieces pop in 0.10–0.15 s apart, one slow push of 100–105 % on the whole card, pieces may step at 12 fps; exit on a cut to him. Never two collage cards in a row.

**Textures.** Only cards Kelmith set to Adopted in the Notion Textures view, with the recipes in the design system's Collage and texture section: paper under the shapes, grain over animation and collage clips only, light and short (grain eats bitrate). Never over his face. Until a card is adopted, grounds stay flat.

**Safe frame.** Everything important inside x 60–940, y 220–1470 (fits Reels AND Shorts).

**Sound.** Kelmith's audio is never processed: cuts only — no limiter, no gain, no normalising, even if it peaks at 0 dB. Levels, limiter settings, music and effects are recommendations from the sound skill; he mixes himself.

Full style values (colours, fonts, sizes, positions): `references/style_rules.md`.

## QA pass (do all of it, every render)

### A. Automated — `python scripts/qa.py work/edit.json --out work/qa`
Checks and fails on:
1. Format 1080×1920 @ 30 fps, duration = trimmed length + tail hold, audio present.
2. Peaks and loudness are reported (not fixed) so the sound map can advise on them.
3. Pace: average picture length ≤ 2 s (counted from the edit, since dissolves hide cuts from scene detection).
4. No still / third-party clip longer than 2 s.
5. No two back-to-back shots from the same source image.
6. No layout switch more than 0.35 s away from a sentence or pause boundary.
7. Hook: ≥ 2 layout changes in the first 5 s; frame 1 shows Kelmith; frame 1 is not AI.
8. Headroom ≥ 80 px in every split (face detection on the render).
9. Eye level within 70 px of the upper third on full-frame shots.
10. Captions inside the safe frame.
12. Message frames spell out spoken words: each one (`role: message`) must sit on a caption line it matches.
11. Punch-in strengths: dramatic ones ×1.4–1.6 and at most 2; punchlines ×1.2–1.3.
It also writes `sheet_timeline.png` (1 frame/s with safe frame + thirds) and `sheet_transitions.png` (just before/after every picture change) for the manual pass.

### B. Manual — `references/qa_checklist.md`
Walk every item with the sheets open and spot-check moments at full resolution. The script can't judge meaning, taste or timing feel — you can. The checklist covers: story and meaning at every beat, word-level sync of cuts/tags/animations, transitions, hook, captions (wording, breaks, highlights), text elements, credits and licences, AI use and labelling, sharpness, and the final technical pass.
Also check: no collage card in frame 1 or under the hook; textures only from Adopted cards and never over his face; every collage photo credited.

### C. Report
Send Kelmith: the video, the list of what changed, every flag with either the fix or the reason it stays, and open decisions. Log new lessons in `references/lessons_log.md` and as a card in the Notion Reference library (the Figma moodboard is retired) — that's how the next video gets easier.