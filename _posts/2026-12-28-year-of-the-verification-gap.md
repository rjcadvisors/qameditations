---
layout: post
title: "2026: The Year of the Verification Gap"
date: 2026-12-28
description: "What 2026 taught us about AI-speed generation, green dashboards, and the work of keeping software honest."
---

![A deep geological chasm separates software code from a checklist and magnifying glass, symbolizing the widening gap between generation and verification.](/images/uploads/verification-gap-cover.jpg){: style="width:100%;height:auto;"}

## The Year the Ground Shifted

If you spent much of 2026 examining the software delivery industry, you may have noticed a rather strange split-screen picture emerging.

On one screen, everything was getting faster. Code generation, test development, documentation, and automation maintenance were all benefiting from advances in AI. Activities that previously consumed days could sometimes be accomplished in minutes.

On the other screen, many of the familiar problems of software quality remained. Complex business workflows still needed to be understood. Downstream integrations still needed to be investigated. Business rules still needed to be verified. Someone still needed to determine whether what the software was doing was what the software ought to be doing.

From what I was observing, the economics of producing software were changing considerably faster than our ability to establish its correctness.

For me, the investigation began in the fall of 2025, when I started questioning the continued relevance of my own professional capabilities, an experience I documented in my series [*The Ground Beneath My Feet*](https://lnkd.in/p/gaJj3uU5).

I went back to foundational texts, debated their principles with AI, studied emerging technologies, and spent much of 2026 investigating how those technologies were being applied to software quality.

What I discovered was that many of the foundational principles remained remarkably sound. What had changed were the mechanics, economics, speed, and scale at which we were attempting to apply them.

The gap between production and verification had always existed to some degree. It was generally crossable. It was a bump in the carpet.

AI was more like an earthquake. The ground dropped out, and as the two sides continued to separate, that manageable gap became both a cliff and a widening chasm.

For me, 2026 became the year of the Verification Gap.

## What AI Actually Got Better At

Before examining that gap, it's worth acknowledging some of the legitimate advances made during the year.

Test automation maintenance has historically been a considerable expense. Those of us who worked with deterministic automation platforms spent a great deal of time building resiliency into our scripts, identifying multiple object attributes and developing strategies that allowed transactions to survive relatively minor application changes.

AI-assisted self-healing offered a more intelligent approach to that problem.

Test authoring also became considerably easier. Generating automation, constructing API payloads, manipulating test data, parsing logs, and developing supporting utilities became less time-consuming.

As the year progressed, I saw vendors making greater efforts to ground their AI capabilities in information about the application under test. Connections to GitHub, requirements management platforms, and other repositories provided additional context before the generation of tests.

The underlying models were improving, too, as was their understanding of software design and testing.

These were meaningful developments.

What was somewhat surprising, particularly from the perspective of a prospective technology partner, was the commercial instability accompanying them. At times, it seemed that a vendor's underlying technology, selling message, pricing, and packaging couldn't remain consistent for more than a quarter.

Rapid innovation is understandable. Building sustainable business relationships around that degree of change is another matter.

Nevertheless, by the latter part of the year, I was seeing signs of a gradual maturation. The excitement to use AI was beginning to be replaced with more responsible usage... not completely responsible usage, but more responsible usage.

Some familiar engineering lessons were being relearned in the process.

## The Widening Verification Gap

Years ago, I used to describe two separate learning curves that automation engineers had to climb.

One involved learning the automation technology. The other involved learning the application under test.

For an experienced automation engineer, moving from one platform to another was generally manageable. The underlying principles of automation were largely transferable.

Learning the intricacies of an accounting system, a human resources platform, or a complex order management application was often a considerably more challenging undertaking.

For someone coming from an internal QA organization with extensive experience testing that application, the situation might be reversed.

These were two distinct sets of capabilities, and effective automation required an appreciation of both.

During 2026, I began repurposing that historical observation into what I've been calling the [Two Lines](https://qameditations.com/blog/2026-11-17-a-tale-of-two-trend-lines/).

One represents the technological capabilities associated with producing and executing automation. The other encompasses the broader disciplines of software quality: domain understanding, investigation, risk assessment, verification, and judgment.

The concern isn't simply that one line is ascending faster than the other. It's that, in some organizations, investment in the second line may actually be diminishing while the first continues to accelerate.

When you juice one loop and slow the other, you're asking for trouble.

### The Oracle Problem at Scale

The Oracle Problem in software testing is hardly new. How do we establish whether the result produced by a system is actually correct?

Generative AI hasn't eliminated that problem. In some circumstances, it has made it considerably more difficult to manage.

An AI agent can generate hundreds of automated checks. But who determines whether those checks are meaningful? Who establishes whether their assertions reflect legitimate business expectations rather than simply confirming existing application behavior?

[Self-healing](https://theautomation.expert/papers/high-speed-yes-man/From-High-Speed-Idiot-to-High-Speed-Yes-Man.pdf) introduces another consideration.

If automation can adapt to a minor application change, that's potentially useful. But what happens when it applies that same capability to a substantial change that should have been reported as a regression?

Navigating an application successfully isn't necessarily the same as navigating it appropriately. Completing a transaction by any means necessary may defeat the very purpose of the test.

The same distinction applies to exploratory testing.

Revisiting Elisabeth Hendrickson's *Explore It!* reminded me of the importance of establishing a purpose for exploration, identifying the resources available, and determining what information we're seeking to discover.

Some of the agents I investigated during 2026 were remarkably capable of navigating applications, varying inputs, probing boundaries, and identifying unexpected behavior.

What I was less convinced of was their ability to formulate and conduct a purposeful, multidimensional investigation using the range of diagnostic tools and contextual knowledge available to an experienced practitioner.

A high-speed wanderer can certainly find things. That doesn't necessarily make wandering equivalent to exploring.

These questions ultimately became the basis of my presentation to the Software Quality Group of New England on [the Oracle Problem in Agentic Testing](https://us02web.zoom.us/rec/share/B-I3XzRd9kbJyoR5rDMXupnR-TV-923M3mYiF7UclHEEIgVwa4J6Q9jzkpRDaxS1.OW4delIntQjDBPH9).

The ability to generate more tests doesn't resolve the Oracle Problem any more than the ability to execute them faster does.

### [Eleven Loops, Not Eleven Hundred](https://qameditations.com/blog/2026-09-13-eleven-loops-not-eleven-hundred/)

Years ago, I worked with a QA team responsible for a tax platform that was experiencing a session-mixing defect under real traffic.

The team had thousands of test cases organized around customer profiles, income brackets, filing statuses, and seemingly every combination anyone could imagine.

None of it was reproducing the defect.

What ultimately broke the investigation open was a question put to an architect: How many genuinely different execution paths does this application actually have?

The answer was eleven.

A handful of transactions constructed specifically to exercise those eleven paths and their interactions exposed the defect that thousands of superficially different test cases had missed.

The apparent variety wasn't real dimensionality.

Now imagine giving that same team the ability to generate another thousand automated tests before lunch.

Without first understanding the nature of the problem, we could easily have produced another thousand variations of the same eleven questions.

I've always maintained that the hardest part of automation is planning the automation. AI has changed the economics of building it, but it hasn't necessarily eliminated the need to decide what is worth building.

### The Load Test Nobody Ordered

Around 2008 or 2009, following Oracle's acquisition of the Empirix web business unit, I encountered another interesting example of automation getting ahead of its supporting systems.

A large customer had constructed an impressive infrastructure around the parallel execution of thousands of OpenScript tests. It involved distributed agents, virtual machines, command-line execution, and a substantial amount of automation.

They were also experiencing a failure rate of approximately 80 percent.

The development environments being targeted were never designed to accommodate the concurrency being imposed upon them. Resources were saturating, activities were colliding, and the resulting failures were becoming increasingly difficult to interpret.

They had inadvertently constructed a load test.

I saw echoes of that experience during 2026 as the ability to generate and execute large quantities of AI-assisted tests became increasingly accessible.

Now, in addition to the difficulty of interpreting results under unintended operating conditions, we have the additional consideration of AI consumption and FinOps costs.

Neither of these problems originated with AI.

What AI provides is an unprecedented ability to amplify them.

### Software as a Thing Versus Software as a System

Connecting AI to requirements, repositories, and design specifications represents genuine progress. But there is a danger in assuming that understanding the design of software is equivalent to understanding its behavior as a complex system.

Enterprise applications rarely operate in isolation.

They exchange data with legacy platforms, cloud services, middleware, external vendors, identity providers, reporting systems, and a variety of other components that may be operating under entirely different assumptions.

A localized change can be perfectly consistent with its design specification and still produce an undesirable downstream consequence.

Those consequences aren't always visible in a requirements document or a code repository.

They are often discovered through investigation, an understanding of system dependencies, realistic test data, and the experience of practitioners who know where to look.

Automating the individual components faster doesn't necessarily improve our understanding of the system they collectively form.

## The Dividends We Risk Losing

One of the more interesting developments I observed during 2026 was how frequently discussions about AI-enabled productivity seemed to end up as discussions about workforce reduction.

There is certainly a legitimate business argument for reducing the cost of performing a particular activity. But maintaining existing output with fewer people is a different proposition from expanding what an organization is capable of accomplishing.

AI provides an opportunity to do either.

Consider an organization that has invested in developing a QA practitioner over many years. Perhaps that individual entered as an apprentice, became a journeyman, and eventually developed into a master practitioner.

Along the way, the organization has invested in training, mentoring, opportunities, and experience.

It now has someone who understands the application, its business context, its history, its vulnerabilities, and perhaps why certain seemingly peculiar things were implemented the way they were.

In late May, I introduced a concept I call Deep Stack Dividends in an article titled [*The Dividends You Stopped Paying Yourself*](https://qameditations.com/blog/2026-05-21-the-dividends-you-stopped-paying-yourself/).

The analogy comes from investing.

There are investments we make in anticipation of substantial appreciation, and there are investments from which we collect dividends over time.

My concern is that organizations may be liquidating mature investments in professional expertise to fund new technological investments, without fully understanding the dividends they're surrendering.

What makes this particularly interesting is that AI offers an opportunity to realize dividends that organizations haven't previously been collecting.

How many times has exploratory testing been deferred until the end of a release cycle, only to disappear altogether when the release window began to close?

If AI can relieve some of that pressure, why not conduct the exploratory testing we never seemed to get around to?

What about testing debt? Application archaeology? Investigating undocumented dependencies? Revisiting historical testing decisions? Understanding whether the existing regression suite still reflects the risks the business actually faces?

These are activities that experienced practitioners have long recognized as valuable but frequently struggled to make time for.

AI may finally provide some of that time.

The question is whether organizations choose to reinvest that capacity or simply remove it.

### The Apprentice's Ceiling Is AI's Floor

There is another dimension to the investment analogy.

If organizations want to continue collecting dividends from experienced practitioners, they need to continue investing in the development of future practitioners.

The apprentice pipeline was already under pressure before generative AI. Changes in educational pathways, offshoring, nearshoring, and access to an increasingly global workforce had altered the opportunities available to those entering the profession.

AI has introduced another challenge.

The apprentice's ceiling is kind of the AI's floor.

At the same time, AI can potentially accelerate the acquisition of technical capabilities. A younger practitioner might acquire some of the raw skills of a journeyman considerably faster than previous generations.

But acquiring those skills isn't necessarily the same as acquiring the judgment to exercise them.

[Part of judgment](https://lnkd.in/p/gvY8r8FJ) is recognizing when the advice you're being given is bad advice. That becomes particularly important when working with a technology capable of presenting incorrect conclusions with considerable confidence.

Experienced human mentors can also give bad advice. But in a good mentoring relationship, the resulting mistake can become a shared experience, a shared burden, and a shared learning moment.

And the relationship isn't entirely about the development of the apprentice.

While developing [*New Beautiful Testing*](https://qameditations.com/blog/2026-04-30-the-new-beautiful-testing-teaser/), I engaged two younger contributors whose questions, enthusiasm, and critiques prompted me to reconsider how I communicated several concepts. Their contributions ultimately led to changes in the paper, including the introduction of graphics that hadn't previously existed.

Throughout my career, younger colleagues have brought skills I didn't possess, fresh perspectives, and sometimes an optimism and curiosity that can fade after you've been through a few too many professional cycles.

We talk extensively about what senior practitioners contribute to the development of their juniors. We probably spend considerably less time considering what those juniors contribute to the continued development of their seniors.

If we diminish the apprentice pipeline, we risk losing something at both ends of it.

## A Conversation Worth Having in 2027

I don't think the objective should be to slow technological innovation to match our existing verification capabilities. I'd much rather see us explore how we might strengthen those capabilities alongside it.

There are several conversations I think would be worth having as a professional community.

The first concerns the planning of automation. As the cost of generating tests continues to decline, should we be investing more of our attention in determining what is worth testing in the first place? Are we making sufficient distinctions between apparent variety and real dimensionality?

Another concerns the boundaries of autonomous testing. Structured charters, independent assertions, visibility into self-healing, and enforceable restrictions all strike me as promising approaches. But I'd be interested in hearing what others have found effective in practice, particularly when working with complex enterprise systems.

And then there's the question of what we do with the capacity AI gives us.

If we're saying yes to faster automation and greater operational efficiency, what are we potentially saying no to? Are we using that capacity to reduce testing debt, deepen our understanding of the applications we support, and develop our practitioners? Or are we simply removing that capacity from the organization?

I suspect the answers will vary considerably depending on the organization, its objectives, and the nature of the systems it supports.

One of the things I've wrestled with during 2026, both professionally and in my own business, is the ease with which AI can create the comforting illusion that you've achieved something.

You can generate hundreds of tests, dozens of documents, numerous reports, and an impressive amount of supporting material. You can be remarkably busy all day.

But what have you actually accomplished?

As we head into 2027, I'd be particularly interested in hearing from other practitioners.

Where have you seen AI genuinely improve your ability to establish software correctness? Where has it introduced new difficulties? Have you found ways to recover valuable testing activities that previously competed unsuccessfully for your time?

I'd be equally interested in hearing about experiences that run contrary to my own observations. Sometimes it's the counterexample that offers the first glimpse of a solution.

And what else should we be discussing that perhaps hasn't received enough attention?

AI has given us considerable leverage. How we use that leverage, and what we choose to preserve along the way, strikes me as one of the more important conversations our profession could be having in 2027.
