---
title: Site relaunch brief (brand and design track)
created: 2026-12-03
status: active
---

# Site relaunch brief

Brief for the brand-and-design session (tmux `reasoncommons-brand`), started from a coordination session on 2026-12-03. Tasks live in Beads under epic `reasoncommons-91c` (label `brand-redesign`); this file only holds the goal and the stages.

## Goal

reasoncommons.com becomes a beautiful site that is a pleasure to read and easy to comment on, focused on the skill: what it changes for a group, how to start using it, and real trees as proof, plus one interactive piece explaining how it works and the vision.

## Done-check

The preview site (`fl website --yes`, https://reasoncommons-preview-rufuspollock.flowershow.me) passes `python3 scripts/check-website.py` and `node scripts/phone-check.mjs`, and Rufus has approved it on the preview. Production deploy is a separate yes from Rufus.

## Stages (Rufus OKs each before the next)

1. **Story** (`91c.9`). Update `docs/marketing/brand/brand.md` with what we now tell funders and users. Sources: product repo (`~/src/reasoncommons/product`) — `foresight/story.md`, `foresight/pitch.md`, `foresight/brand-digest.md`, `funding/applications/` (Epistemics Fund, Lightcone Commons), and the ltp-v2 blog post and changelog in `website/`. Output: a one-page story plus a home-page outline. Work through it in small chunks Rufus approves.
2. **Look** (`91c.10`, `91c.6`). Use the `designing-look-and-feel` skill: references, then 2–3 directions as mockups; Rufus picks one.
3. **Build** (`91c.5`, `91c.7`, `91c.13`, `91c.12`). Flowershow theme (`custom.css`, `layout: plain` pages), Home and "use the skill" pages, reader comments, and the interactive explainer. Model for interactivity: datadeck.datahub.io, source at `~/src/datasets/datadeck` (`site/`).

## Notes

- Stay on Flowershow unless something in the chosen design genuinely needs otherwise; raise it with Rufus first.
- Follow AGENTS.md "How we present Reason Commons". Open question held by the coordinator: Rufus thinks issue trees (question trees) are still useful and distinct from LTP, against the current "retired" rule (`reasoncommons-ffm.2`). Don't remove or retire issue-tree material in this track; flag where it matters.
- Critique substantial drafts with a subagent before showing Rufus.
