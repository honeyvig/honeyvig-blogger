# How Smashing Magazine Uses TinaCMS To Manage An Editorial Workflow

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-09-23T09:05:00.000-07:00
- **Last updated:** 2024-09-04T22:03:13.211-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/09/how-smashing-magazine-uses-tinacms-to.html](https://honeyvig.blogspot.com/2023/09/how-smashing-magazine-uses-tinacms-to.html)
- **Blogger post ID:** `412830394774087435`

---

In
 2019, Smashing Magazine adopted a static site architecture, resulting
in a 6× improvement in page speed but sacrificing some writing and
editing bells and whistles that come with a bona fide content management
 system. Now, with the recent integration of TinaCMS, Smashing Magazine
enjoys the best of both worlds — the performance benefits of static
assets and the writing experience that helps streamline the editing
process. This article is a peek behind the curtain of how content is
managed here at Smashing Magazine. In it, you’ll get a tour of an
article’s full lifecycle, from a basic outline to the sort of thing
you’re reading right this second.

Smashing Magazine is
 drastically different today than it was just a few years ago, and you
may not have even noticed. That’s how it often is with back-end
development — the complete architecture changes, yet the front end you
see is still very much the same.

You may recall this site was powered by WordPress up until 2019 [when the team migrated our large archive](https://www.smashingmagazine.com/2020/01/migration-from-wordpress-to-jamstack/)
 of articles, guides, and tutorials to a Jamstack setup. The change was
less of a mission than it was an experiment that stuck around. Sure,
WordPress is still an incredibly viable CMS, especially for a site like
Smashing Magazine that focuses on long-form content. But after seeing a
blazing 6× improvement in page speed performance, Jamstack was something
 we couldn’t dismiss because the faster experience was a clear win for
readers like you.

What we may not have expected was how the migration from WordPress to Jamstack would **improve our developer experience**
 in the process. We knew for sure that users benefitted from the change,
 but it wound up making our lives easier as well, as it opened up even
more possibilities for what we can accomplish on the site — a real
win-win outcome!

It took work to get to where we are today. We
went from authoring in WordPress to authoring in Markdown files, so it’s
 not like we started reaping benefits right away. It is only now that **we have integrated** [**TinaCMS**](https://tina.io/) **to our stack** that our entire team is reaping the full benefits of our Jamstack architecture.

That’s really what I want to share in this article: a peek behind Smashing Magazine’s curtains at **how we manage content**.
 TinaCMS is not WordPress, so it has influenced the way we work. We
think it’s pretty cool because TinaCMS is all about the developer
experience in a CMS context, so, of course, the inner developers in us
have nerded out over the sorts of things that we are now able to do.

## Tina Who? [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#tina-who)

[TinaCMS](https://tina.io/)
 is not a household name in the CMS space. I’d say that’s likely by
design, as its niche is clearly in the developer community rather than a
 “low-code” offering like WordPress or a completely “no-code” solution
like Squarespace. TinaCMS has a clear audience, and the team here at
Smashing Magazine just so happens to fit that profile in spades. Not
everyone on the team is a developer, but most, if not all, of us are
comfortable working in Git and the command line.

TinaCMS can be broadly characterized in two ways: an **open-source Git-based CMS** that **supports Markdown files**.
 In fact, TinaCMS saves content to Markdown, MDX, YML, and JSON,
allowing a team like us to query data on top of our static assets. It
also creates a GraphQL API for that content, allowing a team like us to
query data from our files. And since it’s all connected to a GitHub
repo, we own and control *everything*. That’s an enticing value proposition for a company whose business **is**
 content. A self-hosted WordPress instance is similar in that regard,
but having all of our content in a centralized repo that contains hard
files makes “owning” our content more tangible than it is to store it in
 an SQL database on some server.

That’s a bit about TinaCMS. It’s
designed for Jamstack the same way that you might think of Sanity,
Storyblok, or Netlify CMS, but it goes further than what we’ve seen,
offering everything from a [content API](https://tina.io/docs/graphql/overview/) (in GraphQL) and [visual editing](https://tina.io/docs/contextual-editing/overview/) to an [integrated local development workflow](https://tina.io/docs/forestry/local-workflow/) that serves us quite well here at Smashing Magazine.

Roll up your sleeves and **boost your UX skills**: with **[Smart Interface Design Patterns](https://smart-interface-design-patterns.com/)** 🍣, a 9h-video library by Vitaly Friedman. **100s of real-life examples** and live UX training. [Free preview](https://www.youtube.com/watch?v=aSP5oR9g-ss&ab_channel=SmashingMagazine).

[Jump to table of contents ↬](https://smart-interface-design-patterns.com/)

[![Feature Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8c98e7f9-8e62-4c43-b833-fc6bf9fea0a9/video-course-smart-interface-design-patterns-vitaly-friedman.jpg)](https://smart-interface-design-patterns.com/)

## The Current Writing Process [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#the-current-writing-process)

Before
 we look at TinaCMS’s UI and specific features, I think it’s worth
sharing how content is written before it’s published on the site. It’s
far from perfect and still a work in progress, but it will give you an
idea of how we work and why TinaCMS fits our needs.

There are two paths we follow for writing articles: write in a **Markdown file** connected to a GitHub repo, or write in a **collaborative space**,
 like Dropbox Paper or Google Docs. The path we take is whichever one a
contributing author is most comfortable using because both have pros and
 cons.

To be honest, the process is pretty much the same, no
matter which path we use. The author writes something, and an editor on
the team reads and edits it. Dropbox Paper exports to Markdown, so it’s
really a matter of whether the author prefers a GUI or a code editor for
 writing. Dropbox Paper might be a *little* more work because it
requires the extra step of exporting content and then cleaning up the
file (because export is never perfect).

Once an article reaches
its final draft, it is given additional formatting for things like pull
quotes and related articles before it is committed to a pull request
that, when merged, triggers the site to rebuild itself and deploy the
changes.

## The New Writing Process [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#the-new-writing-process)

Our
 new writing process abstracts the old process of having to work in
either Markdown or a third-party service. Instead, we get to write
directly in the TinaCMS editor, preview our work, hit Publish, and ***voilà***, an article is born.

Tina’s
 light touch is a big reason why it works for our team. Not everyone is
forced to use TinaCMS. For example, Vitaly prefers to write Markdown in
his code editor on a local Git branch. No problem. That article can be
viewed in TinaCMS once he pushes it to GitHub.

You’re unimpressed,
 right? If so, that’s good because it’s the ease of this new process
that we love so much. There’s nothing inherently impressive about our
new process because it sports features we were already using in
WordPress before the transition took place. What’s impressive is not the
 features but that **the features are available in our Jamstack architecture**.

That’s the third “win” for our team in all of this:

- The site’s faster performance is a win for you,

- Owning hard files of our content is a win for us, and

- The
 fact that we get to write, edit, and collaborate in a CMS that supports
 the new architecture is a win for us and authors alike.

It’s
 truly unique that TinaCMS offers the sorts of features we love about
WordPress and has ported them into a Jamstack experience. Other CMSs
designed for the Jamstack might offer one or two of the features we
wanted, but TinaCMS covers them all. I’ll give you a look at those
specific features.

## The Editing UI [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#the-editing-ui)

First off, I think it’s pretty cool that we are essentially creating Markdown files in a CMS editor.

[It
 looks like (classic) WordPress, smells like (classic) WordPress, but
produces hard files that get committed directly to our repo.](https://twitter.com/share?text=%0aIt%20looks%20like%20%28classic%29%20WordPress,%20smells%20like%20%28classic%29%20WordPress,%20but%20produces%20hard%20files%20that%20get%20committed%20directly%20to%20our%20repo.%0a&url=https://smashingmagazine.com%2f2023%2f09%2fsmashing-magazine-tinacms-manage-editorial-workflow%2f)

“

[![A screenshot of the Tina content editor](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-editor.png)](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-editor.png)It’s your typical content editor, complete with a clean interface. ([Large preview](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-editor.png))

Like many full-fledged CMSs, Tina supports [custom fields](https://tina.io/docs/extending-tina/custom-field-components/).
 That way, we have an easy way to ensure we’re inputting all the correct
 content in the correct places. Those fields are mapped in the content
API, allowing us to query them to populate the front end. It’s true
visual editing in the Jamstack.

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-angular.svg)

It has never been more accessible to have a Data Grid ready in a day.

            Try Our Grid](https://bit.ly/kendo_ui_angular)

## Branch Switching & Live Previews [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#branch-switching-live-previews)

This
 is a killer feature because it doesn’t require us to deploy anything to
 generate a preview of an article that we can share with authors for a
final editing pass before publishing the article.

How does that
work? It’s clever, really. Notice the button in the screenshot indicates
 we’re on the master branch of our repo. That’s right: we’re **fully integrated with GitHub** to the extent that we can switch branches. Tina’s [preview button](https://tina.io/docs/drafts/editorial-workflow/#preview-links)
 integrates with branch deployments offered by services like Netlify,
Vercel, and others. For us, that means we can work on a branch and click
 preview to visit the Netlify preview for that branch. That’s how we’re
able to work on an article without it winding up in front of hundreds of
 thousands of readers.

[![A screenshot of the Tina brunch selector](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-branch-selector.png)](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-branch-selector.png)Clicking the “master” button opens a modal with a branch selector pulled from our GitHub repository. ([Large preview](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-branch-selector.png))
## Working Locally [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#working-locally)

Another neat thing? We can actually log into the Smashing Magazine admin and choose whether we want to [work locally](https://tina.io/docs/forestry/overview/#improved-local-workflow) or directly in production.

[![Overview screen with site URLs for local and production](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-editing-mode.png)](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-editing-mode.png)Overview screen with site URLs for local and production. ([Large preview](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-editing-mode.png))

As
 long as we have a local version of the site running, we can work in a
sandboxed environment that prevents us from publishing accidental
changes. Plus, it’s a nice — and safe — way to collaborate with others
on the team to get an article prepped in advance of a live preview.

From
 there, we create a new branch and write to it before putting the
content through the editing process, getting a live preview ready, and
then merging the branch. That triggers a fresh site build, and
everything gets deployed for your reading pleasure.

It’s also
worth mentioning that TinaCMS automatically protects the repo’s main
branch to prevent us (or, most likely, yours truly) from accidentally
writing to it.

[![A screenshot of the modal displaying when changes are made to a protected branch and promoting to switch branches](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-protected-branch.png)](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-protected-branch.png)Modal displays when changes are made to a protected branch, promoting to switch branches. ([Large preview](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-protected-branch.png))
## The Media Manager [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#the-media-manager)

What’s a CMS without a [media manager](https://tina.io/docs/reference/media/overview/)?!

[It’s funny, but having a flexible option in a Jamstack-based CMS is harder to find than you might think.](https://twitter.com/share?text=%0aIt%e2%80%99s%20funny,%20but%20having%20a%20flexible%20option%20in%20a%20Jamstack-based%20CMS%20is%20harder%20to%20find%20than%20you%20might%20think.%0a&url=https://smashingmagazine.com%2f2023%2f09%2fsmashing-magazine-tinacms-manage-editorial-workflow%2f)

“

Tina
 can commit media assets to your repository, but for a site of our
scale, that would make our repository unmanageable. Instead, we use
Tina’s DigitalOcean Spaces integration. Again, we like the idea of
owning all of our content, and integrating it with our media storage
solution is important.

[![A screenshot of the Tina media manager layout with articles folders](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-media-folders.png)](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-media-folders.png)We create a folder that contains the content and assets for each article, so everything is together. ([Large preview](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-media-folders.png))

Uploading
 a file, like an image, places it on our DigitalOcean Spaces account.
Once the site re-builds itself, the images are optimized and sent off to
 Cloudinary, which [converts the image into several different formats and sizes](https://www.smashingmagazine.com/2021/11/transforming-optimizing-images-videos-wordpress-website/), serving the most optimal version for the reader based on their device, location, network connection, or whatever.

[![A screenshot of the Tina Media Manager with the uploaded images](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-media-file.png)](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-media-file.png)The source file is formatted as a PNG, but it is sent to and transformed by Cloudinary to serve an efficient version of it. ([Large preview](https://files.smashing.media/articles/smashing-magazine-tinacms-manage-editorial-workflow/tina-media-file.png))

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## The Editorial Workflow [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#the-editorial-workflow)

All of the features I’ve been writing about are part of the TinaCMS [“Editor Workflow”](https://tina.io/editorial-workflow/) that is [new as of July 10](https://tina.io/blog/Introducing-Editorial-Workflow-Features-for-your-Team/)
 — a mere couple of weeks before I started drafting this article. That’s
 how fresh all of this is for us, and TinaCMS, for that matter. You
might expect a brand-new set of robust features to be a little bumpy at
first, but it’s incredibly smooth.

I think a video from the
TinaCMS site does a better job illustrating the flow from writing to
review, from review to approval, and subsequent post-publish updates.

The Editor Workflow is available but currently implemented as a plugin for [Business plans and up](https://tina.io/pricing/)
 rather than having it baked right into TinaCMS. Coming from the
WordPress world, I love the concept of keeping the CMS light and
extending it with specific functionalities, if needed.

## Hope You Enjoyed The Tour [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#hope-you-enjoyed-the-tour)

Well,
 that’s a look at how the sausage is made here at Smashing Magazine. I
personally enjoy seeing how things work at different organizations
because no two projects are ever identical. What ends up in a stack and
how work happens is largely based on specific needs that are unique to a
 certain team.

What works for us might seem crazy to you — or
awesome. I don’t know. But we’re excited about it because it
accommodates how we work and has already delivered a number of big wins
for everyone.

TinaCMS is in active development, too, so it is very
 possible we may see new features and functionality that we decide to
adopt. For example, there’s now a [self-hosted version of the CMS](https://tina.io/docs/self-hosted/overview/). And looking at [the roadmap](https://tina.io/roadmap/), we also have more things to look forward to in the next three months.

### Further Reading On SmashingMag [#](https://www.smashingmagazine.com/2023/09/smashing-magazine-tinacms-manage-editorial-workflow/#further-reading-on-smashingmag)

- “[How Smashing Magazine Manages Content: Migration From WordPress To JAMstack](https://www.smashingmagazine.com/2020/01/migration-from-wordpress-to-jamstack/),” Sarah Drasner

- “[How We Improved SmashingMag Performance](https://www.smashingmagazine.com/2021/01/smashingmag-performance-case-study/),” Vitaly Friedman

- “[Improving Core Web Vitals, A Smashing Magazine Case Study](https://www.smashingmagazine.com/2021/12/core-web-vitals-case-study-smashing-magazine/),” Barry Pollard

- “[Gone Floating Labels And Green Lighthouse Scores](https://www.smashingmagazine.com/2021/03/floating-labels-performance-lighthouse/),” Vitaly Friedman

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
