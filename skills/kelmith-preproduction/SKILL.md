---
name: "kelmith-preproduction"
description: "Plan Kelmith's short videos before any editing — inspect the recording, time the words, build the story map (a layout job for every beat) and its beat board, mark the hook and message lines (Kelmith adds all on-screen text except tags), source B-roll from five kinds of sources with licences and credit lines, write AI image/video prompts, plan animations and collage cards in layers and storyboard them for approval, and produce the shopping list. Use this whenever Kelmith sends a script and/or trimmed recording, asks \"how do we tell this story\", \"what B-roll do we need\", \"storyboard this\", \"give me prompts for the AI clips\", or wants links to download assets — before the video-edit skill runs."
---

# Kelmith pre-production

Output: an approved story map and beat board, approved motion tests for every type block, animation and collage card, and every asset ready, so the edit is assembly, not invention.
Two approval gates belong to Kelmith:
1. the story map with its beat board;
2. the storyboards and motion tests.

Don't build past a gate without a yes.

**This file wins.** `references/layout_grammar.md` and `references/story_map_template.md` are older: they still plan a boxed three-row hook title and captions on every line. Where they disagree with this file, follow this file.

**On-screen text: tags only (Kelmith's rule, 30 Nov 2026). This beats every other section of this file.**
- Plan no text for Claude to add except typewriter tags: places, dates, distances, amounts.
- Kelmith writes and adds the hook text, captions, message frame, name titles and any other type in Premiere. Don't design them.
- Still mark the hook line, the message line and each person's entrance with exact times, so the pictures hold long enough for Kelmith's text.
- Animations and collage cards carry no words beyond tag facts; plan a collage card without its giant word.
- Storyboards and motion tests cover pictures, tags, animations and collage cards only.
- Credits a licence needs go in the plan for Kelmith to add, not on the picture.
- Where the sections below describe type blocks, captions, name titles or the message frame, read them as notes on how Kelmith styles that text, not as Claude's job.

## Where the look lives
- Design system **Kelmith Storytelling** (https://claude.ai/artifact/RDp86dX6jbkFAHLYUvXzSD): tokens, components (`KelmithStory`, including `BeatPanel`) and the rules (Layout, Motion, Workflow, References, Series kits, Collage and texture).
  - Until its October update is approved, it still shows blue key-word captions, the boxed hook title, top-corner tags and the mountain-and-route Hard Mode kit. Follow this file where they differ.
- Claude Design canvas **Storytelling Boards** (https://claude.ai/artifact/W2X4L2pTpbBkbGGgRz5nfZ). It holds:
  - the beat board example and the animation layers;
  - the India drawing guide (first draft);
  - the collage boards C1–C4 (proposals);
  - the Hard Mode row;
  - each video's boards for approval.
- Notion **Reference library** (https://app.notion.com/p/41dd40381b7f43558c891b2195bb422a): Status Adopted = follow it, Maybe = ask, Not for us = avoid. Textures and Collage have their own views.
- Each video gets a plan doc in the Content project. It holds the status, decisions, story map, sources, receipts and lessons, and stays current through the edit.

## 1. Inspect and time
- `python scripts/inspect_recording.py rec.mp4 --out work/inspect.json --sheet work/sheet.png` gives the length, jump cuts, pauses, loudness, and each shot's eye line and top of head.
  - Tell Kelmith if the framing breaks the rules: eyes far from the upper third, no headroom, or a face too big for full-size splits.
  - Tell him if peaks hit 0 dB.
- `python scripts/word_timing.py rec.mp4 --inspect work/inspect.json --out work/words.json` maps each script line to its chunk.
  - Note where what he actually said differs from the script, and check the chunk after every pause.
  - Listen to every interjection, filler and repeat. Captions and cuts follow what he said: "Oi!", not the script's "Ohooo!".
- Target length is about 45 s, and he decides the final length.
- List the dead frames that will go, and the pauses to keep: 0.3 s at deliberate beats, and about 0.5 s where a receipt or card has to land.

## 2. Story map and beat board (the core deliverable)
Use `references/story_map_template.md`, with these columns for every beat:
- time;
- the line as he said it;
- **job → layout**;
- the visual and its shot size;
- the tag, if any, and its place in the text zone (no other text: Kelmith adds it);
- receipt;
- animation or collage card?;
- the punch-in tier;
- mood.

**Jobs** (see `references/layout_grammar.md`):
- SHOW → full-screen B-roll.
- EXPLAIN → split, B-roll on top and Kelmith below.
- FEEL → Kelmith full frame.
- MESSAGE → the message frame.
- Switch only at sentence boundaries.
- When the picture carries the line (a disaster, a headline, the moment itself), SHOW it without him.

**Hook (first 3–5 s):**
- Frame 1 is his face and something real. A tight black-and-white shot of him works.
- At least two layout changes.
- Kelmith adds the hook text. Mark the hook line and its time; don't design a type block.
- Optional cold open (V2): his strongest 1–2 s, copied to the front.

**Captions:** none from Claude. Kelmith captions the video.

**Text zone:** one place for every tag, name, counter and stamp, so the eye never hunts.
- Tags start at x 60, just above the caption: about y 1230–1300 on full frame, y 830–890 in splits.
- Type blocks sit in about y 850–1450.
- Nothing goes in the top quarter.

**People:**
- A person enters with their full name as big type over real moving footage of them, and the picture matches the line.
- Find the youngest real footage there is. If none exists, say so.
- Never plan a map or a route just because a kit has one.

**Jokes and mockery:**
- Every one gets a punchline punch-in (×1.2–1.3).
- A joke about the person can land as big Crimson Pro Italic type on him.
- A line he repeats gets a rhythm run: thumps that grow, with a slam on the last.

**Numbers and dates:** a date that carries the story becomes a real calendar page, and numbers are set as type. No abstract charts.

**Two pictures that belong together:** one stacked full frame without him, the key read on top, about 1.8 s.

**A borrowed line in another language:**
- One subtitle line in one language, English unless he picks otherwise: a black box, with a blue underline on the key words.
- Note her loudness against his, for the sound map.

**Message frame:**
- Only on the central line, and only if Kelmith says it. Mark the exact words and time.
- It's the first time the lesson is on screen: no tile, card or caption shows it earlier.
- If the line isn't in his script, suggest he add it, or skip the frame. The line can still be the thumbnail.

**Receipts** for history and business: 2–3 on screen, each with the pause it needs. A receipt can be a collage piece: the source printed on paper, torn and taped, the key line still sweeping blue, the credit still under it.

**Pace:**
- A new picture about every 1.5 s, and no B-roll shot under 1 s.
- Stills and third-party clips 2 s at most. A borrowed spoken line may run whole if he decides.
- Long beats need two different pictures.

**Meaning check** on each beat: the picture must match what the line means.

**Beat board:** one 9:16 panel per beat (`KelmithStory.BeatPanel` on a Claude Design canvas for the video): number, job, seconds, the line he says, and what the picture is.
- Rough for every beat.
- Full detail, on real frames, for each animation or collage card, the tags, and the pictures under the hook and message lines.

Before sending, check that:
- he's in frame 1, and the hook changes layout twice;
- SHOW and FEEL take turns, and no layout runs more than three beats;
- nothing borrowed or still stays past 2 s;
- no text sits in the top quarter;
- the lesson first appears in the message frame.

It goes for approval with the story map.

## 3. B-roll plan: five sources (`references/broll_sources.md`)
1. Wikimedia Commons (credit lines, CC BY-SA): direct links via `Special:FilePath/<File_name>`.
2. Free stock (Pexels, Pixabay): generic real footage.
3. AI (Google Flow: a Nano Banana still → Veo 3.1 Fast): faceless, never frame 1, labelled on upload. Prompts: `references/ai_prompts.md`.
4. YouTube and creators' clips: 1–2 s max, muted, with a faint side credit. Give the channel, the URL and the exact timestamp.
5. Kelmith's own shots: a shot list he can film (hands, objects, places, milestones, reactions).

- Prefer real moving footage of the real people and places.
- **Shot sizes:** shot lists (his own B-roll and AI prompts) come as short sequences, so a 1.5 s pace never repeats a framing:
  - a **wide** to set the place;
  - a **medium** for the action;
  - a **detail** (hands, objects).
- The editing workspace usually can't download from Wikimedia, Pexels or YouTube.
  - Give Kelmith one direct link per asset and the exact seconds to take, and ask him to attach the files.
  - When a download is blocked, ask for his screenshot of the frame. His screenshot of the Prasar Bharati summit photo worked.
  - Firecrawl (if connected) can find exact file URLs and licences.
  - Downloading anything needs his yes first: the file name, the source and the size.
- Never: film stills, agency photos without a licence, AI faces of real people, or Everygen (his call). His Chrome is his real account: read only.

## 4. Animations, type blocks and collage
- **The test:** footage can't show it, it explains one thing, it reads in one look, and it's simple → allowed.
  - 1–2 per video, both modes together.
  - Abstract charts fail (the 1954→1984 route didn't read). Real objects, like a calendar page, work.
- **Two modes.**
  - Bauhaus for numbers, dates, routes, maps, timelines and how things work: flat shapes, a signature brand colour plus 1–3 India colours.
  - Collage for real places, people and objects: cut-out real photos with a white or torn edge, one giant Geist word, a flat palette ground.
- **Three layers.** Plan and review each animation in three layers, and file references the same way in Notion:
  - Background: the ground; texture only from Adopted cards.
  - Characters & objects: drawn from the drawing guide, with no faces and never country or state outlines.
  - Motion: timed to the exact words, ending on a hold.
- **Collage, four jobs:**
  - a place intro after the hook, never frame 1 (for a person, real footage and their name come first);
  - receipts;
  - covers: his cut-out, one giant word, 2–3 story pieces, with the face and word inside the centre 1080×1440 for the grid crop;
  - animation mode.
  Pieces are real photos only: his own, Wikimedia or CC with credit, or licensed stock. The C1–C4 boards are proposals until he approves them.
- **Storyboards, then motion tests.**
  - Storyboard 3 key frames per piece, at the real times on his footage, with the caption that plays then.
  - For anything that moves (type blocks, calendars, cards), follow up with a short motion test: rendered over his real footage, with his own audio, timed to the words.
  - Where a moment has two good solutions, render both as A/B and let him pick. For the ending he chose the "Lesson number ek:" block over the route card.
  - He approves the motion tests, then the build starts.

## 5. Textures
- Use only cards with Status **Adopted** in the Notion **Textures** view. Until he adopts one, grounds stay flat.
- Never add a texture to the system yourself. New finds go into the Textures view as Inbox cards, with their licence and a starting recipe, and he picks.
- Recipes and licence rules: the design system's Collage and texture section. Never over his face. Paper doesn't move; only grain does.

## 6. Series kits
- **A series kit is a frame, not a picture.** Like WTF, it has the same slots every episode:
  - the series name and the episode number;
  - type blocks on the lines he says in every episode;
  - the sign-off he actually says;
  - a cover template;
  - fixed positions in the text zone.
- **Never bake one story's imagery into a kit element** (maps, routes, mountains, a specific object): it fitted one story and failed the next. The pictures come from each episode's real footage.
- **Before a kit goes for approval**, mock it up on three different stories, for example a climber, a business founder and a scientist. An element that only works for one isn't a kit element.
- Lay the kit board out like the moodboard: colour roles, texture, type, hero frame, references by layer, kit elements.
- **Hard Mode** (its rethink is pending in the design system):
  - In use from episode 4:
    - the HARD MODE + episode mark, on the spoken "Hard Mode:";
    - the "Lesson number ek:" type block, followed by the message frame;
    - the cover.
  - Replaced, and not to be planned: the contour-map person intro, the route with the "What I'm stealing" tiles, the number card and the summit sign-off sun.
  - No gaming elements. Series colours are blue, ink and white or off-white. Series elements are overlays, never a panel across his head.

## 7. Hand-off
Send:
- the story map with its beat board;
- the shopping list: download links, plus what to film in shot sizes;
- the AI prompts;
- the storyboards and motion tests;
- a note on framing and audio issues.

After approval, the video-edit skill takes over with the same beats.