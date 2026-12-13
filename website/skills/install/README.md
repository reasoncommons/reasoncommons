---
title: Install and use the skills
description: The full manual. Install a skill in Claude Code or Codex, start a conversation, come back to it, see it in your browser and share it.
---

<!-- Generated from skills/README.md; edit that canonical source and run python3 scripts/export-website.py. -->

# LTP skill

A skill that helps people and groups work out what they are trying to achieve and what to do about it, in conversation with an AI agent, and keeps that reasoning so it builds up. It works in Claude Code, Codex and other agents that support `SKILL.md` skills.

<div class="rc-cards">
<a class="rc-card" href="#start-here"><span class="rc-card-title">1 · Install</span><p>One command puts the skill in your agent.</p></a>
<a class="rc-card" href="#start-a-reasoning-conversation"><span class="rc-card-title">2 · Think together</span><p>Work a goal, problem or plan through in conversation.</p></a>
<a class="rc-card" href="#send-this-to-a-colleague"><span class="rc-card-title">Pass it on</span><p>A short message to send a colleague.</p></a>
</div>

## Start here

We recommend `ltp-v2`, the draft-first version. Install it together with `ltp`, which it uses for its file format and checker:

```sh
npx skills add reasoncommons/reasoncommons -s ltp-v2
npx skills add reasoncommons/reasoncommons -s ltp
```

Each command asks which agents to install into. Then call it by name: in Claude Code type `/ltp-v2`; in Codex, `$ltp-v2`, followed by a brief or a sentence on what you are trying to achieve. The sections below on `ltp` still apply if you prefer the slower, question-by-question version.

To install it for one agent in every project:

```sh
npx skills add reasoncommons/reasoncommons -s ltp -a claude-code -g
```

Replace `claude-code` with the agent you use. Run `npx skills add reasoncommons/reasoncommons --list` to see the available skills without installing them.

Don't want to install anything? Print a skill as a ready-to-paste prompt, or give your agent the raw file:

```sh
npx skills use reasoncommons/reasoncommons@ltp
```

```text
https://raw.githubusercontent.com/reasoncommons/reasoncommons/main/skills/ltp/SKILL.md
```

An installed copy includes the skill's helper script and references, so installation is the best option.

Previously installed `reason-commons`? Install `ltp` and remove the old skill from your agent to avoid duplicate discovery. Existing `reason-commons.yaml` working files and their history remain compatible.

## What ltp-v2 does

`ltp-v2` is the draft-first version we recommend. It drafts your goal straight away from a brief, notes or one sentence, works through the problem in a fixed order, critiques its drafts before showing them, asks when something is unclear, and ends on actions to take. Trees are plain text that fits a chat window, and it keeps a readable summary next to its saved state. See [how the two compare](/blog/ltp-v2-side-by-side).

Install it alongside `ltp`, which it borrows its file format and checker from:

```sh
npx skills add reasoncommons/reasoncommons -s ltp
npx skills add reasoncommons/reasoncommons -s ltp-v2
```

