---
layout: post
title: "The Index, the Denominator, and the Closed Door"
date: 2027-01-01
description: "Cleaning the denominator does not fix the filter."
series: two-curves
series_part: 3
---

*A Tale of Two Lines, Part 3*

![Two glowing lines, one amber and one blue, run down a hallway toward a closed wooden door, with an open book on the floor beside them.](/images/uploads/two-lines-part-3-cover.jpg){: style="width:100%;height:auto;"}

I have been sitting on Part 3 longer than planned. It would be easy to blame the holidays, since Christmas and New Year's have had me running in ten directions, but that is not the real reason.

The truth is I have been writing and rewriting this piece offline in my notebook, and every early draft kept turning into my own version of Lincoln's "hot letters." I touched a nerve with this topic, mostly with myself. And every time I stepped back and read what I had put on the page, it sounded more like a rant than an argument.

This subject deserves better than a rant, and so do the people reading it. So I put the hot letters in the drawer, cooled off, and rebuilt the piece around a simple charter: **Explore where meaningful signals are being lost throughout the recruitment process, from the creation of job descriptions to the evaluation of candidates, using practitioner experiences, hiring discussions, research and a few simple experiments to investigate what our hiring dashboards may not be telling us.**

In Part 1A, I looked at what happens when an automated hiring screen reads the index of a candidate's career but misses the book. This time, I wanted to take a step back and investigate the system surrounding that screen.

Here is Part 3.

## Cleaning the Denominator Does Not Fix the Filter

In a recent LinkedIn discussion about the effectiveness of cold applications, I understood a recruiting leader at Zapier to be making the point that strong candidates still have a reasonable chance of receiving consideration.

An AI résumé-tool founder participating in the discussion made an argument about the denominator. Automated applications were flooding the queue. Remove the noise, and the numbers would improve.

I actually applied to Zapier myself. The position was a technical solutions role involving demonstrations, proofs of concept and working with enterprise customers. In other words, much of what I have done throughout my professional career. Add to that my experience with workflow automation platforms, including Zapier, Make and n8n, and I considered it a particularly good match.

I never heard a word back.

I didn't necessarily expect an interview, but I did expect an acknowledgment. For a company whose business is workflow automation, automating a simple confirmation that an application had been received didn't seem like an unreasonable expectation.

In fact, Zapier's own published [commitment to applicants](https://zapier.com/jobs/our-commitment-to-applicants) states that applicants receive a confirmation email and that people review every application rather than automating the review itself.

I checked my email thoroughly, including my spam folder. Nothing.

Now, a stated policy and actual practice are two different things. My experience doesn't tell me how frequently that discrepancy occurs, but it does tell me that I was left with no idea whether my application had been reviewed, rejected or simply disappeared somewhere in the process.

I understand the denominator argument. Unqualified and automated applications consume resources that could otherwise be spent evaluating legitimate candidates. Cleaning up that noise would help.

But cleaning the denominator does not fix the filter.

Last time, I asked whether we were checking the right things. This time, I began wondering what else the process might be preventing us from seeing. And the more I thought about it, the more I wondered where all that noise was coming from in the first place.

## Who Is Generating the Noise?

I've had an opportunity to look at job advertisements from three different perspectives over the course of my career: as someone seeking employment, as an executive looking to hire, and as someone looking for prospective customers.

One of my more productive lead generation techniques, going all the way back to the Sunday help wanted advertisements, was looking at who was hiring.

If a company was suddenly looking for several people with experience in a particular technology, that told me something. They might be growing, investing in a new system or struggling to find enough people to accomplish something. There might be an opportunity to help them with a product or a service, even if it was just a stopgap while they continued looking for permanent employees.

The job advertisement contained useful business intelligence.

I find that considerably more difficult today.

Imagine reading an advertisement for someone with deep experience in SmartBear TestComplete to test a customized SAP environment. Even if you weren't looking for a job, you would have learned something about that company's technology and potentially its business needs.

Now imagine an advertisement seeking experience with Selenium, Playwright, Cypress, SmartBear or Tosca, to test enterprise systems such as Oracle, SAP, Salesforce or Workday.

What have you actually learned about the company's needs?

Perhaps they genuinely consider those technologies interchangeable. Perhaps they are looking for someone with transferable skills rather than specific product experience, something I often did when hiring people myself.

