---
title: Explainers track (sub-session goal)
created: 2026-12-05
status: done bar Rufus's pick (explainer live at reasoncommons.com/intro and on the home page; briefs for further explainers written, 6 Dec); session `reasoncommons-explainers`, worktree `.worktrees/rc-explainers`, bead `reasoncommons-91c.23` (and `.28`)
---

# Explainers track

**Goal.** A short animated explainer of the Reason Commons story (1 to 2 minutes) that Rufus is happy to put his voice and name to, and a list of further short explainers to make after it.

**Where things are (5 Dec 2026).** Version 2 of "Three things come together" is published at https://claude.ai/artifact/BJGmLgzTyPmDcDumCdnREE (source `docs/marketing/animations/three-things/`; scripts `docs/marketing/animations/2026-12-05-animation-scripts.md`). Rufus liked the pictures (the pen drawing the tree, the green leafing-out) and gave ten points that are now in. His verdict on the voiceover: "crazy". It was 25 separate clips, so his voice changed every few seconds, and the script was incomplete.

**Rufus's instruction.** Do no more animation or audio work until the script is nailed, in text.

**Update, 5 Dec evening.** Rufus dictated his own draft and approved the tightened script (`docs/marketing/animations/2026-12-05-whole-story-script.md`). Version 3 is at the same artifact URL: one continuous ElevenLabs take (94.9s), the timeline re-timed to it from the take's own timestamps, every sentence also a caption (`three-things/voiceover.json`). What we learned about writing scripts is in `docs/marketing/explainers/voiceover-scripts.md`.

**Update, 6 Dec.** Rufus's notes on version 3: too many pauses in the voice, history before the tree, a left-to-right tree, pictures not repeated words, "What should we do about AI?" as the question. Version 4 has all of these. The voice is now the professional clone on `eleven_v4` (the `eleven_multilingual_v2` take had 49 pauses of over 0.3s; this one has 29, all at sentence ends). To re-record or re-time: `voice-take.py` then `make-timing.py` in `three-things/`; the timeline is written against anchor phrases, so a new take needs no hand re-timing. The script-writing guide is now also the `voiceover-script` skill in `rufuspollock/skills`.

**Update, 6 Dec, later.** Rufus approved version 4 with voice A. It is live at https://reasoncommons.com/intro (player files in `website/video/`, copied from `three-things/`) and embedded on the home page under the headline. Step 3: eight briefs in `docs/marketing/plans/2026-12-06-further-explainers.md`, nothing built; Rufus picks. Skills: `voiceover-script` and `animated-explainer` in `rufuspollock/skills`.

## Order of work

1. **The script, as text.** One complete voiceover script for the whole-story piece, written to be read aloud by Rufus in one go: full sentences that carry the argument on their own, with pauses marked in the script (not separate lines per caption). It must cover: we go round the headline, so our discussions could be better; there is a proven way, laying the reasoning out as a tree; why a tree helps (you go down to the exact place you differ, which is tractable); the pedigree (Socrates, Barbara Minto at McKinsey, Eli Goldratt, the most successful firms and thinkers), fact-checked with sources; it took an expert, so only big companies used it; AI can now apply this method with you (the method + an AI that knows it + you); you say something rough and it drafts the tree; it clarifies and keeps track, you do the reasoning and decide how it develops; once you have a tree it keeps growing. Beside each passage, one line on what is on screen. Have a fresh subagent critique it once. Show Rufus the script (as a Claude artifact he can read on his phone) and wait for his OK or edits.
2. **Only after his OK: one voice take.** Generate the voiceover as a single ElevenLabs request from the full script, with pauses in the text, using his professional clone "Rufus Pollock (PVC)" (voice id `bSejVudMAWpp0CYSD7co`; key `ELEVENLABS_API_KEY` via `dotenvx run --quiet --strict -f ~/src/rufuspollock/secrets/.env -- <cmd>`; never print it). Then re-time the animation to the audio, not the audio to the animation. It must still work with the sound off.
3. **More explainers.** Brainstorm a list of short pieces with different takes (the commons idea; the pedigree; why thinking is hard; how people argue past each other, with real cases from `docs/marketing/blog-drafts/2026-12-05-discussions-could-be-better-research.md`). Rufus picks; build after the first is right.

The core example may change: "Could advanced AI be bad for humanity?" is under review in the examples track (`docs/marketing/plans/2026-12-05-examples-track.md`). Write the script so the example can be swapped.

## Done-check

Rufus has approved the script in text; the piece plays through with one continuous voice take in sync, has been watched in real time, and is republished to the same artifact URL (read it first, then publish with `url`); the list of further explainers is in the repo and the beads are updated.

## Rules

Brand: `docs/marketing/brand/brand.md` (Core) and `docs/marketing/design-system/2026-12-05-feel.md`. Gentle, simple words. Never "Keep it human. Make it add up." or "Every claim gets an address". The AI "clarifies", never "pushes back". Do not edit `website/` (the site session owns it). Commit and push your branch as you go; when only docs changed, rebase on `origin/main` and `git push origin HEAD:main`. Replies to Rufus follow his reply shape (detail, then `---`, `### Summary`, `### You`). Never hard-wrap Markdown.
