# Manual QA checklist (run after scripts/qa.py, on every render)

Open `qa/sheet_timeline.png` and `qa/sheet_transitions.png`, then spot-check moments at full size
(`ffmpeg -ss T -i video.mp4 -frames:v 1 check.png`). Tick every line. A failed line is fixed, or explained to Kelmith.

## 1. Story and meaning (the script can't check these)
- [ ] Every beat's picture matches what the line MEANS, not just a word in it (benefit → the result in use, not a tomb; after "she fell" → no shot of her walking fine).
- [ ] No picture contradicts the facts (no film stills presented as real, no AI face presented as the real person, estimates shown with "≈").
- [ ] The layout does the right job: SHOW → full-screen B-roll, EXPLAIN → split, FEEL → Kelmith full-frame.
- [ ] Any message frame spells out words Kelmith is saying at that moment (no unspoken end cards); captions are hidden for that line.
- [ ] History videos: 2–3 receipts on screen (highlighted source line, real map, credible clip).

## 2. Sync (word level)
- [ ] Every cut, tag and animation beat lands on its word (±3 frames). Check the words after every pause — the classic drift point.
- [ ] Animation labels appear as the words are said (e.g. "55 KM" on "fifty-five"), not before.
- [ ] Captions match what he actually SAID, not the script (use word_timing.py --check when unsure).
- [ ] No caption on screen during a long pause or over the wrong speaker line.

## 3. Transitions and pace
- [ ] No cut between two crops of the same image.
- [ ] B-roll → B-roll: soft 0.2 s dissolve. To/from Kelmith: clean hard cut.
- [ ] Layout switches only at sentence boundaries.
- [ ] No still or third-party clip longer than 2 s; a new picture about every 1.5 s overall.
- [ ] No black, frozen or duplicate frames at the start, end or any join (look at sheet_transitions).

## 4. Hook (first 5 seconds)
- [ ] Frame 1: Kelmith's face + something real. Not AI.
- [ ] At least two layout changes in the first 3–5 s.
- [ ] Hook title readable within ~1 s: solid boxes, white on black, payoff line on blue, no grey, no underline.

## 5. Framing
- [ ] Full-frame: eyes on the upper third in every shot, including punch-ins (eyes don't jump).
- [ ] Punch-in strength matches the moment: the dramatic reaction is a hard zoom cut ×1.4–1.6 on the exact word (1–2 per video); punchlines ×1.2–1.3; emphasis ×1.08–1.12.
- [ ] Splits: eyes on/near the lower third, ≥ 100 px headroom, head never touching the line, face inside the safe frame.
- [ ] B-roll fills the frame and is centred on the frame (x 540). Subject not cut off by the crop.
- [ ] Key content inside x 60–940, y 220–1470 (orange box on the sheet).

## 6. Captions and text
- [ ] Solid black boxes, even padding; key-word captions entirely blue; serif only on the emphasis lines.
- [ ] 2–3 words per caption, breaks at natural phrases ("of rock a / day" is a bad break), no typos, numbers kept with their units.
- [ ] y 1413 on full-frame/B-roll, on the split line during splits; never over his face.
- [ ] Tags only for story facts; they type on cleanly and never cover a face or the subject of the shot.
- [ ] Topic label and tags don't overlap each other or the photo's subject.

## 7. Credits, licences, AI
- [ ] Every Wikimedia (CC BY-SA) photo carries its small credit on screen ("(cropped)" if cropped) and in the description.
- [ ] Third-party clips: ≤ 2 s, muted, faint side credit; permission requested where possible.
- [ ] AI clips: faceless or no real person, never frame 1; flagged for the AI-content label on upload.
- [ ] No film stills, no agency photos without a licence.

## 8. Quality
- [ ] Upscaled stills and AI clips look acceptable at phone size (check two frames at 100%).
- [ ] Small credit text is legible but unobtrusive.
- [ ] No compression blocking in dark areas.

## 9. Technical
- [ ] 1080×1920, 30 fps, H.264, AAC. Duration as expected (with the final hold).
- [ ] Audio exactly as recorded, only cut (no limiter, no gain change). Voice only (no stray audio from B-roll clips).
- [ ] Final render made from the full-resolution master, not the proxy.

## 10. Before sending
- [ ] Short note for Kelmith: what changed, QA flags (fixed or why they stay), open decisions.
- [ ] New lessons added to lessons_log.md and flagged for the Figma moodboard.
