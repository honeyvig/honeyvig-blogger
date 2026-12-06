# Getting To The Bottom Of Minimum WCAG-Conformant Interactive Element Size

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-08-01T06:24:00.000-07:00
- **Last updated:** 2024-09-04T21:52:59.960-07:00
- **Labels:** Accessibility, Design, Usability, User experience
- **Original article:** [https://honeyvig.blogspot.com/2024/08/getting-to-bottom-of-minimum-wcag.html](https://honeyvig.blogspot.com/2024/08/getting-to-bottom-of-minimum-wcag.html)
- **Blogger post ID:** `2367899243259849373`

---

WCAG
 provides guidance for making interactive elements more accessible by
specifying minimum size requirements. In fact, the requirements are
documented in two Success Criteria: 2.5.5 and 2.5.8. Despite this, WCAG
can be difficult to achieve due to a number of misconceptions about the
requirements. In this article, Eric Bailey discusses the nuances of
interactive element sizes and clarifies what it looks like to provide
accessible interactive experiences using WCAG-compliant target sizes.

There
 are many rumors and misconceptions about conforming to WCAG criteria
for the minimum sizing of interactive elements. I’d like to use this
post to demystify **what is needed for baseline compliance** and to point out an approach for making successful and inclusive interactive experiences using ample target sizes.

## Minimum Conformant Pixel Size [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#minimum-conformant-pixel-size)

Getting right to it: When it comes to pure Web Content Accessibility Guidelines (WCAG) conformance, **the bare minimum** [**pixel size**](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-css-pixel) **for an interactive, non-inline element is 24×24 pixels**. This is outlined in [Success Criterion 2.5.8: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).

[![Two panels, each featuring a bright pink square. The first panel’s square measures 16 pixels×16 pixels, and its title reads, ‘Not WCAG 2.2 AA Conformant’. The second panel’s square measures 24×24 pixels, and its title reads, ‘WCAG 2.2 AA Conformant.’](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/1-aa-compliant.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/1-aa-compliant.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/1-aa-compliant.png))

Success Criterion 2.5.8 is **level AA**,
 which is the most commonly used level for public, mass-consumed
websites. This Success Criterion (or SC for short) is sometimes confused
 for [SC 2.5.5 Target Size (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhancedhttps://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced),
 which is level AAA. The two are distinct and provide separate guidance
for properly sizing interactive elements, even if they appear similar at
 first glance.

SC 2.5.8 is relatively new to WCAG, having been released as [part of WCAG version 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/#258-target-size-minimum-aa), which was published on October 5th, 2023. WCAG 2.2 is **the most current version of the standard**,
 but this newer release date means that knowledge of its existence isn’t
 as widespread as the older SC, especially outside of web accessibility
circles. That said, **WCAG 2.2 will remain the standard** until WCAG 3.0 is released, something that is likely going to take 10–15 years or more to happen.

SC 2.5.5 calls for larger interactive elements sizes that are at least **44×44 pixels** (compared to the SC 2.5.8 requirement of 24×24 pixels). At the same time, notice that SC 2.5.5 is [**level AAA**](https://tetralogical.com/blog/2021/11/26/understanding-wcag-level-aaa/) (compared to SC 2.5.8, level AA) which is a level reserved for specialized support beyond level AA.

[![Two panels, each featuring a bright pink square. The first panel’s square measures 24 pixels×24 pixels, and its title reads, ‘Not WCAG 2.2 AAA Conformant’. The second panel’s square measures 44×44 pixels, and its title reads, ‘WCAG 2.2 AAA Conformant.’](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/2-aaa-compliant.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/2-aaa-compliant.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/2-aaa-compliant.png))

**Sites that need to be fully [WCAG Level AAA conformant](https://www.w3.org/TR/WCAG22/#conformance-reqs) are rare**.
 Chances are that if you are making a website or web app, you’ll only
need to support level AA. Level AAA is often reserved for large or
highly specialized institutions.

Roll up your sleeves and **boost your UX skills**! Meet **[Smart Interface Design Patterns](https://smart-interface-design-patterns.com/)** 🍣, a 10h video library by Vitaly Friedman. **100s of real-life examples** and live UX training. [Free preview](https://www.youtube.com/watch?v=3mwZztmGgbE).

[Jump to table of contents ↬](https://smart-interface-design-patterns.com/)

[![Feature Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8c98e7f9-8e62-4c43-b833-fc6bf9fea0a9/video-course-smart-interface-design-patterns-vitaly-friedman.jpg)](https://smart-interface-design-patterns.com/)

### Making Interactive Elements Larger With CSS Padding [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#making-interactive-elements-larger-with-css-padding)

The family of [`padding`-related properties](https://developer.mozilla.org/en-US/docs/Web/CSS/padding) in CSS can be used to extend the interactive area of an element to make it conformant. For example, declaring `padding: 4px;`
 on an element that measures 16×16 pixels invisibly increases its
bounding box to a total of 24×24 pixels. This, in turn, means the
interactive element satisfies SC 2.5.8.

[![Two panels, each featuring a bright pink square with a thick, lighter pink outer border. The first panel’s square measures 16 pixels×16 pixels, and its outer border measures 4 pixels wide. Its title reads, ‘WCAG 2.2 AA Conformant’. The second panel’s square measures 24×24 pixels, and its outer border measures 10 pixels wide, and its title reads, ‘WCAG 2.2 AAA Conformant.’](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/3-padding.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/3-padding.png)16 + 4 + 4 = 24. 24 + 10 + 10 = 44. ([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/3-padding.png))

This
 is a good trick for making smaller interactive elements easier to click
 and tap. If you want more information about this sort of thing, I
enthusiastically recommend [Ahmad Shadeed](https://ishadeed.com/)’s post, “[Designing better target sizes](https://ishadeed.com/article/target-size/)”.

I think it’s also worth noting that **CSS `margin` could also hypothetically be used to achieve level AA conformance** since the SC includes a spacing exception:

The size of the [target](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-target) for [pointer inputs](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-pointer-input) is at least 24×24 [CSS pixels](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-css-pixel), except where:

**Spacing:**
 Undersized targets (those less than 24×24 CSS pixels) are positioned so
 that if a 24 CSS pixel diameter circle is centered on the [bounding box](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-minimum-bounding-box) of each, the circles do not intersect another target or the circle for another undersized target;

[…]

The difference here is that **padding extends the interactive area, while margin does not**. Through this lens, you’ll want to honor the spirit of the success criterion because [partial conformance is adversarial conformance](https://adrianroselli.com/2023/12/2-5-8-adversarial-conformance.html#Adversarial). At the end of the day, we want to help people successfully click or tap interactive elements, such as buttons.

### What About Inline Interactive Elements? [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#what-about-inline-interactive-elements)

We
 tend to think of targets in terms of block elements — elements that are
 displayed on their own line, such as a button at the end of a
call-to-action. However, interactive elements can be inline elements as
well. Think of links in a paragraph of text.

Inline interactive elements, such as text links in paragraphs, **do not** need to meet the 24×24 pixel minimum requirement. Just as `margin` is an exception in [SC 2.5.8: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#exceptions), so are inline elements with an interactive target:

The size of the [target](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-target) for [pointer inputs](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-pointer-input) is at least 24×24 [CSS pixels](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#dfn-css-pixel), except where:

[…]

**Inline:** The target is in a sentence or its size is otherwise constrained×the line-height of non-target text;

[…]

[![Two panels, each titled ‘WCAG 2.2 Conformant’. The first panel shows a wireframe illustration of an underlined link placed in a paragraph of text. The second panel shows a wireframe illustration of a form with two inputs and a submit button. The submit button and link are colored blue to suggest they both are related in terms of compliance.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/4-inline.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/4-inline.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/4-inline.png))
## Apple And Android: The Source Of More Confusion [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#apple-and-android-the-source-of-more-confusion)

If
 the differences between interactive elements that are inline and block
are still confusing, that’s probably because the whole situation is even
 further muddied by third-party human interface guidelines requiring
interactive sizes closer to what the level AAA Success Criterion 2.5.5
Target Size (Enhanced) demands.

For example, Apple’s “[Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)” and Google’s “[Material Design](https://m3.material.io)” are guidelines for how to design interfaces for their respective platforms. Apple’s guidelines recommend that [interactive elements are 44×44 points](https://developer.apple.com/design/human-interface-guidelines/accessibility#Buttons-and-controls), whereas Google’s guides stipulate target sizes that are [at least 48×48 using density-independent pixels](https://m3.material.io/foundations/designing/structure#b421e522-35a6-47cd-bfc6-bf94cbacf7bb).

These may satisfy Apple and Google requirements for designing interfaces, but *are they WCAG-conformant*
 Apple and Google — not to mention any other organization with UI
guidelines — can specify whatever interface requirements they want, but *are they copasetic with WCAG SC 2.5.5 and SC 2.5.8?*

It’s
 important to ask this question because there is a hierarchy when it
comes to accessibility compliance, and it contains legal levels:

[![A vertically-oriented flowchart. There are six layers. The topmost layer has one node labeled ‘WCAG’. The second layer down has one node labeled ‘International law’. The third layer down has two nodes. The first node is labeled, ‘Governments: United States, EU, etc.’ The second node is labeled, ‘Companies: Apple, Google, etc.’ The fourth layer down is labeled ‘Human interface guidelines’. The fifth layer down is labeled ‘Design systems’. The sixth and final layer has four nodes. The nodes are labeled, ‘Websites’, ‘Webapps’, ‘Apps’, and ‘Kiosks’. Arrows flow downward from each node to show the parent/child hierarchy.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/5-the-law.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/5-the-law.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/5-the-law.png))

Human
 interface guidelines often inform design systems, which, in turn,
influence the sites and apps that are built by authors like us. But
they’re not the “authority” on accessibility compliance. Notice how
everything is (and ought to be) influenced by WCAG at the very top of
the chain.

Even if these third-party interface guidelines conform
to SC 2.5.5 and 2.5.8, it’s still tough to tell when they are expressed
in “[points](https://developer.apple.com/design/human-interface-guidelines/images#Resolution)” and “[density independent pixels](https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units)” which aren’t pixels, but often get conflated as such. I’d advise not getting too deep into researching [what a pixel truly is](https://www.oddbird.net/2024/07/09/zoomies/#what%E2%80%99s-a-(css)-pixel%3F).
 Trust me when I say it’s a road you don’t want to go down. But whatever
 the case, the inconsistent use of unit sizes exacerbates the issue.

## Can’t We Just Use A Media Query? [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#can-t-we-just-use-a-media-query)

I’ve also observed some developers attempting to use [the `pointer` media feature](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/pointer) as a clever “trick” to [detect when a touchscreen is present](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/pointer#coarse), then conditionally adjust an interactive element’s size as a way to get around the WCAG requirement.

[![Two panels, with an overall title of, ‘Don’t do this’. Each panel has a visual, followed×CSS code. The first panel’s visual is a small pink square. The second panel’s visual is a larger pink square. The CSS code shows how using an any-pointer: coarse media query can turn an 18-pixel wide×18 pixel tall button into a 44-pixel wide×44 pixel tall button.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/6-media-query.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/6-media-query.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/6-media-query.png))

After all, mouse cursors are for fine movements, and touchscreens are for more broad gestures, right? Not always. The thing is, **devices are multimodal**. They can support [many different kinds of input](https://hacks.mozilla.org/2013/04/detecting-touch-its-the-why-not-the-how/)
 and don’t require a special switch to flip or button to press to do so.
 A straightforward example of this is switching between a trackpad and a
 keyboard while you browse the web. A less considered example is a
device with a touchscreen that also supports a trackpad, keyboard,
mouse, and voice input.

You might think that the combination of
trackpad, keyboard, mouse, and voice inputs sounds like some sort of
absurd, obscure Frankencomputer, but what I just described is a [Microsoft Surface laptop](https://www.microsoft.com/en-us/surface/devices/surface-laptop-7th-edition), and guess what? They’re [pretty popular](https://www.windowscentral.com/surface-windows-fy22-q2-revenue-report).

[![A silver Microsoft Surface laptop. It is opened, posed towards the viewer to show its keyboard and trackpad, as well as a full-color display featuring an abstract, prismatic whorl of paper-thin organic shapes. The Windows 11 taskbar is also shown.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/7-microsoft-surface-laptop.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/7-microsoft-surface-laptop.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/7-microsoft-surface-laptop.png))

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-react.svg)

Leverage robust data-fetching and optimized bundle size with the KendoReact Server Data Grid

            Try now](https://bit.ly/SB_March_KendoUI)

## Responsive Design Vs. Inclusive Design [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#responsive-design-vs-inclusive-design)

There
 is a difference between the two, even though they are often used
interchangeably. Let’s delineate the two as clearly as possible:

- Responsive Design is about designing for an **unknown device**.

- Inclusive Design is about designing for an **unknown user**.

The other end of this consideration is that people with [motor control conditions](https://www.w3.org/WAI/people-use-web/abilities-barriers/#physical)
 — like hand tremors or arthritis — can and do use mice inputs. This
means that fine input actions may be painful and difficult, yet
ultimately still possible to perform.

People also use more precise input mechanisms for touchscreens all the time, including both [official accessories](https://www.apple.com/apple-pencil/) and [aftermarket devices](https://www.amazon.com/s?k=stylus+pen+for+touchscreen). In other words, some devices designed to accommodate coarse input can also be used for [fine detail work](https://procreate.com/).

I’d
 be remiss if I didn’t also point out that people plug mice and
keyboards into smartphones. We cannot automatically say that they only
support coarse pointers:

My point is that a **mode-based approach to inclusive design is a trap**. This isn’t even about [view–tap asymmetry](https://www.linkedin.com/pulse/what-world-view-tap-asymmetry-nora-nishia-burtschi).
 Creating entire alternate experiences based on assumed input mode
reinforces an ugly “us versus them” mindset. It’s also far more work to
set up, maintain, and educate others.

It’s better to proactively accommodate an unknown number of unknown people using an unknown suite of devices in unknown ways by [**providing an inclusive experience by default**](https://ericwbailey.website/published/contrast-color-is-a-good-thing-but-also-solving-the-problem-at-the-wrong-layer/#further-issues). Doing so has a list of benefits:

- More proactively accommodating,

- Less effort to create,

- Less effort to maintain,

- Less data to download, and

- Less compliance risk.

After all, [that tap input might be coming from a tongue](https://news.mit.edu/2024/mouth-based-touchpad-augmental-0605), and that click event might be someone [raising their eyebrows](https://thoughtbot.com/blog/an-introduction-to-macos-head-pointer).

## WCAG Is The Floor, Not The Ceiling [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#wcag-is-the-floor-not-the-ceiling)

A WCAG-conformant 24×24 minimum pixel size requirement for interactive elements is **our industry’s best understanding**
 of what can accommodate most access needs distributed across a global
population accessing an unknown amount of content dealing with unknown
topics in unknown ways under unknown circumstances.

The load-bearing word in that previous sentence is *minimum*. The guidance — and the pixel size it mandates — is likely a balancing act between:

- Setting something up that is functional enough while also

- Avoiding a standard that would be impossible to broadly achieve (hence the SC 2.5.5 level AAA rating).

Even the SC itself [acknowledges this potential limitation](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#intent):

“This
 Success Criterion defines a minimum size and, if this can't be met, a
minimum spacing. It is still possible to have very small and
difficult-to-activate targets and meet the requirements of this Success
Criterion.”

Larger interactive areas can be a good thing to strive for. This is to say **a
 minimum of approximately 40 pixels may be beneficial for individuals
who struggle with the smaller yet still WCAG-conformant size**.

## Interactive Area Sizing Is As Much An Art As It Is A Science [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#interactive-area-sizing-is-as-much-an-art-as-it-is-a-science)

We should also **be careful not to overcorrect** by dropping in gigantic interactive elements in all of our work. If an interactive area is *too*
 large, it risks being activated by accident. This is important to note
when an interactive element is placed in close proximity to other
interactive elements and even more important to consider when activating
 those elements can result in irrevocable consequences.

There is
also a phenomenon where elements, if large enough, are not interpreted
or recognized as being interactive. Consequently, users may
inadvertently miss them, despite large sizing.

[![A simplified wireframe illustration of a wide viewport website. There are four large colored blocks that take up the bulk of the main content area, and it is unclear if they are content placeholders or intended to be interactive items.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/8-too-large-touch-target.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/8-too-large-touch-target.png)What on this page is clickable? ([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/8-too-large-touch-target.png))
### Context Is King [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#context-is-king)

Conformant and successful interactive areas — both large and small — require **knowing the ultimate goals of your website or web app**. When you arm yourself with this context, you are empowered to make informed decisions about the kinds of people *who* use your service, *why* they use the service, and *how* you can accommodate them.

For example, the [Glow Baby app uses larger interactive elements](https://www.nngroup.com/articles/touch-target-size/#toc-when-bigger-is-better-4)
 because it knows the user is likely holding an adorable, albeit squirmy
 and fussy, baby while using the application. This allows Glow Baby to
emphasize the interactive targets in the interface to accommodate
parents who have their hands full.

[![Two screenshots placed side×side. It shows two timers, one for the left breast and one for the right, demonstrating how the timers can be activated independently of each other. The UI is minimal, and all interactive items, including the timers, are large and easy to distinguish from each other.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/9-glowbaby-mobileapp-nursingtimer.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/9-glowbaby-mobileapp-nursingtimer.png)Source: “Touch Targets on Touchscreens” by Neilsen Norman Group. ([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/9-glowbaby-mobileapp-nursingtimer.png))

In the same vein, [SC SC 2.5.8 acknowledges that smaller touch targets](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#exceptions) — such as those used in map apps — [may contextually be exempt](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#exceptions):

For
 example, in digital maps, the position of pins is analogous to the
position of places shown on the map. If there are many pins close
together, the spacing between pins and neighboring pins will often be
below 24 CSS pixels. It is essential to show the pins at the correct map
 location; therefore, the Essential exception applies.

[…]

When
 the "Essential" exception is applicable, authors are strongly
encouraged to provide equivalent functionality through alternative means
 to the extent practical.

Note that **this exemption language is not carte blanche to make your own work an exception to the rule**.
 It is more of a mechanism, and an acknowledgment that broadly applied
rules may have exceptions that are worth thinking through and
documenting for future reference.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Further Considerations [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#further-considerations)

We also want to consider the larger context of the device itself as well as the environment the device will be used in.

[Larger, more fixed position touchscreens compel larger interactive areas](https://www.nngroup.com/articles/very-large-touchscreen-ux-design/).
 Smaller devices that are moved around in space a lot (e.g.,
smartwatches) may benefit from alternate input mechanisms such as voice
commands.

What about people who are driving in a car? People in
this context probably ought to be provided straightforward, simple
interactions that are facilitated via large interactive areas to prevent
 them from taking their eyes off the road. The same could also be said
for high-stress environments like hospitals and [oil rigs](https://www.24a11y.com/2017/convince-company-tames-dinosaurs-design-inclusively/).

Similarly, [devices and apps that are designed for children](https://www.smashingmagazine.com/2024/02/practical-guide-design-children/)
 may require interactive areas that are larger than WCAG requirements
for interactive areas. So would experiences aimed at older demographics,
 where age-derived vision and motor control disability factors tend to
be more present.

Minimum conformant interactive area experiences
may also make sense in their own contexts. Data-rich, information-dense
experiences like [the Bloomberg terminal](https://www.bloomberg.com/professional/products/bloomberg-terminal/) come to mind here.

## Design Systems Are Also Worth Noting [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#design-systems-are-also-worth-noting)

While you can control what components you include in a [design system](https://www.figma.com/blog/design-systems-101-what-is-a-design-system/), you cannot control where and how they’ll be used by those who adopt and use that design system. Because of this, I suggest **defensively baking accessible defaults into your design systems** because they can go a long way toward incorporating accessible practices when they’re integrated right out of the box.

One option worth consideration is **providing an accessible range of choices**.
 Components, like buttons, can have size variants (e.g., small, medium,
and large), and you can provide a minimally conformant interactive
target on the smallest variant and then offer larger, equally conformant
 versions.

[![A panel showing three button component variants. The panel’s title reads, ‘WCAG 2.2 AA Conformant’. The first button component variant measures 24 pixels tall and is labeled ‘Variant: Small’. The second button component variant measures 36 pixels tall and is labeled ‘Variant: Medium’. The third button component variant measures 58 pixels tall and is labeled, ‘Variant: Large’.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/10-design-system-variants.png)](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/10-design-system-variants.png)([Large preview](https://files.smashing.media/articles/getting-bottom-minimum-wcag-conformant-interactive-element-size/10-design-system-variants.png))
## So, How Do We Know When We’re Good? [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#so-how-do-we-know-when-we-re-good)

There
 is no magic number or formula to get you that perfect Goldilocks “not
too small, not too large, but just right” interactive area size. It
requires knowledge of what the people who want to use your service want,
 and how they go about getting it.

The best way to learn that? **Ask people**.

Accessibility
 research includes more than just asking people who use screen readers
what they think. It’s also a lot easier to conduct than you might think!
 For example, prototypes are a great way to quickly and inexpensively
evaluate and de-risk your ideas before committing to writing production
code. “[Conducting Accessibility Research In An Inaccessible Ecosystem](https://www.smashingmagazine.com/2024/04/conducting-accessibility-research-inaccessible-ecosystem/)” by [Dr. Michele A. Williams](https://mawconsultingllc.com/) is chock full of tips, strategies, and resources you can use to help you get started with accessibility research.

## Wrapping Up [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#wrapping-up)

The bottom line is that

[“Compliant” does not always equate to “usable.” But compliance does help set baseline requirements that benefit everyone.](https://twitter.com/share?text=%0a%e2%80%9cCompliant%e2%80%9d%20does%20not%20always%20equate%20to%20%e2%80%9cusable.%e2%80%9d%20But%20compliance%20does%20help%20set%20baseline%20requirements%20that%20benefit%20everyone.%0a&url=https://smashingmagazine.com%2f2024%2f07%2fgetting-bottom-minimum-wcag-conformant-interactive-element-size%2f)

“

To sum things up:

- 24×24 pixels is the bare minimum in terms of WCAG conformance.

- Inline interactive elements, such as links placed in paragraphs, are exempt.

- 44×44 pixels is for WCAG level AAA support, and level AAA is reserved for specialized experiences.

- Human interface guidelines by the likes of Apple, Android, and other companies must ultimately confirm to WCAG.

- Devices are multimodal and can use different kinds of input concurrently.

- Baking sensible accessible defaults into design systems can go a long way to ensuring widespread compliance.

- Larger
 interactive element sizes may be helpful in many situations, but might
not be recognized as an interactive element if they are too large.

- User research can help you learn about your audience.

And, perhaps most importantly, all of this is about people and enabling them to get what they need.

### Further Reading [#](https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/#further-reading)

- [Foundations: target sizes](https://tetralogical.com/blog/2022/12/20/foundations-target-size/) (TetraLogical)

- [Large Links, Buttons, and Controls](https://www.w3.org/WAI/perspective-videos/controls/) (Web Accessibility Initiative)

- [Interaction Media Features and Their Potential (for Incorrect Assumptions)](https://css-tricks.com/interaction-media-features-and-their-potential-for-incorrect-assumptions/) (CSS-Tricks)

- [Meeting WCAG Level AAA](https://tetralogical.com/blog/2023/04/21/meeting-wcag-level-aaa/#increased-text-color-contrast) (TetraLogical)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