Or perhaps nobody has taken the time to establish which of those qualifications are actually necessary.

As a prospective applicant, I have no way of knowing.

In Part 1, I wondered whether some of the problem was already encoded into the job description itself. I decided to explore that possibility with a simple experiment.

I asked Grok to pretend it was an HR recruiter and put together a LinkedIn job advertisement for an experienced QA engineer. I deliberately provided very little information about what I actually needed.

What I got back was a perfectly respectable-looking job advertisement. Testing principles, automation frameworks, SQL, API testing, Agile practices, analytical ability and communication skills.

But something caught my attention.

I hadn't mentioned automation.

I hadn't told Grok what kind of applications we were testing, whether we were primarily doing manual or automated testing, or whether we even had an existing automation infrastructure.

Nevertheless, it specified experience building and maintaining automation frameworks, naming Selenium, Playwright and Cypress as examples.

There are certainly plenty of QA positions for which those would be entirely reasonable requirements. But what if I was looking for someone to conduct exploratory testing? What if we were testing SAP using Opkey? What if the problem I needed to solve had very little to do with automation?

The technological qualifications were considerably more specific than the broader quality and judgment capabilities.

And I hadn't described a single quality problem I needed this person to solve.

It turns out you don't even need to open a separate AI tool to do this. Workday's recruiting documentation describes reusable job profiles containing skills and qualifications that can populate positions. It also describes an optional AI feature for generating job descriptions from existing requisition information.

There is nothing inherently wrong with either capability. Templates and AI can save considerable administrative effort.

But somewhere between a busy engineering manager identifying a staffing need and a busy recruiter evaluating an applicant, someone needs to determine whether those requirements make sense.

Otherwise, we may be generating some of the noise ourselves.

## What the Data Says: Adversarial Hiring

Arjun Ramani and Whitney Zhang's December 7, 2026 job market paper, *Adversarial Hiring*, draws on data covering nearly 10,000 companies representing approximately 12 percent of U.S. employment.

Their research examines what happens when technology changes the usefulness of the evidence employers traditionally rely upon when making hiring decisions.

Generative AI makes it easier for applicants to produce polished résumés. But the researchers found that AI-assisted modifications to résumé text can also reduce its usefulness as a predictor of worker outcomes.

In entry-level hiring, particularly in occupations where alternative indicators of competence are limited, employers responded by relying more heavily on referrals, credentials and previous experience, conducting more intensive interviews and reducing hiring.

Those findings are particularly interesting in light of the distinctions I have made in previous articles between apprentices, journeymen and masters.

If AI's floor increasingly approaches the apprentice's ceiling, what happens to the apprentice?

And if employers respond by demanding experience for positions that were previously considered entry-level, what happens to the journeyman? Are we creating a market for journeyman capabilities at apprentice prices? And where does that leave the more experienced practitioner?

The paper doesn't answer all those questions. They remain hypotheses on my part, informed more by practitioner conversations and personal observations than by hard data.

Interestingly, the researchers also found that an earlier generation of automated assessments that improved the quality of hiring signals could produce beneficial results.

So the problem isn't necessarily automation.

It's whether the automation improves or degrades the evidence upon which decisions are being made.

An applicant uses AI to generate a résumé in response to a job description that might itself have been generated by AI or inherited from a template. The employer may then use automated screening to determine how closely one matches the other.

At a certain point, the whole process starts to resemble a book club where nobody has read the book. Half the room has read an AI summary, the other half has skimmed the index, and everyone shows up expecting to have an intelligent discussion.

## The Closed Door

There is another population that never appears in the recruitment denominator at all.

I spoke recently with an experienced colleague who had been laid off. He asked not to go on record, which I understand.

After a series of frustrating experiences, he had effectively stopped considering small and midsize software companies, EdTech and FinTech organizations. Instead, he was concentrating his efforts on large organizations, government contractors and established financial institutions.

Whether his assessment of those employers was entirely fair isn't really the point. His experiences had changed his behavior.

He had decided that applying to certain types of companies was no longer worth the effort.

How would those companies know that?

They couldn't reject his résumé because they never received it. They couldn't measure his conversion to an interview because he never entered the recruitment funnel. They might never know that someone with his experience was available in the first place.

And the standard advice to get around the recruitment portal is becoming more complicated as well.

*Pick up the phone. Network. Make an introduction.*

