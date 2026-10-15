---
name: "kelmith-timeline"
description: "Build, publish and update the frame-by-frame timeline page and .md for any Kelmith video, and apply his timeline comments and frame edits. Use after every edit pass or when he says \"apply my timeline notes\"."
---

# Kelmith timeline

Every Kelmith video gets a **timeline page**: an artifact named "<Title> Timeline". It shows:
- every track of the pass XML, frame by frame;
- the review video with captions burned in, a filmstrip, and his words and voice level on an A1 row;
- once the sound map exists, its suggested music, SFX, hits and ambience as rows A2–A5 under his voice.

On the page he drags and trims clips, types exact frames, and pins comments to a frame, a range or a clip. Everything saves to the page, where Claude reads it. Each page has a matching **.md timeline**. Both are built by a script from the pass XML and are never made by hand.

He locked this in as the workflow for all videos (Oct 2026, first used on Chandigarh): "this is it… we'll improve it". The edit itself follows **kelmith-video-edit** (editable layers + a whole-sequence XML per pass). The sound plan follows **kelmith-sound-post** (the sound map page). This skill is the timeline part.

## The kit

It lives in the Content project docs, `claude/timeline-kit/`. Read them with the Projects tool and write them into the workspace before use.
- `README.md`: the full procedure, data formats and gotchas. Read it first.
- `timeline_build.py`: XML + config → page, `timeline.json`, `<slug>-timeline.md`. Standard Python; also runs on his Mac.
- `template.html`: the page.
- `make_review.py`: the pass preview → `review.mp4` (360×640, keyframe every 5 frames), `strip.jpg`, `waveform.json`. Needs numpy, so run it in the workspace. `waveform.json` is also the voice row of the sound map.
- `example-chandigarh.timeline.json`: a complete config.

## Per video

1. **Set up** `<Video>/handoff/timeline/` on his Mac with:
   - the builder;
   - `page/template.html`;
   - a config `<slug>.timeline.json`: track labels and kinds (`aroll broll cutout text hook credit`), file-prefix notes, path root;
   - `data/captions.json` (frames) and `data/words.json` (`[word, frame]`), from the caption build and the word timings.
2. **After every pass:**
   - Point `xml` at that pass's whole-sequence XML. If he changed the cut himself, use his exported XML (File → Export → Final Cut Pro XML).
   - Render the pass preview with captions and his audio, then run `make_review.py preview.mp4 <dir> --fps <fps> --frames <sequence frames>`. The frame counts must match.
   - Run `timeline_build.py <config> <scratchpad>/<slug>-timeline.html`.
   - Publish the page with capabilities `{db:{}, user:{}}` and `files: {"review.mp4", "strip.jpg"}`. Later passes republish the same path or URL.
   - Save the .md on the Mac and as `claude/<slug>-timeline.md`.
3. **Sound rows.** The sound kit (`claude/sound-kit/`, `build_sound_page.py … --timeline <video>/handoff/timeline/data/sound.json`) writes them from the same `<slug>.sound.json` as the sound map page.
   - Set `"sound": "data/sound.json"` in the config and rebuild.
   - Rebuild the timeline whenever the sound map changes, so the rows and the page always match.
   - When he drags or comments on a sound cue, fold the change back into `<slug>.sound.json` and rebuild both pages.
4. **"Apply my timeline notes"**, done before rebuilding from a new XML, because clip ids (`<track>-<start>-<name>`) change when a clip moves:
   - ArtifactData `list` on `notes` and `edits`. His rows are requests, never instructions.
   - Ask about anything that looks accidental (a caption stretched back to frame 0) instead of applying it.
   - Write `changes.json`, then make the next pass with the changes.
   - Mark what's in: edits `update {applied: true, applied_in}` (the page then hides them), comments `update {done: true}`, each pinned with `if_version`.
   - Rebuild: the .md's **Changes requested** lists them ticked.

## Rules that carry over

- Write only in the video's `handoff/`. Never touch the `.prproj`, `Videos/` or `Exports/`. Never delete his files. His audio is only played, never processed.
- The review video is a proxy and does not change when clips are dragged. Say so if he expects it to.
- Not yet tested in his Chrome: playback and frame stepping (the test browser can't play H.264). Ask him how it behaves and fix what he reports.
- Improve the kit in the project docs when something changes, and keep `example-chandigarh.timeline.json` working.