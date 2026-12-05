---
title: Site design brief (handoff for the look-and-feel and build stages)
created: 2026-12-04
status: active; stage 1 (story) done, stage 2 (look) starts from this brief
---

# Site design brief

Handoff for whoever designs and builds the reasoncommons.com relaunch: this session or a fresh one. Read this first, then the files it links. Parent brief: [2026-12-03-site-relaunch-brief.md](2026-12-03-site-relaunch-brief.md). Tasks: Beads epic `reasoncommons-91c` (`bd ready --label brand-redesign`). Branch `brand-site`, worktree `.worktrees/brand-site`.

## Goal and done-check

reasoncommons.com becomes a beautiful site that is a pleasure to read and easy to comment on. The home page tells the Reason Commons story (a proven method that never spread, made usable by AI); the skills have their own product page. Changed 2026-12-04: the home page was skill-first until then (Rufus: the story, not the skill; the skill-first mockup was "busy and confusing"). This reverses October's "concrete first, vision one level down".

Done when the preview (`fl website --yes`, https://reasoncommons-preview-rufuspollock.flowershow.me) passes `python3 scripts/check-website.py` and `node scripts/phone-check.mjs`, and Rufus has approved it there: one built example of each kind of page, AA contrast in light and dark, and a reduced-motion check. Production is a separate yes.

## The brand, settled (2026-12-04)

Read [brand.md](../brand/brand.md) "## Core". In short:

- **Line:** Have better discussions. Make better plans.
- **Story:** there is a proven way to think through hard questions, laying out the reasoning as a tree; industry has used it for decades, but rarely anyone else, because it took an expert to build and keep up. AI changes that: it drafts the tree, holds it and pushes back; you decide what stands. Once you have a tree it keeps growing. Use it for your own thinking and your team's. Long form: [the vision post](../brand/2026-12-04-post-draft-thinking-tool.md).
- **Primary reader:** anyone who keeps discussing something that matters (AI, climate, a decision at work) and wants to see where views agree and differ and what lies underneath, for their own thinking or with a small team. AI is the lead example, not the boundary. [Personas](../brand/2026-12-04-personas.md).
- **Pages:** [site map](../brand/2026-12-04-site-map.md). Home: [outline](../brand/2026-12-04-home-outline.md), skeleton B (method first): hero with a Diderot-style tree of knowledge; a tree shows the reasoning underneath; an old tool that never spread; what AI changes (one sticky tree through this and the next section); once you have a tree it keeps growing; for your own thinking and your team's; try it. Skills: [outline](../brand/2026-12-04-skills-page-outline.md), a DataDeck-style product page at `/skills` with a sticky ASCII build, install manual at `/skills/install`.

Rufus's own words to hold on to (2026-12-04):

- "I would always prefer thesis or discussion to argument … we want nicer / less aggressive terms for these key elements."
- "I just can't emphasize the value of actually showing someone … the inputs and outputs somehow in a good visual way."
- "Something going down the right-hand side of the screen that really demos how this whole thing works as you scroll down."
- "trees of thought is too abstract and weird. no-one knows what it means."
- "I think I would focus on AI … Many people are aware of it."
- "i think i would need to see things mocked up in a claude artefact to call it" (on choosing the feel).

## Settled and open

- **Settled (Rufus, 2026-12-04):** the line, the story, the reader, the site map, home skeleton B and its sections, the skills page as a product page, the gentle words, simple first. The copy is first draft and gets polished on the page.
- **Open:** the feel (Rufus picks from mockups), the visual direction, the mark, the example prompt. Contact address: hello@lifeitself.org for now (Rufus, 2026-12-06).

## Earlier design work (don't reopen)

Read [design-system/README.md](../design-system/README.md). From October:

- **Living brief artifact:** https://claude.ai/artifact/WT5jZpKEEC2BkVJnMSRH2m (before shots, a mood board, three directions, six marks). **Republish to this URL** with the December work only; take the October sections off the page (they stay in the artifact's old versions). The October brand is retired: see `docs/marketing/brand/archive/`, and don't draw on it.
- Three October full-page directions were set aside as "too standard" and premature.
- Logo shortlist: options 1, 4 and 6 (6 for its simplicity).
- Rufus asked for one direction in IBM Plex Mono + Newsreader (the Way Into AI fonts) with different colours, and for a more technical vibe.
- October feel candidates map onto December's: Lucid instruments → Quiet instrument; Precise and provisional (October's lean) → Pencil over ink; Civic engineering → A map of the discussion; Open workshop is folded into Pencil over ink. Written down as you talk is new.

## Kinds of page and what each needs

