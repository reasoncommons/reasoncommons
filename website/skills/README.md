---
# Hand-made product page (design: docs/marketing/design-system/2026-12-05-design-system/skills.html).
# The full manual is generated from skills/README.md and published at /skills/install; keep the commands here the same as there.
# Keep each HTML element on one line and leave no blank lines inside the block.
title: Skills
description: Think a question through as a tree, with the AI you already use. A skill for Claude Code, Codex and similar agents.
layout: plain
showToc: false
showSidebar: false
---

<div class="rch rc2">
<div class="rc2-col">
<p class="rch-label">Skills · for Claude Code, Codex and similar agents</p>
<h1 class="rch-h1">Think a question through as a tree, with the AI you already use.</h1>
<p class="rch-lede">A skill that helps people and groups work out what they are trying to achieve and what to do about it, in conversation with an AI agent, and keeps that reasoning so it builds up.</p>
<p class="rch-lede rch-lede-2">You do not need to know the method underneath or prepare a document.</p>
<p class="rch-down"><a class="rch-go" href="#try">Try it now</a> <a href="#install">Install</a></p>
<div class="rc2-section" id="get">
<h2 class="rch-h2">Say it, however rough. Get a tree back.</h2>
<div class="rch-say"><p>“Sales are flat. Marketing says nobody’s heard of us; product says people try it and leave.”</p></div>
<div class="rch-tree">
<div class="q">How do we get more sales next quarter?</div>
<div>├─ More marketing: do enough people hear of us? <span class="d">◆ we differ</span></div>
<div>├─ Fix the product: do the people who try it stay? <span class="d">◆ we differ</span></div>
<div>├─ Sell more to customers we have?</div>
<div>└─ What can we afford to do first? <span class="o">○ open</span></div>
</div>
<p class="rch-body">Your AI lays out what the question depends on, and asks you one thing at a time. You see where people agree, where they differ and what is still open.</p>
</div>
<div class="rc2-section" id="try">
<h2 class="rch-h2">Try it now, with nothing to install</h2>
<p class="rch-body">Paste this into Claude, Codex or another AI agent, with your own question. It tells your AI to read our skill, then asks your question.</p>
<div class="rch-prompt">
<p>Read https://raw.githubusercontent.com/reasoncommons/reasoncommons/main/skills/ltp/SKILL.md and use it.</p>
<p>I want to think through: (your question, however rough).</p>
</div>
<p class="rch-body">You can begin with a goal, a problem, a conflict, a proposed change, an obstacle or a sequence of actions.</p>
</div>
<div class="rc2-section" id="install">
<h2 class="rch-h2">Install it</h2>
<p class="rch-body">Installing is the best option: your agent then has the whole skill to hand, and keeps your tree in a file you can come back to.</p>
<div class="rc2-steps">
<div>
<p class="rch-step"><b>1</b> Add the skill to your agent</p>
<p class="rch-body">Run one command in a terminal. It asks which agents to install the skill into.</p>
<div class="rch-prompt"><p>npx skills add reasoncommons/reasoncommons -s ltp</p></div>
</div>
<div>
<p class="rch-step"><b>2</b> Start a conversation</p>
<p class="rch-body">Open your agent in a folder of your choice and say something like this. The agent notes what is said and keeps each person's name with their ideas.</p>
<div class="rch-prompt"><p>Use the ltp skill to help me think through why customer quotes are late. My name is Alice. Keep the working state in reason-commons.yaml.</p></div>
</div>
<div>
<p class="rch-step"><b>3</b> Come back to it</p>
<p class="rch-body">Open the same folder later and pick up where you stopped. For a group, name people as they contribute; the skill does not guess who spoke.</p>
<div class="rch-prompt"><p>Use the ltp skill and resume from reason-commons.yaml. Show me the most useful unfinished reasoning to work on next.</p></div>
</div>
</div>
<p class="rch-links"><a href="/skills/install">The full manual: every command and option →</a></p>
</div>
<div class="rc2-section" id="skills">
<h2 class="rch-h2">One asks first. One drafts first.</h2>
<p class="rch-body">Both help you work out what you are trying to achieve, what is in the way and what to do about it. Pick by how you like to work.</p>
<div class="rc2-skills">
<div class="rc2-skill">
<h3 class="rch-h3"><code>ltp</code>Asks, then records your answer</h3>
<p class="rch-body">Helps people work through a goal or problem in conversation and turn it into agreed next steps, keeping who said what, what is still unfinished, what was accepted and diagrams of it.</p>
<p class="rch-body">Use it when you want to think something through with one person or a group. It is the one the steps above install.</p>
</div>
<div class="rc2-skill">
<h3 class="rch-h3"><code>ltp-v2</code>Drafts, then lets you correct</h3>
<p class="rch-body">Faster, and still experimental. It drafts your goal straight away from a brief, notes or one sentence, works through the problem in a fixed order, checks its drafts before showing them, and ends on actions to take.</p>
<p class="rch-body">Use it when you want a quick first draft to correct. Install it alongside <code>ltp</code> by running the same command with <code>-s ltp-v2</code>, then call it by name: <code>/ltp-v2</code> in Claude Code, <code>&#36;ltp-v2</code> in Codex.</p>
</div>
</div>
<p class="rch-links"><a href="/blog/ltp-v2-side-by-side">See the two run on the same problem, side by side →</a></p>
</div>
<div class="rc2-section" id="more">
<h2 class="rch-h2">Once you are going</h2>
<ul class="rc2-more">
<li><a href="/skills/install">The full manual: install and use the skills</a></li>
<li><a href="/skills/install#see-your-commons-in-the-browser">See the whole tree in your browser</a></li>
<li><a href="/skills/install#share-your-commons-on-the-site">Share it on the Reason Commons site</a></li>
<li><a href="/skills/install#send-this-to-a-colleague">A short message to send a colleague</a></li>
<li><a href="https://github.com/reasoncommons/reasoncommons/tree/main/skills">Read the skill files on GitHub</a></li>
</ul>
</div>
<div class="rc2-foot">
<p>Underneath is the Logical Thinking Process, from Eli Goldratt's Theory of Constraints. <a href="/ltp">Read the Guide</a>.</p>
<p>Made by Rufus Pollock and David Joseph. <a href="/about">About</a>.</p>
<p class="rch-footnav"><a href="/motivation">The long version</a> <a href="/glossary">Glossary</a> <a href="/changelog">Changelog</a> <a href="/demos">Demos</a> <a href="/explainers">Earlier explainers</a> <a href="/tree-render">Tree render</a></p>
</div>
</div>
</div>
