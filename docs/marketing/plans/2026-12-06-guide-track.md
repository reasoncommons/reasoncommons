# Guide track: one clear path from the story to the method

Sub-session goal, set 6 Dec 2026. Bead: `reasoncommons-91c.34` (also `reasoncommons-91c.35`). Project: `projects/2601-site-relaunch.md`.

## Goal

A reader who arrives from the home page and clicks Guide finds one clear path: what the method is, the trees in order, and the details for those who want them. The guide's wording matches the home page's: plain, gentle, people do the reasoning and the AI drafts and clarifies.

## Scope

- The guide: `website/ltp/` (front page already redone on 6 Dec; the nine chapters and the appendix are not). Chapters are full of IDs (G-1, CSF-1, RC-0), internal paths (`docs/ltp_trees/`, "skill contract") and the Second Renaissance group's own wording; turn each into a readable chapter: what this tree is for, the question it answers, a small worked example as a tree box, how to read it, and a link to the next chapter. Keep every URL.
- The overlap: `/explainers` (twelve folders, titled "Thinking in Systems and the Logical Thinking Process"), `/glossary`, `/motivation`, `/demos`. Decide what each is for. Recommended: the guide is the one path; the glossary stays as reference; the old scrolling explainers are archived (kept at their addresses, taken off the main path, the explainers index says so plainly); motivation folds into About or stays linked from the foot only; demos stays off the main path.
- Optional, if time: a short guide chapter introducing question trees and situation-complication-question (`reasoncommons-91c.35`).

## Rules

- Read `AGENTS.md`. Never hard-wrap Markdown. No blank lines inside raw HTML in Markdown. Don't coin terms ("tree of change", "tree of action" go). The AI "clarifies", never "pushes back". The method may be named on guide pages.
- The look is live: reuse the site's existing CSS (`website/custom.css`: `.rch-tree` style tree boxes, the ordinary-page and contents styles). Don't restyle the site; if a new style is truly needed, add a small block at the end of `custom.css` under a comment.
- Simple first, gentle words. Have a fresh subagent critique the rewritten guide once before shipping; apply its points with judgment.
- `python3 scripts/export-website.py` and `python3 scripts/check-website.py` must pass (0 errors). Check phone width with `node scripts/phone-check.mjs <url>`.
- Preview with `fl website --yes` (https://reasoncommons-preview-rufuspollock.flowershow.me), then ship: Rufus has authorised pushing website changes to `main` (`git push origin HEAD:main`), which serves reasoncommons.com. Merge `origin/main` before pushing (never rebase or stash; the stash is shared). Commit as you go.
- Tasks live only in Beads. Add a changelog entry (`website/changelog/YYYY-MM-DD-slug.md`) when it ships.
- Don't touch `website/README.md` (home), `website/story*`, `website/blog/`, or `docs/marketing/design-system/`; other work is editing those.

## Done when

The guide's chapters read as one plain path with no internal IDs or paths, the overlapping pages each have a clear job (or are archived off the main path), checks pass, it is live, the beads are closed or updated, and you have told Rufus what changed in his reply shape (detail, then `---`, `### Summary`, `### You`).
