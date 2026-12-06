---
title: "Argument mapping, deliberation and sensemaking tools: a survey of what exists"
description: "What exists in December 2026 for groups that want to reason together, what each kind of tool gets right, where they fall short, and a short reference entry for each of some forty tools."
created: 2026-12-06
date: 2026-12-06
authors: [ "Rufus Pollock" ]
image: /blog/images/reasoning-tools-survey-museum-wormianum.jpg
---

# Argument mapping, deliberation and sensemaking tools: a survey of what exists

![Engraving of a room lined floor to ceiling with labelled shelves of shells, minerals, tools and stuffed animals](/blog/images/reasoning-tools-survey-museum-wormianum.jpg)

*Ole Worm's cabinet of curiosities, from the frontispiece of Museum Wormianum, Leiden, 1655.*

Suppose a group has something hard to think through together. A team is choosing a strategy. A council wants to know what residents make of a 25-year plan. A research community keeps having the same argument and would like to stop. What software could help?

There are dozens of answers, under several names: argument mapping (drawing out the reasons for and against a claim), deliberation (a group weighing a question before deciding) and sensemaking (working out what a mass of contributions adds up to). Some of the tools are twenty years old, some launched this year, and a fair number no longer exist. This post lays them out: what kinds of tool there are, what each kind gets right, where they fall short for real groups, and what has been tried and dropped. Underneath the essay is a reference section with a short entry for each tool: what it is, who makes it, whether it is still alive, the licence, what it is good for and where it stops.

Two things to know before you read on.

**We are not neutral.** We work on a tool in this area ourselves (Reason Commons), so we have a stake in how the field is described. This is not a comparison with our own work, which gets one short section at the end. We have tried to write the survey we wanted to find when we started, and to be as hard on ideas we like as on ideas we don't. Where the lessons we draw happen to suit what we are building, read them with that in mind.

**Everything here is dated.** We checked each tool's status on 6 December 2026: whether the site loads, when the code was last changed, what the licence file says, what the pricing page says. Where we could not confirm something we say so. Tools in this field die quietly, so treat any status as true on that date and check again before you rely on it. If we have something wrong, please [open an issue](https://github.com/reasoncommons/reasoncommons/issues) and we will fix it.

**The short version.** There are four kinds of tool, doing four different jobs. Argument maps show the shape of a disagreement but ask a lot of the people contributing, and most public mapping sites have faded. Opinion-mapping tools such as Polis are the best-evidenced way to find where a large group agrees. Decision platforms such as Loomio and Decidim are plain and widely used. AI tools have made it cheap to read thousands of contributions, with open questions about whose views get dropped. What has lasted is attached to an institution with a recurring need and somebody paid to run the process. Evidence that any of this improves the decisions groups make is thin.

## Four jobs, four kinds of tool

These tools get grouped together because they all promise "better group thinking". They do quite different jobs, and most of the disappointment people report comes from using one kind of tool for another kind's job.

