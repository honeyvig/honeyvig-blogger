# Fostering An Accessibility Culture

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-06-16T05:53:00.000-07:00
- **Last updated:** 2025-06-16T05:53:37.367-07:00
- **Labels:** Accessibility, UX, Web Design
- **Original article:** [https://honeyvig.blogspot.com/2025/06/fostering-accessibility-culture.html](https://honeyvig.blogspot.com/2025/06/fostering-accessibility-culture.html)
- **Blogger post ID:** `5761226298151376665`

---

Building
 an accessibility culture isn’t easy, and there’s no clear playbook. But
 Dani offers insights from his own journey, where small, consistent
habits made a big difference.

A year ago, I learned
that my role as an accessibility engineer was at risk of redundancy. It
was a tough moment, both professionally and personally. For quite some
time, my mind raced with guilt, self-doubt, plain sadness… But as I sat
with these emotions, I found one line of thought that felt productive:
reflection. What did I do well? What could I have done better? What did I
 learn?

Looking back, I realized that as part of a small team in a
 massive organization, we focused on a long-term goal that we also
believed was the most effective and sustainable path: gradually shaping
the organization’s culture to embrace accessibility.

Around the same time, I started listening to [“Atomic Habits” by James Clear](https://jamesclear.com/atomic-habits).
 The connection was immediate. Habits and culture are tightly linked
concepts, and fostering an accessibility culture was really about **embedding accessibility habits into everyone’s processes**.
 That’s what we focused on. It took us time (and plenty of trial and
error) to figure this out, and while there’s no definitive playbook for
creating an accessibility program at a large organization, I thought it
might help others if I shared my experiences.

**Before we dive in, here’s a quick note**: *This
 is purely my personal perspective, and you’ll find a bias towards
culture and action in big organizations. I’m not speaking on behalf of
any employer, past or present. The progress we made was thanks to the
incredible efforts of every member of the team and beyond. I hope these
reflections resonate with those looking to foster an accessibility
culture at their own companies.*

## Goals Vs. Systems

To
 effectively shape habits, it’s crucial to focus on systems and
processes (who we want to become) rather than obsessing over a final
goal (or what we want to achieve). This perspective is especially
relevant in accessibility.

Take the goal of making your app
accessible. If you focus solely on achieving compliance without changing
 your systems (embedding accessibility into processes and culture),
progress will be temporary.

For example, you might request an
accessibility audit and fix the flagged issues to achieve compliance.
While this can provide “quick” results, it’s often a short-lived
solution.

Software evolves constantly: features are rewritten, old
 code is removed, and new functionality is added. Without an underlying
system in place, accessibility issues can quickly resurface. Worse, this
 approach may reinforce the idea that accessibility is something
external, checked by someone else, and fixed only when flagged. Not to
mention that [it becomes increasingly expensive the later accessibility issues are addressed in the process](https://www.browserstack.com/guide/what-is-shift-left-testing).
 It can also feel demoralizing when accessibility becomes synonymous
with a long list of last-minute tickets when you are busiest.

[![A graph showing a relative cost to fix bugs based on time of detection](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/fostering-accessibility-culture/bug-fix-cost.jpg)](https://files.smashing.media/articles/fostering-accessibility-culture/bug-fix-cost.jpg)Image source: [BrowserStack](https://www.browserstack.com/guide/what-is-shift-left-testing). ([Large preview](https://files.smashing.media/articles/fostering-accessibility-culture/bug-fix-cost.jpg))

Despite this, companies constantly focus on the goal rather than the systems.

“Accessibility is both a state and a practice.”

— Sommer Panage, SwiftTO talk, “[Building Accessibility into Your Company, Team, and Culture](https://youtu.be/sb_fhIa3PKg?si=YUKpoxB31-yhv7yD)”

I’ll
 take the liberty of tweaking that to an aspirational state. Without
recognizing the importance of the practice, any progress made is at risk
 of regression.

Instead, I encourage organizations to focus on
building habits and embedding good accessibility practices into their
workflows. A strong system not only ensures lasting progress but also
fosters a culture where accessibility becomes second nature.

## What Is Your Actual Goal?

That doesn’t mean goals are useless — they’re very effective in setting up direction.

In
 my team, we often said (only half-jokingly) that our ultimate goal was
to put ourselves out of a job. This mindset reflects an important
principle: **accessibility is a cross-organizational responsibility**, not the task of a single person or team.

That’s
 why, in my opinion, focusing solely on compliance rather than culture
transformation (or prioritizing the “state” of accessibility over the
“practice”) is a flawed strategy.

The real goal should be to build **a user-centric culture**
 where accessibility is embedded in every workflow, decision, and
process. By doing so, companies can create products where accessibility
is not about checking boxes and closing tickets but delivering **meaningful and inclusive experiences** to all users.

## How Do We Get There?

Different
 companies (of various sizes, structures, and cultures) will approach
accessibility differently, depending on where they are in their journey.
 I still have to meet, though, an accessibility team that ever felt they
 had enough resources. This makes careful resource allocation a
cornerstone of your strategy. And while there’s no one-size-fits-all
solution, shifting left (addressing issues earlier in the development
process) tends to be the most effective approach in most cases.

### Design Systems

If
 your company has a design system, partnering with the team that owns it
 can be one of your biggest wins. Fixing a single component used across
dozens of places improves the experience everywhere it’s used. This
approach scales beautifully.

Involvement
 in foundational decisions and discussions, like choosing color
palettes, typography, and component interactions, and so on, can also be
 very valuable. Contributing to documentation and guidelines tailored to
 accessibility can help teams across the organization make informed
decisions.

For a deeper dive, I recommend Feli Bernutz’s excellent talk, “[Designing APIs: How to Ensure Accessibility in Design Systems](https://youtu.be/tHYtjAXnQcI?si=FpkSxJ3QQ86aaOu6).”

### Community Building

It
 is worth repeating, you’ll need as many allies as possible. The more
limited your resources, the more important this becomes. Something as
simple as a Slack channel that becomes a safe space where people can ask
 questions and share tips can go a long way. Other ideas include
lunch-and-learns, regular meetups, office hours, or building a more
formal champions network. And, very importantly, it is about finding
ways of recognising and celebrating wins and everyone’s good work.

If you’re exploring this, I highly recommend joining the [Champions of Accessibility Network (CAN) group](https://www.linkedin.com/groups/12499821/). It’s a great way to learn and connect with others who are passionate about accessibility.

### Education

Education is key for scaling accessibility efforts. While not everyone needs to be an expert, **we should strive for everyone to know the basics**.
 Repeatedly raising basic issues like missing accessibility labels,
small target sizes, poor color contrast, and so on, can’t be productive.

Consider
 periodic training for different roles (PMs, designers, engineers…),
embedding accessibility into onboarding sessions and documentation.
You’ll need to find what works for you.

At Spotify, I found onboarding sessions for designers highly effective, as most features start with design. [A Deque case study found that 67% of automatically detectable accessibility issues originate with design](https://www.deque.com/blog/auditing-design-systems-for-accessibility/#design-should-consider-accessibility), reinforcing the importance of this approach. If your company has an education or training programme, partner with them. [At Spotify, they were our biggest allies](https://makeitfable.com/article/how-to-scale-accessibility-knowledge-from-experts-at-spotify/). They’ll help you get it right.

### Automation

Everything
 that can be automated should eventually be automated. We know there’s
already a lot on your plate, and automation should help lighten the
load. This is especially true in larger organizations, where it can help
 scale efforts more efficiently. However, automated accessibility checks
 are not the silver bullet some might hope for.

One key issue is
viewing automation as the solution rather than a safety net. Some
companies claim automated tools catch as much as [57% of all issues](https://www.deque.com/automated-accessibility-testing-coverage/) or even [80% of issues by volume](https://accessibility.deque.com/hubfs/Semi-Automated-Accessibility-Testing-Coverage-Report.pdf)
 (PDF), though it is widely accepted that the figure is about 30%.
Native mobile apps present greater challenges, making it likely that the
 real number is significantly lower for iOS and Android. These tools,
and the high expectations around them, can create a false sense of
security or reduce efforts to merely appease an automated tool of
choice.

[Automation
 doesn’t (and shouldn’t) replace intentionality. We should aim to
deliver great accessible experiences from the start rather than wait for
 a tool to flag issues after the fact.](https://twitter.com/share?text=%0aAutomation%20doesn%e2%80%99t%20%28and%20shouldn%e2%80%99t%29%20replace%20intentionality.%20We%20should%20aim%20to%20deliver%20great%20accessible%20experiences%20from%20the%20start%20rather%20than%20wait%20for%20a%20tool%20to%20flag%20issues%20after%20the%20fact.%0a&url=https://smashingmagazine.com%2f2025%2f04%2ffostering-accessibility-culture%2f)

“

Whether
 your focus is on compliance or customer satisfaction, manual testing
remains an essential part of the process. Whenever possible, you should
also be testing with real users.

For me, the greatest value of automation is in **catching basic regressions before release** and serving as **a gentle nudge**
 to developers, reminding them to consider accessibility more
thoughtfully. Ideally, they don’t just fix an issue and move on but take
 a moment to reflect:

- How did this issue arise in the first place?

- Did we consider accessibility during development?

- Did we skip manual testing with a screen reader?

When
 it comes to shaping habits, the environment matters. A strong
accessibility culture isn’t built on willpower alone. It thrives on
systems that encourage good practices and make bad ones harder to fall
into. Nudges like automated checks, documentation, and proactive
education are invaluable for keeping accessibility at the top of the
mind.

### Remediation

I
 won’t lie; the moment I was first told my new job was to work on
accessibility, I immediately jumped in, doing what I knew best, trying
to fix as many issues as possible myself. While rewarding at first, this
 approach isn’t scalable in larger organizations. It can quickly lead to
 burnout. It also sets an expectation within the company that it’s your
team’s responsibility to get it done, an expectation that becomes
increasingly difficult to reset as time goes on.

Not saying you shouldn’t be hands-on, though! But you need to be **strategic**.
 Try to focus on supporting teams with complex issues, pair programming
with colleagues, code reviews, or implementing cross-app improvements,
ideally in partnership with the design system teams. This way, your
efforts can have a broader impact.

### Auditing

Accessibility
 audits are another tool in your toolbox. Audits can be valuable but are
 often overused. They’re most effective after teams have done their best
 to make the product accessible, serving as **a validation step rather than the starting point**.
 After all, how useful is an audit if a significant portion of the
flagged issues are basic problems that automated tools could have
detected?

Alternatively, audits might help when you need quick
results but don’t have the time or resources to upskill your workforce
in time for a timely and necessary remediation.

While audits have
their place and, as mentioned, can be valuable in certain situations, I
wouldn’t rely on them to be the cornerstone of your strategy.

### And So Much More

​​Try
 to find what works for your team, and, most importantly, adapt as
circumstances change. Beyond the strategies mentioned, you might explore
 other initiatives:

- Collecting accessibility metrics,

- Conducting user research and testing,

- Improving procurement practices,

- Ensuring accessible content and communications,

- Supporting accessible hiring, workplace platforms, and tools.

It
 doesn’t mean one area of action is more important than another.
Actually, in my view, one of the biggest reasons cultural change around
accessibility takes longer than other areas is the **lack of diversity in the workforce**. Contributing to lines of action to address this issue might not be as immediately obvious as others.

[The industry hasn’t done enough to hire people with disabilities](https://www.bcs.org/policy-and-influence/equity-diversity-and-inclusion/bcs-diversity-report-2023-disability/disability-and-it-employment/),
 leaving them underrepresented in building products that truly work for
them. Worse yet, they face more barriers in the hiring process. And even
 when they do get hired, they may find that the tools meant to enable us
 to do our work and be productive don’t work for them.

The key is
to identify and lay out your areas of action first, then prioritize
strategically while staying flexible as circumstances evolve. A
thoughtful, adaptive approach ensures that no matter the challenge, your
 efforts remain impactful, avoiding stretching your team too thin and
losing focus.

## Valley Of Despair

Here’s the truth that everyone working in accessibility inevitably and unfortunately faces sooner rather than later: **accessibility done right, as we’ve seen so far, takes time**.
 And that goes against the “move fast and break things” culture of quick
 results and short-termism that many companies still follow, even if
they won’t openly admit it.

The slow-cooking nature of the process
 can, therefore, work against us. Being patient and trusting that small
changes will aggregate and compound over time is incredibly challenging
and sometimes nerve-racking. On top of that, if there’s a misalignment
with leadership about what the ultimate goal is, or if there’s pressure
to deliver quick results, it’s easy to feel like throwing in the towel,
or worse, to experience burnout.

Unfortunately, burnout is an all-too-common issue in the accessibility community.

If you’d like to learn more about it, I highly recommend Shell Little’s talk, “[The Accessibility to Burnout Pipeline](https://www.youtube.com/watch?v=5gs54WDVBIw).”

In those moments of doubt, it is useful to remember the [quote embraced by the San Antonio Spurs NBA team, originally from social reformer Jacob Riis](https://www.cbssports.com/nba/news/nba-finals-a-rock-hammer-and-cracking-of-spurs-majesty-in-game-7/):

“When
 nothing seems to help, I go and look at a stonecutter hammering away at
 his rock perhaps a hundred times without as much as a crack showing in
it. Yet at the hundred and first blow it will split in two, and I know
it was not that blow that did it — but all that had gone before.”

— Jacob Riis

This
 serves as a powerful reminder that every small effort contributes to
the eventual breakthrough, even when progress feels invisible.

## An Uncomfortable Truth

Top-down
 approaches are easier, and yet, most accessibility initiatives start
from the bottom. For a sustainable strategy, however, you’ll need both.
If necessary, you’ll have to get buy-in from leadership or risk feeling
like you’re constantly swimming upstream. Surprisingly, this is often
harder than it seems. This topic could easily be an article on its own,
but Vitaly Friedman offers some useful pointers in his piece “[How To Make A Strong Case For Accessibility](https://www.smashingmagazine.com/2024/06/how-make-strong-case-accessibility/).”

In my experience, **leadership buy-in is crucial to fostering an accessibility culture**.
 Leaders often want to see how accessibility impacts the bottom line and
 whether investing in it is profitable. The hardest part is getting
started, so if you can make a convincing case this way, do it.

I once watched a talk by [Dave Dame](https://www.linkedin.com/in/daviddame?miniProfileUrn=urn%3Ali%3Afsd_profile%3AACoAAAA5GpQBnIE99fhtGBHhwX8OG8mUW2SqBaI&lipi=urn%3Ali%3Apage%3Ad_flagship3_detail_base%3Bhd0Q7%2BvrQGKtdxtNjXHe6w%3D%3D)
 titled “Stakeholders Agree That Accessibility Is Important, But That
Does Not Mean They Will Invest In Accessibility.” He made an excellent
point: You may need to speak the business language to get their
attention. As Dave put it, “[I have Cerebral Palsy, but my money doesn’t](https://www.linkedin.com/posts/daviddame_accessibility-activity-7291902787003551745-ZUDt?utm_source=share&utm_medium=member_desktop&rcm=ACoAAAddFqsBZwIBQzaaJzWCPkPlL5CFAxXi5Rc).”

There is also [data out there suggesting that accessibility can be a worthwhile investment](https://hdsunflower.com/uk/insights/post/who-is-purple).

[![Inforgraphic showing stats of the Purple pound](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/fostering-accessibility-culture/inforgraphic-showing-stats-purple-pound.jpg)](https://files.smashing.media/articles/fostering-accessibility-culture/inforgraphic-showing-stats-purple-pound.jpg)Image source: [Hidden Disabilities Sunflower](https://hdsunflower.com/uk/insights/post/who-is-purple). ([Large preview](https://files.smashing.media/articles/fostering-accessibility-culture/inforgraphic-showing-stats-purple-pound.jpg))

Still, I would encourage everyone to strive to change that mindset.

[Doing
 accessibility for economic or legal reasons is valid, but it can lead
to perverse incentives, where the bare minimum and compliance become the
 strategy, or where teams constantly need to prove their return on
investment.](https://twitter.com/share?text=%0aDoing%20accessibility%20for%20economic%20or%20legal%20reasons%20is%20valid,%20but%20it%20can%20lead%20to%20perverse%20incentives,%20where%20the%20bare%20minimum%20and%20compliance%20become%20the%20strategy,%20or%20where%20teams%20constantly%20need%20to%20prove%20their%20return%20on%20investment.%0a&url=https://smashingmagazine.com%2f2025%2f04%2ffostering-accessibility-culture%2f)

“

It
 is better to do it for the “wrong” reasons than not to do it at all.
But ultimately, those aren’t the reasons we should be doing it.

The “[13 Letters](https://www.bemyeyes.com/podcasts/who-invented-voiceover/)”
 podcast opened with an incredibly interesting two-part episode
featuring Mike Shebanek. In it, Mike explains how Apple eventually
renewed its commitment to accessibility because, in the state of Maine,
schools were providing Macs and needed a screen reader for students who
required one. It seems like a somewhat business-driven decision. But
years later, Tim Cook famously stated, “[When we work on making our devices accessible by the blind, I don’t consider the bloody ROI.](https://www.forbes.com/sites/stevedenning/2014/03/07/why-tim-cook-doesnt-care-about-the-bloody-roi/)” He also remarked, “[Accessibility rights are human rights.](https://x.com/tim_cook/status/624584736862679040)”

That’s
 the mindset I wish more CEOs and leaders had. It is a story of how a
change of mindset from “we have to do it” to “it is a core part of what
we do” leads to a lasting and successful accessibility culture. Going
beyond the bare minimum, Apple has become a leader in accessibility. An
innovative company that consistently makes products more accessible and
pushes the entire industry forward.

## The Good News

Once
 good habits are established, they tend to stick around. When I was let
go, some people (I’m sure trying to comfort me) said the accessibility
of the app would quickly regress and that the company would soon realize
 their mistake. Unexpectedly for them, I responded that I actually hoped
 it wouldn’t regress anytime soon. That, to me, would be the sign that I
 had done my job well.

And honestly, I felt confident it wouldn’t.
 Incredible people with deep knowledge and a passion for accessibility
and building high-quality products stayed at the company. I knew the app
 was in good hands.

But it’s important not to fall into complacency. Cultures can be taken for granted, but they need constant **nurturing** and **protection**.
 A company that hires too fast, undergoes a major layoff, gets acquired,
 experiences high turnover, or sees changes in leadership or priorities…
 Any of these can pretty quickly destabilize something that took years
to build.

## Wrapping Up

This
 might not be your experience, and what we did may not work for you, but
 I hope you find this insight useful. I have, as they say, strong
opinions, but loosely held. So I’m looking forward to knowing what you
think and learning about your experiences too.

There’s no easy way
 or silver bullet! It’s actually very hard! The odds are against you.
And we tend to constantly be puzzled about why the world is against us
doing something that seems so obviously the right thing to do: to invite
 and include as many people as possible to use your product, to remove
barriers, to avoid exclusion. It is important to talk about **exclusion**, too, when we talk about accessibility.

“Even
 though we were all talking about inclusion, we each had a different
understanding of that word. Exclusion, on the other hand, is unanimously
 understood as being left out (...) Once we learn how to recognize
exclusion, we can begin to see where a product or experience that works
well for some might have barriers for someone else. Recognizing
exclusion sparks a new kind of creativity on how a solution can be
better.”

— [Kat Holmes](https://www.campaignlive.com/article/recognizing-exclusion-key-inclusive-design-conversation-kat-holmes/1488872)

Something
 that might help: always assume goodwill and try to meet people where
they are. I need to remind myself of this quite often.

“It
 is all about understanding where people are, meeting them where they’re
 at (...) People want to fundamentally do the right thing (...) They
might not know what they don’t know (...) It might mean stepping back
and going to the fundamentals (...) I know some people get frustrated
about having to re-explain accessibility over and over again, but I
believe that if we are not willing to do that, then how are we gonna
change the hearts and minds of people?”

— [Jennison Asuncion](https://www.linkedin.com/posts/bencongleton_ndeam-goodjobsforall-inclusionworks-activity-7257013809737789440-CRwS?utm_source=share&utm_medium=member_desktop&rcm=ACoAAAddFqsBZwIBQzaaJzWCPkPlL5CFAxXi5Rc)

I’d encourage you to:

- If you haven’t, just start. No matter what.

- Play the long game, and focus more on systems and processes than just goals.

- Build
 a network: rally allies around you and secure buy-in from leadership by
 showing that accessibility is not extra work; if considered after the
fact, they’re actually missed steps.

- Shift left and be strategic: reflect on where your limited resources can have the biggest, most lasting impact.

- Be persistent. Be resilient.

But
 honestly, anything you can do is progress. And progress is all we need,
 just for things to be a little better every day. Your job is incredibly
 important. Thanks for all you do!

Accessibility: This is the way!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