| Page | Needs |
|---|---|
| Home | The story in six short sections; the Diderot-style hero picture; one sticky tree (claim → question → pushback → a source read against it); one call to action to `/skills`. No install block, no buttons, no today/next block. |
| Skills (`/skills`) | A product page: what the skills do, shown with a small ASCII tree building as you scroll, one view at a time; an example prompt early; three skill cards; install as the call to action. |
| Install (`/skills/install`) | The manual: install for any agent, paste-the-file route, first prompts, what you leave with. |
| A tree page | A real tree people can read on a phone, with points of difference marked; comments. |
| Blog post (the vision post first) | Long reading comfort; inline ASCII trees and figures; comments. |
| Guide (LTP) | Reference reading; the method named properly. |
| Interactive explainer (`91c.12`) | How it works and the vision, datadeck-style. |

## Good practice for each kind of page (stage 1 answers)

Added 2026-12-04 by the design session, from the ux-patterns archive and Rufus's October reactions there, then revised after a subagent critique. These are needs, not style: fonts, colours and paper are chosen at the specimens stage, not here.

- **Simple first** (brand.md, "Simple first"). The full method feels overwhelming; Rufus wants to "run away" from the dense demos. Every page opens with one small tree you take in at a glance (a question, three or four branches, the difference marked), plain ASCII or a simple two-axis sketch; depth comes on request. Dense references (whole-field trees, crowded commentary pages, full argument maps) are for texture, not for how a tree is shown.
- **Phone first.** Most readers arrive from a shared link, on a phone. Every page is designed at 375px first.
- **Home.** The story first, in the first screen: the proven method and what AI changes. One idea per section; at most one small tree per section; the sticky tree runs only through "What AI changes" and "keeps growing". Avoid the generic landing rhythm (hero, three feature cards, testimonial, CTA).
- **Skills.** Show, don't tell: many readers will never install, so the scrolling build is the product demo. Each scene replaces the last; no method words on the stage. **Install** is a manual, not a sales page: numbered steps, copy buttons, one route per agent, short enough to follow on a phone.
- **Tree page.** The tree is the page. Reads top-down at 375px without sideways scrolling. Where views differ is marked in the tree itself with a glyph or label as well as a colour (colour alone fails WCAG 1.4.1), with a plain-words legend.
- **Blog post.** Reading comfort first: a 60–70 character measure and generous body size. Trees and figures sit in the column and never scroll sideways on a phone.
- **Guide.** Reference reading: contents up front, stable headings to link to, the method named and defined, glossary terms linked.
- **Interactive explainer (`91c.12`).** Later, a separate page; the home page's "What AI changes" section may link to it. DataDeck pattern: text scenes on one side, a sticky stage on the other; on phones the stage sits above each scene. Works without motion (reduced motion shows each scene's end state).
- **Pages that inherit the theme and must not break:** about and people, changelog, the explainer series, shared commons pages, the glossary, nav and footer, 404.
- **Everywhere.** One accent colour with a meaning (where views differ), not decoration; status words (today, next) styled the same way site-wide; AA contrast; no tracked-caps eyebrows, gradients or card triads.

### Decisions this brief leaves to later stages

- **Trees on a phone.** Raw ASCII breaks when it wraps. Recommendation: render trees on the site as nested lists drawn with CSS rules in a mono face (wrapping under their branch), keeping the ASCII as the copyable source. Settle it at specimens.
- **Comments.** What Flowershow supports is unchecked (`91c.13`). Assume page-level comments today; comments on a branch are next.
- **Dark mode.** Wanted, but it roughly doubles theme work; confirm with Rufus at specimens.
- **Research with measurements** (skill step 2) runs on the references Rufus keeps after the mood board, not before.

## Artifacts (log)

- **Design System** (draft 2, 2026-12-05: four logo sketches, the name decision, colour, type, parts, four inner-page mockups; source in `docs/marketing/design-system/2026-12-05-design-system/`): https://claude.ai/artifact/PLobquWVBF1MCjQBzehVt4

Private until shared from each page's Share menu. Republish to the same URL rather than making new ones.

