---
title: Site design brief (handoff for the look-and-feel and build stages)
created: 2026-12-04
status: active; stage 1 (story) done, stage 2 (look) starts from this brief
---

# Site design brief

Handoff for whoever designs and builds the reasoncommons.com relaunch: this session or a fresh one. Read this first, then the files it links. Parent brief: [2026-12-03-site-relaunch-brief.md](2026-12-03-site-relaunch-brief.md). Tasks: Beads epic `reasoncommons-91c` (`bd ready --label brand-redesign`). Branch `brand-site`, worktree `.worktrees/brand-site`.

## Goal and done-check

reasoncommons.com becomes a beautiful site that is a pleasure to read and easy to comment on, focused on the skill: what it changes, how to start, real trees as proof, and one interactive piece showing how it works.

Done when the preview (`fl website --yes`, https://reasoncommons-preview-rufuspollock.flowershow.me) passes `python3 scripts/check-website.py` and `node scripts/phone-check.mjs`, and Rufus has approved it there. Production is a separate yes.

## The brand, settled (2026-12-04)

Read [brand.md](../brand/brand.md) "## Core". In short:

- **Line:** Have better discussions. Make better plans.
- **Story:** people discuss things for years, AI above all, and rarely say where they actually differ. Lay each view out as a tree (the claim or question at the top, what it rests on underneath) and the difference becomes something you can point at. Trees work but never spread: hard to hold in your head, costly to buy. AI removes both: it drafts the tree, holds it and pushes back; you decide what stands. Today it is a skill for your AI agent. Long form: [the vision post](../brand/2026-12-04-post-draft-thinking-tool.md).
- **Primary reader:** someone who takes part in public discussion about things that matter, AI above all, and wants to know where they really differ from others. Second: teams planning together. [Personas](../brand/2026-12-04-personas.md).
- **Home page:** [outline](../brand/2026-12-04-home-outline.md): hero; see where views differ; why AI changes this; try it, with the side-by-side illustration; read your sources against the tree; the same shape makes a plan; today and next; footer.

Rufus's own words to hold on to (2026-12-04):

- "I would always prefer thesis or discussion to argument … we want nicer / less aggressive terms for these key elements."
- "I just can't emphasize the value of actually showing someone … the inputs and outputs somehow in a good visual way."
- "Something going down the right-hand side of the screen that really demos how this whole thing works as you scroll down."
- "trees of thought is too abstract and weird. no-one knows what it means."
- "I think I would focus on AI … Many people are aware of it."
- "i think i would need to see things mocked up in a claude artefact to call it" (on choosing the feel).

## Settled and open

- **Settled (Rufus, 2026-12-04):** the line, the story, the primary reader, the home outline's sections and names, the gentle words, AI as the example topic, the input → tree illustration on the home page. The files are still marked "draft" only because the prose will be polished on the page.
- **Open:** the feel (Rufus picks from mockups), the visual direction, the mark, his AI tree (`91c.14`).

## Earlier design work (don't reopen)

Read [design-system/README.md](../design-system/README.md). From October:

- **Living brief artifact:** https://claude.ai/artifact/WT5jZpKEEC2BkVJnMSRH2m (before shots, a mood board, three directions, six marks). **Republish to this URL**, adding December sections at the top; keep the October material below as history.
- Three October full-page directions were set aside as "too standard" and premature.
- Logo shortlist: options 1, 4 and 6 (6 for its simplicity).
- Rufus asked for one direction in IBM Plex Mono + Newsreader (the Way Into AI fonts) with different colours, and for a more technical vibe.
- October feel candidates map onto December's: Lucid instruments → Quiet instrument; Precise and provisional (October's lean) → Pencil over ink; Civic engineering → A map of the discussion; Open workshop is folded into Pencil over ink. Written down as you talk is new.

## Kinds of page and what each needs

| Page | Needs |
|---|---|
| Home | The hero line; a real AI tree; the input → tree illustration as you scroll; install in one step; honest today/next. |
| Use the skill (`/skills`) | Install for any agent, paste-the-file route, first prompts, what you leave with. |
| A tree page | A real tree people can read on a phone, with points of difference marked; comments. |
| Blog post (the vision post first) | Long reading comfort; inline ASCII trees and figures; comments. |
| Guide (LTP) | Reference reading; the method named properly. |
| Interactive explainer (`91c.12`) | How it works and the vision, datadeck-style. |

## Assets to use

