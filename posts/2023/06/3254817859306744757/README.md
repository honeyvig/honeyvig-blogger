# Designing Sticky Menus: UX Guidelines

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-06-23T17:51:00.001-07:00
- **Last updated:** 2023-07-24T07:21:46.564-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/06/designing-sticky-menus-ux-guidelines.html](https://honeyvig.blogspot.com/2023/06/designing-sticky-menus-ux-guidelines.html)
- **Blogger post ID:** `3254817859306744757`

---

Are
 sticky headers always a good idea? Best practices for designing sticky
headers, with examples, UX guidelines and usability considerations.

We often rely on **sticky headers**
 to point user’s attention to critical features or calls to action.
Think of sidebar navigation, CTAs, sticky headers and footers, “fixed”
rows or columns in tables, and floating buttons. We’ve already looked
into mobile navigation patterns in [Smart Interface Design Patterns](https://smart-interface-design-patterns.com/), but sticky menus deserve a closer look.

As
 users scroll, a sticky menu always stays in sight. And typically, it’s
considered to be a good feature, especially if the menus are frequently
used and especially if we want to [speed up navigation](https://www.smashingmagazine.com/2012/09/sticky-menus-are-quicker-to-navigate/).

[![Two examples of sticky menus with Sverigesradio on the left and  TV Gids on the right](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/1-sticky-menus-sverigesradio-tv-gids.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/1-sticky-menus-sverigesradio-tv-gids.png)Multiple sticky menus in use: On [Sverigesradio](https://sverigesradio.se/kanaler) and [TV Gids](https://www.tvgids.nl/gids/14-05-2023/npo1), with multiple chained sticky menus. ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/1-sticky-menus-sverigesradio-tv-gids.png))

However, sticky menus also come with a few disadvantages. In his recent article on [Sticky Menus Are Problematic, And What To Do Instead](https://adamsilver.io/blog/the-problem-with-sticky-menus-and-what-to-do-instead/), Adam Silver argues about some common usability issues of sticky menus — and how to solve them. Let’s take a closer look.

## When Sticky Menus Are Useful [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#when-sticky-menus-are-useful)

How do we decide if a menu should be sticky or not? This depends on the **primary job**
 of a page. If it’s designed to primarily convey information and we
don’t expect a lot of navigation, then sticky menus aren’t very helpful.

[![A sticky bar on France TV](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/2-sticky-bar-france-tv.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/2-sticky-bar-france-tv.png)A helpful sticky bard for navigation through channels on [France TV](https://www.france.tv/). ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/2-sticky-bar-france-tv.png))

However,
 if we expect users to navigate between different views on a page a lot
and stay on the page while doing so — as it often is on long landing
pages, **product pages, and filters** — then having access to navigation, A-Z or tabs [can be very helpful](https://www.nngroup.com/articles/sticky-headers/).

Also, when users **compare features in a data table**,
 sticky headers help them verify that they always look at the right
piece of data. That’s where sticky headers or columns can help and aid
understanding. That’s why sticky bars are so frequently used **in eCommerce**, and in my experience, they improve the discoverability of content and speed of interaction.

## Keep Sticky Headers Small, But Large Enough To Avoid Rage Taps [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#keep-sticky-headers-small-but-large-enough-to-avoid-rage-taps)

The downside of sticky menus is that they typically make it more difficult for users to explore the page as **they obscure content**.
 Full-width bars on mobile and desktop are common, but they need to be
compact, especially on narrow screens. And they need to accommodate for [accessible tap sizes](https://smart-interface-design-patterns.com/articles/accessible-tap-target-sizes/) to prevent rage taps and rage clicks.

[![A sticky bar navigation of a postal service](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/3-sticky-bar-navigation-postal-service.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/3-sticky-bar-navigation-postal-service.png)Postal Service from Iceland with four items in the sticky bar navigation (now changed). (Source: [Posturinn](https://posturinn.is/)) ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/3-sticky-bar-navigation-postal-service.png))

Typically, that means we **can’t have more than five items**
 in the sticky bar navigation. The choice of the items displayed in the
sticky menu should be informed by the most important tasks that users
need to perform on the website. If you have more than five items, you
probably might need to look into some sort of an overflow menu, as
displayed by [Samsung](https://www.samsung.com/us/tvs/neoqled-tv/picture-quality-sound/).

[![Sticky overflow menu at Samsung](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/4-sticky-overflow-menu-samsung.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/4-sticky-overflow-menu-samsung.png)Sticky overflow menu at [Samsung](https://www.samsung.com/us/tvs/neoqled-tv/picture-quality-sound/). ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/4-sticky-overflow-menu-samsung.png))

Whenever
 users have to deal with forms on a page on mobile, consider replacing
sticky menus with accordions. Virtual keyboards typically take **up to 60% of the screen**, and with a sticky bar in view, filling in a form quickly becomes nothing short of impossible.

More after jump! Continue reading below ↓

**Boost your UX skills** with **[Smart Interface Design Patterns](https://smart-interface-design-patterns.com/)**, a 9h-video library by Vitaly Friedman. With **100s of real-life examples**, design guidelines and a friendly live UX training. [Check the free preview](https://www.youtube.com/watch?v=aSP5oR9g-ss&ab_channel=SmashingMagazine).

[Jump to the UX video course ↬](https://smart-interface-design-patterns.com/)

[![Feature Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8c98e7f9-8e62-4c43-b833-fc6bf9fea0a9/video-course-smart-interface-design-patterns-vitaly-friedman.jpg)](https://smart-interface-design-patterns.com/)

## Accessibility Issues of Sticky Menus [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#accessibility-issues-of-sticky-menus)

By their nature, sticky menus always live on top of the content and often **cause accessibility issues**.
 They break when users zoom in. They often block the content for
keyboard users who tab through the content. They obscure links and other
 focusable elements. And there is often not **enough contrast** between the menu and the content area.

[![Example of a poor contrast between the sticky sub-menu-navigation and the content area](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/5-sticky-sub-menu-navigation-accessibility-issues.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/5-sticky-sub-menu-navigation-accessibility-issues.png)Poor contrast between the sticky sub-menu-navigation and the content area can cause accessibility issues. Discovered via [NN/Group](https://www.nngroup.com/articles/sticky-headers/). ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/5-sticky-sub-menu-navigation-accessibility-issues.png))

Whenever
 we implement a sticky menu, we need to make sure that focusable
elements are still visible with a sticky menu in action. And this also
goes for internal page anchors that need to account for the sticky bar
with the **scroll-padding** property in CSS.

## Avoid Multiple Scrollbars Of Long Sticky Menus [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#avoid-multiple-scrollbars-of-long-sticky-menus)

When sticky menus become lengthy, the last items on the list **become difficult to access**. We could make them visible with some sort of an **overflow** menu, but often they appear as scrollable panes, causing multiple scroll bars.

[![A large sticky sidebar navigation of the Australian Bureau of Statistics](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/6-sticky-sidebar-navigation-australian-bureau-statistics.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/6-sticky-sidebar-navigation-australian-bureau-statistics.png)[Australian Bureau of Statistics](https://www.abs.gov.au) with a large sticky sidebar navigation. ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/6-sticky-sidebar-navigation-australian-bureau-statistics.png))

Not only does this behavior cause **discoverability issues**,
 but it’s also often a cause for mistakes and repetitive actions on a
page. Ideally, we would prevent it by keeping the number of items short,
 but often it’s not possible or can’t be managed properly.

[![Example of an accordion menu on Smashing Magazine](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/7-accordion-menu-smashing-magazine.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/7-accordion-menu-smashing-magazine.png)Showing and hiding cart details when needed. On Smashing Magazine. ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/7-accordion-menu-smashing-magazine.png))

A way out is to **show the menu as an accordion instead**
 in situations when the space is limited, especially on mobile devices.
That’s what we do at Smashing Magazine in the checkout, with a button
that reveals and hides the contents of the cart when needed.

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-angular.svg)

It has never been more accessible to have a Data Grid ready in a day.

            Try Our Grid](https://bit.ly/kendo_ui_angular)

## Partially Persistent Menus [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#partially-persistent-menus)

Because sticky menus often take up too much space, we could **reveal them when needed**
 and hide them when a user is focused on the content. That’s the idea
behind partially persistent headers: as a user starts scrolling down,
the menu disappears, but then any scrolling up prompts the menu to
appear again.

[![Partially persistent menu](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/8-partially-persistent-menu.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/8-partially-persistent-menu.png)Partially persistent menu on [CB2](https://www.cb2.com), appearing when you need it, and disappearing when you don't need it. ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/8-partially-persistent-menu.png))

The
 issue with this pattern is that sometimes users just want to jump back
to a previous section of the page or double-check some details in a
previous paragraph, and the menu often gets in the way. Page Laubheimer
from NN/Group recommends using a **slide-in animation** that [is roughly 300–400ms long](https://www.nngroup.com/articles/sticky-headers/) and will preserve the natural feel without being distracting.

## Alternatives To Sticky Menus [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#alternatives-to-sticky-menus)

In some situations, we might not need a sticky menu after all. We can avoid their downsides with **shorter pages**, or lengthy pages which repeat relevant calls-to-actions or navigation *within* the page.

[![Tables of Contents displayed on UK Government and New Zealand Government websites](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/sticky-menus-ux-guidelines/9-tables-of-contents.png)](https://files.smashing.media/articles/sticky-menus-ux-guidelines/9-tables-of-contents.png)Tables of Contents displayed on [UK Government](https://www.gov.uk/find-legal-advice) and [New Zealand Government](https://www.govt.nz/browse/immigration-and-visas/visas-and-travel/) websites. ([Large preview](https://files.smashing.media/articles/sticky-menus-ux-guidelines/9-tables-of-contents.png))

We could display a **table of contents**
 on the top of the page and bring the user’s attention to the table of
contents with a back-to-top link at the bottom of the page.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Wrapping Up [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#wrapping-up)

Whenever
 the job of the page is to help users act, save, and compare, or we
expect users to rely on navigation a lot, we might consider displaying
sticky navigation. They are most harmful when there isn’t enough space
anyway, as it often is with forms on mobile devices.

Sticky menus do come at a cost, as we need to account for usability and accessibility issues, especially for **zooming, keyboard navigation, and anchor jumps**. Add them if you need them, but be careful in plugging them in by default.

We
 need to prioritize what matters and remove what doesn’t. And too often,
 the focus should lie entirely on content and not navigation.

You can find more details on **navigation UX** in the [**video library on Smart Interface Design Patterns**](https://smart-interface-design-patterns.com) 🍣 — with a **live UX training** that’s coming up in September this year.

### Further Resources [#](https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/#further-resources)

Of
 course, the techniques listed above barely scratch the surface. Here
are wonderful articles around sticky headers, from design considerations
 to technical implementations:

- “[The Problem With Sticky Menus, And What To Do Instead](https://adamsilver.io/blog/the-problem-with-sticky-menus-and-what-to-do-instead/)”, by [Adam Silver](https://www.linkedin.com/in/adambsilver?miniProfileUrn=urn%3Ali%3Afs_miniProfile%3AACoAAAKPgv4BhBlcQZzpi3QD2sssbjghdYhQI1o),

- “[Sticky Headers: 5 Ways To Make Them Better](https://www.nngroup.com/articles/sticky-headers/)”, by Page Laubheimer,

- “[A Different Approach To Sticky In-page Navigation](https://uxdesign.cc/porting-long-scroll-content-to-a-small-screen-a-different-approach-to-sticky-in-page-navigation-ca94f15262fe)”, by Corey Snyder.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