- **Living design brief** (current work only; newest section at the top): https://claude.ai/artifact/WT5jZpKEEC2BkVJnMSRH2m. Version 5 (2026-12-05) holds the character board plus a brief in short taken from this file (story-first home, skeleton B, skills product page).
- **Reason Commons Design History** (superseded rounds, labelled as superseded on 4 Dec): https://claude.ai/artifact/LnMBVxXdNgHsNeKjTCogY5. Holds the first December round built on the skill-first brief: the stage 2 header, the Cold Type link, the old brief in short, Before, the first mood board, anti-references and the old reaction ask. Created 2026-12-05 at Rufus's request, because the mix on one page confused him. Private until shared. Older October versions stay in the living brief's version history.
- **Reason Commons Home Mockups** (2026-12-05): https://claude.ai/artifact/AhVy53Jd1ZHDMpwA7bieDh. Now shows mockup A3 (version 5), which Rufus called close to shippable: the living brief's page style on its grey off-white, a clean text-only hero with Cohoon's *Tree of Life* large below it, her green and red as the only colour, "Reason Commons · trees of thought" in the top bar, "An old tool that never spread" told first (Minto, Goldratt, big companies) with "What a tree shows" under it, "What AI changes" rebuilt around dictating and getting a drafted tree (the AI clarifies), the example question "Could advanced AI be bad for humanity?", and a copy prompt that points at the skill file on GitHub. Earlier mockups stay reachable from the top bar: A2 (`a2.html`), A and B (`ab.html`), C (`c.html`). Feel and directions: `docs/marketing/design-system/2026-12-05-feel.md`. Source: `docs/marketing/design-system/2026-12-05-home-mockups/`. Private until shared.
- **Second Direction Board** (2026-12-05): https://claude.ai/artifact/KH8jaXEDcyUHmBS81hHMt4. A picture board of ten real sites in four groups (the pen, paint and brush, the illustrated magazine, the desk), for finding a bolder second direction beside the main line. Full list of sixteen sites, with what was and wasn't checked: `docs/marketing/design-system/2026-12-05-second-direction-sites.md`. Source: `docs/marketing/design-system/2026-12-05-second-direction/`. Awaiting Rufus's reaction; nothing is built from it. Private until shared.
- **Live site** (2026-12-05): the relaunch home page and site look went live on reasoncommons.com at Rufus's say-so (commit 638063f): mockup A3 rebuilt as `website/README.md` with more room, the Cohoon tree under a heading, and Minto, Goldratt and McKinsey told as three rows with photos; theme in `website/custom.css`; nav cut to Skills, Guide, Blog, About. Image credits: `docs/marketing/design-system/2026-12-05-home-image-credits.md`.
- **Three Things Come Together** (2026-12-05): https://claude.ai/artifact/BJGmLgzTyPmDcDumCdnREE. A 94-second animated explainer of the whole story in ten scenes, with captions and no sound yet. First draft, checked from still frames only. Source: `docs/marketing/animations/three-things/`; scripts for this and five shorter pieces: `docs/marketing/animations/2026-12-05-animation-scripts.md`. Private until shared.
- **Living design brief, version 4 (design session 2, 2026-12-04):** new top section "Where could the character come from?", a character board of twelve pictures in four groups (Plain hand: Cohoon, Darwin, stick chart; Lucid colour: Klee, Neurath, af Klint; Cabinet of curiosities: Encyclopédie, Humboldt, Talmud; The working drawing: Massin, Gaines, Making Software), reviewed by an art-director subagent first. Earlier December sections stay below it. Credits, checks and cuts: `docs/marketing/design-system/2026-12-04-character-board/CREDITS.md`. Awaiting Rufus's reaction; the hero-directions draft is still unpublished.
- **Home skeletons A and B** (crude wireframes; B chosen 2026-12-04): https://claude.ai/artifact/Rvby9kWG37J69prwdFXjnc
- **Reason Commons home, Cold Type** (design session's skill-first home mockup, superseded 2026-12-04): https://claude.ai/artifact/8ksETqT7GaceSX3rtx32zr
- **Living design brief, published state (design session, 2026-12-04):** version 3 has the December brief, "before" shot and mood board (Making Software, Encyclopédie, Talmud, git log, Co-Star, DataDeck; anti: argument map, Kialo) and a link to Cold Type; October removed. Not yet published: the board revised for "simple first" (Talmud swapped for Darwin's "I think" sketch, Encyclopédie marked as texture, the current demos added as an anti-reference) and three hero directions for the feel "a learned diagram, plainly set" (Figured System, Cold Figure, Plain Stage). Their sources are `docs/marketing/design-system/2026-12-04-hero-directions-draft.html` and `…-specs.py`; the board images are in `docs/marketing/design-system/2026-12-04-mood-board/`. They are unchecked and uncritiqued.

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
- Status honesty: never present "next" as built; label demos and illustrations. Status sits at the feature on feature pages and posts, not as a today/next block on the home page. Next: pointing it at a pile of posts; others answering in one shared tree; a hosted no-install route.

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

- Rufus's own AI tree (`91c.14`): no longer needed for the home page, which uses the annotation demo's simple question tree; keep for a later post.
- Whether the new vision post replaces or follows the July post *We argue badly, and nothing accumulates* (recommend: follow it, linking back).
- The skill's wording is LTP-only; the site will talk about question and thesis trees too.
