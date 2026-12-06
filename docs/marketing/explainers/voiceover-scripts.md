---
title: Writing a voiceover script (guide and worked example)
created: 2026-12-05
status: living guide; learned from the whole-story explainer script, 5 Dec 2026
---

# Writing a voiceover script

How to write a script that Rufus will read aloud (or his cloned voice will) for a short explainer. Learned the hard way on 5 Dec 2026: three agent drafts were turned down as "bullet points", "choppy" and "weak", then Rufus dictated a rough draft in two minutes that was better than all of them. The worked example is below. Read this before drafting any voiceover, talk or spoken piece; the [voice guide](series/voice-guide.md) covers written explainers.

## The rules

1. **Start from speech.** Ask Rufus to talk a rough draft, or draft by saying it aloud as he would to a friend, and then tighten. Do not write from the brief's checklist: a script built from a list of points reads as a list, however the sentences are joined.
2. **Open on something anyone can see.** "Look at almost any discussion, online or off." Do not ask the viewer to recall their own experience ("think of the last time you…"); they may not have had it.
3. **Use ordinary examples, more than one, with the real lines people say.** "What to do about AI" beside "how to get more sales next quarter"; "we should spend more on marketing", "no, we should fix the product". One abstract "big question" is weak. Include a work example so teams see themselves.
4. **Keep the framing positive.** "The thing we could clarify to move forward", "how could we do better?". Not "what divides us", not "why don't we do better?".
5. **Say who is doing what.** "At Reason Commons we have … taught them to AI, so it can be the expert facilitator for you and your team." A plain claim with a subject beats a formula such as "three things come together".
6. **Do not hedge.** Do not soften history or qualify claims to make them unchallengeable ("one version of", dates, a sources table). Rufus does not care about dates. Say "Barbara Minto first developed it at McKinsey". Flag a fact only if it is plainly wrong, and then offer the word to use instead ("systems thinking", not "complexity theory").
7. **Do not over-qualify the AI's role.** "Expert facilitator" already says it: a facilitator helps and does not decide. "You work it through together" is enough.
8. **Write for one breath of telling.** Whole sentences with their joining words. Few marked pauses: one between passages at most. Under two minutes, about 300 words.
9. **Put words on screen.** Three or four short phrases per passage, so the piece works with the sound off. Keep them in a table apart from the script.
10. **Keep the script in Markdown, in the repo, and show it inline in chat.** No artifact page for a draft script.
11. **Script before anything else.** No audio or animation until Rufus has OK'd the text. Then one voice take from the whole script, and time the pictures to the audio.

## Added on 6 Dec 2026, after the first recording

12. **A full stop is a pause.** Text-to-speech pauses at every full stop, so a run of short sentences sounds artificial. Join them with commas inside a passage, and use a paragraph break only where you want a real pause between moments.
13. **Say "for example" before examples.**
14. **Once captions carry the words, use the screen for pictures.** Don't repeat the caption as big text.
15. **Tell the history before the demonstration.** "People discovered structures that help us reason better; Minto; Goldratt" comes first, then how the tree works.

