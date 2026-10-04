---
name: "kelmith-sound-post"
description: Post-production sound planning for Kelmith's approved (picture-locked) short videos — design the sound storyline (where music enters, drops, stops and peaks), recommend specific Epidemic Sound music and sound effects (with Pixabay free backups), give a timed SFX cue sheet and mix levels, export the cues as an .srt Kelmith can drop onto his Premiere timeline, and check his final mix loudness. Use this whenever the edit is approved and Kelmith asks what music or sound effects to use, where to put them, for a "sound storyline", Epidemic Sound picks, or to check his exported mix. Claude never adds audio to the video itself.
---

# Kelmith sound post-production

Runs after picture lock. Kelmith places all audio himself in Adobe Premiere Pro with his own Epidemic Sound subscription
(a different account from any connected one), so everything here is recommendation plus timing. Never change his audio in the
video either — no limiter, no gain, no normalising; levels and limiter settings are advice only.
Be honest that you can't listen: picks come from mood, tempo, instrumentation and descriptions — he is the final ear.

## Inputs
The approved MP4 and its edit.json / beat map (exact times of cuts, words, tags, animation beats). If there's no edit.json,
list the beats from the video first (time, line, picture).

## 1. Sound storyline
Write the arc in one line (e.g. tender → tragic silence → rising resolve → sudden stop → breather → triumphant payoff → quiet close),
then per section: time range, what the story is doing, music behaviour (enter / swell / drop out / hard stop / peak on a word).
Silence is a tool: drop the music on the heaviest line and on comic beats; stop dead on a punchline hit.

## 2. Music picks
2–3 options per section from Epidemic Sound (see `references/epidemic_search.md` for how to find tracks and what has worked),
each with: title, artist, BPM, mood, link, and which part of the track to use (e.g. "the build from 0:48"). Indian colour
(bansuri, sitar, tabla) for Indian stories where it fits; cinematic builds for resolve and payoff. One free Pixabay backup.
Keep to 2–3 tracks per video — more feels like a playlist.

## 3. SFX cue sheet
Table: time · picture event · sound · Epidemic name or search terms · level. Sync to picture: title pops, typewriter tags,
tool hits on screen, whooshes on reveals/layout changes (sparingly), a hit on the punchline, ambience that places the story.
Nothing that masks a word.

## 4. Levels and mix (`references/mix_rules.md`)
Music −24 to −30 dB under the voice (Essential Sound → Music → ducking), impacts −12 to −14 dB, other SFX −18 to −24 dB.
Hard Limiter on the Mix at −3 dB (never red); export −14 LUFS integrated.

## 5. Deliver
- The storyline + picks + cue sheet in chat (tables).
- `python scripts/cues_to_srt.py cues.json --out sound_cues.srt` → Kelmith imports it in Premiere (File → Import) and gets
  every cue as a labelled caption marker at the right frame. cues.json: [{"start": 16.28, "end": 17.4, "text": "SFX hammer x3"}, …]
- After he mixes: `python scripts/loudness_check.py his_export.mp4` → integrated loudness, true peak, pass/fix notes.
