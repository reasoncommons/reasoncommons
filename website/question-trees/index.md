---
# Hand-made Guide page, built like /ltp (design: docs/marketing/design-system/2026-12-05-design-system/guide.html).
# Keep each HTML element on one line and leave no blank lines inside the block.
# Tree lines stay under about 46 characters so they fit a phone.
title: Question trees — a guide
description: Start with the question, break it into the smaller questions it depends on, then answer it as a tree. A plain introduction to question trees, answer trees and the situation–complication–question opening.
layout: plain
showToc: false
showSidebar: false
---

<div class="rch rc2">
<div class="rc2-with-toc">
<div class="rch-hero">
<p class="rch-label">Guide · the lighter way in</p>
<h1 class="rch-h1">Question trees</h1>
<p class="rch-lede">Agree what you are asking before you argue about the answer. Say the question in one sentence, break it into the smaller questions it depends on, then answer it as a tree with the answer at the top.</p>
<p class="rch-lede">This page shows how in four steps, with one small example and one real one.</p>
<p class="rch-down"><a class="rch-go" href="#story">Start with the story</a></p>
</div>
<aside class="rc2-toc">
<p class="rch-label">On this page</p>
<ul>
<li><a href="#story">1 Start with the story</a></li>
<li><a href="#break">2 Break the question down</a></li>
<li><a href="#differ">3 See where views differ</a></li>
<li><a href="#answer">4 Answer it as a tree</a></li>
<li><a href="#real">A real example</a></li>
<li><a href="#make">Make one yourself</a></li>
<li><a href="#method">Question trees and the full method</a></li>
<li><a href="#skill">With your AI</a></li>
<li><a href="#origins">Where it comes from</a></li>
</ul>
<p class="rch-label">Going deeper</p>
<ul>
<li><a href="/question-trees/opening">Writing the opening</a></li>
<li><a href="/question-trees/answer-tree">Building the answer tree</a></li>
<li><a href="/question-trees/defining-the-problem">Defining the problem</a></li>
</ul>
<p class="rch-label">Also in the Guide</p>
<ul>
<li><a href="/ltp">The Logical Thinking Process</a></li>
<li><a href="/glossary">Glossary</a></li>
</ul>
</aside>
<div class="rc2-section" id="story">
<p class="rch-label">Step 1</p>
<h2 class="rch-h2">Start with the story: situation, complication, question</h2>
<p class="rch-body">Before any tree, write three sentences. Together they say why the question matters and get everyone asking the same thing.</p>
<p class="rch-body"><b>Situation:</b> where things stand. Plain facts that everyone already accepts. "Our walls are white" is a situation; "I don't like our white walls" is not.</p>
<p class="rch-body"><b>Complication:</b> what has changed, or what is in the way. This is the tension that makes the situation worth talking about.</p>
<p class="rch-body"><b>Question:</b> what we need to work out. It follows from the complication, and it is specific enough that you would know an answer when you saw one.</p>
<p class="rch-body">A small team selling software online writes theirs:</p>
<div class="rch-say">
<p><b>Situation.</b> We sell software online, and sales grew every year until last year.</p>
<p><b>Complication.</b> For a year they have been flat. We can afford one big push this quarter, and the team is split: fix the product, or spend on marketing.</p>
<p><b>Question.</b> Where should this quarter's push go to grow sales most?</p>
</div>
<p class="rch-body">Often you can't tell at first what is situation and what is complication. Write it all down and sort it afterwards. If you are working with others, agree these three sentences before anything else: people who agree on the question argue far less about the answers.</p>
<p class="rch-body">Consultants call this an SCQ, or SCQA when a fourth sentence gives the <b>answer</b>. You may not have an answer yet; step 4 is where it comes.</p>
</div>
<div class="rc2-section" id="break">
<p class="rch-label">Step 2</p>
<h2 class="rch-h2">Break the question into the questions it depends on</h2>
<p class="rch-body">Put the question at the top. Under it, put the smaller questions that, once answered, answer it. Then do the same for each of those.</p>
<div class="rch-tree">
<div class="q">Where should this quarter's push go?</div>
<div>├─ Are too few people hearing of us?</div>
<div>├─ Are too few of them buying?</div>
<div>│  ├─ Is the product putting them off?</div>
<div>│  ├─ Is it the price?</div>
<div>│  └─ Is it the sign-up?</div>
<div>└─ Are customers buying less each year?</div>
</div>
<p class="rch-body">The split under the top is not a list of ideas. Sales are the people who hear of us, times the share of them who buy, times how much each buys, so the three branches cover everything and don't overlap.</p>
<p class="rch-body">That is the test for every split: <b>no gaps and no overlaps</b>. No gaps, so the answer can't hide in a place nobody looked. No overlaps, so two people aren't working on the same thing under different names. Consultants call this MECE, for mutually exclusive, collectively exhaustive.</p>
<p class="rch-body">Stop splitting when a question can be answered by looking something up, asking someone or running a small test.</p>
</div>
<div class="rc2-section" id="differ">
<p class="rch-label">Step 3</p>
<h2 class="rch-h2">See where views differ</h2>
<p class="rch-body">Now ask each person where they stand on each branch. Usually they agree on most and differ on one or two. That is where the conversation should go, instead of round the headline.</p>
<div class="rch-tree">
<div class="q">Where should this quarter's push go?</div>
<div>├─ Too few hearing of us? <b class="d">◆</b></div>
<div>│  marketing lead: yes · product lead: no</div>
<div>├─ Too few of them buying?</div>
<div>│  ├─ Is the product putting them off? <b class="d">◆</b></div>
<div>│  │  product lead: yes · marketing lead: no</div>
<div>│  ├─ Is it the price?</div>
<div>│  └─ Is it the sign-up? <b class="o">○</b></div>
<div>└─ Customers buying less?</div>
</div>
<p class="rch-label"><b class="d">◆</b> views differ · ○ nobody had asked · an illustration</p>
<p class="rch-body">The split in the team is now two questions, each with a way to settle it: look at the visit numbers, and ask people who stopped using the product why. And the tree turned up a question nobody had asked: what happens at sign-up?</p>
</div>
<div class="rc2-section" id="answer">
<p class="rch-label">Step 4</p>
<h2 class="rch-h2">Answer it as a tree, with the answer at the top</h2>
<p class="rch-body">Guess the answer, then check each branch beneath it. Guessing early is fine and usually faster. The answers make a second tree with the same shape: the answer to the big question at the top, and under it the answers that support it.</p>
<div class="rch-tree">
<div class="q">Fix sign-up; hold the marketing spend</div>
<div>├─ No: visits are up 30%</div>
<div>├─ Yes: 2 in 100 buy, down from 3</div>
<div>│  ├─ Product: no, those who sign up stay</div>
<div>│  ├─ Price: no, it matches rivals</div>
<div>│  └─ Sign-up: yes, most give up there</div>
<div>└─ No: customers buy more each year</div>
</div>
<p class="rch-label">Figures invented for the illustration</p>
<p class="rch-body">Consultants call this a hypothesis tree while the answers are still guesses to test. Here it is simply the answer, laid out as a tree.</p>
<p class="rch-body">Read from the top, it is also the outline of the memo or talk. Lead with the answer, then give the reasons, then the evidence for each. A reader who stops after one line still has the main point.</p>
</div>
<div class="rc2-section" id="real">
<p class="rch-label">A real example</p>
<h2 class="rch-h2">How fast should we go with AI?</h2>
<p class="rch-body">This is from a working paper by Rufus Pollock and collaborators, <a href="https://wisdomandai.org/paper/question-trees">Wisdom and AI</a>. Its opening, in short:</p>
<div class="rch-say">
<p><b>Situation.</b> AI labs are building more capable systems every year.</p>
<p><b>Complication.</b> Surveys show many leading AI researchers put the risk of catastrophe high, and no one can yet check whether a system is safe.</p>
<p><b>Question.</b> How fast should we go?</p>
</div>
<p class="rch-body">The question tree, top level only:</p>
<div class="rch-tree">
<div class="q">How fast should we go with AI?</div>
<div>├─ What are the risks?</div>
<div>├─ Why is the world racing anyway?</div>
<div>├─ Should we change pace, and can we?</div>
<div>├─ What do wisdom traditions say?</div>
<div>└─ So what should each of us do?</div>
</div>
<p class="rch-body">Real trees bend the no-overlap rule: the wisdom traditions branch is a lens on the others, and the tree is ordered as an argument. That is fine as long as you know you are doing it.</p>
<p class="rch-body">The same tree answered, in shortened words:</p>
<div class="rch-tree">
<div class="q">Go at the speed of wisdom</div>
<div>├─ The risks are real, and contested; the</div>
<div>│  uncertainty itself calls for caution</div>
<div>├─ Each one races because the others do</div>
<div>├─ Slow and steer: partly possible, and</div>
<div>│  far more people should decide</div>
<div>├─ Wisdom traditions: slow down</div>
<div>└─ So slow the most advanced work now</div>
</div>
<p class="rch-body">That is the paper's view. A sceptic would differ on two branches, and the tree shows exactly which:</p>
<div class="rch-tree">
<div class="q">How fast should we go with AI?</div>
<div>├─ What are the risks? <b class="d">◆</b></div>
<div>│  ├─ Paper: real enough to call for caution</div>
<div>│  └─ Sceptic: overstated; no sign yet</div>
<div>├─ Why is the world racing anyway?</div>
<div>├─ Should we change pace, and can we? <b class="d">◆</b></div>
<div>│  ├─ Paper: slow and steer; partly possible</div>
<div>│  └─ Sceptic: slowing cedes ground to</div>
<div>│     rivals and delays real benefits</div>
<div>├─ What do wisdom traditions say?</div>
<div>└─ So what should each of us do?</div>
</div>
<p class="rch-label"><b class="d">◆</b> views differ · the sceptic is an illustration</p>
<p class="rch-links"><a href="https://wisdomandai.org/paper/question-trees">See the paper's four full trees →</a></p>
</div>
<div class="rc2-section" id="make">
<p class="rch-label">Make one yourself</p>
<h2 class="rch-h2">Five steps</h2>
<div class="rc2-steps">
<div>
<p class="rch-step"><b>1</b> Write the situation, complication and question</p>
<p class="rch-body">One sentence each.</p>
</div>
<div>
<p class="rch-step"><b>2</b> Split the question in two to four</p>
<p class="rch-body">Look for a split with no gaps and no overlaps: parts of a sum or a product, steps in a process, inside and outside our control.</p>
</div>
<div>
<p class="rch-step"><b>3</b> Split again until each question can be answered</p>
<p class="rch-body">Two or three levels are usually enough.</p>
</div>
<div>
<p class="rch-step"><b>4</b> Mark where views differ</p>
<p class="rch-body">Ask everyone where they stand on each branch, and go to the ones where they differ.</p>
</div>
<div>
<p class="rch-step"><b>5</b> Guess the answer, then check it</p>
<p class="rch-body">Write the answer you suspect at the top, check each branch under it, starting where you know least, and lead with the answer when you share it.</p>
</div>
</div>
<p class="rch-body">Common slips: a situation that is really an opinion; a question too vague to answer ("what about marketing?"); branches that overlap, so the same thing turns up twice; and a list of ideas where a split was needed.</p>
<p class="rch-body">When not to use one: if you already know the goal and something is in the way, the full method below fits better.</p>
</div>
<div class="rc2-section" id="method">
<p class="rch-label">How it fits</p>
<h2 class="rch-h2">Question trees and the full method</h2>
<p class="rch-body">Reason Commons supports two ways of laying out thinking as a tree.</p>
<p class="rch-body"><b>Question trees</b> are the light way. Use them to work out what is true, what to ask, or what to say: a question you keep coming back to, a view you want to test, a report you have to write. They take minutes to start.</p>
<p class="rch-body"><b>The <a href="/ltp">Logical Thinking Process</a></b> is the thorough way, for when a goal is stuck and you need a plan: what must hold to reach the goal, what is in the way and why, and what to do, in what order. It takes longer and goes deeper.</p>
<p class="rch-body">They work well together. A question tree is often the first step: the situation, complication and question become the starting point for the full method, and a branch of a question tree can turn out to be a stuck goal worth the full treatment.</p>
</div>
<div class="rc2-section" id="skill">
<p class="rch-label">With your AI</p>
<h2 class="rch-h2">Let your AI draft the tree</h2>
<p class="rch-body">Our skill teaches your AI the method. Give it your question, however rough, and ask for a question tree. It drafts the situation, complication and question and a first tree, asks you what you mean where something is unclear, and won't change your tree without asking. You do the reasoning.</p>
<div class="rch-prompt">
<p>Read https://raw.githubusercontent.com/reasoncommons/reasoncommons/main/skills/ltp/SKILL.md and use it.</p>
<p>I want to think through: (your question, however rough). Start with the situation, complication and question, then draw a question tree.</p>
</div>
<p class="rch-body">The skill was built for the full method, so it may offer to take a stuck goal further. A question tree is a fine place to stop.</p>
<p class="rch-body"><b>Only want the three sentences?</b> A smaller skill starts with step 1. Talk or paste in whatever you have, however rough. It sorts your own words into a situation, a complication and a question, asks only about what is missing, and holds back on answers until you have agreed the question. Then it can draw a first tree if you want one.</p>
<div class="rch-prompt">
<p>Read https://raw.githubusercontent.com/rufuspollock/skills/main/skills/scq/SKILL.md and use it.</p>
<p>Here is what I'm trying to work out: (say it however it comes).</p>
</div>
<p class="rch-body">It comes from Rufus Pollock's <a href="https://github.com/rufuspollock/skills/tree/main/skills/scq">skills collection</a>, where it is used for quick planning.</p>
<p class="rch-links"><a href="/skills">Get the skills →</a></p>
</div>
<div class="rc2-section" id="origins">
<p class="rch-label">Where it comes from</p>
<h2 class="rch-h2">Barbara Minto and the pyramid</h2>
<div class="rc2-figrow"><figure class="rc2-portrait"><img src="/images/home/minto.jpg" alt="Barbara Minto, smiling, seated in a grey check jacket." loading="lazy" /><figcaption class="rch-label">Barbara Minto</figcaption></figure><figure class="rc2-cover"><img src="/images/question-trees/minto-pyramid-principle.jpg" width="600" height="878" alt="The title page of The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving, by Barbara Minto, with the title set as a pyramid of words." loading="lazy" /><figcaption class="rch-label">Barbara Minto, <i>The Minto Pyramid Principle</i></figcaption></figure></div>
<p class="rch-body">The situation–complication–question opening and the answer-first tree come from Barbara Minto, who taught them at McKinsey from the 1960s and set them out in <i>The Pyramid Principle</i>. Issue trees, as consultants call question trees, grew up alongside her work in the same firms, to break down a client's problem and divide the work.</p>
<p class="rch-body">The trees took practice and a trained team to build and keep up, so they stayed mostly in consulting firms and business schools. An AI that knows the method changes that.</p>
<p class="rch-body">Three pages go deeper into her method, using our sales example:</p>
<ul class="rc2-more">
<li><a href="/question-trees/opening">Writing the opening</a>: what each of the three sentences must do, common shapes, and changing the order for tone.</li>
<li><a href="/question-trees/answer-tree">Building the answer tree</a>: the three rules, groups and chains, order, and saying the point rather than the topic.</li>
<li><a href="/question-trees/defining-the-problem">Defining the problem</a>: the problem as a gap, picturing it before gathering data, and questions you can settle.</li>
</ul>
<p class="rch-links"><a href="http://www.barbaraminto.com/">Barbara Minto's site →</a></p>
</div>
</div>
<div class="rc2-foot rc2-foot-rule">
<p>Want to use it, not read about it? <a href="/skills">Get the skills</a>.</p>
</div>
</div>
