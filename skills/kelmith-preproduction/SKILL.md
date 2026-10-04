---
name: "kelmith-preproduction"
description: "Plan Kelmith's short videos before any editing — inspect the recording, time the words, build the story map (a layout job for every beat) and its beat board, design the hook and message frame, source B-roll from five kinds of sources with licences and credit lines, write AI image/video prompts, plan animations and collage cards in layers and storyboard them for approval, and produce the shopping list. Use this whenever Kelmith sends a script and/or trimmed recording, asks \"how do we tell this story\", \"what B-roll do we need\", \"storyboard this\", \"give me prompts for the AI clips\", or wants links to download assets — before the video-edit skill runs."
---

# Kelmith pre-production

Output: an approved story map and beat board, plus every asset ready, so the edit is assembly, not invention.
Two approval gates belong to Kelmith: the story map with its beat board, and any animation or collage storyboards. Don't build past a gate without a yes.

## Where the look lives
- Design system **Kelmith Storytelling** (https://claude.ai/artifact/RDp86dX6jbkFAHLYUvXzSD): tokens, components (`KelmithStory`, including `BeatPanel`) and the rules: Layout, Motion, Workflow, References, Series kits, Collage and texture.
- Claude Design canvas **Storytelling Boards** (https://claude.ai/artifact/W2X4L2pTpbBkbGGgRz5nfZ): the beat board example, animation layers, the India drawing guide (first draft), the collage boards C1–C4 (proposals) and the Hard Mode kit (draft).
- Notion **Reference library** (https://app.notion.com/p/41dd40381b7f43558c891b2195bb422a): Status Adopted = follow it, Maybe = ask, Not for us = avoid. Textures and Collage have their own views.

## 1. Inspect and time
- `python scripts/inspect_recording.py rec.mp4 --out work/inspect.json --sheet work/sheet.png` — length, jump cuts, pauses,
  loudness, per-shot eye line/top of head. Tell Kelmith if framing breaks the rules (eyes far from the upper third,
  no headroom, face too big for full-size splits) and if peaks hit 0 dB.
- `python scripts/word_timing.py rec.mp4 --inspect work/inspect.json --out work/words.json` — map each script line to its chunk.
  Note what he actually said where it differs from the script. Check the chunk after every pause.
- Target length ~45 s; list the dead frames that will go.

## 2. Story map and beat board (the core deliverable)
Use `references/story_map_template.md`. For every beat: time, line, **job → layout**, visual and its shot size, text element, receipt, animation or collage card?, mood.
- **Jobs** (see `references/layout_grammar.md`): SHOW → full-screen B-roll; EXPLAIN → split (B-roll top, Kelmith bottom);
  FEEL → Kelmith full-frame. Switch only at sentence boundaries.
- **Hook (first 3–5 s):** frame 1 = Kelmith's face + something real; at least two layout changes; hook title (3 short lines,
  white on black boxes, payoff on blue).
- **Message frame:** only on the central line if Kelmith says it — mark the exact words and time; the big Crimson Pro text spells them out while he speaks. If the line isn't in his script, suggest he add it, or skip the frame (it can still be the thumbnail).
- **Receipts** for history/business: 2–3 on screen. A receipt can be a collage piece: the source printed on paper, torn and taped, the key line still sweeping blue, the credit still under it.
- **Pace:** a new picture about every 1.5 s; stills and third-party clips ≤ 2 s. Long beats need two different pictures.
- **Meaning check** each beat: the picture must match what the line means.
- **Beat board:** one 9:16 panel per beat (`KelmithStory.BeatPanel` on a Claude Design canvas for the video): number, job, seconds, the line he says, what the picture is. Rough for every beat; full detail, on real frames with the caption that plays then, only for the hook, each animation or collage card, and the message frame. Before sending, check: he's in frame 1, the hook changes layout twice, SHOW and FEEL take turns, no layout runs more than three beats, nothing borrowed or still stays past 2 s. It goes for approval with the story map.

## 3. B-roll plan — five sources (`references/broll_sources.md`)
1. Wikimedia Commons (credit lines, CC BY-SA) — direct links via `Special:FilePath/<File_name>`.
2. Free stock (Pexels, Pixabay) — generic real footage.
3. AI (Google Flow: Nano Banana still → Veo 3.1 Fast) — faceless, never frame 1, labelled on upload. Prompts: `references/ai_prompts.md`.
4. YouTube / creators' clips — 1–2 s max, muted, faint side credit; give channel, URL and exact timestamp.
5. Kelmith's own shots — a shot list he can film (hands, objects, places, milestones, reactions).

**Shot sizes:** shot lists (his own B-roll and AI prompts) come as short sequences: a **wide** to set the place, a **medium** for the action, a **detail** (hands, objects), so a 1.5 s pace never repeats a framing.

The editing workspace usually can't download from Wikimedia, Pexels or YouTube: give Kelmith one direct link per asset and
the exact seconds to take, and ask him to attach the files. Firecrawl (if connected) can find exact file URLs and licences.
Never: film stills, agency photos without a licence, AI faces of real people.

## 4. Animations and collage
- Test: footage can't show it + it explains one thing + it's simple → allowed. 1–2 per video, both modes together.
- **Two modes.** Bauhaus for numbers, dates, routes, maps, timelines and how things work (flat shapes, a signature brand colour + 1–3 India colours). Collage for real places, people and objects (cut-out real photos with a white or torn edge, one giant Geist word, a flat palette ground).
- **Three layers.** Plan and review each animation as Background (the ground; texture only from Adopted cards), Characters & objects (drawn from the drawing guide: no faces, never country or state outlines) and Motion (timed to the exact words, ending on a hold). File references the same way in Notion.
- **Collage, four jobs:** a place or person intro after the hook (never frame 1), receipts, covers (his cut-out, one giant word, 2–3 story pieces; face and word inside the centre 1080×1440 for the grid crop) and animation mode. Pieces are real photos only: his own, Wikimedia or CC with credit, or licensed stock. The C1–C4 boards are proposals until he approves them.
- Storyboard 3 key frames per animation or collage card at the real times on his footage, with the caption that plays then. Send for approval, then render timed to the exact words.

## 5. Textures
- Use only cards with Status **Adopted** in the Notion **Textures** view. Until he adopts one, grounds stay flat.
- Never add a texture to the system yourself: new finds go into the Textures view as Inbox cards with their licence and a starting recipe, and he picks.
- Recipes and licence rules: the design system's Collage and texture section. Never over his face; paper doesn't move, only grain does.

## 6. Series kits
A named series gets a kit board laid out like the moodboard: colour roles, texture, type, hero frame, references by layer, kit elements. Hard Mode's kit is a draft on the Storytelling Boards canvas: no series elements in an edit until he approves it.

## 7. Hand-off
Send: the story map with its beat board, the shopping list (download links + what to film, in shot sizes), AI prompts, animation and collage storyboards, and a
note on framing/audio issues. After approval, the video-edit skill takes over with the same beats.