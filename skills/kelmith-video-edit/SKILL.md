---
name: "kelmith-video-edit"
description: "Edit Kelmith's short-form storytelling videos (Reels + Shorts, 9:16) pass by pass as editable MOV layers plus a whole-sequence Premiere XML, reviewed on a frame-by-frame timeline page, with the full QA pass. Use for any edit, new pass, fix or render check."
---

# Kelmith video edit

Turns an approved story map and beat board + recording + B-roll into a vertical video built **pass by pass in Kelmith's own Premiere timeline**. Every pass hands him editable layers and an XML of the whole sequence, checked frame by frame, plus a timeline page where he comments and edits frame by frame.
The story map comes from the pre-production skill; sound comes afterwards from the sound skill.
Claude never adds music or sound effects. The output carries Kelmith's voice only, plus any borrowed spoken line he approved, which keeps its own audio.

The rules come from real mistakes on the videos so far (Anandibai Joshi, Dashrath Manjhi, Harekala Hajabba, Bachendri Pal, Chandigarh). Each one says why it exists, so apply the reasoning, not just the letter.

**This file wins.** The bundled references and scripts are older than these rules:
- `references/style_rules.md`, `references/qa_checklist.md` and `scripts/captions.py` still describe blue key-word caption boxes, the boxed three-row hook title and top-corner tags.
- `scripts/compose.py` and `scripts/qa.py` lack frame-exact timing and the leak check, and assume 30 fps.
Where anything disagrees with this file, follow this file. The patches are under **Script fixes**.

**On-screen text: tags only (Kelmith's rule, 30 Nov 2026). This beats every other section of this file.**
- The only text Claude puts on the picture is typewriter tags (Special Elite): places, dates, distances, amounts, in the text zone.
- Claude adds no captions or subtitles, no hook type block or title, no message frame, no name titles, no big phrases or emphasis type, no lesson block, no counters and no series marks. Kelmith adds all of these in Premiere.
- Text that is part of a real picture stays: a receipt, a newspaper, a calendar page, the place names on a map.
- Animations and collage cards carry no words beyond tag facts. Build a collage card without its giant word; Kelmith adds one if wanted.
- Credits a licence needs aren't burned in. List each one (credit text, clip, time) in the edit guide for Kelmith to add.
- Where the sections below describe captions, the hook block, the message frame, name titles or other type, read them as notes on how Kelmith styles that text, not as build steps.
- If Kelmith asks for captions as a file, hand over a word-accurate `captions.srt`; never put them on the picture.

## How work is delivered (locked in by Kelmith, Oct 2026)

He locked this in after Chandigarh as the workflow for every video ("this is it… we'll improve it"). It replaces sending a finished MP4.
- **Editable first.** Every piece is something he can change in Premiere:
  - overlays and text as ProRes 4444 MOV with alpha;
  - opaque processed shots as ProRes 422 HQ MOV;
  - stills as PNG (captions only as an SRT file, and only when Kelmith asks).
  - **Text sits on its own layers**, one line per layer when its alignment could change, so he moves or re-aligns it with Motion → Position. Give the Position values for left, centred and right in the README.
  - **MP4 only when it's needed**: review proxies, chat previews, the timeline page's video.
- **One piece at a time, pass by pass.** Each pass goes in `<Video>/handoff/passN/`, holding:
  - `elements/`, `shots/`, `layers/`, `credits/`;
  - the XML;
  - a `README.md` with a table of tracks, files and timecodes, the import steps and any assumption;
  - `preview/`.
- **Every pass XML is the whole sequence.** FCP7 xmeml at HIS sequence's size and frame rate, read from his exported XML (Chandigarh: 2160×3840, 25 fps):
  - `alphatype straight` on alpha MOVs;
  - clipitem and file ids unique across passes (prefix `p<pass>-`): a reused file id linked the wrong media.
  - A part-only pass (an ending) also gets the full sequence with it spliced in.
- **The timeline page and its .md are rebuilt after every pass** with the **kelmith-timeline** skill (the kit lives in the Content project docs `claude/timeline-kit/`). Never by hand.
  - When he says "apply my timeline notes", that skill reads his comments and frame edits from the page, and they go into the next pass.
- **Layers are checked against the baked version:** composite them back and diff against the original frames before sending.
- **When a layer covers what's under it in his Premiere**, Premiere is ignoring the alpha. On a dark matte this looks like each new line wiping out the one before (Chandigarh's final card, Oct 2026).
  - First check the stacking. Lines that build up must sit on separate tracks: on one track, each clip cuts off the one before it.
  - Then Interpret Footage on those files, with both Ignore Alpha Channel and Invert Alpha Channel unticked.
  - If it persists, make Animation-codec copies in `passN/layers_animation/` (`ffmpeg -i x.mov -c:v qtrle -pix_fmt argb`; a few MB each for text). He swaps them in with Replace Footage, which keeps his trims and Position.
  - Check that the copies keep the frame count and stay transparent (alphaextract) before sending.
  - Once he confirms which format his Premiere reads, make that the default for text layers.