I've recently been trying to reconnect with former colleagues with whom I worked closely on education-related projects. People with whom I had good professional relationships.

Almost nobody answers the phone. Calls go to voicemail. LinkedIn messages may sit unread because the person who created a profile several years ago doesn't necessarily use LinkedIn regularly today.

I don't take those experiences personally. I screen calls too.

But consider what we have done. We have created more ways to communicate, while simultaneously building defensive mechanisms around virtually every one of them.

The doors aren't necessarily permanently locked. They are just considerably harder to get through.

And none of this is particularly apparent when looking at the performance of a recruitment funnel.

## The Comforting View from 30,000 Feet

There is a similar problem when we step back and look at the broader labor market.

Consider the headline unemployment rate. Someone who stops actively seeking employment generally leaves the population classified as unemployed. That doesn't mean they found employment or no longer need it. The measurement itself may be perfectly correct, but it doesn't tell the whole story.

Researchers at Yale's Budget Lab have found little evidence so far of broad employment and wage effects attributable to AI using their occupational-exposure analysis.

The researchers themselves acknowledge limitations in their data, including the difficulty of examining smaller workforce segments. They specifically note that effects concentrated within a narrow portion of the workforce may require other datasets and research designs to identify them.

That is an important qualification.

But how often do those qualifications survive the journey from an academic paper to a news headline, a political discussion or a LinkedIn comment?

There is a considerable difference between saying that we haven't established a broad economic effect and saying that there isn't a problem.

There is also a distinction between jobs eliminated because AI can perform their functions and jobs potentially eliminated to free up resources for investment in AI. These are different mechanisms, and establishing the extent of either requires evidence.

My concern is that the prevailing wisdom can become considerably more definitive than the research upon which it is supposedly based.

We need to be careful not to ask a measurement to answer a question it wasn't designed to answer, particularly when the answer provides us with a comforting reason to stop investigating.

That applies to economic research, recruitment dashboards and, as we have discussed previously in this series, software testing.

## Where the Two Lines Meet

What continues to concern me is the number of advertisements for QA engineers and QA analysts that read like wish lists for SDETs.

Frameworks, pipelines, scripting, Selenium, Playwright, Cypress.

All legitimate skills. But where are the requirements for exploratory testing? Understanding complex business workflows? Investigating unfamiliar problems? Recognizing the limits of the available evidence? Exercising judgment when nobody has supplied a definitive expected result?

The premise of this series is that the relative importance of these capabilities is changing.

AI is becoming increasingly capable of generating test scripts, manipulating data, searching log files and performing many of the technical activities that dominate these job descriptions. These are the capabilities associated with Curve 2, or Line Two. What about the domain knowledge and human judgment on Curve 1, or Line One?

Yet we continue to place considerable emphasis on those increasingly automatable activities when hiring QA practitioners.

If we define the QA profession primarily in terms of work that AI is becoming increasingly capable of performing, should we really be surprised when someone eventually looks at the department and asks why we still need QA?

We may be contributing to that conclusion through the very people we choose to hire and the work we assign them.

Cleaning up the denominator may make recruitment more efficient. Better automation may make the screening process faster.

But unless somebody has reconsidered what the organization actually needs, we could just become more efficient at hiring for the wrong line.

So what would a recruitment process designed to recognize the capabilities on the other line actually look like?

Perhaps it's time somebody read the book.

---

### References

- Arjun Ramani and Whitney Zhang, [*Adversarial Hiring*](https://arjunramani.com/files/adversarial-hiring.pdf), December 2026.
- Yale's Budget Lab, [*What We Do and Don't Know About How AI is Affecting the Labor Market*](https://budgetlab.yale.edu/research/what-we-do-and-dont-know-about-how-ai-affecting-labor-market).
- Zapier, [Our Commitment to Applicants](https://zapier.com/jobs/our-commitment-to-applicants).
- Workday Education, [Job Requisition Components](https://doc.workday.com/workday-education/en-us/course-manuals/recruiting-for-administrators/job-requisition-components.html?toc=2) and [Job Requisitions](https://doc.workday.com/workday-education/en-us/course-manuals/recruiting-for-administrators/job-requisitions.html?toc=3).
- U.S. Bureau of Labor Statistics, [Current Population Survey: Concepts and Definitions](https://www.bls.gov/cps/definitions.htm).
