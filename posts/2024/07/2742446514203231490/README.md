# How I Learned To Stop Worrying And Love Multimedia Writing

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-07-17T06:00:00.000-07:00
- **Last updated:** 2024-09-04T21:53:05.072-07:00
- **Labels:** content, Inspiration, MDX
- **Original article:** [https://honeyvig.blogspot.com/2024/07/how-i-learned-to-stop-worrying-and-love.html](https://honeyvig.blogspot.com/2024/07/how-i-learned-to-stop-worrying-and-love.html)
- **Blogger post ID:** `2742446514203231490`

---

Balancing
 the age-old simplicity of words on paper with the myriad creative
possibilities of the web is a tension as old as the web itself. Leaning
into that overlap can bring new dimensions not just to the things we
write but also to how we write them.

Prior to the
World Wide Web, the act of writing remained consistent for centuries.
Words were put on paper, and occasionally, people would read them. The
tools might change — quills, printing presses, typewriters, pens, what
have you — and an adventurous author may perhaps throw in imagery to
compliment their copy.

We all know that the web shook things up.
With its arrival, writing could become interactive and dynamic. As web
development progressed, the creative possibilities of digital content
grew — and continue to grow — exponentially. **The line between web writing and web technologies is blurry these days**,
 and by and large, I think that’s a good thing, though it brings its own
 challenges. As a sometimes-engineer-sometimes-journalist, I straddle
those worlds more than most and have grown to view the overlap as the
future.

Writing for the web is different from traditional forms of
 writing. It is not a one-size-fits-all process. I’d like to share the
benefits of writing content in digital formats like MDX using a personal
 project of mine as an example. And, by the end, my hope is to convince
you of the greater writing benefits of MDX over more traditional
formats.

## A Little About Markdown [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#a-little-about-markdown)

At its most basic, MDX is [Markdown](https://www.markdownguide.org/) with components in it. For those not in the know, **Markdown** is a lightweight markup language [created by John Gruber in 2003](https://daringfireball.net/projects/markdown/), and it’s *everywhere*
 today. GitHub, Trello, Discord — all sorts of sites and services use
it. It’s especially popular for authoring blog posts, which makes sense
as blogging is very much the digital equivalent of journaling. The
syntax doesn’t “get in the way,” and many content management systems
support it.

Markdown’s goal is an “[easy-to-read and easy-to-write plain text format](https://web.archive.org/web/20040402182332/http://daringfireball.net/projects/markdown/)”
 that can readily be converted into XHTML/HTML if needed. Since its
inception, Markdown was supposed to facilitate a writing workflow that
integrated the physical act of writing with digital publishing.

We’ll
 get to actual examples later, but for the sake of explanation, compare a
 block of text written in HTML to the same text written in Markdown.

HTML is a pretty legible format as it is:

```text
`<h2>Post Title</h2>

<p>This is an example block of text written in HTML. We can link things up like this, or format the code with <strong>bolding</strong> and <em>italics</em>. We can also make lists of items:</p>

<ul>
  <li>Like this item<li>
  <li>Or this one</li>
  <li>Perhaos a third?</li>
</ul>

<img src="image.avif" alt="And who doesn't enjoy an image every now and then?">
`
```

But Markdown is somehow even less invasive:

```text
`## Post Title

This is an example block of text written in HTML. We can link things up like this or format the code with **bolding** and *italics*. We can also make lists of items:

- Like this item
- Or this one
- Perhaos a third?

![And who doesn't enjoy an image every now and then?"](image.avif)
`
```

I’ve become a Markdown disciple since I first learned to code. Its **clean** and relatively **simple syntax** and **wide compatibilities**
 make it no wonder that Markdown is as pervasive today as it is. Having
structural semantics akin to HTML while preserving the flow of plain
text writing is a good place to be.

However, it could be accused of being a bit *too clean*
 at times. If you want to communicate with words and images, you’re
golden, but if you want to jazz things up, you’ll find yourself looking
further afield for other options.

Gruber set out to create a “[format for writing for the web](https://daringfireball.net/projects/markdown/syntax#html),”
 and given its ongoing popularity, you have to say he succeeded, yet the
 web 20 years ago is a long way away from what it is today.

This is the all-important context for what I want to discuss about MDX because **MDX is an offshoot of Markdown**,
 only more capable of supporting richer forms of multimedia — and even
user interaction. But before we get into that, we should also discuss
the concept of **web components** because that’s the second significant piece that MDX brings to the table.

### Further Reading [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#further-reading)

- “[Thoughts On Markdown](https://www.smashingmagazine.com/2022/02/thoughts-on-markdown/)” by Knut Melvær

- “[Improving The Accessibility Of Your Markdown](https://www.smashingmagazine.com/2021/09/improving-accessibility-of-markdown/)” by Eric Bailey

Meet **[Touch Design for Mobile Interfaces](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)**, Steven Hoober’s brand-new guide on **designing for mobile** with proven, universal, human-centric guidelines. **400 pages**, jam-packed with in-depth user research and **best practices**.

[Jump to table of contents ↬](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)

[![Feature Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b14658fc-bb2d-41a6-8d1a-70eaaf1b8ec8/touch-design-book-shop-opt.png)](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)

## A Little About Components [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#a-little-about-components)

The
 move towards richer multimedia websites and apps has led to a thriving
ecosystem of web development frameworks and libraries, including React,
Vue, Svelte, and Astro, to name a few. The idea that we can have
reusable components that are not only interactive but also respond to
each other has driven this growth and continues to push on evolving web
platform features like [web components](https://www.smashingmagazine.com/2022/04/cta-modal-build-web-component/).

[MDX
 is like a bridge that connects Markdown with modern web tooling. Simply
 put, MDX weds Markdown’s simplicity with the creative possibilities of
modern web frameworks.](https://twitter.com/share?text=%0aMDX%20is%20like%20a%20bridge%20that%20connects%20Markdown%20with%20modern%20web%20tooling.%20Simply%20put,%20MDX%20weds%20Markdown%e2%80%99s%20simplicity%20with%20the%20creative%20possibilities%20of%20modern%20web%20frameworks.%0a&url=https://smashingmagazine.com%2f2024%2f06%2fmdx-or-how-i-learned-love-multimedia-writing%2f)

“

By **leaning into the overlaps** rather than trying to abstract them away at all costs, we find untold potential for beautiful digital content.

### Further Reading [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#further-reading-1)

- “[The Key To Good Component Design Is Selfishness](https://www.smashingmagazine.com/2023/01/key-good-component-design-selfishness/)” by Daniel Yuschick

- “[Developer Decisions For Building Flexible Components](https://www.smashingmagazine.com/2021/09/developer-decisions-building-flexible-components/)” by Michelle Barker

- “[When CSS Isn’t Enough: JavaScript Requirements For Accessible Components](https://www.smashingmagazine.com/2021/06/css-javascript-requirements-accessible-components/)” by Stephanie Eckles

- “[A Complete Guide To Accessible Front-End Components](https://www.smashingmagazine.com/2021/03/complete-guide-accessible-front-end-components/)” by Vitaly Friedman

## A Case Study [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#a-case-study)

My own experience with MDX took shape in a side project of mine: [teeline.online](https://teeline.online/).
 To cut a long story short, before I was a software engineer, I was a
journalist, and part of my training involved learning a type of
shorthand called Teeline. What it boils down to is ripping out as many
superfluous letters as possible — I like to call this process
“disemvowelment” — then using Teeline’s alphabet to write the remaining
content. This has allowed people like me to write lots of words very
quickly.

During my studies, I found online learning resources
lacking, so as my engineering skills improved, I started working on the
kind of site I’d have used when I was a student if it was available.
Hence, teeline.online.

I built the teeling.online site with the [Svelte](https://svelte.dev)
 framework for its components. The site’s centerpiece is a dataset of
shorthand characters and combinations with which hundreds of outlines
can be rendered, combined, and animated as SVG paths.

Another
 part of the site is a very modest syllabus that includes lessons on
Teeline theory and best practices. The site is in its early stages, yet
is already threatened to become overrun with images and SVGs. There was a
 time when every word had its own bespoke SVG outline, and every image
was made from scratch. Over time, though, I managed to abstract the SVG
outlines into a core dataset, with which an infinite number of outlines
could be generated.

These refinements were obviously handy from
technical and organizational standpoints, but wouldn’t it be nice to
weave them into learning materials?

### Blending [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#blending)

Svelte’s framework has its own variant of MDX called [MDsveX](https://mdsvex.pngwn.io/).
 Although the syntax is tightly coupled to Svelte-based components
(rather than components made by other frameworks, e.g., React), the
underlying principles are the same. I was able to use it to weave
reusable interactive elements into the syllabus.

The first and
simplest application of this was to have animated outlines in an
“Alphabet” section. Elsewhere, individual outline cards could be dropped
 in to illustrate points.

[![Showing a card component embedded between two paragraphs of text on a webpage.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/1-card-component-embedded-between-two-paragraphs.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/1-card-component-embedded-between-two-paragraphs.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/1-card-component-embedded-between-two-paragraphs.png))[![Showing four card components embedded in a single row between two paragraphs of text on a webpage.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/2-special-outlines.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/2-special-outlines.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/2-special-outlines.png))

Likewise,
 Teeline’s “disemvowelment” script could be wired into a single
component that I could then use as many times as I like.

[![Showing three card components in a vertical stack between two paragraphs of text on a webpage.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/3-disemvowelment.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/3-disemvowelment.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/3-disemvowelment.png))

Then,
 of course, as is only natural when working with components, I could
combine them to show the Teeline evolution that converts longhand words
into shorthand outlines.

[![Showing two cards embedded on a webpage, side-by-side, between two paragraphs of text.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/4-connecting-letters.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/4-connecting-letters.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/4-connecting-letters.png))

The Markdown, meanwhile, looks as simple as this:

[![Showing raw Markdown code in a code editor with syntax highlighting.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/5-markdown.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/5-markdown.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/5-markdown.png))

It’s
 not exactly the sort of complex codebase you might expect for an app.
Meanwhile, the files themselves can sit in a nice, tidy directory of
their own:

[![A file directory showing a list of files in the directory.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/6-file-directory.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/6-file-directory.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/6-file-directory.png))

The
 syllabus is neatly filed away in its own folder. With a bit of metadata
 sprinkled in, I have everything I need to render an entire section of
the site using [routing](https://kit.svelte.dev/docs/routing). The setup feels like a **fluid medium between worlds**.
 If you want to write with words and pictures, you can. If an idea comes
 to mind for a component that would better express what you’re going
for, you can go make it and drop it in.

In fairness, a
“WordToOutline” component like this might not mean much to Teeline
newcomers, though with such a clear connection between the Markdown and
the rendered pages, it’s not much of a stretch to work out what it is.
And, of course, there’s always the likes of services like [Storybook](https://storybook.js.org/) that can be used to organize component libraries as they grow.

[![Animated outline card component displayed in Storybook’s interface.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/7-animated-outline-card-component.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/7-animated-outline-card-component.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/7-animated-outline-card-component.png))

The
 raw form of multimedia content can be pretty unsightly — something that
 needs to be kept at arm’s length by content management systems. With
MDX — and its ilk — the content feels rather friendly and legible.

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-react.svg)

Leverage robust data-fetching and optimized bundle size with the KendoReact Server Data Grid

            Try now](https://bit.ly/SB_March_KendoUI)

### Benefits [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#benefits)

I
 think you can start to see some of the benefits of an MDX setup like
this. There are two key benefits in particulart that I think are worth
calling out.

#### Editorial Benefits [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#editorial-benefits)

First and foremost, **MDX doesn’t distract the writing and editorial flow**
 of working with content. When we’re working with traditional code
languages, even HTML, the code format is convoluted with things like
opening and closing tags. And it’s even more convoluted if we need the
added complexity of embedding components in the content.

MDX (and
Markdown, for that matter) is much less verbose. Content is a
first-class citizen that takes up way less space than typical markup,
making it clear and legible. And where we need the complex affordance of
 components, those can be dropped in without disrupting that nice
editorial experience.

Another key benefit of using MDX is **reusability**.
 If, for example, I want to display the same information as images
instead, each image would have to be bespoke. But we all know how
inefficient it is to maintain content in raster images — it requires
making edits in a completely different application, which is highly
inconvenient. With an old-school approach, if I update the design of the
 site, I’m left having to create dozens of images in the new style.

With
 MDX (or an equivalent like MDsveX), I only need to make the change
once, and it updates everywhere. Having done the leg work of building
reusable components, I can weave them throughout the syllabus as I see
fit, safe in the knowledge that updates will roll out across the board —
 and do it without affecting the editorial experience whatsoever.

Consider
 the time it would take to create images or videos representing the same
 thing. Over time, using fixed assets like images becomes a form of
technical — or perhaps *editorial* — debt that adds up over time,
 while a multimedia approach that leans into components proves to be
faster and more flexible than vanilla methods.

#### Tech Benefits [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#tech-benefits)

I
 just made the point that working with reusable components in MDX allows
 Markdown content to become more robust without affecting the content’s
legibility as we author it. Using Svelte’s version of MDX, MDsveX, I was
 able to combine the clean, readable conventions of Markdown with the
rich, interactive potential of components.

[![MDX code showing examples of components embedded in the content in a code editor with syntax highlighting.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/8-mdx-code.png)](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/8-mdx-code.png)([Large preview](https://files.smashing.media/articles/mdx-or-how-i-learned-love-multimedia-writing/8-mdx-code.png))
### Caveats [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#caveats)

It’s
 only right that all my gushing about MDX and its benefits be tempered
with a reality check or two. Like anything else, MDX has its
limitations, and your mileage with it will vary.

That said, I
believe that those limitations are likely to show up when MDX is perhaps
 not the best choice for a particular project. There’s a sweet spot that
 MDX fills and it’s when we need to **sprinkle in additional web functionality to the content**. We get the best of two worlds: minimal markup and modern web features.

But
 if components aren’t needed, MDX is overkill when all you need is a
clean way to write content that ports nicely into HTML to be consumed by
 whatever app or platform you use to display it on the web.

[Without
 components, MDX is akin to caring for a skinned elbow with a cast; it’s
 way more than what’s needed in that situation, and the returns you get
from Markdown’s legibility will diminish.](https://twitter.com/share?text=%0aWithout%20components,%20MDX%20is%20akin%20to%20caring%20for%20a%20skinned%20elbow%20with%20a%20cast;%20it%e2%80%99s%20way%20more%20than%20what%e2%80%99s%20needed%20in%20that%20situation,%20and%20the%20returns%20you%20get%20from%20Markdown%e2%80%99s%20legibility%20will%20diminish.%0a&url=https://smashingmagazine.com%2f2024%2f06%2fmdx-or-how-i-learned-love-multimedia-writing%2f)

“

Similarly,
 if your technical needs go beyond components, you may be looking at a
more complex architecture than what MDX can support, and you would be
best leaning into what works best for content in the particular
framework or stack you’re using.

Code doesn’t age as well as words or images do. An MDX-esque approach does sign you up for the **maintenance work of dependency updates**, **refactoring**, and — god forbid — **framework migrations**.
 I haven’t had to face the last of those realities yet, though I’d say
the first two are well worth it. Indeed, they’re good habits to keep.

### Key Takeaways [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#key-takeaways)

Writing with MDX continues to be a learning experience for me, but it’s already made a positive impact on my editorial work.

Specifically, I’ve found that **MEX improves the quality of my writing**. I think more laterally about how to convey ideas.

Is what I’m saying best conveyed in words, an image, or a data visualization? Perhaps an interactive game?

There is way more potential to **enhance my words with componentry** than I would get with Markdown alone, opening more avenues for what I can say and how I say it.

Of
 course, those components do not come for free. MDX does sign you up to
build those, regardless of whether you have a set of predefined
components included in your framework. At the same time, I’d argue that
the **opportunities MDX opens up for writing greatly outweigh having to build or maintain a few components**.

If
 MDX had been around in the age of Leonardo Di Vinci, perhaps he may
have reached for MDX in his journals. I know I’m taking a great leap of
assumption here, but [the complexity of what he was writing and trying to describe](https://www.vam.ac.uk/articles/leonardo-da-vincis-notebooks)
 in technical terms with illustrations would have benefited greatly from
 MDX for everything from interactive demos of his ideas to a better
writing experience overall.

#### Further Reading [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#further-reading-2)

- “[The Power of Pen and Paper Sketching](https://www.smashingmagazine.com/2021/09/power-pen-paper-sketching/)” by Tracy Osborne

- “[What Leonardo Da Vinci Can Teach Us About Web Design](https://www.smashingmagazine.com/2023/03/leonardo-da-vinci-teach-web-design/)” by Frederick O’Brien

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Multimedia Writing [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#multimedia-writing)

In
 many respects, MDX’s rich, varied way of approaching content is
something that Markdown — and writing for the web in general —
encourages already. We don’t think only in terms of words but of links,
images, and semantic structure. MDX and its equivalents merely take the
lid off the cookie jar so we can enhance our work.

*Wouldn’t it be nice if…*
 is a redundant turn of phrase on the web. There may be technical
hurdles — or, in my case, skill and knowledge hurdles — but it’s a buzz
to think about ways in which your thoughts can best manifest on screen.

At
 the same time, the simplicity of Markdown is so unintrusive. If someone
 wants to write content formatted in vanilla Markdown, it’s totally
possible to do that without trading up to MDX.

[Just
 having the possibility of bespoke multimedia content is enough to
change the creative process. It leaves you using words because you want
to, not because you have to.](https://twitter.com/share?text=%0aJust%20having%20the%20possibility%20of%20bespoke%20multimedia%20content%20is%20enough%20to%20change%20the%20creative%20process.%20It%20leaves%20you%20using%20words%20because%20you%20want%20to,%20not%20because%20you%20have%20to.%0a&url=https://smashingmagazine.com%2f2024%2f06%2fmdx-or-how-i-learned-love-multimedia-writing%2f)

“

Why
 describe the solar system when you can render an explorable one? Why
have a picture of a proposed skyscraper when you can display a 3D model?
 Writing with MDX (or, more accurately, MDsveX) has changed my entire
thought process. Potential answers to the question, *How do I best get this across?*, become more expansive.

### As You Please [#](https://www.smashingmagazine.com/2024/06/mdx-or-how-i-learned-love-multimedia-writing/#as-you-please)

Good
 things happen when worlds collide. New possibilities emerge when
seemingly disparate things come together. Many content management
systems shield writers — and writing — from code. To my mind, this is
like shielding painters from wider color palettes, chefs from exotic
ingredients, or sculptors from different types of tools.

Leaning
into the overlap between writing and coding gets us closer to one of the
 web’s great joys: if you can imagine it, you can probably do it.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
