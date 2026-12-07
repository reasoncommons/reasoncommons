---
title: Where exactly do they differ? (Pinker and Alexander), voiceover script
created: 2026-12-06
status: version 2 (6 Dec 2026): Rufus's corrections to questions 2 and 3, calmer voice; going deeper on the crux still to decide
---

# Where exactly do they differ? Voiceover script

The second explainer (brief 1 in [the further explainers](../plans/2026-12-06-further-explainers.md), bead `reasoncommons-91c.28.1`). It comes as a pair: this video, and a scrolling page of text and pictures built from the same script and drawings. Drafted by Claude for Rufus to correct, following the [voiceover guide](../explainers/voiceover-scripts.md). Each paragraph is one moment; the voice pauses only between paragraphs. About 352 words, about two minutes twenty.

## Script

This autumn, two well-known thinkers, Steven Pinker and Scott Alexander, had a long public exchange about AI. And they disagree strongly. Alexander thinks there's about a one in four chance that AI wipes out humanity. Pinker thinks that's far-fetched.

They set out their views in three long essays, over twenty thousand words. Both know exactly where they stand, but for the rest of us, it takes a lot of reading to see how two such careful people arrive at such different conclusions.

So let's pull out the core questions, and how each of them answers.

First, does being smarter mean being able to do almost anything? Pinker says no, intelligence is a mechanism, good at some problems, and limited by what you can learn from the world. Alexander says AI will outthink us, and no one can say for sure what it couldn't do.

Second, could an AI come to want to survive, and to gain power? Pinker says those drives come from evolution, and machines are built to stop when told. Alexander says almost any goal means staying alive to finish it, and the labs are already seeing AIs put their own survival first.

Third, could AI gain power, either because we hand it over, or without our help? Pinker says control is lent within limits we can take back, and faulty systems get grounded, like the Boeing 737 MAX. Alexander says the money is too good to turn down, and a misaligned AI would hide its aims.

Fourth, can anyone put a real number on this? Pinker calls these numbers moods with decimal points. Alexander says an honest estimate, like a geologist's on a volcano, still tells you what the experts believe.

And fifth, does warning of doom help? Pinker thinks it breeds recklessness. Alexander thinks it's the denial that backfires.

Laid out like this, you can see exactly where their paths split, and ask yourself how you'd answer each one. That's what a tree gives you, for a big public discussion like this one, or for one in your own team.

That's Reason Commons. Have better discussions. Make better plans.

## Pictures on screen

Every sentence is also a caption, so the stage is for pictures. Pinker's words in one ink, Alexander's in another (for example black and a deep blue), so their answers can be told apart at a glance.

| Moment | Picture |
|---|---|
| The exchange | Two pen portraits facing each other; between them, "a 25-30% chance" under Alexander and "sceptical" under Pinker (their own words; "far-fetched" is our paraphrase, so never in quote marks). |
| Three long essays | Three pages of their real text scroll past, dated 26 Sept, 6 Oct and 23 Nov, with a running word count. |
| Pull out the questions | A highlighter moves over the pages; highlighted phrases lift off and fly into place; the top question settles at the left: "How likely is it that AI wipes out humanity?" |
| Each of the five questions | The question writes in as a branch, left to right, and is underlined. Then one highlighted line from each man's essay flies in beneath it, with his name: for example, under question four, Pinker's "moods with decimal points" and Alexander's volcano line. |
| Where their paths split | The whole tree, five branches, each with two short answers; a small fork mark where each splits. |
| Close | The tree leafs out a little; the name, the line, the address. |

The quotes that fly in are exact, from [the question tree](../explainers/pinker-alexander/question-tree.md), which gives every quote with its source and section.

## The scrolling page

Same order as the script, one picture per step. Under each of the five questions: the question, each man's answer in one line, and his own words quoted with a link to the essay. Then what they agree on (AI keeps getting smarter; near-term harms such as cyberattacks are real), and where they talk past each other. It ends with the whole tree, a link to the two-minute intro, and the skills. Source material: [the question tree](../explainers/pinker-alexander/question-tree.md).

## Facts behind the script (checked 6 Dec 2026)

- Every answer in the script comes from [the question tree](../explainers/pinker-alexander/question-tree.md): five questions, each with exact quotes from both men, 61 quotes in all, each checked word for word against the full texts.
- The full texts are kept in a local `sources` repo (`~/src/reasoncommons/sources`), not here, because they are other people's copyrighted essays.
- **Three essays, over twenty thousand words:** Pinker, 26 Sept, about 2,000 words ([Quillette](https://quillette.com/2026/09/26/an-open-letter-to-scott-alexander-steven-pinker-ai-alignment-safety/)); Alexander, 6 Oct, about 10,700 ([Astral Codex Ten](https://www.astralcodexten.com/p/an-open-letter-to-steven-pinker-on)); Pinker, 23 Nov, about 13,000 ([Quillette](https://quillette.com/2026/11/23/will-we-all-go-together-when-we-go-ai-alignment-scott-alexander-doomerism/)).
- **One in four:** Alexander, "about a 25-30% chance that AI drives humanity extinct".
- **Not answered yet:** Alexander's letter came before Pinker's November essay, so he has not replied to the chain-of-steps argument under question four. As of 6 Dec 2026 he has not replied to that essay at all. Date the piece.

## Version 2: improvements (Rufus, 6 Dec 2026)

Rufus: "overall the script is good". Version 1 shipped as it is. For the next version:

1. **Gentler voice.** Done: Rufus picked "calmest" (stability 0.9, speed 0.93); sample 4 had an echo. The delivery is a little too emphatic, mostly at the start. Four ~30-second samples of the opening were sent to choose from: as now (`eleven_v4`, stability 0.5, speed 0.97); calmer (stability 0.75, speed 0.95); calmest (stability 0.9, speed 0.93); calm on `eleven_multilingual_v2` (stability 0.8, speed 0.95). Re-record the whole piece with his pick.
2. **Done. "Could", not "would".** Question 2 becomes "Could an AI come to want to survive, and to gain power?": Alexander does not need it to be certain, only possible.
3. **Done. Question 3 has two parts.** Not "would we hand AI control, and lose it?" but "Could AI gain power, with our help or without it?", with the two sub-questions under it: would we hand it control, and could it take control anyway.
4. **Go a level deeper on the crux.** They differ at every step, so it is no surprise they differ at the top; the useful thing is to show which steps matter most. Rufus's sense: questions 1, 2 and 3 together (smarter means more power; it could come to want power; it could get control) are the chain the 25-30% rests on. Options: open up one of them (for example question 2) in this video and let it run to three minutes or more, or keep this one short and make a deeper follow-up on the chain. Decide before scripting version 2.
