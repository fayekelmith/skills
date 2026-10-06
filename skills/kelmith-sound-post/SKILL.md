---
name: "kelmith-sound-post"
description: "Post-production sound planning for Kelmith's approved (picture-locked) short videos — design the sound storyline (where music enters, drops, stops and peaks), recommend specific Epidemic Sound music and sound effects (with Pixabay free backups), give a timed SFX cue sheet and mix levels, export the cues as an .srt Kelmith can drop onto his Premiere timeline, and check his final mix loudness. Use this whenever the edit is approved and Kelmith asks what music or sound effects to use, where to put them, for a \"sound storyline\", Epidemic Sound picks, or to check his exported mix. Claude never adds audio to the video itself."
---

# Kelmith sound post-production

Runs after picture lock. Kelmith places all audio himself in Adobe Premiere Pro, with his own Epidemic Sound subscription (a different account from any connected one). Everything here is recommendation plus timing.
- Never change his audio in the video: no limiter, no gain, no normalising. Levels and limiter settings are advice only.
- Be honest that you can't listen. Picks come from mood, tempo, instrumentation and descriptions; he is the final ear.

## Inputs
- The approved MP4, in every version (V1, the V2 cold open…).
- Its edit.json or the edit guide's timeline: the exact times of cuts, words, tags, punch-ins (with their tiers) and animation beats.
- With neither, list the beats from the video first: time, line, picture.

Write every time as a timecode on the final timeline (00:00:SS:FF).

## 1. Find sounds: the Epidemic Sound connector
- When the Epidemic Sound connector is available, search with it:
  - `SearchRecordings` for music: mood, genre, tempo, instruments. It returns titles, artists, BPM and moods.
  - `SearchSoundEffects` for SFX.
  - `SearchSimilarToRecording` for alternatives to a pick.
- Give him exact titles, artists and SFX names to find in his own Epidemic app. The connector returns no public track links he can open.
- Don't download through the connector, and don't open preview or waveform links. Those files (audiocdn.epidemicsound.com) are blocked here, so never fetch them another way; say the picks come from descriptions.
- Without the connector, search the web as in `references/epidemic_search.md`, which also lists what worked before.
- Bachendri Pal (Oct 2026) used three tracks:
  - Kari Badariya (Instrumental), Palace on Wheels;
  - Last Frontier, Hampus Naeselius;
  - Dark to Light, Pawan Krishna.
- One free Pixabay backup per section.

## 2. Sound storyline
- Write the arc in one line, for example: tender → tragic silence → rising resolve → sudden stop → breather → triumphant payoff → quiet close.
- Then, per section: the time range, what the story is doing, and what the music does (enter, swell, drop out, hard stop, peak on a word).
- Silence is a tool:
  - drop the music on the heaviest line, on comic beats ("no job.", "Padhna kyun?") and under a borrowed voice;
  - stop dead on a punchline, or on a hard stop like "Lesson".
- Line the track's biggest hit up with the story's peak picture ("Top of Mount Everest").

## 3. Music picks
- 2–3 options per section, each with the title, artist, BPM, mood, and the part to use (e.g. "the build from 0:48").
- Indian colour (bansuri, sitar, tabla) for Indian stories where it fits; cinematic builds for resolve and payoff.
- Keep to 2–3 tracks per video: more feels like a playlist.

## 4. SFX cue sheet
- A table: timecode · picture event · sound · Epidemic name or search words · level.
- Sync to the picture:
  - type blocks landing (soft pops, whooshes);
  - typewriter tags and stamps;
  - paper and highlight sweeps on receipts;
  - on-screen objects;
  - ambience that places the story.
- Hits follow the punch-in tiers:
  - the one dramatic hit at −12 dB;
  - rhythm beats growing −18 → −16 → −15 → −14 → −12 dB, the slam last.
- Nothing masks a word, and nothing plays over a borrowed voice.

## 5. Levels, effects and fixes (`references/mix_rules.md`)
**Levels:**
- Voice peaks around −6 dB; tag it Dialogue.
- Music −24 to −30 dB under the voice; tag it Music and turn ducking on.
- Hits −12 to −14 dB; other SFX −18 to −24 dB; ambience about −28 dB.
- A Hard Limiter on the mix at −3 dB: orange is fine, never red.
- Export at −14 LUFS integrated.

**A borrowed voice:** measure its loudness against his and suggest the lift for his mix. Her clip read −14.6 LUFS against his −12.6, so about +2 dB.

**Effects to suggest for his mix:**
- Voice: light Reduce Noise, a Parametric EQ (a low cut at 80 Hz, +2 dB around 3–5 kHz) and Dynamics taking loud words down 3–6 dB.
- Music: a −3 dB dip around 1–4 kHz.
- SFX: a little of one shared reverb on hits and whooshes.

**When a music cut sounds off** (his recurring problem):
1. Cut on the beat, just before a downbeat at the start of a bar. A bar lasts 240 ÷ BPM seconds (2.45 s at 98 BPM), and the downbeats are the tall spikes in the waveform.
2. Never cut through a held note or its reverb tail: jump from one drum hit to another.
3. Crossfade every music cut: Constant Power, 4–8 frames.
4. Let Premiere find the seams: Essential Sound → Music → Duration → Remix.
5. Use the track's stems instead of chopping: drums and bass only under a tense question, then the melody back for the build.
6. Hard stops: stop on a beat with a 2-frame fade, hidden under a hit or a whoosh.
7. Hide a jump between two parts of a track under a hit or riser on a picture cut.
8. Put 2-frame fades on every audio clip edge to avoid pops.

## 6. Versions
- A cold open (V2) shifts every cue by its length: 48 frames, or 1.6 s, on Bachendri Pal.
- The cold open itself is his voice and hits only. Music starts after it, with an optional rewind whoosh at the jump.
- Give each version its own cue sheet and marker file.

## 7. Deliver
- The storyline, picks and cue sheet go in the edit guide's Sound section, or in chat when there's no guide.
- **Markers.** Premiere's caption track can't overlap, and the bundled `cues_to_srt.py` writes overlapping spans. Prepare the cues first:
  - merge cues that start within 0.34 s of each other into one marker;
  - end each marker within 1 s, and before the next one starts;
  - write long spans into the text ("until 48.07 s").
- Then run `python scripts/cues_to_srt.py cues_markers.json --out sound_cues.srt`.
- In Premiere: File → Import, then drag the file onto the timeline at 00:00:00:00. Every cue shows up as a labelled caption block on its frame. He deletes that track before export.
- After he mixes, run `python scripts/loudness_check.py his_export.mp4`. It gives the integrated loudness and true peak, with pass/fix notes.