It runs only when you ask for it by name. In Claude Code type `/ltp-v2`; in Codex, `$ltp-v2`. Then give it a brief or say in a sentence what you are trying to achieve. The skill itself: [skills/ltp-v2/SKILL.md](https://github.com/reasoncommons/reasoncommons/blob/main/skills/ltp-v2/SKILL.md).

## The skills

| Skill | What it does | Use it when |
|-------|--------------|-------------|
| [`ltp`](https://github.com/reasoncommons/reasoncommons/blob/main/skills/ltp/SKILL.md) | The question-by-question version. Helps people work through a goal or problem in conversation and turn it into agreed next steps, keeping who said what, what is still unfinished, what was accepted and diagrams of it | You want to think through a goal, problem, conflict, proposed change, obstacle or action with one person or a group |
| [`ltp-v2`](https://github.com/reasoncommons/reasoncommons/blob/main/skills/ltp-v2/SKILL.md) (recommended) | The draft-first version: drafts the goal tree straight away from an SCQ or a short prompt, works through the trees in a fixed order, critiques drafts before showing them, shows trees as plain text and keeps a readable summary next to the state file. Runs only when called by name: `/ltp-v2` | You want a quick first draft to correct, rather than building it up one question at a time. Install with `-s ltp-v2` |

## Start a reasoning conversation

After installing, open your agent in the folder where you want the working state to live and paste a prompt like this:

```text
Use the ltp skill to help me think through why customer quotes are late. My name is Alice. Keep the working state in reason-commons.yaml.
```

You can begin with a goal, a problem, a conflict, a proposed change, an obstacle or a sequence of actions. You do not need to know the method underneath or prepare a document. The agent will capture useful statements, keep contributors' names attached to their ideas, and ask one focused question at a time.

To resume later, open the same folder and say:

```text
Use the ltp skill and resume from reason-commons.yaml. Show me the most useful unfinished reasoning to work on next.
```

For a group, name people as they contribute. If speaker labels come from a transcript or voice system, give those labels to the agent; the skill does not guess who spoke.

### What the backlog is for

The backlog is the reasoning that still needs attention: an observation that has not been connected or explained, a causal link that needs testing, an assumption to examine, or an objection to resolve. It is not a second task manager and it is not a list of every possible question. The agent keeps a small active subset, preserves the rest, and prefers working through existing reasoning before asking the group for more material.

Acceptance and backlog are separate. A person can accept a useful statement or connection while leaving a question about it in the backlog. Drawing an arrow does not by itself finish the reasoning.

### How accepted reasoning becomes diagrams

New statements and connections begin as proposals. They become accepted only when a person explicitly endorses the identified item or fragment; silence and moving on do not count. A substantive objection marks the item disputed until it is resolved.

After an accepted change, the helper validates the working YAML and saves one numbered snapshot of that turn's accepted state. It then updates two SVG diagrams for each affected tree:

- The full view shows all currently accepted statements and accepted connections.
- The latest-change view highlights what was added, changed or removed, with enough neighboring context to review the change.

Proposals, disputes and backlog-only edits stay in the working YAML but do not create a new accepted snapshot. The YAML is the source of truth; the diagrams are derived views. The skill normally runs the helper and links both diagrams when accepted reasoning changes. Python with PyYAML is required; the current helper draws its SVG directly without Graphviz or a JavaScript renderer; see [`ltp/references/views.md`](https://github.com/reasoncommons/reasoncommons/blob/main/skills/ltp/references/views.md) for details.

### See your commons in the browser

To read the whole thing at once, ask:

```text
Show me our commons in the browser.
```

The agent opens a workspace for your working file. Follow a path through the recorded reasoning, search or trace a statement, and select it to see its exact wording, who contributed it, who accepted it and what is still open. You can also open the detailed diagrams and any outcome reports. The view stays on your computer, next to the working file. Ask again after the reasoning changes to see the new version.

## Share your commons on the site

When a group wants others to read its commons, ask:

```text
Help us share our commons on the Reason Commons site.
```

The agent works through it with you:

1. You choose what goes public: which questions, whether to include proposed or disputed reasoning, and whether to include assumptions, challenges and open questions.
2. Everyone it would name agrees to be named, under the name they choose. Someone who agreed elsewhere, such as by email, can be vouched for by the person sharing it.
3. You see a preview on your own computer before anything is shared.
4. The person sharing it signs in to GitHub themselves. A GitHub account is needed, because the commons arrives as a pull request.
5. With your go-ahead, the agent opens the pull request. A maintainer reviews it, and once it is merged the commons appears on [the commons page](/demos/reason-commons-in-use/index.html), on a shelf of commons shared by the people working on them.

Shared commons are published under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/): anyone may reuse them with credit to the people named. Reason Commons reviews each one before it appears but doesn't check the reasoning. Anyone named can ask for a change or removal through an issue on [the repository](https://github.com/reasoncommons/reasoncommons/issues); copies already made elsewhere can't be recalled. To share a new version, ask again.

## Send this to a colleague

```text
Try the LTP skill from Reason Commons to think through a goal, problem, conflict or plan together. Install it with `npx skills add reasoncommons/reasoncommons -s ltp-v2` and `npx skills add reasoncommons/reasoncommons -s ltp`, then type in your agent: "/ltp-v2 Help me think through [topic]. My name is [name]." It drafts a first version for you to correct and ends on actions to take. More: https://reasoncommons.com/skills
```

## For contributors

The explainer-writing skill has moved to its own repository: [Scrollable Explainer](https://github.com/rufuspollock/scrollable-explainer). Its research, worked examples and installation instructions live there. It is installed separately and is not bundled with the Reason Commons skill.

## For maintainers

- Skills live at top level so they work outside one agent runtime. Link the skills you use into `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. This repository tracks the Codex link for `ltp`.
- `ltp-project` and `ltp-visualize` were retired on 2026-10-21 with the Reason Commons app whose import format they served. `tree-gen`, `annotation-mapping`, `contribution-proposals`, `goal-alignment` and `project-ltp` were retired earlier. All remain in Git history.

## Canonical packages and public guide

Installable packages and their helpers/tests remain under `skills/`. The public manual at `/skills/install` is exported from this file by `python3 scripts/export-website.py`; its package links point to canonical repository sources. Finished website content lives under `website/`.
