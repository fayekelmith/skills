---
name: "kelmith-sound-post"
description: "Post-production sound planning for Kelmith's picture-locked short videos, delivered as a one-page sound map with Epidemic Sound music, SFX, cue markers and mix levels. Never adds audio to the video."
---

# Kelmith sound post-production

Runs after picture lock. Kelmith places all audio himself in Adobe Premiere Pro, with his own Epidemic Sound subscription (a different account from any connected one). Everything here is recommendation plus timing.
- Never change his audio in the video: no limiter, no gain, no normalising. Levels and limiter settings are advice only.
- Be honest that you can't listen. Picks come from mood, tempo, instrumentation, stems and descriptions; he is the final ear.
- **Deliver it as the sound map page** (section 7), not a long chat answer: he called the written version "too wordy" and asked for this format "for other videos… and add music to the mix" (Chandigarh, Oct 2026).

## Inputs
- The approved MP4 or the pass XML, in every version (V1, the V2 cold open…).
- Its edit.json, the edit guide's timeline or the timeline kit's data: the exact times of cuts, words, tags, punch-ins (with their tiers) and animation beats.
- With none of these, list the beats from the video first: time, line, picture.
- His voice waveform: the timeline kit's `waveform.json` (from `make_review.py`), one value per frame.

Write every time as a timecode on the final timeline (00:00:SS:FF); the page data uses sequence frames.

## 1. Find sounds: the Epidemic Sound connector
- When the Epidemic Sound connector is available, search with it:
  - `SearchRecordings` for music: mood, genre, tempo, instruments. It returns titles, artists, BPM, moods and whether stems exist.
  - `SearchSoundEffects` for SFX.
  - `SearchSimilarToRecording` for alternatives to a pick.
- Give him exact titles, artists and SFX names to find in his own Epidemic app. The connector returns no public track links he can open.
- Don't download through the connector, and don't open preview or waveform links. Those files (audiocdn.epidemicsound.com) are blocked here, so never fetch them another way; say the picks come from descriptions.
- Without the connector, search the web as in `references/epidemic_search.md`, which also lists what worked before.
- Don't repeat recent videos' tracks:
  - Bachendri Pal (Oct 2026): Kari Badariya (Instrumental), Palace on Wheels; Last Frontier, Hampus Naeselius; Dark to Light, Pawan Krishna.
  - Kamala: Delhi Street Food.
  - Chandigarh (Oct 2026): Pattern View, David Celeste; Shanti Shakti, Palace on Wheels; Aero, Trevor Kowalski.
- One free Pixabay backup per track.

## 2. Sound storyline
- Write the arc in one line, for example: tender → tragic silence → rising resolve → sudden stop → breather → triumphant payoff → quiet close.
- Give each track a story role and hand over between tracks on a story turn. Chandigarh: A the plan (a pulse), B Nek Chand (Indian, organic), C him. Each handover happened on an UNPLANNED stamp.
- Then, per section: the frame range, the line he says over it, the track (or silence) and which stems play.
- Silence is a tool:
  - drop the music on the heaviest line, on comic beats ("no job.", "Padhna kyun?", "Too good fellow.") and under a borrowed voice;
  - stop dead on a punchline, or on a hard stop like "Lesson".
- Line the track's biggest hit up with the story's peak picture or word ("Top of Mount Everest", "rebellion.").

## 3. Music picks and stems
- Keep to 2–3 tracks per video: more feels like a playlist.
- **2–3 picks per track**, my pick first, each with title, artist, BPM, mood and one line of why. One pick plays the whole track, so every section of a track shows the same picks. That is how he gets 2–3 suggestions per section.
- **Per section:**
  - the stems (drums, bass, melody, instruments), with a one-line why for what drops out. Drums are momentum, bass is weight, melody is emotion and competes with his voice, instruments are colour;
  - 2–3 Epidemic search phrases, for when none of the picks fit there.
- Snap to the bar grid. At 25 fps a bar is 6000/BPM frames; at 125 BPM a beat is exactly 12 frames. Put entries, stops and the big word on downbeats, and say in the section's why where a downbeat should land.
- Indian colour (bansuri, sitar, tabla) for Indian stories where it fits; cinematic builds for resolve and payoff.

## 4. SFX cue sheet
- Each cue: frame · picture event · sound · exact Epidemic name(s) · level, with kind HIT, SFX or AMB (ambience has a length).
- Sync to the picture:
  - type blocks landing (soft pops, whooshes);
  - typewriter tags and stamps;
  - paper and highlight sweeps on receipts;
  - on-screen objects;
  - ambience that places the story.
- Hits follow the punch-in tiers:
  - the one dramatic hit at −12 dB;
  - rhythm beats growing −18 → −16 → −15 → −14 → −12 dB, the slam last.
- Nothing masks a word, and nothing plays over a borrowed voice. Mark optional cues as optional.
- Build the download list from the cues: each name once, with how many times it's used, most used first.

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
- Give each version its own data file, page and marker file.

## 7. Deliver: the sound map page (kit in project docs `claude/sound-kit/`)
1. Write `<slug>.sound.json` in the kit's format (its README and `example-chandigarh.sound.json`):
   - `title`, `fps`, `frames`, `wave`;
   - `music.tracks` (picks) and `music.sections` (tiling the video, `t` null for silence, stems, line, why, search);
   - `cues`, `dl`.
2. Build. It checks the data first; fix anything it reports:
   `python3 build_sound_page.py <slug>.sound.json <scratchpad>/<slug>-sound-map.html --srt <Title>_sound_cues.srt --timeline <video>/handoff/timeline/data/sound.json --doc claude/<slug>-sound-map.md`
   - The page: his voice waveform; a Music row coloured by track (silences hatched); Hits, SFX and Ambience rows.
   - Tapping a section or cue opens a card with copyable names and search phrases.
   - Below: the music to audition and the SFX download list.
   - The SRT already follows Premiere's caption rules: cues within 0.34 s merged, each marker under 1 s and ending before the next, long spans written as "until …".
3. Look once at desktop and phone width. Then publish it as the artifact "<Title> Sound Map" (icon `sound`); on changes, republish the same file path to keep the URL.
4. Hand it over:
   - put the page, the data file and the SRT in `<Video>/handoff/sound/` (new file names, never overwrite or delete his files);
   - save a short `.md` of the same plan as `claude/<slug>-sound-map.md`;
   - if the timeline exists, rebuild it so the sound rows match.
5. The chat reply is two or three lines: what the page shows, my picks, and anything he must decide.

**Markers in Premiere:** File → Import the SRT, then drag it onto the timeline at 00:00:00:00. Every cue shows up as a labelled caption block on its frame. He deletes that track before export. Without the kit, `python scripts/cues_to_srt.py cues_markers.json --out sound_cues.srt` still works, after merging cues as above.

After he mixes, run `python scripts/loudness_check.py his_export.mp4`. It gives the integrated loudness and true peak, with pass/fix notes.