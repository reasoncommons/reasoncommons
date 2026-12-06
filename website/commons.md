---
title: Why "Commons"?
description: Why the project is called Reason Commons. A commons is not a free-for-all but something a group looks after with a few rules of its own, and a group's reasoning can be looked after the same way.
created: 2026-12-06
---

# Why "Commons"?

People ask about the name. "Reason" is clear enough. But a commons of what, and whose?

The short answer: what a group works out together belongs to all of its members, and like anything held in common it needs a few rules to stay useful. Reason Commons helps a group keep those rules without much effort.

The longer answer has three parts. We start with the smallest, because it is the one that exists today.

## A commons is not a free-for-all

For a long time the best-known thing said about commons was that they end in ruin. In 1968 the ecologist Garrett Hardin described a pasture open to all: each herder gains by adding one more animal, so everyone does, and the grass is destroyed. He called it the tragedy of the commons.

Elinor Ostrom looked at real ones. In *Governing the Commons* (1990) she brought together studies of mountain pastures in Switzerland, village forests in Japan, and irrigation systems in Spain and the Philippines, some of which had been shared without ruin for centuries. These were not open to all. Each had a known group of users and rules about how the shared thing could be used, and the users had mostly made those rules themselves. In 2009 she became the first woman to win the Nobel prize in economics for this work.

So a commons, in her sense, is three things together: something shared, the people who share it, and the rules they keep so that it stays worth sharing. Take away the rules and you have Hardin's pasture.

## The small version: a group's own discussion

Now think of a team, a committee or a group of friends trying to work something out together. What they share is not grass. It is what they have worked out so far, and the limited attention each of them has to give it.

That can be ruined too. One person says the same thing five times and it starts to sound agreed. A good point made on Tuesday is gone by Friday. Nobody is quite sure what was decided, so the same argument comes round again. Nobody intends this. It happens because there are no rules, and keeping any would be more work than anyone has time for.

This is where the name comes from. Reason Commons is a skill, a set of instructions, that you add to an AI assistant such as Claude or Codex. As a group talks a question through, the AI lays the reasoning out as a tree, with each statement joined to the ones it rests on, and keeps it in a plain file. It follows a few rules while it does so:

- Each statement it records carries the name of whoever put it forward. What the AI suggests is marked as the AI's.
- Whatever the AI writes down starts as proposed. It becomes accepted only when a named person in the group says so. The AI cannot accept anything, and silence does not count as agreement.
- Accepted means "we are willing to build on this for now". It does not mean proven.
- A serious objection is kept next to the statement it objects to, with the name of whoever raised it, and the statement is marked as disputed until the group has dealt with it.
- Each time the accepted reasoning changes, a dated copy is kept beside the file, so you can trace how the group got to where it is.

Ostrom drew a short list of features that long-lasting commons had in common. A few of them carry over to a discussion without much strain:

- **Clear boundaries.** The file says who is taking part and what question they are working on.
- **Those affected help make the rules.** The skill is open source and written in plain text, so a group can change the rules it works by. And only people in the group can accept anything; the AI can raise an objection but cannot agree on anyone's behalf.
- **Monitoring.** The file shows what is accepted, what is only proposed and what is disputed, and by whom.

We do not want to lean on the comparison too hard. Ostrom studied fisheries and fields, where what one person takes is no longer there for others. Ideas are not used up like that, though attention is. She also listed things we have not addressed at all, such as penalties for breaking the rules and a quick, cheap way to settle conflicts. And her commons were tested over generations, while ours is a set of conventions in a file, new and little tested. The point of the comparison is only this: shared reasoning stays useful when a group has a few rules about it, and the rules need to be cheap to keep. AI makes them cheap, because it does the record-keeping.

## The bridge: reasoning done with AI

There is a second reason the word fits, and it is about AI itself.

The AI models people now use were trained on a vast amount of human writing, much of it written by people who never expected it to be used that way. Whatever else one thinks about that, the models draw on something like a shared inheritance.

What people then work out with these models mostly goes nowhere. It sits in separate private chats, one per person. A colleague who asks nearly the same question the next day starts from nothing, and neither of them knows the other was there. A great deal of reasoning is being done and very little of it adds up.

We are not saying all of it should be public. Most of it is private and should stay that way. But where a group does want its reasoning to build up, that reasoning needs a form it can travel in and some rules that go with it: who said this, who has accepted it, what is still open, and what may be shared, with whose consent.

Reason Commons is an early attempt at that. Today it amounts to a file format, the rules above, and one way of sharing: a group can choose to put its reasoning on this site, which happens only after each person named in it has agreed in their own words, and the result is published under a Creative Commons licence so others may reuse it with credit. A maintainer reviews it before it goes live. It is a working example of what rules for shared reasoning with AI could look like.

## The large version: a dream

Then there is the large version. We dream of a global commons of discourse: reasoning on the questions that matter to everyone, held in common, looked after by rules, and useful to anyone who wants to build on it.

We know this is grandiose. Nothing we have built works at that scale, and we do not know what would. Ostrom's work gives one hint. In the larger systems she described that lasted, the work was organised in layers, with small groups nested inside bigger ones and each keeping its own rules. If a large commons of reasoning ever exists, we would expect it to be made of many small groups that each look after their own.

That is one more reason to start small. The dream is where the name points. The small version is what you can use now.

## So, the name

"Reason" is the thing being looked after. "Commons" says how: held in common by the people who made it, and kept useful by rules they agree to.

The rest of this site mostly talks about trees, because a tree is the easiest way to see what the method does. The name says what the trees are for.

If you want to try the small version, [the skills page](/skills) shows how. For the problem this is meant to solve, see [the long version](/motivation).

## References

- Elinor Ostrom, *Governing the Commons: The Evolution of Institutions for Collective Action* (Cambridge University Press, 1990). The design principles are set out in chapter 3.
- Garrett Hardin, "The Tragedy of the Commons", *Science* 162 (1968), pp. 1243–1248.
- Charlotte Hess and Elinor Ostrom (eds), *Understanding Knowledge as a Commons: From Theory to Practice* (MIT Press, 2007), for how the idea carries over to knowledge.
