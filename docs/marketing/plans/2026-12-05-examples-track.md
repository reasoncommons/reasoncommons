---
title: Example stories track (sub-session goal)
created: 2026-12-05
status: done 2026-12-06 (picks: sales and clean energy; see docs/marketing/brand/2026-12-06-example-stories-final.md); session `reasoncommons-examples`, worktree `.worktrees/rc-examples`, bead `reasoncommons-91c.27`
---

# Example stories track

**Goal.** A settled short list of three or four example stories for Reason Commons, with one chosen by Rufus as the core story for the home page and the explainer, each backed by a real tree; and a small library of real cases of people talking past each other.

**Why.** The site and explainer lean on "Could advanced AI be bad for humanity?". Rufus finds it too intense as the core example, and it sits oddly beside "big companies used this for decades", who ask things like "How do we grow revenue next quarter?". He wants something more neutral with wide appeal, with AI and climate kept in the set.

**Where things are (5 Dec 2026).** A first brainstorm of fifteen candidates is in `docs/marketing/brand/2026-12-05-example-stories.md`. It recommends "Should we move to a four-day week?" as the core, then sales next quarter, clean energy in ten years, and advanced AI. Its trees are hand-written and some facts are from memory. Research on real debates (Scott Alexander and Steven Pinker, and five more) is in `docs/marketing/blog-drafts/2026-12-05-discussions-could-be-better-research.md`; the post is live at `/blog/why-our-discussions-could-be-better`.

## Order of work

1. **A one-page choice for Rufus.** Take the strongest five or six candidates and show each as it would appear: the rough thing someone says, the first tree, one clarifying question, one later addition. Make the trees with the real skill (`skills/ltp-v2`) rather than by hand, and say so. Check every fact used. Have a fresh subagent critique it once. Publish as a Claude artifact he can read on his phone, with a recommendation, and wait for his pick.
2. **After his pick.** Write the final worked version of the core story and the three supporting ones in `docs/marketing/brand/`, and a precise change list for the home page, skills page and explainer (as a bead for the site session and a note for the explainers track). Do not edit `website/` yourself.
3. **Real cases library.** Extend the research into a short, sourced list of real cases where capable people argued past each other, each with the point they actually differed on, for use in posts and explainers. Re-check the open items in the blog draft's "Before publishing" list (`docs/marketing/blog-drafts/2026-12-05-discussions-could-be-better-draft.md`) and report any correction the live post needs.

## Done-check

Rufus has picked the core story; the four worked examples and the change list are in the repo; the cases library is in the repo with sources; beads updated.

## Rules

Brand: `docs/marketing/brand/brand.md` (Core). Gentle, simple words; no hype; not partisan. Do not name the Logical Thinking Process in titles or openings; do not use the retired term "issue trees". Do not edit `website/` (the site session owns it). Commit and push your branch as you go; when only docs changed, rebase on `origin/main` and `git push origin HEAD:main`. Replies to Rufus follow his reply shape (detail, then `---`, `### Summary`, `### You`). Never hard-wrap Markdown.