- **"How would it look?" or "how do I do this in Premiere?"** gets an artifact page, not a long chat reply. He asked for artifacts with a simple, essential timeline (Oct 2026). The page has:
  - mockup frames rendered from the real layers;
  - an essential timeline of the tracks involved;
  - the numbers to type, tap to copy;
  - numbered Premiere steps;
  - an A/B toggle when there are two options;
  - a troubleshooting box when he reports a problem.
  Copy it into the pass folder too. Chandigarh's "Final Card" page is the model.

## Before you start

- Get the approved story map (beats, layout per beat, assets), its beat board, the approved motion tests and the trimmed recording. No story map → stop and use the pre-production skill; editing without one produced most of the early rework.
- The look lives in the design system **Kelmith Storytelling** (https://claude.ai/artifact/RDp86dX6jbkFAHLYUvXzSD) and on the Claude Design canvas **Storytelling Boards** (https://claude.ai/artifact/W2X4L2pTpbBkbGGgRz5nfZ). Until their October update is approved, they still show blue key-word captions, the boxed hook title, top-corner tags and the mountain-and-route Hard Mode kit. Follow this file where they differ.
- Keep the upload untouched as the master. Work on a low-res copy until Kelmith approves. Layers and XMLs are made for his master's size and frame rate.
- Fonts: `bash scripts/fetch_fonts.sh work/fonts` then `export KELMITH_FONTS=$PWD/work/fonts`.
- Scripts need ffmpeg, Pillow, numpy, opencv-python, mediapipe==0.10.14 (the older build that ships its own segmentation model) and pocketsphinx. Motion pieces need Playwright with headless Chromium.
- Never use Everygen (his call). His Chrome is his real account: read only.
- During a build, collect lessons in the video's plan doc in the Content project. The skills are updated after the video is done, not mid-build.

## Pipeline

1. **Inspect**: `python scripts/inspect_recording.py rec.mp4 --out work/inspect.json --sheet work/sheet.png`.
   - It gives jump cuts, pauses, loudness, and each shot's eye line and top of head.
   - On the sheet, check: are the eyes on the upper third, and is the head inside the safe frame?
2. **Word timings**: `python scripts/word_timing.py rec.mp4 --inspect work/inspect.json --out work/words.json`.
   - Map every script sentence onto the chunks, and check the chunk after every pause: a pause can sit before the end of a sentence.
   - When unsure what he said, use `--check start end "wording a" "wording b"`.
   - Never spread a sentence evenly over a chunk; that caused a 1 s drift.
   - Listen to every interjection and repeat. He said "Oi!", not the script's "Ohooo!", and "kya baat hai" five times.
3. **Trim dead frames**: `python scripts/trim.py rec.mp4 --inspect work/inspect.json --out work/aroll.mp4 --timeline work/timeline.json --proxy`.
   - Pauses of 0.25 s or more become 0.14 s.
   - Keep 0.3 s at deliberate beats: before a punchline, after "And then…", before a borrowed line.
   - Keep about 0.5 s where a receipt or card has to land. Tight trims starved a receipt of screen time.
   - Audio is only cut, never limited or re-levelled.
   - When he cuts the A-roll himself in Premiere, skip this: build on his exported XML instead.
4. **Build B-roll, text and motion**.
   - B-roll: `scripts/broll.py`. Stills fill the frame; `--card` is only for landscape video.
   - Tags, calendar pages and cards come from the design system's components (its React bundle); no type blocks, name titles or counters, since Kelmith adds those. Render them frame by frame in headless Chromium, with the word times as cues: alpha → ProRes 4444 `.mov`, opaque → ProRes 422 HQ `.mov` (H.264 only for previews). Build each one from its approved motion test.
   - `scripts/text_overlays.py` is retired: no hook title, and credits go in the edit guide instead of on the picture.
5. **Write edit.json**: every layer with ORIGINAL-recording times. Format and a full example: `references/edit_json.md`. Mark each punch's `tier` (emphasis, punchline, dramatic, rhythm, creep), and put `"cut": true` on a B-roll shot that hard-cuts in (no dissolve).
6. **Captions: skip.** Kelmith does the captions. Don't run `captions.py` or put any caption on the picture. If Kelmith asks for a captions file, export a word-accurate `captions.srt` from words.json.
7. **Preview the pass**: `python scripts/compose.py work/edit.json --preview` (with `--range a b` for one moment). It's an MP4 proxy for review, never the deliverable.
8. **QA**: `python scripts/qa.py work/edit.json --out work/qa` (it includes the leak check), then the manual checklist. Nothing is sent before this passes or every flag is explained.
9. **Deliver the pass**: the layers (MOV), the whole-sequence XML and the pass README go to `handoff/passN/` on his Mac.
10. **Rebuild the timeline** (kelmith-timeline skill). Republish the page, and update `claude/<slug>-timeline.md`.
11. **Send**: a short note (what changed, what the QA found, what Kelmith must decide) with the preview. He builds the cut in Premiere.

## The rules (why they exist)

**Layout has a job.**
- Full-screen B-roll SHOWS the story. A split EXPLAINS a fact while Kelmith reacts. Kelmith full-frame FEELS: emotion, punchlines, direct questions.
- Pick the layout from the job of the line, and switch only at a sentence boundary: mid-sentence switches felt like mistakes.
- When the picture carries the line (an avalanche, a headline, the summit), show it full screen without him. In a split, half the frame competed with it.

**The hook (first 3–5 s).**
- Frame 1 is Kelmith's face and something real, never an AI clip: an AI first frame reads as "AI video" and people scroll. A tight black-and-white shot of him, held for the whole first shot, worked.
- At least two layout changes in the first 5 s. A static 6 s split lost attention.
- The hook is a **type block** built on his words, not a boxed title (his instahook reference):
  - Small connecting words (Geist Bold, about 44 px) tuck onto the corners of huge idea words (Geist Black, about 124 px, and Crimson Pro Italic, about 250 px).
  - The end of the sentence ticks underneath one word at a time and stops on the payoff, which turns blue as type, never as a box.
  - Every word lands on its spoken frame.
  - The block stays fixed in the lower middle (its top at about y 1000) while the shots change behind it, over a soft dark fade from y 760 to y 1740.
  - No captions under it.
- **Cold open (optional, his V2 idea).** Copy the episode's strongest 1–2 s to the front (on Bachendri Pal, the last two "kya baat hai" beats), then hard-cut into the hook. The moment also stays where it was. Build it as its own version from the final's frames, cut the audio on exact samples, and check the join for a click and for leak frames.

**Eye level and headroom.**
- Full frame: his eyes sit on the upper third (640 px). compose.py anchors every shot and every punch-in on the eyes.
- Splits: his eyes drop to the lower third (1280 px), with at least 100 px between the top of his head and the split line (958 px). compose pushes him down when needed.
- The line never cuts or touches his head.

**Pace.**
- A new picture about every 1.5 s.
- No B-roll shot under 1 s: two pictures that would each be shorter merge into one frame instead.
- Stills and third-party clips stay on screen 2 s at most, never 3. A borrowed spoken line may run whole when Kelmith decides (her 2.63 s line).
- Other creators' clips: 1–2 s, muted, with a faint side credit.

**B-roll craft.**
- Fill the frame, centred on the FRAME (x 540). Small cards looked lost; cards centred on the safe area looked off-centre.
- One continuous move per image. Cutting between two crops of the same picture reads as a glitch: use a different picture.
- Cut his own shots as short sequences, wide → medium → detail, so a 1.5 s pace never repeats a framing.
- Soft 0.2 s dissolve between two B-roll shots. Hard cuts only to and from Kelmith, or where a shot is marked `cut`.
- Meaning check: the picture must match what the line MEANS. "So that no one else suffers" over his tomb was wrong; it needed the path in use today.
- **Two pictures, one frame.** Pictures that belong together (the 1984 summit photo and the newspaper) stack full frame without him:
  - two panels with a 4 px line between them, held about 1.8 s;
  - the key read (the headline) in the top panel, where the eyes land first;
  - each credit in its own picture's panel.

**Text.**
- **One text zone.** Every tag, label, name, counter, stamp, series mark and type block sits in the same place every time, where the eyes already are.
  - Nothing goes in the top quarter (above y 480). Tags in the top corners were hard to see in the app, and moving them around made the eye jump.
  - Full frame: tags, counters and stamps start at x 60, just above the caption, at about y 1230–1300.
  - Splits: the same tags sit at the bottom of the top panel, at about y 830–890, just above the caption on the seam.
  - Type blocks (hook, name title, big phrase, lesson block) sit in about y 850–1450, on a soft dark fade.
  - The message-frame line continues from there, starting at about y 800.
  - Only the faint credits sit outside the zone.
- **Captions are always black.** Inter Bold 48, tracking −60, white on a see-through black box with even padding around the letters (the Lijjat lesson; before that it was solid). Never a blue box.
  - Emphasis comes from size and style: Crimson Pro Italic 58 on the black box for a comic or heavy line ("Padhna kyun?", "Oi!"), or the line set as big type with no caption.
  - 2–3 words at a time, at y 1413, or on the split line during splits.
  - Above any rule, captions keep their contrast and sit where they don't pull attention from the video's main goal.
- **Captions never repeat what's on screen.** When a tag, card, counter, receipt or type block says it, that caption goes.
- **Captions follow the recording**, never the script. Check every interjection and repeat by ear.
- **Tracking:**
  - captions −0.06 em (Premiere −60);
  - type-block words: Geist Black −0.05 em, Crimson Pro Italic −0.02 em, small Geist −0.01 em;
  - tags, labels and credits 0.
- **Names.** A person enters with their FULL NAME as big Geist Black type (about 104 px), on the spoken name, over real moving footage of them (the youngest real footage there is). No map, and no small title in a corner. A joke about them can land as big Crimson Pro Italic type on Kelmith, with a punch-in ("Sharma ji ki beti").
- **Typewriter tags** (Special Elite) carry story facts only: places, dates, distances, amounts. Counters (24,000 FT) follow the same rule. Credits are never tags.
- **A borrowed line in another language** gets one subtitle line, in one language: English unless he picks otherwise.
  - The line is Crimson Pro Italic on the black box, broken over two boxes if it's long.
  - A blue underline grows under the key words as she says them.
  - Never stack a translation over the original, especially on a bright background.
- **Message frame.** Only on a line Kelmith says, at the moment he says it.
  - The big Crimson Pro text spells out his words while his shot dims behind it, for 2–3 s. Normal captions hide for that line.
  - It is the first time the lesson is on screen: nothing shows it earlier. A tile showing the lesson 1.5 s early spoiled the moment.
  - Never an unspoken end card. A central line he doesn't say can still be the thumbnail.
  - Deliver each line of it as its own MOV layer (Chandigarh's ending), so he can re-align or move one line. Each line goes on its own track.
  - **Two looks.**
    - The default: his shot dims behind the text.
    - An ink Color Matte (#0B0D10), when he wants himself out of the frame completely (his Chandigarh ask, Oct 2026). The matte replaces the dimmed shot, with hard cuts in and out, and the lines are centred on it (Chandigarh: Position Y 1844).
    - On Chandigarh, my pick was cutting back to him for the sign-off.
    - Show both looks as mockups from the real layers and let him pick.
- **Dates.** When a date carries the story, use a real calendar page. It read better than a number card. It needs:
  - the right weekday layout;
  - the days marked as he says them;
  - the key date filling blue and zooming to full screen.

**History videos need receipts.**
- Two or three on-screen research assets: a source line with a blue highlight sweep, a real map, a credible 1–2 s clip. Credibility is the product.
- A receipt may be a collage piece (the source on paper, torn and taped), as long as the key line still sweeps blue and the credit stays under it.
- A receipt sits over blurred video, never a flat background.
- Keep the pause each receipt needs to land.

**Punch-ins have tiers.** All are anchored on the eyes and marked with their `tier` in edit.json; the sound skill puts hits on the dramatic and rhythm frames.
- **Emphasis**: ×1.08–1.12 on a key word.
- **Punchline**: ×1.2–1.3, hard cut in and out, on every joke or mockery ("no job." ×1.2, "Padhna kyun?" ×1.25).
- **Dramatic**: ×1.4–1.6, a zoom cut on the exact frame of the word, held 0.5–0.8 s, then a hard cut out.
  - 1–2 per video at most, or none of them land.
  - A ×1.2 "DAMN!" felt too soft.
- **Rhythm**: a line he repeats (a meme said 3–5 times) gets a thump on each repeat that grows: ×1.08, ×1.14, ×1.20, ×1.26, then a ×1.35 slam on the last.
  - Each thump lands with a 3-frame overshoot: +0.05 for 0.1 s.
  - The zoom returns to 100 % between phrases.
- **Creep**: a slow ramp (+0.08) over the sign-off.
- A punch-in that coincides with a cut starts on the cut frame. One that ends at a jump cut in his recording ends exactly there. Otherwise slivers of 1–5 frames show.

**Animation is the minimum necessary.**
- Use one only if footage can't show it, it explains one thing, and it reads in one look.
- Abstract charts don't read: the 1954→1984 "route" didn't. Real objects such as a calendar page did.
- 1–2 per video, Bauhaus and collage together.
- Approve it first as a motion test, then time it to the exact words (the map's "15 KM" lands on "fifteen").
- Build it in three layers: background, characters & objects, motion.

**Collage cards** (only from an approved storyboard).
- Use one for a place intro after the hook, never frame 1: full frame, or the split's top panel while he reacts. For a person, real footage and their name come first.
- Real photos only, each credited. 3–5 pieces per card, one of them the hero. Each piece gets:
  - a 10–14 px white or torn paper edge;
  - a 2–4 px soft shadow;
  - a 2–3° turn.
- One giant Geist Black word (white, ink or cream) on one flat palette colour.
- Captions stay on their line. Letters and pieces stay inside the safe frame; only the ground and loose paper bleed off the edges.
- Motion:
  - the word slides in first;
  - the pieces pop in 0.10–0.15 s apart, and may step at 12 fps;
  - one slow push of 100–105 % on the whole card;
  - exit on a cut to him.
- Never two collage cards in a row.

**Series kits are episode-agnostic.** A kit element is type, colour, position and timing on a line he says in every episode, never a picture of one story.
- Hard Mode, in use from episode 4:
  - The HARD MODE + episode mark lands where the caption would be, on the spoken "Hard Mode:", in place of that caption.
  - "Lesson number ek:" is a type block that mirrors the hook. "Lesson" is Geist Black at about 166 px, "number" is small, and "ek:" is a huge Crimson Pro Italic at about 300 px, with a ×1.2 punch-in. The message frame follows it.
  - The cover: his cut-out, the full name (on two lines if needed), two real story photos and the mark. It's the Reel cover and the Shorts thumbnail, not part of the video.
- Series colours are blue, ink and white or off-white. Series elements are overlays, never a panel across his head.
- Don't use HardModeMap, HardModeRoute, HardModeSteal or HardModeNumber, even though the design system still lists them. In episode 4:
  - the map didn't fit the line;
  - the route didn't read;
  - the steal tile showed the lesson early;
  - the number card lost to a calendar.
- The summit sign-off plays only if he says its line.
- No gaming elements.

**Textures.**
- Only cards Kelmith set to Adopted in the Notion Textures view, with the recipes in the design system's Collage and texture section.
- Paper goes under the shapes. Grain goes over animation and collage clips only, light and short: it eats bitrate.
- Never over his face. Until a card is adopted, grounds stay flat.

**Safe frame.** Everything important inside x 60–940, y 220–1470 (fits Reels AND Shorts); text also follows the zone above.

**Sound.** Kelmith's audio is never processed: cuts only. No limiter, no gain, no normalising, even if it peaks at 0 dB. Levels, limiter settings, music and effects are recommendations from the sound skill; he mixes himself.

Style values not covered here (colours, sizes, credit positions): `references/style_rules.md`, minus its blue captions and boxed hook title.

## Frame-exact timing (leak frames)

A leak frame is a frame or two of the wrong picture at a cut. Usually it's him showing between two full-screen B-roll shots, or his old framing for one frame before a punch-in. Kelmith catches them, so every layer has to switch on its exact frame:
- Work in whole frames at the sequence's frame rate (fps below: his sequence's, e.g. 25 for Chandigarh; the bundled scripts assume 30). In the XML every start, end, in and out is a frame number.
- Snap every edit time to whole frames: round(t × fps) / fps.
- Start every layer's frames on the main frames: `setpts=PTS-STARTPTS+<frame>/fps/TB`.
- Put on/off edges between frame times, never on them. Use overlay `enable='between(t,t0-q,t1-q)'` and zoompan `gte(it,a-q)*lt(it,b-q)`, with q = 0.25/fps written to 6 decimals.
- Caption layers look up whole frames too.
- The bundled compose.py writes times to 3 decimals, so cuts on every third frame slipped by one. Patch it first.

## Script fixes (apply before the first render)

The fixed files are in the Content project doc `claude/kelmith-pipeline-fixes.md`. Without it, make these changes yourself:
- **compose.py**:
  - the frame-exact timing above;
  - `"cut": true` on a B-roll entry, so it skips the dissolve;
  - `--final` (the encode is below).
- **qa.py**: add check 13, leak frames, with three passes:
  - (a) In the edit: every picture state (layout, clip, A-roll shot, zoom) holds at least 6 frames, except a rhythm punch's 3-frame overshoot.
  - (b) In the render, with frames scaled to 54×96 grey: at every hard cut the picture changes once, on that frame, and not again 1–2 frames later.
  - (c) Anywhere: no 1–2 frame picture between two big changes (a mean difference over 40).
- **captions.py**: look captions up by whole frames (`round(t0*fps) <= i < round(t1*fps)`), and keep `highlight` empty. Also write the captions as SRT and as frames (`data/captions.json` for the timeline kit).

## Final render and delivery

- **The final is his**: he renders it from Premiere once the passes are in.
- **Final render by Claude, only if he asks for one**: `compose.py --final` from the 4K master (PCM audio).
  - The encode: libx264 slow, CRF 15, High profile, GOP 60, AAC 320k, 1080×1920, at his sequence's frame rate. That's about 12–13 Mbps, or roughly 100 MB a minute.
  - Run long renders fully detached (`setsid nohup … > log 2>&1 & disown`) and poll with short checks. A tool timeout kills the whole process group, and it killed the first final halfway.
  - Then run the leak check and qa.py on the final file itself.
- **To his Mac**: everything goes into the video's `handoff/` (pass folders and `timeline/`). Replaced files move to a `_v1/` beside them with `mv -n`. Never delete anything without asking. Never touch the `.prproj`, `Videos/` or `Exports/`.
  - Frame sequences: stored zips of 16 MB or less. Commit them, unzip on the Mac with Python, and encode ProRes there with ffmpeg.
    - Run encodes in the foreground, a few per call (180 s limit): background processes die when the call ends.
  - Other files over about 24 MB: split them into 24 MB stored zips, commit the parts, rebuild the file on the Mac with Python, and check its md5.
  - Stage every new version under a new staging path: re-committing the same path once delivered the old content.
  - Files committed from a staged path get C2PA metadata, so compare their packet md5 instead.
  - The Mac has no numpy: analysis runs in the workspace.
- **To chat**: a 720p preview. Uploads near 100 MB fail.
- **Edit guide**: the generated timeline .md (`claude/<slug>-timeline.md`, never typed by hand) plus each pass README. Between them they hold:
  - the files table and the import steps (README);
  - the timeline, with every clip in frames and Premiere timecodes (.md);
  - the punch-in table (README);
  - the credits list (credit text, clip, time) for Kelmith to add;
  - the sound map, recommendations only (the sound skill's page and doc);
  - the QA flags (README).

## QA pass (do all of it, every render)

### A. Automated: `python scripts/qa.py work/edit.json --out work/qa`
It checks, and fails on:
1. Format matches his sequence (size, fps), duration = trimmed length + tail hold, audio present.
2. Peaks and loudness are reported (not fixed) so the sound map can advise on them.
3. Pace: average picture length ≤ 2 s, counted from the edit (dissolves hide cuts from scene detection).
4. No still or third-party clip longer than 2 s.
5. No two back-to-back shots from the same source image.
6. No layout switch more than 0.35 s from a sentence or pause boundary.
7. Hook: at least 2 layout changes in the first 5 s; frame 1 shows Kelmith; frame 1 is not AI.
8. Headroom ≥ 80 px in every split (face detection on the render).
9. Eye level within 70 px of the upper third on full-frame shots.
10. Captions inside the safe frame.
11. Punch-in strengths: dramatic ones ×1.4–1.6, at most 2; punchlines ×1.2–1.3.
12. No Claude text but tags: fail if edit.json has a `role: message` layer, a caption layer, or any type layer that isn't a tag (Kelmith adds those).
13. Leak frames (see **Script fixes**).

It also writes two sheets for the manual pass:
- `sheet_timeline.png`: 1 frame a second, with the safe frame and the thirds.
- `sheet_transitions.png`: just before and just after every picture change.

### B. Manual: `references/qa_checklist.md`, with these changes
Walk every item with the sheets open and spot-check moments at full resolution. The script can't judge meaning, taste or timing feel. Ignore the checklist where it asks for blue key-word captions or a boxed hook title, and add:
- [ ] No text on the picture except tags and the text inside real pictures: no captions, hook block, message frame, name titles, counters, series marks or burned-in credits.
- [ ] Text zone: every tag in its zone; nothing in the top quarter; no position jumps between beats.
- [ ] Every credit a licence needs is listed in the edit guide for Kelmith to add.
- [ ] Every cut and every punch-in stepped through frame by frame at full size: the leak check can't see inside a dissolve.
- [ ] No B-roll shot under 1 s; stacked frames carry the key read on top.
- [ ] No collage card in frame 1 or under the hook; textures only from Adopted cards and never over his face; every collage photo credited.
- [ ] Every deliverable is editable (MOV/PNG/SRT + XML); every XML path exists on his Mac; layers composite back to the baked look; every alpha layer still decodes as transparent (alphaextract) after the encode on his Mac.

### C. Report
- Send Kelmith the pass, what changed, every flag with its fix or the reason it stays, and the open decisions.
- When a moment has two good solutions, render both as test clips (or mockups on an artifact page) and let him pick (the ending's A/B).
- Lessons go into the video's plan doc during the build, and onto a card in the Notion Reference library. After the video, fold them into this skill with a skill update.
- Figma is retired.