These rules also live in the `voiceover-script` skill, and the recording and animation steps in the `animated-explainer` skill, both in [rufuspollock/skills](https://github.com/rufuspollock/skills).

## Worked example: the whole-story explainer, 5 Dec 2026

### 1. The agent's draft (turned down)

This was the third agent draft, already rewritten once to be "more narrative".

> Think of the last time you talked about a big question, like whether advanced AI could be bad for humanity. If it went like most of ours, we circled the headline, traded conclusions, and never quite reached what lay underneath. Our discussions could be better.
>
> There is an old, proven way to do better. You lay the reasoning out as a tree, with the question at the top and what it rests on underneath. Then you walk down it together, to the exact place where you differ. Usually it is one small branch, and that is something you can actually work on.
>
> People have reasoned this way for a long time. Socrates tested views by asking what they rested on. At McKinsey, Barbara Minto taught consultants to build their thinking as a pyramid, and Eli Goldratt gave managers trees for finding root causes and planning change.
>
> But it always took an expert and a lot of time, so it mostly stayed with big companies, and most of us never met it.
>
> Now that has changed. Bring together the method, an AI that knows it, and you, and anyone can do this. You say something rough, or hand it a document, and it drafts the tree. It clarifies what you mean and keeps track of who said what, while you do the reasoning and decide how it grows.
>
> And now you can see where you agree, where you differ and why, and what to do next. And the tree keeps growing, so next week's conversation builds on this one, instead of starting again.
>
> That is Reason Commons. It works with the AI you already use. Have better discussions. Make better plans.

Rufus: "It's just weak, the script." "I don't think you want to make it about you. People reading this may or may not have talked about a big question. And why does it have to be a big question?"

### 2. What Rufus dictated

Unedited speech-to-text, about two minutes of talking.

> So, like, not think of the last time when you see a lot of debates online or offline, and it could be anything from, what should we do about AI to to how do we get more sales next quarter? You can often find there's a lot of heat, but not a lot of light. We just kind of trade things back and forth. AI is going to be amazing. AI could be terrible. And we don't really get, we should spend more on marketing. We should improve the product, whatever it is. But you don't often make progress. You don't really kind of clarify the disagreements or advance the discussion in the way we'd like. And in the end, we kind of circle the headline again and again. And, we can ask a question, whether it's for yourself, whether it's in a team, whether it's in a community, or whether it's your whole society. Why don't we do better? Well, there is an old proven way that has been doing better that was developed over the last 50 years. In particular, and there's a structure and a technique that really has worked, and it's based around trees. It was developed first by Barbara Minto. There's one version at McKinsey in the 1960s, and then there's a much more elaborate and powerful version developed by Elihu Goldratt with basically the book The Goal, and the idea about constraint, the theory of constraints based on complexity theory. And it's worth mentioning complexity theory. You say the problem was that it was quite complex. It took often days in a group with an expert facilitator, or it was consultants who had the time and the budget to really do it properly. But that has now changed thanks to AI. What we're doing at Reason Commons is taking those old techniques, integrating them, teaching them to AI, and then having the AI act as the expert facilitator for you and your team or your community, so that you can make better choices and plans together.

### 3. The final script

Rufus's draft, tightened to about 300 words, with his second round of edits (positive framing, "first developed", "systems thinking", "work it through together"). The live copy is [the whole-story script](../animations/2026-12-05-whole-story-script.md).

> Look at almost any discussion, online or off. What to do about AI. How to get more sales next quarter. There is often a lot of heat, and not much light. AI will be amazing. AI could be a disaster. We should spend more on marketing. No, we should fix the product. We trade the headlines back and forth, round and round, and rarely get to the thing we could clarify to move forward.
>
> Whether it's you alone, a team or a whole society, how could we do better?
>
> There is an old, proven way. Over the last fifty years, people have learned to lay the reasoning out as a tree, with the question at the top and what it rests on underneath. Instead of circling the headline, you walk down the tree to the exact place where you differ. Usually that is one small branch, and that you can work on.
>
> Barbara Minto first developed it at McKinsey in the 1960s. Eli Goldratt, the author of *The Goal*, built a much more powerful version, drawing on systems thinking, in his theory of constraints.
>
> The catch was, it was hard. It took days with an expert facilitator, or consultants with the time and budget to do it properly. So mostly, only big companies used it.
>
> AI has changed that. At Reason Commons we have brought these techniques together and taught them to AI, so it can be the expert facilitator for you and your team. You say something rough, or hand it a document, and it drafts the tree. It clarifies what you mean and keeps track of who said what, and you work it through together. And the tree keeps growing, so next time you build on it instead of starting again.
>
> Reason Commons. Have better discussions. Make better plans.

### What made the dictated draft better

| | Agent's draft | Rufus's draft |
|---|---|---|
| Opening | Asks the viewer to remember their own conversation about "a big question". | Points at something anyone has seen: discussions with "a lot of heat, not much light". |
| Examples | One abstract question. | Two everyday ones, AI and next quarter's sales, with the lines people actually trade. |
| Who acts | "Bring together the method, an AI that knows it, and you": a diagram in words. | "At Reason Commons we … taught them to AI, so it can be the expert facilitator." |
| Sound | Written to a word count and a checklist; compressed, even. | Spoken, so it has a talker's rhythm and joining words. |
| History | Hedged: Socrates as a reach, dates, "one version". | Two names and what each did, said plainly. |
| Framing | "Never quite reached what lay underneath"; later "what actually divides us". | "Clarify … advance the discussion"; "how could we do better?" |

### What tightening kept and added

- Kept his order, his phrases ("heat … light", "circle the headline", "expert facilitator") and his examples.
- Cut repeats and false starts, from about 330 spoken words to about 300.
- Added back two things the brief needed that the dictation skipped: why a tree helps (you walk down to the one small branch where you differ) and what using it is like (say something rough, it drafts the tree, it keeps growing).
- Swapped "complexity theory" for "systems thinking", at Rufus's choice.
