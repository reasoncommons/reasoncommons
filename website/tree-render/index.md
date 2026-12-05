---
title: Tree render
description: Turn a nested list into a clear tree diagram in your browser. Paste the list, see the tree, download the picture. Nothing to install, nothing uploaded.
showToc: false
---

# Tree render

Turn a nested list into a clear tree diagram you can put in a report, a slide or a post. Paste the list, see the tree, download the picture. It runs in your browser: nothing to install, and nothing is uploaded.

**[Open Tree render →](/tree-render/app.html)**

![Before and after. Left: wordy notes as a nested bullet list. Right: the same argument drawn as a tree, the question on the left and five branches curving right to five short points, each opening with a bold lead.](/images/tree-render/hero-before-after.png)

It is for trees of thought: a question and its answers, a claim and its reasons, a plan and its parts.

## How to use it

1. [Open the page](/tree-render/app.html). An example tree is already loaded: its text on the left, its picture on the right.
2. Replace the text with your own list. The picture redraws as you type.
3. Choose a style, and if you like a palette and a font, from the bar at the top.
4. Click **Download PNG** for a picture to paste into a document or post, or **Download SVG** for one that stays sharp at any size.

**Copy link** gives you a link that reopens the page with your tree in it. The tree is stored in the link itself, so nothing is uploaded, but anyone you send the link to can read the tree.

## Writing the list

The list is plain text. The first bullet is the root, usually a question. Indent two spaces for each level below it. Put the opening words of each main point in `**bold**`: that is its lead, and it is drawn heavier.

```markdown
- How fast should we develop AI?
  - **The risks are real** and contested, and the uncertainty itself calls for caution.
    - The precursors became visible in 2026.
    - Experts disagree deeply on the odds, and we must decide anyway.
  - **So push towards the speed of wisdom:** every actor, with its own lever.
    - Labs: accept binding external checks.
    - States: build verification, agree red lines.
```

A good tree is short. Aim for a root of about eight words, three to five main points, and two to four short points under each. Read alone from top to bottom, the bold leads should tell the whole argument. If the picture looks crowded, shorten the text; don't shrink the type. The [content guide](https://github.com/reasoncommons/tree-render/blob/main/skills/tree-render/CONTENT-GUIDE.md) shows how to get from a long argument to a tree like this.

## Starting from Coggle or another mind map

If your tree is in [Coggle](https://coggle.it), download it from Coggle as a mind map file (`.mm`) or as text, then drop the file onto the Tree render page, or use **Open file**. The page turns it into a list you can edit. FreeMind and Freeplane `.mm` files work the same way.

Mind maps are often bigger and deeper than a tree that reads well as a picture. When a file goes more than two levels below the root, the page switches to the `coggle-exact` style, which draws every level, and tells you so. For a picture to share, cut the list down first.

## Five styles

![The same tree in five styles: ribbon, coggle-exact, coggle-thin, dendrogram and lanes.](/images/tree-render/styles-strip.png)

| Style | Look | Use when |
| --- | --- | --- |
| `ribbon` | Bold root on a dot, tapered ribbons, hairlines to the points | Most cases |
| `coggle-exact` | Coggle's look: thick coloured curves, grey root box | You want colour, or the tree is more than two levels deep |
| `coggle-thin` | The same layout with thin branches and an outlined root | A quieter page |
| `dendrogram` | Dark curves, rounded elbows to the points | Print, or a sober look |
| `lanes` | Like ribbon, each branch on a soft grey band | Many points per branch |

## Other ways to use it

- **From an AI agent.** Install the skill in Claude Code, Codex or Cursor with `npx skills add reasoncommons/tree-render`, then ask your agent to "draw this as a tree". It tightens the text, renders the picture and checks the result.
- **From the command line.** With Node 20 or later: `npx -y github:reasoncommons/tree-render tree.md --out out`.
- **The code** is open, at [github.com/reasoncommons/tree-render](https://github.com/reasoncommons/tree-render). The page and the command draw exactly the same picture.

## Good to know

- Everything happens in your browser. Your text is not sent anywhere.
- The page is built for a desktop or laptop screen.
- It is new. If something looks wrong, [tell us](https://github.com/reasoncommons/tree-render/issues).