- **ASCII trees.** A loved, existing asset; the skill draws them. Monospace is for trees.
- **AI trees, public:** the four question trees with short answers at https://wisdomandai.org/paper/question-trees (source `~/src/life-itself/ai-wise/site/paper/question-trees.md`; JSON trees and rendered SVGs in `~/src/life-itself/ai-wise/projects/wise-ai-briefing/trees/`). Q2 "risk and pace" ("How fast should we go?") is the best base for "see where views differ"; an opposing tree must be drawn beside it, since each is one author's view. Rufus cleared all of these for use.
- **Input → output:** the ltp-v2 garden transcript ([website/blog/ltp-v2-side-by-side-transcripts.md](../../../website/blog/ltp-v2-side-by-side-transcripts.md)) shows a brief going in and a tree coming back.
- **Annotation demo:** `website/claim-tree-annotation-demo/index.html`, sources read against a tree (clean energy; a short AI appendix only).
- **Sticky-scroll pattern:** DataDeck home page, hand-written: `~/src/datasets/datadeck/site/index.md` (`layout: plain`, `scripts: [/js/deck.js]`), `site/js/deck.js` (IntersectionObserver on `data-scene` sections, Flowershow page-leave cleanup, reduced-motion), `site/css/home.css` (two-column grid, sticky `.stage`), imported from `site/custom.css`.

## Fixed

- Flowershow; theme in `website/custom.css`; `layout: plain` pages for designed pages. Raise anything that needs leaving Flowershow with Rufus first.
- No production deploy; preview only.
- Don't use the words "issue tree(s)" in site copy until the coordinator changes the rule (`reasoncommons-ffm.2`); describe question trees plainly.
- The method (Logical Thinking Process) named only where the site explains how it works.
- Gentle words: thesis, question, discussion, view; not argument, debate, attack.
- Status honesty: today / next on every claim. Next: pointing it at a pile of posts; others answering in one shared tree; a hosted no-install route.

## Process (skill `designing-look-and-feel`, in order)

Follow the skill at `~/src/rufuspollock/skills/skills/designing-look-and-feel/` (SKILL.md and principles.md; pull the repo first). Don't skip steps: on the slides kit, skipping cost three rounds.

1. **Design brief, reviewed.** Turn this file into the skill's brief: goal, who it's for, the kinds of use and what each needs, what's fixed, done-check, with the first questions answered (good practice for each kind of page). Have a fresh subagent critique it, then get Rufus's OK. Most of it is already above.
2. **Mood board, small (first thing Rufus sees after the brief).** 4–6 real references and 1–2 anti-references, each one large image captured at its beautiful moment, with take → and leave →; the current site as "before". Pictures, not options: name no directions. Look in `~/src/rufuspollock/ux-patterns` first, then siblings (DataDeck, wisdomandai.org, design.seedsofrenaissance.org), then galleries. Real objects count. Have a subagent review it as an art director first. Publish on the living brief artifact. Gate: Rufus reacts and says where to look further.
3. **Widen, then feel.** Widen where the reaction points. Then settle the feel phrase against the board: the four options in [feel.md](../design-system/feel.md) are inputs, not choices. Rufus has said he needs to see things mocked up to choose, so show each candidate feel as a small specimen (type, paper, accent, how a tree is drawn; the real hero line and a few lines of the Q2 tree), not as words alone.
4. **Directions and specimens.** 3–5 named directions read from the board on their own section, then 2–3 as specimen cards side by side with a recommendation. Rufus picks or blends. Include one in IBM Plex Mono + Newsreader as asked in October.
5. **Mark.** Wordmark options at nav and favicon size, starting from the October shortlist (1, 4, 6).
6. **Full pages.** Home and one inner page with real copy, then the theme on the preview site; the side-by-side illustration; comments (`91c.13`); the explainer (`91c.12`).

Fonts in artifacts load only from Google Fonts (no Iosevka; use Plex Mono or JetBrains Mono). Republish the same artifact as it grows. Critique each stage with a fresh subagent before showing Rufus; use Fable for brainstorming and outlines; follow principles.md (no captions or per-image credits by default).

## Open

- Rufus's own AI tree with points of difference marked (`91c.14`): build from the Q2 tree plus an opposing tree.
- Whether the new vision post replaces or follows the July post *We argue badly, and nothing accumulates* (recommend: follow it, linking back).
- The skill's wording is LTP-only; the site will talk about question and thesis trees too.
