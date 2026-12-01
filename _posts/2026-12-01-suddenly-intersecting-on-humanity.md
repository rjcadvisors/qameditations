---
layout: post
title: "Suddenly Intersecting on Humanity"
date: 2026-12-01
description: "I tested my own profile against several hiring platforms, and the matchers read the index but missed the book."
series: two-curves
series_part: 1.5
---

*Two Lines, Part 1A*

Last week, I watched an AI hiring screen misread decades of enterprise QA architecture in seconds.

Before moving on to Part 2 of the Two Lines series, I wanted to shine a spotlight on a thread that broke out in the comments and feedback from Part 1. Those insights were too important to stay buried in a reply chain.

Jim Hazen, an Automation Architect with 30+ years of experience, brought up the quiet part of senior tech hiring out loud: how the length of a practitioner’s track record can get treated as a liability instead of an asset. It got me wondering what happens before a human recruiter ever lays eyes on a resume. What does the automated gatekeeper actually see when it looks at a senior practitioner?

Between Jim’s comment, videos circulating on the exact same struggle, and a passage I had just read in a book (more on that in a minute), I started wondering if I was just experiencing the Baader-Meinhof effect... noticing a pattern everywhere simply because it was top of mind.

So I did what any tester does when they suspect a touch of confirmation bias: I ran an experiment.

I tested my profile against multiple live job listings across several platforms. In each case, I looked for roles that reflected my last three enterprise engagements: multi-module workflows, complex test data configuration, regulatory audit traceability, and performance validation for large complex systems.

On paper, those reqs were practically blueprints of my career. Across the board, the automated matchers told a very different story.

The funniest result? The single role the algorithm scored as a near-perfect match and recommended for me voluntarily was actually a sales position. It keyed off my Salesforce experience along with jobs I held in the 1990s. The funny thing is, my experience with Salesforce is from testing it, not selling with it. Meanwhile, when I checked a Sr. QA Automation Engineer posting that mirrored my current architecture work, the platform flagged me as a "low match" (3 out of 7 required qualifications) and politely suggested I "look for jobs that are a closer fit" for my skills and experience.

Looking closer at the breakdown exposed three symptoms of a broken screening oracle:

1. Literal strings beat real architecture: Because my profile did not repeat the exact phrases "multi-module QA frameworks" or "configuring test data," the parser scored both as missing, even though architecting regression suites across line of business systems is the literal definition of both.

2. Siloed data creates blind spots: The same page recognized my professional connections at the company, including colleagues who held the exact same credentials from the same provider, yet placed a question mark next to those qualifications in my own profile two scrolls higher. It even flagged me for lacking familiarity with application modernization programs while listing one of my former enterprise partners, a specialist in that very work, as a direct competitor.

3. Pre-emptive discouragement does the rest: Before a human recruiter ever evaluates a candidate, the automated nudge tries to talk qualified practitioners out of clicking Apply, while tempting everyone else to stuff their profiles with unnatural keywords just to satisfy a literal parser.

The system read the index but misunderstood the book.

Recruiter and career strategist Bryan Creely ("A Life After Layoff") has been pointing out from the hiring side of the desk how automated knock-out filters and rigid keyword matching reject strong candidates minutes after they apply. Looking at that same failure through a quality engineering lens, what he is describing is a classic Oracle failure: the system is grading surface strings instead of underlying capability.

It would be easy to stop right there and blame the whole mess on clumsy keyword matching. Still, if we are going to treat this like an honest systems diagnosis, we have to ask a harder question: is there a reason organizations filter out deep experience on purpose?

So back to the book I mentioned above... In "Signals and Levers", Elisabeth Hendrickson and Joel Tosi note, almost in passing, how a senior developer can struggle to fit into a new environment when they walk in assuming that what worked at their last company will automatically work at the next one. That is a genuine blind spot. Every organization has its own constraints, vocabulary, and regulatory reality, and trying to copy-paste an old playbook into a new system rarely ends well. Hendrickson's rallying cry of "more testing is not necessarily better testing" is a not so distant cousin of more experience is not necessarily better experience.

The problem is that hiring filters can turn that legitimate concern into a blanket assumption. After getting burned once by someone who was rigid and set in their ways, organizations start treating deep experience itself as the red flag. Instead of screening for diagnostic judgment... the ability to read a new system before prescribing a fix... the filter assumes every seasoned practitioner brings dogmatic baggage. It throws out the exact adaptability earned across ten different environments just to avoid the friction of someone who might challenge the status quo.

Zoom out, and you see why this matters far beyond one job posting. In "The Digitalist Papers, Volume 2", the authors describe something aggregate predictions about AI displacement tend to miss: the same AI tools act as a force multiplier for seasoned practitioners who already possess Curve 1 domain judgment, while automating away the routine work through which junior practitioners traditionally developed their expertise.

When automated hiring screens optimize purely for narrow Curve 2 keyword strings, organizations get caught in a self-inflicted squeeze from both ends: they cut the lower rungs of the learning ladder where junior engineers build foundational mastery, while filtering out the Curve 1 veterans who already know how systems break in the wild.

For years, we have talked about human craft and automated tools as two separate curves running side by side. Right now, those two lines are suddenly intersecting on humanity... on who gets a foot on the first rung of a career, who gets screened out before a human ever reads their name, and whether we still value judgment over keyword strings.

The answer is not abandoning automation in hiring, nor is it pretending every senior candidate is automatically the right fit. It is fixing the oracle. Hire for foundational mastery and diagnostic judgment, not literal tool wrappers, and stop letting a three-second keyword check answer for the candidate before a real conversation ever begins.

Next up in Part 2, we will look at an old engineering trick for reasoning against systems and why human judgment still beats raw probability metrics when the stakes are real.
