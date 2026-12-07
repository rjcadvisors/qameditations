---
layout: post
title: "Simple Reasoning for Complex Times"
date: 2026-12-07
description: "Push each line to its extremes and see what happens: a circuit-theory trick for thinking about AI, hiring screens, and where human judgment fits."
series: two-curves
series_part: 2
---

*A Tale of Two Lines, Part 2*

*Charter: Explore the two lines at their extremes, using frequency reasoning, to discover what each is worth on its own and where they depend on each other.*

Lately I’ve been sitting in the office of my consultancy, reading and thinking about what’s happening to my industry and the people who work in it. Try to make sense of AI, hiring filters, and the future of software quality all at once and you can spend a whole morning going in circles.

It reminds me of sitting in a college lecture hall just trying to master basic circuit theory.

I was fortunate to have a professor who knew how to take an intimidating problem and strip it down. When a problem had too many moving parts to solve head-on, Professor Bauman showed us how to simplify, simplify, simplify until we had something we could reason through.

When he taught us how filter circuits behave, he had us think about what would happen at two extremes. What would the circuit do as the frequency of the input approached zero? What would it do as the frequency approached infinity? Once we could reason about the ends, we had a better idea of what to look for in between.

He called it “frequency reasoning.” You may have learned it as asymptotic reasoning. We still had to do the math if we wanted an exact answer. But when we were trying to get our bearings, this gave us something useful. It showed us the nature of the thing.

## “What if?” and “And then what?”

Across my consulting career, when a client’s system is knotted up in competing symptoms, I’ve leaned on two simple questions.

**What if?** Push something to an extreme and see what happens.

**And then what?** Follow the consequences far enough to see who feels them.

In Part 1, I drew two lines (I called them curves there) across the software quality landscape. **Line One** is human judgment, the ability to understand the system, decide what matters, and own the risk of getting it wrong. **Line Two** is automated execution, the ability to build scripts and run checks quickly and repeatedly.

AI gives us a reason to revisit both. So let’s borrow Professor Bauman’s trick and see what gets easier, and what gets harder, at the ends of each line.

## Line One: Human Judgment and Domain Stewardship

**What if we could bring deep domain judgment to every feature and workflow?**

Imagine someone who knows the business well enough to ask what happens when a customer on credit hold tries to submit an order, and who knows where to look to see whether the order actually went through.

**And then what?** The team knows what failure it’s looking for and what evidence would settle the question. That gives it a concrete check it can run again the next time something changes.

**What if human judgment drops to zero?**

Leave the checks, pipelines, and models running. Take away the people who can question what counts as a pass.

**And then what?** The suite can keep turning green long after the business has changed around it. Eventually a customer, an auditor, or someone trying to reconcile the orders may be the first to notice that the team has been checking the wrong thing.

## Line Two: Automated Execution and Checking

**What if automated execution goes through the roof?**

Imagine that generating and running checks costs so little that every pull request can trigger thousands of them in seconds.

**And then what?** A team can find more problems sooner when those checks cover the right things. It can also get a green dashboard by lunchtime while a customer still can’t complete an order. The dashboard tells you how the checks came out. You still have to ask what they covered.

**What if automated execution drops to zero?**

Every regression check a team wants to repeat has to be run by hand.

**And then what?** People can still find subtle, expensive problems. They also have to spend part of every release checking whether yesterday’s work still works. By Friday, the time left can decide what gets tested.

## Putting the Two Lines Back Together

What interests me is where those two lines meet. If I’m hiring someone to lead test automation, I want to see what they can do with the tools and how they decide where to use them. In any hiring pool, I’d expect to find people who are stronger on one line, people who are stronger on the other, and people who can bring the two together.

Now imagine I use tool keywords to decide who gets through the first gate. By the time I ask a practitioner to look for judgment, I’ve already narrowed the pool to the people who described their technical experience in the terms I expected. The intersection I see is the one my filter let me see.

I got a small taste of that in Part 1A. I tried ten listings and came up without a match on the criteria I was testing. One sales role picked up Salesforce. Salesforce really was in my background. So were decades of work in enterprise software quality. When I wrote about it on LinkedIn, some of the first people I saw were sales recruiters. Then peers who knew the work joined the thread and picked up on a different part of the story.

It made me wonder how often a hiring team sees a perfectly plausible set of results and never gets a chance to look at what its screen left behind.

## And Then What?

Suppose I’m hiring that test automation lead. I’d take a handful of résumés that made it through the screen and a handful that didn’t. I’d ask a practitioner to read them without knowing which group they came from. Can you point to a project where this person used automation and made a decision about what to test, what evidence to trust, or what risk to raise?

A résumé may only give you enough to ask a good interview question. That’s enough for this experiment. Would the practitioner want to talk to anyone the filter had already ruled out? If so, what did they see? If they saw the same thing the filter saw, I’d want to know that too.

I’ve asked a version of that question for years when a test suite comes back green. What did we check, and what might we have missed?

I think it’s fair to ask the same thing of a hiring screen.

In Part 1A, I promised to explain why human judgment still beats raw probability metrics when the stakes are real. That answer will take more than one piece, but this is where the question starts. A green dashboard tells me the tests passed. A three-out-of-seven match tells me the résumé met three of the screen’s criteria. In both cases, I still have a question.

Were those the right things to check?
