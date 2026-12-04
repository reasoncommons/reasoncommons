---
title: Skills page outline (relaunch)
created: 2026-12-04
status: draft for Rufus; Fable draft, revised after critique
---

# Skills page outline

A product page in the DataDeck style: what the skills do, shown, for people who may never install them. Words on the left, a sticky stage on the right that builds a small ASCII tree as you scroll. The step-by-step install is a separate page.

**URL:** `/skills` becomes this page, and the current manual (the export of `skills/README.md`) moves to `/skills/install`. This avoids a redirect and the export and check-script changes a new `/skill` would need, and the plural fits a page with three skills.

**Stage rule:** one view at a time. Each scene swaps the stage rather than adding to it, so the reader never sees the whole tree at once. Method words (CSF, current reality, cloud) stay off the stage; describe them in plain words.

## Sections

The build follows the published ltp-v2 garden run ([transcripts](../../../website/blog/ltp-v2-side-by-side-transcripts.md)): a made-up brief, a real run. Tags shown are the ones the run uses: `(yours)` and `(assumption)`; nothing in it was accepted, so no `accepted` tag.

0. **Hero.** Working title: "Turn a conversation into a tree." Sub: a skill for Claude Code, Codex and any agent that reads skills; you talk a question or a goal through, it drafts the tree, pushes back and keeps who said what; you decide what stands. Links: "Try a prompt" and "Install". Stage: the garden question typed in, nothing else.
1. **Try this prompt.** A copy box with an example prompt (the garden brief, written as one prompt; labelled and tested before launch to produce the first scene), and "or your own question". Stage: the goal and four things that must be true.
2. **It pushes back.** Not a note-taker: it questions the draft. Stage: "we need some money for seeds and tools", the pushback (money may be a solution, not a need) and the fifth branch reworded.
3. **What's in the way.** It goes under the goal to what is getting in the way and why. Stage: three of the run's effects, one cause tagged `(yours)`, one `(assumption)`.
4. **When two needs pull apart.** It lays out the two sides, names the assumption underneath and suggests one step. Stage: "hand jobs over" against "keep standards", the assumption, then the step (a short checklist of what good looks like, handed over with each job).
5. **Kept for next time.** Who said what and what is assumed, saved to a plain file in your project. Stage: the step and the line `ltp/reason-commons.yaml · saved`.
6. **Three skills.** Short cards, no stage:
   - **ltp-v2:** drafts first, a few branches, plain ASCII, one step at a time; what this page showed. The default (Rufus, 2026-12-04: "not experimental, it's my default"); drop the "experimental" label in `skills/README.md` when the site ships. Runs alongside `ltp`.
   - **ltp:** the full Logical Thinking Process, asking before drafting; link to the Guide.
   - **tree-render:** draws a nested list as a finished diagram in five styles, for a post or a slide (`npx skills add reasoncommons/tree-render`; needs Node 20). One image: the five-style strip.
   - A line: question and thesis trees work in conversation today; a skill of their own is next.
7. **Install.** The call to action: "Install" → `/skills/install` (Claude Code, Codex, paste into any AI chat; both `ltp` and `ltp-v2` commands). Secondary: source on GitHub, read a full run.

## Site map changes

- `/skills` is the product page; the manual moves to `/skills/install` (update `export-website.py` and `check-website.py`).
- Nav: **Skills · Guide · Blog · About**. The explainers are listed on the Guide (`/ltp`), with their URLs unchanged. Demos, Glossary and Changelog go in the footer.
- The commons, with annotate and accumulate at length and the talk, is a later page; the home page's "keeps growing" section links to the annotation demo and the talk until then.
- The talk goes on YouTube and is embedded on its dated page.