**Laying out an argument.** Argument maps and debate trees show the reasons for and against a claim and how they connect. [Kialo](#kialo), [Argdown](#argdown), [Rationale](#rationale-and-bcisive), [Debategraph](#debategraph), [Debate Map](#debate-map), the [Society Library](#the-society-library) and [Flying Logic](#flying-logic) are in this family. The question they answer is: what is the structure of this disagreement?

**Finding out what a large group thinks.** Opinion-mapping tools collect short statements and votes from hundreds or thousands of people and show where they agree and where they split. [Polis](#polis), [Remesh](#remesh), [All Our Ideas](#all-our-ideas), [Consider.it](#considerit) and, in a different setting, [Community Notes](#community-notes) are here. The question: where is the common ground, and where are the real divides?

**Running a decision or a participation process.** [Loomio](#loomio), [Decidim](#decidim), [Consul Democracy](#consul-democracy), [Your Priorities](#your-priorities) and [Go Vocal](#go-vocal) carry a proposal from first idea through discussion to a vote or a budget. The question: how do we get to a decision that people accept as fairly made?

**Reading a discussion and reporting back.** The newest family uses language models to read what people said (survey answers, interviews, transcripts, forum threads) and write a summary, a set of themes or a statement the group can sign. [Talk to the City](#talk-to-the-city), [Jigsaw's Sensemaker](#jigsaw-sensemaker), the [Habermas Machine](#habermas-machine), [Harmonica](#harmonica), [Deliberation.io](#deliberationio) and [Dembrane ECHO](#dembrane-echo) are the dedicated tools; the summaries now built into forum software, chat and meeting note-takers are the everyday version. The question: what was said, in a form someone can read in ten minutes?

Two neighbours are worth a mention and nothing more here. Forecasting platforms such as Metaculus turn disagreements into predictions that can be scored, which is a powerful discipline for the questions it fits. And some forums have added small structural features, such as LessWrong's separate votes for "this is a good comment" and "I agree with it", which cost participants almost nothing. Stack Overflow's separation of questions, answers and comments is the same idea at far larger scale.

## What each kind gets right

It is easy to be dismissive about this field, so it is worth saying plainly what works.

### Argument maps make the shape of a disagreement visible

A good map does something a thread cannot: it puts each point in one place, shows what it is a reply to, and makes gaps obvious. A point made forty times in a thread appears once on a map. Kialo has shown that this can be made pleasant enough for school classrooms, at real scale: its public site held about 18,000 debates and 720,000 claims by mid-2023, and its education version reports over a million users ([Wikipedia](https://en.wikipedia.org/wiki/Kialo), [Kialo Edu](https://www.kialo-edu.com/about)). Argdown has shown that an argument map can be a plain text file you keep in version control and render when you want a picture, which turns out to matter a great deal for longevity.

There is also some evidence that mapping arguments improves individual reasoning. University courses built around intensive argument-mapping practice report gains of roughly 0.7 to 0.8 standard deviations on critical-thinking tests, against about 0.3 for typical courses (Tim van Gelder's results, summarised and partly replicated by [Twardy](https://web-archive.southampton.ac.uk/cogprints.org/3008/)). The caveats are that much of this evidence comes from the method's developers, and that one controlled trial with 81 students found mapping beat no training but was no better than ordinary hierarchical outlining ([Dwyer, Hogan and Stewart 2011](https://research.universityofgalway.ie/en/publications/the-promotion-of-critical-thinking-skills-through-argument-mappin-6/)). The gain may come from the practice of pulling an argument apart more than from the diagram.

### Opinion mapping finds agreement that shouting hides

Polis's central idea is simple and has aged well. People submit short statements and vote agree, disagree or pass on other people's. There are no replies, on purpose, so there is nothing to win. The software groups voters by how they vote and then highlights the statements that every group supports. On divisive topics this regularly surfaces a list of things nearly everyone agrees on, which a comment thread on the same topic would bury.

It works at a scale no meeting can, and it has been used for more than local planning: in 2023 about 1,000 Americans used it to draft principles for how an AI model should behave ([Collective Constitutional AI](https://arxiv.org/abs/2406.07814)). In Bowling Green, Kentucky, in early 2025, close to 8,000 residents took part in a month-long Polis conversation about the county's long-term plan, casting around a million votes ([Google Cloud case study](https://cloud.google.com/customers/warren-county-ky), [Apolitical](https://apolitical.co/en/navigator/case-studies/using-ai-to-make-sense-of-nearly-8000-residents-ideas-for-a-25-year-community-plan)). Community Notes applies a related idea inside X: a note is shown only when raters who usually disagree with each other both find it helpful. Once a note is shown, reposts of the post fall by nearly half, though because notes often arrive late the reduction over a post's whole life is about 12% ([Slaughter et al., PNAS 2025](https://arxiv.org/abs/2502.13322)).

### Decision platforms make the process legible

Loomio, Decidim and Consul Democracy are the least glamorous tools here and the most durably used. They don't try to improve anyone's reasoning. They make it clear what is being decided, by when, by whom and with what result, and they keep a record. Loomio began in 2011 and has been a worker co-operative since 2013. Decidim, which started at Barcelona City Council, says more than 500 organisations use it; Consul Democracy, which started in Madrid, says more than 250 cities and organisations do. A clear process with a visible outcome is worth more to most groups than a clever structure for the discussion.

### AI synthesis makes it affordable to listen

Reading 3,000 free-text answers used to take an analyst weeks, so most consultations either didn't ask open questions or didn't really read the answers. Language models have changed that. Talk to the City and Sensemaker turn thousands of responses into themes with supporting quotes in hours. The Bowling Green conversation produced about 4,000 distinct ideas, which Sensemaker sorted into 12 topics and around 70 subtopics for the plan's authors. The UK government's Consult does the same job for official consultations, and has published comparisons of its theme-coding against human reviewers.

DeepMind's Habermas Machine went a step further and drafted statements for small groups to endorse. In a study with 5,734 UK participants, people preferred the AI's group statements to those written by human mediators 56% of the time, and groups ended up less divided than they started ([Tessler et al., Science 2024](https://www.science.org/doi/10.1126/science.adq2852)). The authors note that the human mediators were not professionals, and that groups converged about as much in the rounds where the human's statement won, so the benefit may come from the mediation process as much as from the AI.

## Where they fall short for real groups

The same handful of problems turn up again and again, across tools built decades apart, often by people who knew the earlier attempts well.

### The work of structuring falls on the person contributing

To add a point to a map you must decide what kind of thing it is, find where it goes, and check it isn't there already. That is real work, and it lands at the moment someone just wanted to say something. Researchers studying design-rationale tools in the 1990s and 2000s called this the capture problem: how to get good structured input without disrupting the work or hiring someone to do the documenting ([Buckingham Shum et al.](https://research-archive.stem.open.ac.uk/stemra-data/uploads/files/KMI-05-18.pdf)). A LessWrong thread asking why argument mapping never caught on drew answers in the same vein; one commenter said using these systems is "like learning a new language" ([LessWrong, 2022](https://www.lesswrong.com/posts/bHXpbf6jXc4bgyrrp/why-is-argument-mapping-not-more-common-in-ea-rationality)).

One study of an argument-map platform found it lowered participants' sense of mutual understanding and of how well they were collaborating, compared with a forum (Iandoli et al. 2016, summarised in [Shortall et al. 2021](https://arxiv.org/abs/2107.12711)). In fairness, a later real-world comparison by some of the same researchers found the map less intuitive but with similar retention, more interaction and a more respectful tone ([Klein et al. 2023](https://eprints.soton.ac.uk/502909)). The cost is real; it is not always fatal.

### The conversation moves somewhere else

When the structured space is hard to talk in, people talk elsewhere. A study of MIT's Deliberatorium, one of the best-studied map-based deliberation systems, found that normal conversation moved off the platform (Gürkan et al. 2010, in [Shortall et al. 2021](https://arxiv.org/abs/2107.12711)). The Open University's LiteMap found that people building maps needed a separate channel to negotiate what things meant ([De Liddo and Strube 2021](https://oro.open.ac.uk/78284)). Once the conversation and the map are in different places, the map is out of date, and somebody has to carry things across by hand.

### Somebody has to keep the structure tidy, and it's a lot of work

In the Deliberatorium, moderators checked each post, moved misplaced ones and filed new ones. Mark Klein, who built it, estimated it needed about one moderator for every 20 active users (Klein 2012, in [Shortall et al. 2021](https://arxiv.org/abs/2107.12711)). Wikiversity's Wikidebate project was formally discontinued "due to a lack of moderation and policy implementation". Kialo depends on debate owners and editors accepting or rejecting each suggested claim. Maintaining a shared structure is skilled work and most projects have relied on volunteers to do it.

The obvious exceptions are Wikipedia and Stack Overflow, where volunteers do maintain a large shared structure. Both grew very large communities around a unit of work that is easy to grasp (an article, an answer), and both took years to build the rules and the corps of editors that keep them in order. No argument-mapping site has come close to either.

### A tree of pros and cons often isn't the shape of the disagreement

This is the deepest criticism, and Scott Alexander put it most bluntly in April 2026, in [Your Attempt To Solve Debate Will Not Work](https://www.astralcodexten.com/p/your-attempt-to-solve-debate-will). Real disputes, he argues, rarely turn on a false fact or a logical slip that a map would expose. They turn on how to weigh evidence, on costs against benefits, on values. "Lockdowns hurt the economy" is true and settles nothing. Adding nodes adds complication without getting closer to what the two sides actually differ on.

One small study points the same way. The Forecasting Research Institute put 22 people, half AI-risk sceptics and half worried about AI risk, through eight weeks of structured reading, forecasting and discussion. The two groups' estimates barely moved: the concerned group's median went from 25% to 20%, the sceptics' from 0.10% to 0.12% ([FRI, 2024](https://forum.effectivealtruism.org/posts/orhjaZ3AJMHzDzckZ/results-from-an-adversarial-collaboration-on-ai-risk-fri)). What the exercise did produce was a sharper account of what each side would need to see to change its mind.

Jamie Joyce of the Society Library wrote [a reply](https://justjamiejoyce.substack.com/p/your-attempt-to-refute-argument-maps) arguing that maps are a different tool from the one critics assume: a reference library of what has been argued, not a machine for settling fights. We think both are right. A map that promises to end a disagreement will disappoint. A map that shows exactly where two sides part, and what each is assuming, can still be worth having.

### An empty map attracts nobody

A debate platform is only useful once it has good content, and it only gets good content once it is useful. Alexander compares this to dating apps. Arbital, the most ambitious attempt at a structured explanation and debate platform, spent about $300,000 of early investment and closed; its founder's [post-mortem](https://www.lesswrong.com/posts/kAgJJa3HLSZxsuSrf/arbital-postmortem) lists too few writers and readers, too many features, and a vision that was hard to explain because its value came from everything working together. There is also a plain incentive problem: careful structure gives a contributor no immediate reward, and it takes away the room for rhetoric that many people come to arguments for.

### The report stops, and the discussion carries on

Almost every AI synthesis tool works on a batch. It takes in a set of responses, produces a report or a statement, and is done. That suits a consultation with a closing date. It does not suit a team, a community or a field whose discussion never closes. Next month's conversation starts from a blank page again, or from a PDF nobody reopens. Polis conversations can stay open, but the analysis is a snapshot. Community Notes is the one system at scale that runs continuously, and it works on single notes attached to single posts, not on a picture of a whole question.

### Summaries leave people out, and it is hard to tell when

A summary has to drop things. The question is what. A large benchmark of 18 language models summarising public opinion found they consistently under-represented minority positions, and that models used to judge summary quality agreed poorly with human judges ([Zhu et al. 2025](https://arxiv.org/abs/2510.05154)). An audit of the official summaries of Canada's 2025 AI strategy consultation found they covered submissions better than chance, but that the least-covered submissions clustered around criticism and distrust ([Mahajan 2026](https://arxiv.org/abs/2604.20711)).

Some tools take this seriously. Talk to the City links each theme back to the quotes behind it, and in one small pilot had interviewees check about 500 extracted claims, with under 3% judged wrong (the institute's own account of one case; we have not seen it written up). But most reports arrive without any such check, and a reader has no way to tell what was dropped.

There is a quieter cost too. In a representative German survey, people were less willing to take part in a deliberation when told AI would facilitate it, and expected it to be worse ([Jungherr and Rauchfleisch 2025](https://arxiv.org/abs/2503.07690)). The people most wary of AI may be the first to drop out of AI-run processes.

### Agreement is the wrong thing to optimise

A tool that drafts statements a group will sign can be tuned to produce statements that are easy to sign. Critics of the Habermas Machine argue that it reduces deliberation to finding words that offend nobody, and that participants never actually talk to each other ([CACM](https://cacm.acm.org/blogcacm/computation-and-deliberation-the-ghost-in-the-habermas-machine)). The authors themselves say an endorsed statement may reflect "settled disagreement" more than a change of mind, and that the system has no way to check facts: badly informed input gives badly informed output.

Community Notes shows the other side of requiring agreement. Because a note needs support from people who usually disagree, fewer than one in ten proposed notes was being shown in early 2025 ([Poynter](https://www.poynter.org/?p=1155813)), and those that are shown often arrive after the post has done most of its travelling. That is a deliberate choice: the system prefers showing few notes to showing a wrong one.

### The tool is rarely the hard part

vTaiwan is the most cited success of Polis-style consultation, and its history is instructive. It worked while a minister was committed to acting on the results. It is now run by volunteers without direct government support ([People Powered](https://www.peoplepowered.org/news-content/digital-participation-case-study-taiwan)), while the government's own petition site carries on. A study of Decidim makes the same point from another angle: the platform can do a great deal, but in practice institutions use a few simple features and rarely hand participatory processes real power to decide ([book chapter](https://link.springer.com/chapter/10.1007/978-3-031-50784-7_5)). Software can make listening cheap. It cannot make anyone act on what they hear.

### The evidence is thin where it matters most

We have reasonable evidence that mapping arguments helps individual students, that AI-drafted statements are acceptable to small groups, and that crowd notes slow the spread of false posts. We found no controlled study showing that a map or a structured model helps a group understand its own long-running discussion better than a plain summary would, and no study of any of these tools improving the decisions a group goes on to make. That is the claim most of them, including ours, are implicitly making.

## What has been tried and abandoned

A short roll-call, because the dead tools are as informative as the live ones.

- **Shared maps that anyone can edit, for the whole world's debates.** Debategraph (2008) built maps with CNN, the White House and the UK Foreign Office; the site still loads, with nothing visibly new for years. TruthMapping's domain is for sale. Arguman's code was last touched in 2022. Wikidebate is closed to new debates. The Canonical Debate Lab, which aimed at a single shared record of every argument, has gone quiet.
- **Structured-knowledge platforms.** Arbital closed in 2017; its content was imported into LessWrong in February 2025, which is a decent afterlife.
- **Dialogue mapping in meetings.** Compendium, the main software for the IBIS method (questions, ideas, pros and cons, captured live by a facilitator), has had no release since about 2014. The practice survives among facilitators; the dedicated software has not.
- **Research systems that never became services.** The Deliberatorium is behind a research login. LiteMap is an archive page. The Habermas Machine is a paper, a dataset and a code repository last changed in January 2025; its designers did not intend it as a public tool.
- **Desktop argument-mapping packages.** Argunet stopped development in 2018 in favour of Argdown. Rationale and bCisive are still sold but look much as they did.

The reasons given are consistent. Few of these failed because the software was bad. Where we have an account, they ran out of contributors, moderators or money.

## What has lasted, and why

Set the survivors side by side and a pattern shows.

Each is attached to an institution with a recurring need and someone whose job it is to run the process. Kialo found classrooms, where a teacher sets the debate and the students have a reason to take part. Decidim and Consul have city governments with participation duties and budgets. Loomio has co-operatives and boards that must make decisions between meetings. Polis has governments and NGOs commissioning time-limited consultations. Community Notes has a platform that already owns the audience.

None of them depends on volunteers structuring arguments for its own sake.

Two smaller observations. Plain formats outlive applications: Argdown is still growing after its parent application was retired, because a text file needs nothing to keep it alive. And asking very little of each participant works: a vote on a statement (Polis), a rating on a note (Community Notes), a position on a proposal (Loomio). The tools that asked contributors to learn a notation mostly did not last outside classrooms.

## What AI has and hasn't changed

Language models remove the oldest obstacle. The work of structuring no longer has to fall on the contributor: people can write or talk as they normally do, and a model can sort what they said afterwards. That is why the newest family of tools exists at all, and why older ones are adding models (Polis, Consul and Your Priorities all have; Flying Logic now lets an AI assistant read and edit its diagrams).

It has not removed the other obstacles, and it has added some. Someone still has to act on the result. And there are new questions: whether the model's sorting is faithful, whose views it drops, whether people will trust or even join a process run by one, and who checks. The tools that have thought hardest about this put a human decision between the model's output and anything that counts: participants rank the Habermas Machine's drafts, human raters decide which Community Notes appear (AI may write notes but may not rate them), and Talk to the City ties themes to quotes that can be checked.

## If you are choosing a tool

A rough guide, on the understanding that the process around the tool matters more than the tool.

- **A group of 5 to 500 that needs to make decisions between meetings:** [Loomio](#loomio).
- **A city, institution or large membership running formal participation (proposals, budgets, votes):** [Decidim](#decidim) or [Consul Democracy](#consul-democracy) if you want free software you can host; [Go Vocal](#go-vocal) or [Your Priorities](#your-priorities) if you want it run for you.
- **Hundreds or thousands of people, one question, and you want to know where they agree:** [Polis](#polis). Add [Talk to the City](#talk-to-the-city) or [Sensemaker](#jigsaw-sensemaker) to make sense of the free text.
- **A pile of interviews, workshop recordings or survey answers to turn into themes:** [Talk to the City](#talk-to-the-city), [Dembrane ECHO](#dembrane-echo) or [Harmonica](#harmonica), and check the output against the source before you publish it.
- **Teaching students to argue:** [Kialo Edu](#kialo); [Rationale](#rationale-and-bcisive) for essay planning.
- **Working out the structure of an argument yourself, or with a few colleagues who don't mind a text format:** [Argdown](#argdown).
- **Cause-and-effect analysis of a problem or a plan:** [Flying Logic](#flying-logic).
- **A team that wants a running record of what it has decided and why:** we know of no dedicated tool with a track record. A decision log in a shared document, [Loomio](#loomio) for the decisions themselves, or a notebook tool that answers questions from your own documents (Google's NotebookLM is the best known) will each get you part of the way.

---

## Reference: the tools, one by one

Status was checked on 6 December 2026. "Active" means the software or service changed in the last few months; "quiet" means it is available but we saw little sign of change; "dormant" means available but apparently unmaintained; "closed" means gone. Dates of last code changes are from each project's public repository.

| Tool | Kind | Status | Licence | Price |
|---|---|---|---|---|
| [Kialo](#kialo) | Debate tree | Active | Closed | Free |
| [Argdown](#argdown) | Argument maps as text | Active | MIT | Free |
| [Rationale and bCisive](#rationale-and-bcisive) | Argument maps | Quiet | Closed | Paid |
| [Debategraph](#debategraph) | Debate maps | Dormant | Closed | Free |
| [Debate Map](#debate-map) | Debate tree | Quiet | MIT | Free |
| [The Society Library](#the-society-library) | Debate maps | Active | Not stated | Free to read |
| [Flying Logic](#flying-logic) | Cause-and-effect diagrams | Active | Closed | From $8 a month |
| [Compendium](#compendium) | Dialogue mapping | Dormant | Open source | Free |
| [OVA and AIFdb](#ova-and-aifdb) | Argument analysis | Quiet | Not confirmed | Free |
| [MindMup](#mindmup) | Mind maps | Active | Closed | Free and paid |
| [Deliberatorium](#deliberatorium) | Map-based deliberation | Dormant | Not available | n/a |
| [LiteMap, DebateHub and BCause](#litemap-debatehub-and-bcause) | Research tools | Mostly archived | LGPL (DebateHub) | n/a |
| [Argunet](#argunet) | Argument maps | Closed (2018) | Open source | Free |
| [Arguman](#arguman) | Argument maps | Dormant | Open source | Free |
| [Arbital](#arbital) | Explanations and debate | Closed (2017) | n/a | n/a |
| [TruthMapping](#truthmapping) | Argument maps | Closed | n/a | n/a |
| [Wikidebate](#wikidebate) | Structured debates | Closed to new debates | Creative Commons | Free |
| [Canonical Debate Lab](#canonical-debate-lab) | Design effort | Dormant | n/a | n/a |
| [Polis](#polis) | Opinion mapping | Active | AGPL-3.0 | Free |
| [Remesh](#remesh) | Live opinion sessions | Active | Closed | On request |
| [All Our Ideas](#all-our-ideas) | Pairwise ranking | Quiet | BSD | Free |
| [Consider.it](#considerit) | Pros and cons with a slider | Quiet | AGPL-3.0 | Paid hosting |
| [Community Notes](#community-notes) | Crowd notes on posts | Active | Apache-2.0 (algorithm) | n/a |
| [Loomio](#loomio) | Group decisions | Active | AGPL-3.0 | From $199 a year |
| [Decidim](#decidim) | Institutional participation | Active | AGPL-3.0 | Free |
| [Consul Democracy](#consul-democracy) | Institutional participation | Active | AGPL-3.0 | Free |
| [Your Priorities](#your-priorities) | Idea collection | Active | MIT | Free |
| [Go Vocal](#go-vocal) | Community engagement | Active | Commercial | By quote |
| [LiquidFeedback](#liquidfeedback) | Delegated voting | Quiet | Open source | Free |
| [vTaiwan](#vtaiwan) | Consultation process | Small, volunteer-run | n/a | n/a |
| [DemocracyOS](#democracyos) | Debate and voting | Dormant | GPL-3.0 | Free |
| [Stanford Online Deliberation Platform](#stanford-online-deliberation-platform) | Moderated video groups | Active | Not open | By arrangement |
| [Fora](#fora) | Recorded conversations | Quiet | Not confirmed | Not confirmed |
| [Talk to the City](#talk-to-the-city) | AI reports from text | Active | Apache-2.0 | Not public |
| [Jigsaw Sensemaker](#jigsaw-sensemaker) | AI reports from statements | Active | Apache-2.0 | Model costs |
| [Habermas Machine](#habermas-machine) | AI-drafted group statements | Research only | Apache-2.0 | n/a |
| [Harmonica](#harmonica) | AI interviews and write-up | Active | AGPL-3.0 core | Free; $49 a month |
| [Deliberation.io](#deliberationio) | AI-assisted consultation | Quiet | Not confirmed | Not public |
| [Dembrane ECHO](#dembrane-echo) | AI analysis of recordings | Active | Business Source | From about €500 |
| [Consult](#consult) | AI coding of consultation responses | Active | MIT | Government only |
| [Built-in summaries](#summaries-built-into-the-tools-you-already-use) | Summaries in forums, chat, meetings | Everywhere | Varies | Varies |
| [Language models that build argument maps](#language-models-that-build-argument-maps) | Research and prototypes | Early | Varies | n/a |

### Argument maps and debate trees

#### Kialo

- **What it is:** A website for debates laid out as a tree of pros and cons under a thesis, with voting on the weight of each claim. Kialo Edu is a private version for classrooms.
- **Who:** Kialo, founded by Errikos Pitsos, with offices in Berlin and New York. Kialo Edu's [pricing page](https://www.kialo-edu.com/pricing) says Kialo is a nonprofit funded entirely by a private philanthropic foundation; Wikipedia describes Kialo Inc. as a for-profit company. We could not resolve the difference.
- **Status:** Active. Both sites are up; Kialo Edu reported an award and a Moodle integration across Austrian schools in 2025.
- **Licence and price:** Closed source. Free, with no ads.
- **Good for:** Classroom debate, and reading a tidy overview of a well-worn public question.
- **Limits:** Pro and con is the only relationship. Quality depends on each debate's editors. Discussions can be exported as plain text, but commercial reuse needs Kialo's permission. We found no AI features announced.
- **Link:** [kialo.com](https://www.kialo.com), [kialo-edu.com](https://www.kialo-edu.com)

#### Argdown

- **What it is:** A plain-text notation for arguments, in the spirit of Markdown, with tools that turn the text into argument-map diagrams. Works in a browser sandbox, in VS Code and from the command line.
- **Who:** Christian Voigt and Gregor Betz (Karlsruhe Institute of Technology).
- **Status:** Active. Version 2.0 was released in April 2026; code changed this month. Researchers at KIT have also trained open language models to read and write it (the Argunauts project).
- **Licence and price:** Open source (MIT). Free.
- **Good for:** Individuals and small teams who are happy in a text editor, want detailed premise-and-conclusion reconstruction, and want files they will still be able to open in ten years.
- **Limits:** Not a place for a group to discuss. The syntax takes an afternoon to learn and the audience is mostly philosophers and programmers.
- **Link:** [argdown.org](https://argdown.org)

#### Rationale and bCisive

- **What it is:** Box-and-arrow argument-mapping software for teaching critical thinking (Rationale) and for structuring business decisions (bCisive). Descended from Tim van Gelder's Reason!Able at the University of Melbourne.
- **Who:** Now sold by ReasoningLab (Critical Thinking Skills BV, Netherlands).
- **Status:** Quiet. Still sold, online and for Windows.
- **Licence and price:** Closed source. Paid, with a free tier and education discounts; we could not confirm current prices.
- **Good for:** Structured essay planning in schools and universities. This is the tool behind much of the published evidence on argument mapping and critical thinking.
- **Limits:** Built for one person or one class, not for a group's live discussion. Little visible development.
- **Link:** [rationaleonline.com](https://www.rationaleonline.com), [reasoninglab.com](https://www.reasoninglab.com)

#### Debategraph

- **What it is:** A website of public, editable maps of large policy debates, shown as a web of linked issues, positions and arguments.
- **Who:** Thoughtgraph Ltd, founded in 2008 by Peter Baldwin and David Price.
- **Status:** Dormant, as far as we can tell. The site loads and carries a 2025 copyright line, but the featured maps date from about 2010 to 2012 and we saw no recent activity.
- **Licence and price:** Closed source. Free to browse.
- **Good for:** Historical interest; it had the most prominent partners of any debate-mapping site (CNN, the White House, the UK Foreign Office).
- **Limits:** Users on LessWrong were criticising its interface as clumsy as early as 2009. We could find no founder's account of why it faded.
- **Link:** [debategraph.org](https://debategraph.org)

#### Debate Map

- **What it is:** An open-source web app for collaborative tree-shaped debate maps, with ratings of truth and relevance on each claim.
- **Who:** Stephen Wicklund, with part of the development supported by the Society Library.
- **Status:** Quiet. The last substantive code change to the main branch we could see was in May 2026.
- **Licence and price:** Open source (MIT). Free.
- **Good for:** People who want Kialo-style mapping on software they can inspect and host.
- **Limits:** Small community; largely one developer.
- **Link:** [debatemap.app](https://debatemap.app)

#### The Society Library

- **What it is:** A nonprofit that builds very large debate maps of contested public questions (nuclear energy, AI, elections), using human researchers together with its own AI tools for collecting and checking claims.
- **Who:** Founded by Jamie Joyce; a US 501(c)(3).
- **Status:** Active. News items from late 2025 and February 2026.
- **Licence and price:** Maps are browsable on its site. It does not say its tools are open source, and we could not find a licence for the maps.
- **Good for:** A reference library of everything that has been argued on a question, built by a team whose job it is. That staffing is what most map projects lacked.
- **Limits:** The maps are large and take effort to read. Being built by a central team, they are a publication more than a place where a community reasons. We could not tell how often maps are updated once published.
- **Link:** [societylibrary.org](https://www.societylibrary.org)

#### Flying Logic

- **What it is:** Desktop software for cause-and-effect diagrams: the "thinking process" trees from Eliyahu Goldratt's Theory of Constraints (a management method), evidence diagrams and similar. A diagram can calculate how confidence flows through it.
- **Who:** Arciem LLC.
- **Status:** Active. Version 4.1 (November 2026) added a local connector that lets AI assistants read and edit open diagrams.
- **Licence and price:** Closed source. From about $8 a month; the maker lists the AI connector under its higher tiers.
- **Good for:** A consultant or analyst working through why a problem persists or whether a plan will work.
- **Limits:** Single-user by design. Building a good diagram takes training in the method, which is the usual barrier.
- **Link:** [flyinglogic.com](https://flyinglogic.com)

#### Compendium

- **What it is:** Software for dialogue mapping with IBIS: a facilitator captures a meeting live as questions, ideas, and arguments for and against. IBIS dates from 1970 and is the most used notation in research on deliberation platforms.
- **Who:** Developed at the Open University's Knowledge Media Institute and by Jeff Conklin's CogNexus Institute; continued by volunteers as CompendiumNG.
- **Status:** Dormant. The last release we could find is from 2014 and the last site post from January 2016.
- **Licence and price:** Open source. Free.
- **Good for:** Understanding the method, which is still worth learning. A skilled dialogue mapper with any diagramming tool can do the same thing.
- **Limits:** Depends on a trained facilitator. Research on this family of tools named the capture problem described above.
- **Link:** [compendiumng.org](https://compendiumng.org)

#### OVA and AIFdb

- **What it is:** OVA is a browser tool for marking up the argument structure of a text; AIFdb is a public database of arguments analysed that way.
- **Who:** The Centre for Argument Technology at the University of Dundee.
- **Status:** Quiet. Both sites load and the centre is active in research.
- **Licence and price:** Free to use; we did not confirm the licence.
- **Good for:** Researchers and students analysing arguments in existing texts; a source of data for training and testing language models.
- **Limits:** Academic tools with an academic interface.
- **Link:** [ova.arg.tech](https://ova.arg.tech), [aifdb.org](https://aifdb.org)

#### MindMup

- **What it is:** A general mind-mapping web app that includes an argument-map style.
- **Who:** MindMup, Inc.
- **Status:** Active.
- **Licence and price:** Closed source. Free for a few maps; paid plans from $6 a month.
- **Good for:** A quick argument diagram for teaching, with nothing to install.
- **Limits:** Argument mapping is a diagram style, not a system.
- **Link:** [mindmup.com](https://www.mindmup.com)

#### Deliberatorium

- **What it is:** A research platform for large-scale deliberation in which participants build a shared map of issues, ideas and arguments, with moderators keeping it organised. Tested with groups of 400 to 600 people in Italy and Switzerland.
- **Who:** Mark Klein, MIT Center for Collective Intelligence.
- **Status:** Dormant as a service: the site shows a research login only. The research continues; we found a 2025 paper on using language models as moderators.
- **Licence and price:** Not publicly available.
- **Good for:** Its published findings, which are the best evidence we have on what map-based deliberation costs to run.
- **Limits:** About one moderator per 20 users, and conversation moved off the platform.
- **Link:** [deliberatorium.org](https://deliberatorium.org)

#### LiteMap, DebateHub and BCause

- **What it is:** A series of research tools from the Open University for collective sensemaking: LiteMap (annotate web discussions and build light argument maps from them), DebateHub (structured online debate), and their successor BCause.
- **Who:** Anna De Liddo and colleagues at the Knowledge Media Institute.
- **Status:** LiteMap is archived. DebateHub's page loads but we could not confirm it is usable. BCause has a live site; we could not confirm how active it is.
- **Licence and price:** DebateHub's source is published under LGPL.
- **Good for:** The research, especially the finding that untrained people can summarise a forum discussion as a map, and that they need somewhere to talk while they do it.
- **Limits:** Research prototypes without long-term hosting.
- **Link:** [LiteMap archive](https://research-archive.stem.open.ac.uk/litemap/), [bcause.app](https://bcause.app)

#### Argunet

- **What it is:** A desktop application for detailed argument maps, started in 2006 and downloaded more than 50,000 times.
- **Who:** Gregor Betz, Christian Voigt and colleagues.
- **Status:** Closed to new development since 2018, when its authors moved to Argdown. Still downloadable.
- **Link:** [argunet.org](http://www.argunet.org)

#### Arguman

- **What it is:** An open-source website for public argument maps using "because", "but" and "however" links.
- **Status:** Dormant. The code was last changed in March 2022. The site still loads and showed recent posts in Turkish when we checked, along with a good deal of spam.
- **Licence and price:** Open source. Free.
- **Link:** [arguman.org](https://arguman.org)

#### Arbital

- **What it is:** An ambitious platform (2015 to 2017) for explanations and structured debate, with pages at several levels of difficulty, prerequisites and claims that readers could vote on.
- **Who:** Alexei Andreev and team, working closely with Eliezer Yudkowsky.
- **Status:** Closed. The content was imported into LessWrong in February 2025.
- **Why it ended:** By the founder's account: too few writers and readers, too many features, no clear business model, and a vision that was hard to explain. See the [post-mortem](https://www.lesswrong.com/posts/kAgJJa3HLSZxsuSrf/arbital-postmortem).
- **Link:** [arbital.com](https://arbital.com) (redirects to LessWrong)

#### TruthMapping

- **What it is:** An early website for laying out arguments as premises and conclusions, with critiques attached to each premise.
- **Status:** Closed. The domain (truthmapping.com) is for sale. We found no account of why.

#### Wikidebate

- **What it is:** Structured debates on Wikiversity, with arguments, objections and objections to objections.
- **Status:** Closed to new debates. The existing ones remain, under Wikiversity's Creative Commons licence. The project page says it was discontinued "due to a lack of moderation and policy implementation".
- **Link:** [Wikiversity: Wikidebate](https://en.wikiversity.org/wiki/Wikidebate)

#### Canonical Debate Lab

- **What it is:** A volunteer effort to design a single shared record of every argument on every question, each stated once.
- **Status:** Dormant. The site is up; its white paper was last changed in 2023.
- **Link:** [canonicaldebatelab.com](https://canonicaldebatelab.com)

### Opinion mapping

#### Polis

- **What it is:** People submit short statements and vote agree, disagree or pass on each other's. The software finds groups of like-minded voters and the statements that all groups support. No replies, by design.
- **Who:** The Computational Democracy Project, a US nonprofit, founded by Colin Megill and colleagues.
- **Status:** Active, with a release this month. A rebuilt "Polis 2.0" was presented in 2025 with language-model features (turning free text into statements, topic grouping, written reports).
- **Licence and price:** Open source (AGPL-3.0). A hosted version is at pol.is; you can also host it yourself, which takes some engineering.
- **Good for:** One question, hundreds to tens of thousands of people, and a sponsor who wants to know where agreement lies. The best-evidenced tool in this survey for that job.
- **Limits:** It shows what people think, not why, and gives no way to work through a disagreement. The result is a snapshot. It is more than a small team needs. What happens next depends entirely on whoever commissioned it.
- **Link:** [pol.is](https://pol.is), [compdemocracy.org](https://compdemocracy.org)

#### Remesh

- **What it is:** A live, moderated conversation with up to a few thousand people at once: a moderator asks open questions, participants answer and rate each other's answers, and the software shows which answers have broad support.
- **Who:** Remesh Inc.
- **Status:** Active, and now sold mainly for market research and employee research. It also runs the Collective Intelligence Project's Global Dialogues on AI.
- **Licence and price:** Closed source. Prices on request.
- **Good for:** Organisations with a budget that want a facilitated session at scale.
- **Limits:** Commercial and closed; a session, not a standing record.
- **Link:** [remesh.ai](https://www.remesh.ai)

#### All Our Ideas

- **What it is:** A "wiki survey": people are shown two ideas at a time and pick one, and can add their own. The result is a ranked list. The site reports more than 27,000 surveys and 60 million votes.
- **Who:** Created in 2010 by Matthew Salganik's group at Princeton; now moving to the Citizens Foundation in Iceland.
- **Status:** Quiet, and in transition to a new home: the original code was last changed in April 2024 and the site says it will be relaunched by the Citizens Foundation.
- **Licence and price:** Open source (BSD). Free.
- **Good for:** Ranking a long list of suggestions with very little effort from each person.
- **Limits:** Ranks ideas; does not explore reasons.
- **Link:** [allourideas.org](https://allourideas.org)

#### Consider.it

- **What it is:** For each proposal, people place themselves on a slider from oppose to support and list the pros and cons that matter to them, borrowing points from others. You can then see which points persuade supporters, opponents and both.
- **Who:** Travis Kriplean; grew out of research at the University of Washington and the Living Voters Guide used in Washington State in 2010 and 2012.
- **Status:** Quiet. The code changed in November 2026, but the main website did not load properly when we checked, and we could not confirm current pricing or customers.
- **Licence and price:** Open source (AGPL-3.0), with paid hosting.
- **Good for:** Its design, which gets people to engage with the other side's points more gently than a debate does.
- **Limits:** Small operation; self-hosting is not documented.
- **Link:** [consider.it](https://consider.it)

#### Community Notes

- **What it is:** Volunteers on X attach notes to posts. A note is shown only if raters who usually disagree with one another both rate it helpful. Meta and TikTok have adopted versions of it.
- **Who:** X; the ranking code and data are public.
- **Status:** Active. Since July 2025 AI systems may write notes, but only people rate them.
- **Licence and price:** The algorithm is open source (Apache-2.0).
- **Good for:** Adding context to viral claims in a way people across the political divide accept. The only system here that runs continuously at very large scale.
- **Limits:** By design it shows few notes (fewer than one in ten in early 2025), and often late. It handles one post at a time and builds no wider picture. On the most polarised topics the agreement it requires may never come.
- **Link:** [communitynotes.x.com](https://communitynotes.x.com/guide/en/about/introduction)

### Deliberation, decisions and participation

#### Loomio

- **What it is:** Discussion threads with built-in proposals and polls (consent, consensus, score, ranked choice), deadlines and a record of outcomes.
- **Who:** Loomio Cooperative in Aotearoa New Zealand; started in 2011, a worker-owned co-operative since 2013.
- **Status:** Active, with a release in November 2026.
- **Licence and price:** Open source (AGPL-3.0). Hosted plans from $199 a year for 20 people; free to host yourself.
- **Good for:** Boards, co-ops and volunteer groups that need to reach decisions without a meeting.
- **Limits:** Structures the decision, not the reasoning: the thread above the poll is an ordinary thread.
- **Link:** [loomio.com](https://www.loomio.com)

#### Decidim

- **What it is:** A framework for institutional participation: proposals, participatory budgets, assemblies, consultations and votes.
- **Who:** The Decidim Free Software Association; started at Barcelona City Council.
- **Status:** Active, with a release in November 2026. It says more than 500 organisations use it.
- **Licence and price:** Open source (AGPL-3.0). Free; hosting and support from third parties.
- **Good for:** Cities and large organisations with staff to run participation properly.
- **Limits:** A large system that needs technical and administrative effort. Researchers find most installations use a few simple features, and that the institutions rarely give the process real power.
- **Link:** [decidim.org](https://decidim.org)

#### Consul Democracy

- **What it is:** A participation platform for governments: debates, proposals, participatory budgeting, voting and collaborative drafting of legislation.
- **Who:** The Consul Democracy Foundation; started at Madrid City Council.
- **Status:** Active. Its latest news (November 2026) is about adding language models. It says more than 250 cities and organisations use it.
- **Licence and price:** Open source (AGPL-3.0). Free.
- **Good for:** Much the same as Decidim; the choice often comes down to which has a community in your country.
- **Limits:** Much the same as Decidim.
- **Link:** [consuldemocracy.org](https://consuldemocracy.org)

#### Your Priorities

- **What it is:** A platform for collecting and prioritising citizens' ideas, with points for and against each one shown side by side. Its makers also build Policy Synth, a toolkit for using AI agents in policy work.
- **Who:** Citizens Foundation, a nonprofit in Reykjavík, since 2008.
- **Status:** Active.
- **Licence and price:** Open source (MIT). No per-citizen fees.
- **Good for:** Idea collection with a light for-and-against structure; long experience from Better Reykjavík onwards.
- **Limits:** Small team; the AI features are self-described and we found no independent evaluation.
- **Link:** [citizens.is](https://citizens.is)

#### Go Vocal

- **What it is:** A commercial community-engagement platform for local government (formerly CitizenLab), with surveys, idea collection, budgeting and AI analysis of responses.
- **Who:** Go Vocal, Brussels.
- **Status:** Active.
- **Licence and price:** The code is published but under a commercial licence that does not allow you to run it yourself. Priced by quote.
- **Good for:** Councils that want a supported product, not a software project.
- **Limits:** Cost, and dependence on one supplier.
- **Link:** [govocal.com](https://www.govocal.com)

#### LiquidFeedback

- **What it is:** Software for proposal development and voting with delegation: you can pass your vote on a topic to someone you trust. Known from its use by the German Pirate Party around 2010.
- **Who:** Interaktive Demokratie e.V. and the Public Software Group, Berlin.
- **Status:** Quiet. Available, with little visible news.
- **Licence and price:** Open source.
- **Good for:** Organisations that specifically want delegated voting.
- **Limits:** Austere interface; in the Pirate Party a small number of delegates came to hold a large share of the votes.
- **Link:** [liquidfeedback.com](https://liquidfeedback.com/en/)

#### vTaiwan

- **What it is:** Less a tool than a process: an open consultation method that combined Polis, live-streamed meetings and working groups to shape Taiwanese regulation, most famously on Uber in 2015.
- **Who:** Volunteers from Taiwan's g0v civic technology community, started in 2014 with the backing of minister Jaclyn Tsai. Audrey Tang, a g0v contributor, was digital minister from 2016 to 2024.
- **Status:** Still running, on a small scale, now volunteer-driven and without direct government support. The government's own Join platform carries most official participation.
- **Good for:** The clearest worked example of opinion mapping tied to real decisions, and of what happens when the tie loosens.
- **Link:** [vtaiwan.tw](https://vtaiwan.tw)

#### DemocracyOS

- **What it is:** An open-source platform for debating and voting on legislation, from Argentina's Partido de la Red.
- **Status:** Dormant. No substantive development since 2020 and the original domain now points elsewhere.
- **Licence and price:** Open source (GPL-3.0). Free.
- **Link:** [github.com/DemocracyOS/democracyos](https://github.com/DemocracyOS/democracyos)

#### Stanford Online Deliberation Platform

- **What it is:** Video-call software for small-group deliberation with an automated moderator that manages the speaking queue, moves the agenda along and nudges quiet participants. Used for Deliberative Polls, including Meta's Community Forums.
- **Who:** Stanford's Deliberative Democracy Lab and Crowdsourced Democracy Team.
- **Status:** Active. The lab reports use in dozens of countries.
- **Licence and price:** Not open source as far as we could find; available by arrangement with the lab.
- **Good for:** Running many small deliberating groups at once without hiring a moderator for each. One study found participants rated the automated moderator about as highly as human ones.
- **Limits:** It moderates the conversation; it does not capture or structure what was said.
- **Link:** [Online Deliberation Platform](https://deliberation.stanford.edu/tools-resources/online-deliberation-platform)

#### Fora

- **What it is:** A platform for recorded small-group conversations in communities, with tools to find themes across them and share selected voices.
- **Who:** Cortico, a nonprofit working with the MIT Center for Constructive Communication.
- **Status:** Quiet but running.
- **Licence and price:** We could not confirm either.
- **Good for:** Listening projects where hearing people's actual voices and stories matters more than counting positions.
- **Link:** [cortico.ai](https://cortico.ai)

### AI that reads a discussion and reports back

#### Talk to the City

- **What it is:** Takes a body of text (survey answers, interview transcripts, Polis exports) and produces a browsable report of themes and sub-themes, each linked to the claims and quotes behind it.
- **Who:** The AI Objectives Institute, a nonprofit.
- **Status:** Active. The current code changed this month; the original code is archived.
- **Licence and price:** Open source (Apache-2.0). No public price; the institute offers to run it for you.
- **Good for:** Turning hundreds or thousands of responses into something a decision-maker can explore, with a route back to the source. Its site lists work with Taiwan's digital ministry, the Tokyo Metropolitan Government and Chatham House.
- **Limits:** One report from one batch. Its only accuracy check we know of is a small self-reported pilot. We found no independent evaluation.
- **Link:** [talktothe.city](https://talktothe.city)

#### Jigsaw Sensemaker

- **What it is:** A code library that uses Google's Gemini models to sort large sets of statements into topics, summarise them and show where people agree. Used with Polis in Bowling Green, Kentucky.
- **Who:** Jigsaw, part of Google.
- **Status:** Active; code changed this month. Jigsaw describes it as a proof of concept, not a product.
- **Licence and price:** Open source (Apache-2.0). You pay for the model usage.
- **Good for:** Teams with engineers who are already running a large consultation.
- **Limits:** Not something a non-technical group can pick up. Tied to one company's models. We found no evaluation of what the Bowling Green report changed.
- **Link:** [github.com/Jigsaw-Code/sensemaking-tools](https://github.com/Jigsaw-Code/sensemaking-tools)

#### Habermas Machine

- **What it is:** A research system in which each member of a small group writes their view privately, a model drafts statements the group might share, members rank and criticise them, and the model revises.
- **Who:** Google DeepMind.
- **Status:** A research result, not a service. The published code (last changed January 2025) is a simplified version, not the model used in the study.
- **Licence and price:** Open source (Apache-2.0).
- **Good for:** Evidence that AI-drafted common-ground statements can be acceptable to participants, and no worse than human mediators at including minority views, at least in small groups.
- **Limits:** No fact-checking; participants don't talk to each other; groups of five; UK participants only. Critics argue it optimises for agreement. Its authors say it should sit inside a larger human process.
- **Link:** [paper in Science](https://www.science.org/doi/10.1126/science.adq2852), [code](https://github.com/google-deepmind/habermas_machine)

#### Harmonica

- **What it is:** An AI facilitator that interviews each participant one to one in a chat, then writes up what the group said.
- **Who:** Harmonious Technologies.
- **Status:** Active; small.
- **Licence and price:** Open core (AGPL-3.0 for the part you can host). Free tier; $49 a month for the hosted Pro plan.
- **Good for:** A team or community that wants everyone's input before a meeting without scheduling one.
- **Limits:** Session by session. No published evaluation or usage figures.
- **Link:** [harmonica.chat](https://www.harmonica.chat)

#### Deliberation.io

- **What it is:** A platform for running deliberation experiments and public consultations in which each participant can reason through an issue with an AI before giving a view. Used for Washington DC's public sessions on AI in 2025.
- **Who:** Stanford's Digital Economy Lab and MIT's GOV/LAB.
- **Status:** Quiet. A system paper appeared in December 2025.
- **Licence and price:** Described as open source; we could not confirm the licence from the repository.
- **Good for:** Researchers and public bodies working with those labs.
- **Limits:** Early; results so far are preliminary.
- **Link:** [deliberation.io](https://deliberation.io)

#### Dembrane ECHO

- **What it is:** Records in-person or online conversations (workshops, citizens' panels), transcribes them and lets you question and summarise the whole set.
- **Who:** Dembrane, a Dutch company.
- **Status:** Active, with a release in November 2026.
- **Licence and price:** Source published under the Business Source License, which is free for organisations with finances under €1 million a year and converts to an open-source licence (GPL) three years after each release. Hosted events from about €500.
- **Good for:** Facilitators who run many table conversations and need the content afterwards.
- **Limits:** Usage figures are the company's own. As with all tools in this group, check the summary against the recordings.
- **Link:** [dembrane.com](https://dembrane.com)

#### Consult

- **What it is:** A tool for analysing responses to government consultations: a model proposes themes for each question and assigns each response to them, with officials reviewing the result. Part of the UK government's "Humphrey" set of AI tools.
- **Who:** The Incubator for AI (i.AI) in the UK Department for Science, Innovation and Technology.
- **Status:** Active; code changed this month.
- **Licence and price:** Open source (MIT). Built for government teams, not offered as a public service.
- **Good for:** A rare case of published evaluations: on consultations for the Scottish Government and the Department for Work and Pensions, its theme-coding was compared with human reviewers'.
- **Limits:** It codes responses to fixed questions; it does not handle discussion. We have read summaries of the evaluations, not the full reports.
- **Link:** [github.com/i-dot-ai/consult](https://github.com/i-dot-ai/consult), [transparency record](https://www.gov.uk/algorithmic-transparency-records/dsit-consult)

#### Summaries built into the tools you already use

- **What it is:** Discourse (forum software) can show AI summaries of long topics; Slack summarises channels and threads; meeting note-takers such as Granola, Otter and Fireflies turn calls into notes and action lists.
- **Status:** Everywhere, and for most groups the only "AI sensemaking" they will meet.
- **Good for:** Catching up. They cost nothing extra in effort, which is why they are used.
- **Limits:** Each summary stands alone and is thrown away. Nothing connects this week's summary to last week's, records who holds which view, or shows what is agreed and what is still open.

#### Language models that build argument maps

- **What it is:** A cluster of mostly academic projects from 2024 to 2026 that have models extract or construct argument structures: [Argunauts](https://huggingface.co/blog/ggbetz/argunauts-intro) (open models trained on Argdown), [ArgLLMs](https://arxiv.org/abs/2405.02079) from Imperial College (models that build an argument graph to justify a verdict you can then contest), ArgueMapper Assistant from Trier, and Microsoft Research's Claimify for extracting checkable claims. Several small prototypes were funded by the Cosmos Institute's truth-seeking grants in 2025.
- **Status:** Research and prototypes. We did not find a widely used product yet.
- **Good for:** Watching. This is where the cost of building a map is falling fastest.
- **Limits:** A model can produce a tidy map of an argument nobody actually holds. Who checks the map, and how, is mostly an open question.

## How this was put together

We began from desk research we did in October 2026 on tools for collective reasoning and the published evidence about them, then rechecked every tool on 6 December 2026: we loaded each site, read each pricing and licence page we could find, and read last-change dates and licences from public code repositories. Research findings are linked where they are used; several older studies (Klein 2012, Gürkan et al. 2010, Iandoli et al. 2016) are cited through the review by [Shortall, Itten, van der Meer, Murukannaiah and Jonker (2021)](https://arxiv.org/abs/2107.12711), which is the best single overview of the design research and well worth reading in full. Usage figures are the makers' own unless we say otherwise.

A few terms used in the entries. "Open source" licences let anyone use, change and host the software; AGPL and GPL are versions that require changes to be shared back, MIT, BSD and Apache do not. "Open core" means a free open-source base with paid extras. The Business Source License publishes the code but restricts commercial use for a period.

Things we know are missing: commercial engagement suites (Granicus, Bang the Table, Delib's Citizen Space), national consultation platforms such as Make.org, decision tools such as Ethelo, IBM's Project Debater research, the projects funded by OpenAI's 2023 "Democratic Inputs to AI" grants, live audience tools (Slido, Mentimeter), prediction markets, and the many whiteboard and mind-mapping products that people use for this work without it being their purpose. Suggestions and corrections are welcome through [GitHub issues](https://github.com/reasoncommons/reasoncommons/issues).

## Where we sit

We said at the start that we are not neutral, so here is the interest declared. Reason Commons helps a group work out what it is trying to achieve and what to do about it, with AI doing the structuring and the record-keeping and people deciding what is accepted. It is early and unproven, there is no study showing it works, and every criticism in this post applies to it until we show otherwise. There is more on the [home page](/) if you are curious.
