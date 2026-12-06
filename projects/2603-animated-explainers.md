---
title: Animated explainers
description: Short animated pieces, each with one complete spoken script, that tell the Reason Commons story and its parts; each paired with a page that reads as a scrolling story.
created: '2026-12-05'
owner: rufus
status: in-progress
tracker: beads
workspace: ~/src/reasoncommons/reasoncommons/.worktrees/rc-explainers
status_notes:
- "2026-12-06 (evening) — Pinker and Alexander explainer live at reasoncommons.com/pinker-alexander (video + reading page), version 2 with Rufus's question fixes and the calmest voice. Both explainers have their own covers and MP4s for social media. New private repo reasoncommons/marketing holds piece records and media. Next: the commons explainer."
- "2026-12-06 — First piece done and live: https://reasoncommons.com/intro, also on the home page under the headline. Eight briefs for further pieces written; Rufus picked the Pinker and Alexander piece first, as a video plus a scrolling page. His spoken draft for the commons piece is logged. Learnings are in the voiceover-script and animated-explainer skills."
- "2026-12-05 — First piece (the whole story, about two minutes) built as an animation. The first voiceover was rejected: 25 separate clips and too thin a script. Now script-first: one complete script, Rufus's OK, then one voice take."
---

# Animated explainers

Tasks: Beads epic `reasoncommons-91c.28` and label `project:animated-explainers`. Next is `reasoncommons-91c.28.1`.

## What it is

A set of short films, each built from a script first, each working with the sound off. From the second piece on, each comes as a pair: the video, and a page that reads as a scrolling story of text and pictures, made from the same script and drawings.

## Where it stands

- Done: "Reason Commons in two minutes", live at [/intro](https://reasoncommons.com/intro) and on the home page; "Where exactly do they differ?" (Pinker and Alexander), live at [/pinker-alexander](https://reasoncommons.com/pinker-alexander). Both have covers and MP4 downloads.
- Next: the commons story (Rufus's spoken draft is in). Then how the Logical Thinking Process works, and a deeper piece on the crux of the Pinker and Alexander disagreement (questions 1 to 3).
- Open: whether these replace the older scrolling explainers under `/explainers` (`reasoncommons-91c.33`).

## How to make one

1. Rufus talks a rough draft; tighten it into a script in Markdown, following the [voiceover guide](../docs/marketing/explainers/voiceover-scripts.md); get his OK in text.
2. One voice take: his professional clone ("Rufus Pollock (PVC)") on `eleven_v4`, stability 0.9, speed 0.93 (the "calmest" take, Rufus's pick for new pieces).
3. Animate, timed to the audio: see the `animated-explainer` skill in `rufuspollock/skills`, and `voice-take.py` and `make-timing.py` beside the first piece.
4. Check it in real time; show Rufus as a Claude artifact; after his OK, publish on the site.
5. Give it a cover (`docs/marketing/animations/player-cover.py`), copy it to the site (`sync-site.py`), and render an MP4 for social media (`render-mp4.mjs`, 1080p with captions, opening on the cover). Each piece's record, social copy and media (in `media/`, kept out of git, and on Drive) live in the [reasoncommons/marketing](https://github.com/reasoncommons/marketing) repo; the MP4 is also a download on each page.

## Key files

- Briefs for further pieces: [docs/marketing/plans/2026-12-06-further-explainers.md](../docs/marketing/plans/2026-12-06-further-explainers.md)
- Commons story, Rufus's notes: [docs/marketing/explainers/2026-12-06-commons-vision-rufus-dictation.md](../docs/marketing/explainers/2026-12-06-commons-vision-rufus-dictation.md)
- First piece: script [docs/marketing/animations/2026-12-05-whole-story-script.md](../docs/marketing/animations/2026-12-05-whole-story-script.md); source `docs/marketing/animations/three-things/`; on the site `website/intro.md` and `website/video/`
- Track history: [docs/marketing/plans/2026-12-05-explainers-track.md](../docs/marketing/plans/2026-12-05-explainers-track.md)

## Done when

The first piece is live with Rufus's voice and approval (done), and the Pinker and Alexander piece, the commons piece and the Logical Thinking Process piece are each live as a video plus a scrolling page.
