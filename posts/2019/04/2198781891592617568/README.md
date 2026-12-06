# Equivalent Experiences: Thinking Equivalently

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2019-04-17T03:25:00.000-07:00
- **Last updated:** 2020-07-30T03:26:12.745-07:00
- **Labels:** Accessibility, User experience
- **Original article:** [https://honeyvig.blogspot.com/2019/04/equivalent-experiences-thinking.html](https://honeyvig.blogspot.com/2019/04/equivalent-experiences-thinking.html)
- **Blogger post ID:** `2198781891592617568`

---

Constructing an equivalent experience may mean changing the way you
think about development and design, and potentially reevaluating your
existing work. In this article, we’ll address common accessibility
issues, and how to best go about improving them so everyone can
effortlessly access your content.

 In this article, I will discuss learning how to embrace an equivalent,
inclusive mindset. I will also provide practical, robust ways to improve
 your websites and web apps by providing solutions to common, everyday
barriers cited by the people

###
Setting A Standard

[The Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/)
 outlines in painstaking detail how to craft accessible digital
experiences. While a long and dense document, it is incredibly
comprehensive — to the point where it’s been [codified as an international standard](https://www.iso.org/standard/58625.html). For over 10 years, we’ve had a globally agreed upon, canonical definition of what constitutes as usable.

####
How Would I?

If
 you need a little help constructing the initial mental framework the
WCAG gets at, a question I always ask myself when making something is,
“How would I use this if…” It’s a question that gets you to check [all the biases](https://en.m.wikipedia.org/wiki/List_of_cognitive_biases) that might be affecting you in the moment.

Examples could be:

- How would I use this if...

- ...I can’t see the screen?

- ...I can’t move my arms?

- ...I’m sensitive to flashing and strobing animation?

- ...English isn’t my primary language?

- ...I have a limited budget for bandwidth?

- ...I’ve set a large default type size?

- ...and so on.

####
A Gentle Introduction

If you’re looking for a more approachable resource for how to dig into what the WCAG covers, the [Inclusive Design Principles](https://inclusivedesignprinciples.org/) would be a great place to start. The seven principles it describes all map back to [WCAG success criterion](https://www.w3.org/WAI/WCAG21/Understanding/conformance#levels).

###
Learn From The People Who Actually Use It

You don’t have to take my word for it. Here are some common issues cited by the people I interviewed, and how to fix them:

####
Wayfinding

#####
Headings

Heading elements are incredibly important for maintaining an equivalent, accessible experience.

When [constructed with skill and care](https://webdesign.tutsplus.com/articles/the-importance-of-heading-levels-for-assistive-technology--cms-31753),
 heading elements allow screen reader users to quickly determine the
contents of a page or view and navigate to content relevant to their
interests. This is equivalent to [how someone might quickly flit around](https://www.nngroup.com/articles/how-people-read-online/), scrolling until something that looks pertinent comes into view.

alone.

[WebAIM’s screen reader survey](https://webaim.org/projects/screenreadersurvey8/#finding)
 cites headings as the most important way to find information. This
survey is well-worth paying attention to, as it provides valuable
insight into how disabled people actually use assistive technology.

#####
Landmarks

In addition to heading elements, another way to determine the overall structure and layout are [landmarks](https://www.scottohara.me/blog/2018/03/03/landmarks.html). Landmarks are roles implicitly described by [HTML sectioning elements](https://developer.mozilla.org/en-US/docs/Web/HTML/Element#Content_sectioning), used to help describe the overall composition of the main page or view areas.

Here’s what Justin has to say:

“If I’m just trying to find the main content, I’ll first try the Q JAWS shortcut key to see if a `main` region’s set up. If not, I’m just more or less stuck trying to scan the page to find it arrowing through the page.”

Much as how we might use a layer group name of “primary nav” in our design file, or a class name of `c-nav-primary` in our CSS, it’s important we also use a [`nav` sectioning element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/nav) to describe our main site navigation (as well as any other navigation the page or view contains).

Doing
 so ensures intent is carried all the way through from conception, to
implementation, to use. The same notion carries through for [the other HTML sectioning elements that create landmarks](https://www.w3.org/TR/wai-aria-practices/examples/landmarks/HTML5.html) for assistive technology.

####
Labeled Controls

[Brian Moore](https://twitter.com/bmoore123) tells us about “form fields with no label or at least one that isn’t programmatically associated so it doesn’t read anything.”

It’s another [frustratingly common problem](https://webaim.org/projects/million/#labels).

Providing a valid `for`/`id` attribute pairing creates a programmatic association between [form inputs](https://developer.mozilla.org/en-US/docs/Web/HTML/Element#Forms) and [the label that describes what it does](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/label). And when I say `label`, I mean the `label` element. Not a clickable `div`, a [placeholder](https://www.smashingmagazine.com/2018/06/placeholder-attribute/), `aria-label`, or some other [brittle and/or overwrought solution](https://www.matsuko.ca/blog/stop-using-material-design-text-fields/). `label` elements are a tried-and-true solution that enjoys [wide and deep support](https://a11ysupport.io/tech/html/label_element) for accessibility.

In addition, a `label`
 element should not be used by itself, say for a label on a diagram.
This might seem counter-intuitive at first, but please bear with me.

```text
`<!-- Please do this -->
<label for="your-name">Your name</label>
<input type="text" id="your-name" name="your-name" autocomplete="name">

<!-- Don’t do this -->
<label for="eye">Cornea</label>
<label for="eye">Pupil</label>
<label for="eye">Lens</label>
<label for="eye">Retina</label>
<label for="eye">Optic Nerve</label>
<img id="eye" alt="A diagram of the human eye." src="parts-of-the-eye.png" />
`
```

The
 same kinds of assistive technology that let a person jump to headings
and landmarks also allow them to jump to input labels. Because of this,
there is the expectation that when a `label` element is present, there is also a corresponding input it is associated with.

####
Alternative Descriptions

If you have low or no vision, and/or have difficulty understanding an image, [HTML’s alt attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/img#attr-alt) (and not [the title attribute](https://developer.paciellogroup.com/blog/2013/01/using-the-html-title-attribute-updated/))
 provides a mechanism to understand what the image is there for. The
same principle applies for providing captions for video and audio
content like [podcasts](https://thisten.co/).

[Kenny Hitt](https://twitter.com/hittsjunk) mentions that when:

“…someone
 posts something on Twitter, if it’s just an unlabeled image, I don’t
even take the time to participate in the conversation. When you start
every conversation by asking what’s in the picture, it really derails
things.”

[Up until last week](https://twitter.com/TwitterA11y/status/1265689579371323392), the only way for Twitter to [provide alternative descriptions for its images](https://adrianroselli.com/2016/03/twitter-has-alt-text-with-some-caveats.html) was to enable an option buried away in the subsection of a preference menu. Compare this to a platform like [Mastodon](https://joinmastodon.org/), where the feature is enabled by default.

![Article image](moz-extension://792c11d4-b6a8-4dce-8815-36d550ed2d65/data/download-white.png)

[Soren Hamby](https://linktr.ee/uxicorn), mentions [Stitcher](https://www.stitcher.com/),
 a popular podcast app. “The onboarding was a lot of themed graphics,
but the alt text for each one was ‘unselected’ and for the same image
with a check over it was selected. I think it would be reasonable for
them to say ‘sci-fi genre selected’ […] it’s such a small thing but it
makes all the difference.”

Ensuring that alternate description content is concise and descriptive is just as important as including the ability to add it. [Daniel Göransson](https://twitter.com/danielgoransson), a developer for [Axess Lab](https://axesslab.com/), has a [great article on how to write them effectively](https://axesslab.com/alt-texts/).

Robust,
 accessible features can also be part of evaluation criteria, as well as
 a great method for building customer loyalty. Soren mentions that they
are “often the deciding factor, especially between services.” In
particular, they cite Netflix’s audio descriptions.

####
ARIA

One
 topic Daniel Göransson’s article on alternative descriptions mentions
is to not over-describe things. This includes information like that it
is an image, who the photographer is, and keyword stuffing.

The same principle applies for [Accessible Rich Internet Applications (ARIA)](https://www.w3.org/WAI/standards-guidelines/aria/).
 ARIA is a set of attributes designed to extend HTML to fill in the gaps
 between interactive content and assistive technology. When ARIA is used
 to completely replace HTML, it oftentimes leads to an over-described
experience.

Brian explains: “There seems to be a perception that
more ARIA fixes accessibility and it can help, but too much either reads
 wrong things or just talks way too much. If on screen text of one or
two words is good enough for everyone else, it is good enough for screen
 reader users too. We don’t need whole sentence or two descriptions of
buttons or links i.e ‘link privacy policy’ is far better than something
like ‘this link will open our privacy policy, this link will open in a
new window’ when the on screen link text is ‘privacy policy.’”

[The First Rule of ARIA Use](https://www.w3.org/TR/using-aria/#rule1) advises us to only use it when a native element won’t suffice. [You don’t need to describe what your interactive component is](https://adrianroselli.com/2019/10/stop-giving-control-hints-to-screen-readers.html) or how it works, the same way you don’t need to include the word “image” in your alternative description.

Provided
 that you use the appropriate native HTML element, assistive technology
will handle all of that for you. Do more, more robustly, with less
effort? Sounds great to me!

Unlike most of HTML, CSS, and JS, the success of implemented ARIA is
contextual, variable, and largely invisible. In spite of this, we seem
to be [slathering ARIA onto everything](https://css-tricks.com/aria-spackle-not-rebar/) without bothering to check not only if it actually works, but also [what the people who actually use it think of it](https://www.gatsbyjs.org/blog/2019-07-11-user-testing-accessible-client-routing/).

[Support for ARIA](https://a11ysupport.io/)
 is fragmented across operating systems, browsers, and assistive
technology offerings, all their respective versions, and every possible
permutation of all three. Simply put, writing ARIA and trusting it will
work as intended isn’t enough.

If misconfigured and/or over-applied, [ARIA can break](https://a11yproject.com/posts/aria-has-perfect-support/).
 It may not report actual functionality, announce the wrong
functionality, and (accurately or inaccurately) over-describe
functionality. Obviously, these experiences aren’t equivalent.

[Representation matters](https://en.m.wikipedia.org/wiki/Nothing_About_Us_Without_Us).
 To get a better understanding of how the ARIA code you wrote actually
works, I recommend hiring people to tell you. Here are four such
services that do exactly that:

- [Accessible360](https://accessible360.com/)

- [AccessWorks (by Knowbility)](https://access-works.com/)

- [Fable Tech Labs](https://www.makeitfable.com/)

- [Perkins School For The Blind](https://www.perkins.org/services/other)

####
Contrast

#####
Color Contrast

Color
 contrast is another common issue, one whose severity often seems to be
downplayed. If I could wager a guess, it’s because it’s easy to forget
that other people’s vision might be different than your own. Regardless,
 it is a concern that affects [a wide swath of the global population](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment), and we should treat the issue with the seriousness it deserves.

The
 Click-Away Pound Survey tells us that out of the top issues faced by
users with access needs, contrast and legibility weighs in as the fifth
most significant issue. On top of that, it has *increased* as a concern, going from 44% of respondents in 2016 to 55% in 2019.

We live in an age where there’s more color contrast checking resources than I can count. Products like [Stark](https://www.getstark.co/) can help designers audit their designs before it is translated into code. Tools like [Eightshape’s Contrast Grid](http://contrast-grid.eightshapes.com/) and [Atul Varma’s Accessible color palette builder](https://toolness.github.io/accessible-color-matrix/) let you craft your design systems with robust, accessible color combinations out of the gate.

The somewhat ironic thing about color contrast is how, ah, visible it
 is. While some of the previous accessibility issues are
invisible—hidden away as the underlying code—contrast is a pretty
straightforward issue.

Mostly, contrast is a binary scenario, in
that you either can or cannot see content. So, the next time you check
your website or webapp with an automated accessibility checker such as [Deque’s axe](https://www.deque.com/axe/), don’t be so quick to downplay the color contrast errors it reports.

#####
High Contrast

There are technology solutions for situations where even satisfactory color contrast ratios isn’t sufficient—namely, [inverted colors mode](https://a11yproject.com/posts/operating-system-and-browser-accessibility-display-modes/#inverted-colors-mode) and [High Contrast Mode](https://a11yproject.com/posts/operating-system-and-browser-accessibility-display-modes/#high-contrast-mode). Many participants I interviewed mentioned using these display modes during their daily computer use.

Provided you use semantic HTML, both of these modes [don’t need much effort on the development end of things](https://www.gwhitworth.com/blog/2017/04/how-to-use-ms-high-contrast/)
 to work well. The important bit is to check out what you’re building in
 these two modes to make sure everything is working as intended.

###
Striving For Perfection

To quote [Léonie Watson](https://tink.uk/),

“Accessibility doesn’t have to be perfect, it just needs to be a little bit better than yesterday.”

By
 understanding both why, and how to improve your digital accessibility
experiences in ways that directly address common barriers, you’re able
to provide meaningful and enjoyable experiences to all.

####
Further Reading

- [Accessibility For Teams](https://accessibility-for-teams.com/) (a project by [Peter van Grieken](https://twitter.com/petervangrieken))

- “[One Of My Favourite Accessibility Testing Tools: The Tab Key](https://www.matuzo.at/blog/testing-with-tab/),” Manuel Matuzović

- “[These Are The Web Accessibility Standards Designers Need To Know](https://thenextweb.com/syndication/2020/03/14/these-are-the-web-accessibility-standards-designers-need-to-know-syndication/),” Yichen He, The Next Web

- “[Web Accessibility Standards: An Overview For Designers](https://uxdesign.cc/web-accessibility-standards-an-overview-for-designers-1a4d39f2fe5e),” Yichen He, UX Collective

- “[What A Year Of Learning And Teaching Accessibility Taught Me](https://www.24a11y.com/2019/what-a-year-of-learning-and-teaching-accessibility-taught-me/),” Sara Soueidan , 24 Accessibility

*Thank
 you to Brian Moore, Damien Senger, Jim Kiely, Justin Yarbrough, Kenny
Hitt, and Soren Hamby for sharing their insights and experiences.*

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
