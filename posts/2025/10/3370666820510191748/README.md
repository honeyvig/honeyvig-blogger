# Designing For TV: Principles, Patterns And Practical Guidance (Part 2)

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-12T01:46:00.000-07:00
- **Last updated:** 2025-10-12T01:46:52.199-07:00
- **Labels:** Design, Inspiration, TV, UX
- **Original article:** [https://honeyvig.blogspot.com/2025/10/designing-for-tv-principles-patterns.html](https://honeyvig.blogspot.com/2025/10/designing-for-tv-principles-patterns.html)
- **Blogger post ID:** `3370666820510191748`

---

it’s
 time to get practical. In the second part of the series, you’ll explore
 the building blocks of the “10-foot experience” and how to best utilise
 them in your designs.

Having covered the developmental history and legacy of TV in [**Part 1**](https://www.smashingmagazine.com/2025/08/designing-tv-evergreen-pattern-shapes-tv-experiences/),
 let’s now delve into more practical matters. As a quick reminder, the
“10-foot experience” and its reliance on the six core buttons of any
remote form the basis of our efforts, and as you’ll see, most principles
 outlined simply reinforce the unshakeable foundations.

In this
article, we’ll sift through the systems, account for layout constraints,
 and distill the guidelines to understand the essence of TV interfaces.
Once we’ve collected all the main ingredients, we’ll see what we can do
to elevate these inherently simplistic experiences.

Let’s dig in, and let’s get practical!

## The Systems

When
 it comes to hardware, TVs and set-top boxes are usually a few
generations behind phones and computers. Their components are made to
run lightweight systems optimised for viewing, energy efficiency, and
longevity. Yet even within these constraints, different platforms offer
varying performance profiles, conventions, and price points.

Some notable platforms/systems of today are:

- **Roku**, the most affordable and popular, but severely bottlenecked by weak hardware.

- **WebOS**, most common on LG devices, relies on web standards and runs well on modest hardware.

- **Android TV**, considered very flexible and customisable, but relatively demanding hardware-wise.

- **Amazon Fire**,
 based on Android but with a separate ecosystem. It offers great smooth
performance, but is slightly more limited than stock Android.

- **tvOS**, by Apple, offering a high-end experience followed by a high-end price with extremely low customizability.

Despite
 their differences, all of the platforms above share something in
common, and by now you’ve probably guessed that it has to do with *the remote*. Let’s take a closer look:

If these remotes were stripped down to just the D-pad, OK, and BACK
 buttons, they would still be capable of successfully navigating any TV
interface. It is this shared control scheme that allows for the [agnostic approach](https://www.techtarget.com/whatis/definition/agnostic) of this article with broadly applicable guidelines, regardless of the manufacturer.

Having already discussed the TV remote in detail in [**Part 1**](https://www.smashingmagazine.com/2025/08/designing-tv-evergreen-pattern-shapes-tv-experiences/),
 let’s turn to the second part of the equation: the TV screen, its
layout, and the fundamental building blocks of TV-bound experiences.

## TV Design Fundamentals 

### The Screen 

With
 almost one hundred years of legacy, TV has accumulated quite some
baggage. One recurring topic in modern articles on TV design is the
concept of “[overscan](https://en.wikipedia.org/wiki/Overscan)” — a legacy concept from the era of cathode ray tube ([CRT](https://en.wikipedia.org/wiki/Cathode-ray_tube))
 screens. Back then, the lack of standards in production meant that
television sets would often crop the projected image at its edges. To
address this inconsistency, broadcasters created guidelines to keep
important content from being cut off.

[![Diagram showing the TV screen safe area. The inner frame is labeled ‘Title Safe’ and the outer ‘Action Safe’, illustrating traditional TV overscan zones used to keep key content visible on all TV displays.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/2-safe-zones.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/2-safe-zones.jpg)Overscan guides on a 16:9 image. Broadcasters differentiate between title safe and action safe areas. (Photo by [Tom Morbey](https://unsplash.com/photos/man-in-white-t-shirt-and-brown-pants-riding-skateboard-on-brown-sand-during-daytime-r1SwcagHVG0)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/2-safe-zones.jpg))

While
 overscan gets mentioned occasionally, we should call it what it really
is — a thing of the past. Modern panels display content with greater
precision, making thinking in terms of title and action safe areas
rather archaic. Today, we can simply consider the **margins** and get the same results.

[![Diagram showing the TV red margin frames on all sides of an image, illustrating how overscan areas can be simplified into consistent screen margins for modern TV layouts.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/3-tv-margins.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/3-tv-margins.jpg)Simplifying overscan, we can turn it into margins. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/3-tv-margins.jpg))

[Google calls for a 5% margin layout](https://developer.android.com/design/ui/tv/guides/styles/layouts) and [Apple advises](https://developer.apple.com/design/human-interface-guidelines/layout)
 a 60-point margin top and bottom, and 80 points on the sides in their
Layout guidelines. The standard is not exactly clear, but the takeaway
is simple: leave some breathing room between screen edge and content,
like you would in any thoughtful layout.

[![Diagram showing the TV screen safe area. A dark central rectangle represents the usable safe zone, inset by 60 points from the top and bottom and 80 points from the left and right edges. These margins ensure content isn't clipped or hard to see on TVs with overscan.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/4-tvos-safe-zones.png)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/4-tvos-safe-zones.png)Be
 prepared for a wide range of TV sizes and adhere to the screen’s safe
area. Inset primary content 60 points from the top/bottom of the screen,
 and 80 points from the sides. (Image source: [Layout, Apple Developer Docs](https://developer.apple.com/design/human-interface-guidelines/layout)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/4-tvos-safe-zones.png))

Having left some baggage behind, we can start considering what to put within and outside the defined bounds.

### The Layout [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#the-layout)

Considering
 the device is made for content consumption, streaming apps such as
Netflix naturally come to mind. Broadly speaking, all these interfaces
share a common layout structure where a vast collection of content is
laid out in a simple **grid**.

[![Screenshot of Netflix’s TV interface showing horizontally scrolling content shelves with thumbnail images of shows and movies arranged in rows, illustrating a common layout pattern used in TV apps.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/5-netflix-tv-ui.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/5-netflix-tv-ui.jpg)The Netflix TV UI features ‘content shelves,’ a common design pattern for TV apps. (Photo by [Rasmus Larsen](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1698138139)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/5-netflix-tv-ui.jpg))

These
 horizontally scrolling groups (sometimes referred to as “shelves”)
resemble rows of a bookcase. Typically, they’ll contain dozens of items
that don’t fit into the initial “fold”, so we’ll make sure the last
visible item “peeks” from the edge, subtly indicating to the viewer
there’s more content available if they continue scrolling.

If we were to define a standard 12-column layout grid, with a 2-column-wide item, we’d end up with something like this:

[![12-column TV layout grid with two horizontal content shelves. Each shelf contains rectangular tiles, each spanning 2 columns. The tiles are aligned to the grid, and the last tile in each row extends beyond the visible screen area.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/6-twelve-column-grid-layout.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/6-twelve-column-grid-layout.jpg)Example of a 12-column layout with 80px margin on the sides. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/6-twelve-column-grid-layout.jpg))

As you can see, the last item falls outside the “safe” zone.

**Tip:** A useful trick I discovered when designing TV interfaces was to utilise an *odd*
 number of columns. This allows the last item to fall within the defined
 margins and be more prominent while having little effect on the entire
layout. We’ve concluded that overscan is not a prominent issue these
days, yet an additional column in the layout helps *completely* circumvent it. Food for thought!

[![3-column TV layout grid with two horizontal content shelves and 80-pixel side margins. Each tile spans 2 columns. The 13th column allows more of the final tile in each row to be visible, though it still extends slightly beyond the screen edge.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/7-thirteen-column-grid-layout.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/7-thirteen-column-grid-layout.jpg)Example
 of a 13-column layout with 80px margin on the sides. One additional
column within the set bounds gives more prominence to the last visible
item on the shelf. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/7-thirteen-column-grid-layout.jpg))
### Typography [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#typography)

TV
 design requires us to practice restraint, and this becomes very
apparent when working with type. All good typography practices apply to
TV design too, but I’d like to point out two specific takeaways.

First, accounting for the distance, everything (including type) needs to **scale up**.
 Where 16–18px might suffice for web baseline text, 24px should be your
starting point on TV, with the rest of the scale increasing
proportionally.

“Typography can become especially tricky in 10-ft experiences. When in doubt, **go larger**.”

— [Molly Lafferty](https://marvelapp.com/blog/designing-for-television/) (Marvel Blog)

With that in mind, the second piece of advice would be to **start with a small 5–6 size scale**
 and adjust if necessary. The simplicity of a TV experience can, and
should, be reflected in the typography itself, and while small, such a
scale will do all the “heavy lifting” if set correctly.

[![A type scale with five text sizes and weights, demonstrating a simplified system suitable for TV interfaces.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/8-type-application.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/8-type-application.jpg)A 5–6 size type scale can carry the “burden” of a TV interface. (Image source: [TV UI Base Type Scale](https://www.figma.com/community/file/1533026722522937199), by Milan Balać) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/8-type-application.jpg))

What you see in the example above is a scale I reduced from [Google](https://developer.android.com/design/ui/tv/guides/styles/typography) and [Apple](https://developer.apple.com/design/human-interface-guidelines/typography)
 guidelines, with a few size adjustments. Simple as it is, this scale
served me well for years, and I have no doubt it could do the same for
you.

#### Freebie [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#freebie)

If you’d like to use my basic reduced type scale Figma design file for kicking off your own TV project, feel free to do so!

[![A screenshot of the first page in the Figma design file by the author Milan Balać. Below the screenshot there is a link which points to the Figma file.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/9-figma-freebie.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/9-figma-freebie.jpg)[TV UI Base Type Scale](https://www.figma.com/community/file/1533026722522937199) (Figma Design file, [CC-BY](https://creativecommons.org/licenses/by/4.0/) license) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/9-figma-freebie.jpg))
### Color [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#color)

Imagine
 watching TV at night with the device being the only source of light in
the room. You open up the app drawer and select a new streaming app; it
loads into a pretty splash screen, and — bam! — a bright interface opens
 up, which, amplified by the dark surroundings, blinds you for a
fraction of a second. That right there is our main consideration when
using color on TV.

Built for cinematic experiences and often used
in dimly lit environments, TVs lend themselves perfectly to darker and
more subdued interfaces. Bright colours, especially pure white (`#ffffff`), will translate to maximum luminance and may be straining on the eyes. As a general principle, you should **rely on a more muted color palette**.
 Slightly tinting brighter elements with your brand color, or undertones
 of yellow to imitate natural light, will produce less visually
unsettling results.

Finally, without a pointer or touch capabilities, it’s crucial to **clearly highlight**
 interactive elements. While using bright colors as backdrops may be
overwhelming, using them sparingly to highlight element states in a
highly contrasting way will work perfectly.

[![A row of buttons, with one button animating into a high-contrast focus state, where its color shifts from a dark tone to a bright, light color against a dark background. This illustrates how TV interfaces visually emphasize the selected element.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/10-button-focus-basic-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/11-button-focus-basic.gif)A
 focus state is the underlying principle of TV navigation. Most
commonly, it relies on creating high contrast between the focused and
unfocused elements. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/11-button-focus-basic.gif))

This highlighting of UI elements is what TV leans on heavily — and it is what we’ll discuss next.

### Focus [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#focus)

In [Part 1](https://www.smashingmagazine.com/2025/08/designing-tv-evergreen-pattern-shapes-tv-experiences/),
 we have covered how interacting through a remote implies a certain
detachment from the interface, mandating reliance on a focus state to
carry the burden of TV interaction. This is done by visually accenting
elements to anchor the user’s eyes and map any subsequent movement
within the interface.

If you have ever written HTML/CSS, you might recall the use of the `:focus` [CSS pseudo-class](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus). While it’s primarily an accessibility feature on the web, it’s the **core of interaction** on TV, with more flexibility added in the form of two additional directions thanks to a dedicated D-pad.

#### Focus Styles

There are a few standard ways to style a focus state. Firstly, there’s **scaling** — enlarging the focused element, which creates the illusion of depth by moving it closer to the viewer.

[![A horizontal row of image cards where one enlarges slightly on focus, demonstrating a common TV UI technique where focused elements scale up to indicate selection, especially when using image-only content.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/12-focus-scale-base-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/13-focus-scale-base.gif)Example of scaling elements on focus. This is especially common in cases where only images are used for focusable elements. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/13-focus-scale-base.gif))

Another common approach is to **invert** background and text colors.

[![A horizontal row of image cards where one changes its background from dark to light on focus, demonstrating color inversion as a common technique for highlighting selected cards in TV interfaces.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/14-focus-bg-base-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/15-focus-bg-base.gif)Color inversion on focus, common for highlighting cards. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/15-focus-bg-base.gif))

Finally, a **border** may be added around the highlighted element.

[![A horizontal row of image cards where one displays a bright border on focus, illustrating how outlining is used in TV interfaces to visually highlight the selected element.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/16-focus-bg-base-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/17-focus-border-base.gif)Example of border highlights on focus. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/17-focus-border-base.gif))

These
 styles, used independently or in various combinations, appear in all TV
 interfaces. While execution may be constrained by the specific system,
the purpose remains the same: **clear and intuitive feedback, even from across the room**.

[![A horizontal row of three image cards, each demonstrating a different combination of focus styles: the first scales and changes background color, the second changes background color and adds a border, and the third scales and adds a border — illustrating how focus states can be mixed for visual emphasis in TV interfaces.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/18-focus-combo-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/19-focus-combo.gif)The three basic styles can be combined to produce more focus state variants. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/19-focus-combo.gif))

Having
 set the foundations of interaction, layout, and movement, we can start
building on top of them. The next chapter will cover the most common
elements of a TV interface, their variations, and a few tips and tricks
for button-bound navigation.

## Common TV UI Components

Nowadays,
 the core user journey on television revolves around browsing (or
searching through) a content library, selecting an item, and opening a
dedicated screen to watch or listen.

This translates into a few fundamental screens:

- **Library** (or Home) for content browsing,

- **Search** for specific queries, and

- **A player screen** focused on content playback.

These screens are built with a handful of components optimized for the [10-foot experience](https://en.wikipedia.org/wiki/10-foot_user_interface), and while they are often found on other platforms too, it’s worth examining how they differ on TV.

### Menus

Appearing as a horizontal bar along the top edge of the screen, or as a vertical sidebar, the **menu**
 helps move between the different screens of an app. While its
orientation mostly depends on the specific system, it does seem TV
favors the side menu a bit more.

[![Netflix TV interface with an expanded vertical side menu overlaying content tiles, showing navigation options like Watch Now, Browse, and Search, while dimming the background to keep focus on the menu.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/20-netflix-sidebar-expanded.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/20-netflix-sidebar-expanded.jpg)The Netflix side menu expanded. (Photo by [Variety](https://variety.com/2019/digital/news/netflix-watch-now-test-1203431588/)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/20-netflix-sidebar-expanded.jpg))

Both
 menu types share a common issue: the farther the user navigates away
from the menu (vertically, toward the bottom for top-bars; and
horizontally, toward the right for sidebars), the more button presses
are required to get back to it. Fortunately, usually a Back button shortcut is added to allow for immediate menu focus, which greatly improves usability.

Example
 of a top menu in Prime Video. As soon as focus is moved from the first
shelf toward the bottom, the top menu disappears. Interestingly, Prime
Video implemented both menus for different purposes: the sidebar for
global navigation between screens, and the top menu for filtering.

While
 not without its flaws, the side menu remains persistently on the
screen, no matter how far you move away from it. Paired with “Back” for
quick refocusing, it offers a slightly more consistent experience.

That
 said, the problem will arise a lot sooner for top menus, which, paired
with the issue of having to hide or fade the element, makes a *persistent sidebar* a more common pick in TV user interfaces, and allows for a more consistent experience.

### Shelves, Posters, And Cards

We’ve
 already mentioned shelves when covering layouts; now let’s shed some
more light on this topic. The “shelves” (horizontally scrolling groups)
form the basis of TV content browsing and are commonly populated with
posters in three different aspect ratios: **2:3**, **16:9**, and **1:1**.

**2:3**
 posters are common in apps specializing in movies and shows. Their
vertical orientation references traditional movie posters, harkening
back to the cinematic experiences TVs are built for. Moreover, their
narrow shape allows more items to be immediately visible in a row, and
they rarely require any added text, with titles baked into the poster
image.

[![Grid of vertically oriented 2:3 Netflix posters showing various movie and show titles, illustrating the common use of poster-style imagery in TV interfaces for visually dense content browsing.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/21-netflix-2-3-posters.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/21-netflix-2-3-posters.jpg)Netflix 2:3 posters. (Photo by [Xbox Wire](https://news.xbox.com/en-us/2023/05/10/join-the-netflix-xbox-insider-preview/)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/21-netflix-2-3-posters.jpg))

**16:9**
 posters abide by the same principles but with a horizontal orientation.
 They are often paired with text labels, which effectively turn them
into cards, commonly seen on platforms like YouTube. In the absence of
dedicated poster art, they show stills or playback from the videos,
matching the aspect ratio of the media itself.

[![Amazon Prime Video interface displaying a row of 16:9 horizontally oriented posters for various shows and movies, illustrating the use of media thumbnails with aspect ratios matching video content.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/22-amazon-prime-16-9-posters.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/22-amazon-prime-16-9-posters.jpg)Amazon Prime 16:9 posters. (Photo by [Amazon](https://techcrunch.com/2022/06/15/amazon-revamps-fire-tv-user-interface-with-new-home-screen-improved-navigation-and-more/)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/22-amazon-prime-16-9-posters.jpg))

**1:1**
 posters are often found in music apps like Spotify, their shape
reminiscent of album art and vinyl sleeves. These squares often get used
 in other instances, like representing channel links or profile tiles,
giving more visual variety to the interface.

[![Spotify TV interface displaying square 1:1 posters for playlists and albums in a grid layout, reflecting the visual style of album art and offering a consistent, music-focused browsing experience.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/23-spotify-1-1-posters.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/23-spotify-1-1-posters.jpg)Spotify 1:1 posters. (Photo by [Henrik Adler](https://www.linkedin.com/pulse/today-we-released-spotify-apple-tv-henrik-adler/)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/23-spotify-1-1-posters.jpg))

All
 of the above can co-exist within a single app, allowing for richer
interfaces and breaking up otherwise uniform content libraries.

And speaking of breaking up content, let’s see what we can do with **spotlights**!

### Spotlights [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#spotlights)

Typically
 taking up the entire width of the screen, these eye-catching components
 will highlight a new feature or a promoted piece of media. In a sea of
uniform shelves, they can be placed strategically to introduce aesthetic
 diversity and disrupt the monotony.

[![Large spotlight component with abstract background art and a call-to-action message, spanning the full width of the row to draw attention and visually break up the content grid in a TV interface.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/24-spotlight-main.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/24-spotlight-main.jpg)Example of a large spotlight component, with “Create Account” and “Login” buttons. (Photo by [Joel Filipe](https://unsplash.com/photos/multicolored-abstract-painting-QwoNAhbmLLo)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/24-spotlight-main.jpg))

A
 spotlight can be a focusable element by itself, or it could expose
several actions thanks to its generous space. In my ventures into TV
design, I relied on a few different spotlight sizes, which allowed me to
 place multiples into a single row, all with the purpose of highlighting
 different aspects of the app, without breaking the form to which
viewers were used.

[![Two horizontally arranged spotlight components, each featuring a large portrait, title, and call-to-action label, showing a smaller spotlight variant that fits two items per row while clearly indicating interactivity.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/25-spotlight-half.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/25-spotlight-half.jpg)Defining
 a few spotlight variants comes in handy — a smaller variant allows
promoting two items per row while maintaining a strong visual presence.
In this example, the entire element is focusable, but exposing an action
 label helps communicate what will happen upon selection. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/25-spotlight-half.jpg))[![Two compact spotlight components arranged in a row, featuring large portraits and bold titles without action buttons — illustrating a minimized layout that maintains visual impact while saving vertical space.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/26-spotlight-mini.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/26-spotlight-mini.jpg)In
 their most compressed version, the spotlights reduce their vertical
footprint, doing away with actions and focusing solely on visuals and
titles to preserve space while still drawing attention. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/26-spotlight-mini.jpg))

Posters,
 cards, and spotlights shape the bulk of the visual experience and
content presentation, but viewers still need a way to find specific
titles. Let’s see how **search** and **input** are handled on TV.

### Search And Entering Text

Manually browsing through content libraries can yield results, but having the ability to **search** will speed things up — though not without some hiccups.

TVs
 allow for text input in the form of on-screen keyboards, similar to the
 ones found in modern smartphones. However, inputting text with a remote
 control is quite inefficient given the restrictiveness of its control
scheme. For example, typing “hey there” on a mobile keyboard requires 9
keystrokes, but about 38 on a TV (!) due to the movement between
characters and their selection.

Typing with a D-pad may be an arduous task, but at the same time, having the ability to search is unquestionably useful.

[![Roku TV interface showing an on-screen grid keyboard used for text input, with a search query partially entered and matching content displayed on the right. This illustrates the standard grid layout commonly used for TV search.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/27-roku-search.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/27-roku-search.jpg)Example
 of an on-screen keyboard for Roku. The grid keyboard layout is the most
 common on generally all platforms, aside from tvOS. (Photo by [Roku](https://developer.roku.com/docs/developer-program/discovery/search/implementing-search.md)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/27-roku-search.jpg))

Luckily
 for us, keyboards are accounted for in all systems and usually come in
two varieties. We’ve got the grid layouts used by most platforms and a
horizontal layout in support of the touch-enabled and gesture-based
controls on tvOS. Swiping between characters is significantly faster,
but this is yet another pattern that can only be enhanced, not replaced.

[![tvOS on-screen keyboard with a horizontally scrolling layout of letters, numbers, and symbols, designed for gesture-based input using a touch-enabled remote.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/28-tvos-horizontal-keyboard.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/28-tvos-horizontal-keyboard.jpg)The tvOS horizontal keyboard is designed to support touch and gesture-enabled remote controllers. (Photo by [Andrew Cunningham](https://arstechnica.com/gadgets/2016/03/mini-review-tvos-9-2-fixes-all-the-apple-tvs-biggest-problems/)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/28-tvos-horizontal-keyboard.jpg))

[Modernization
 has made things significantly easier, with search autocomplete
suggestions, device pairing, voice controls, and remotes with physical
keyboards, but on-screen keyboards will likely remain a necessary
fallback for quite a while. And no matter how cumbersome this fallback
may be, we as designers need to consider it when building for TV.](https://twitter.com/share?text=%0aModernization%20has%20made%20things%20significantly%20easier,%20with%20search%20autocomplete%20suggestions,%20device%20pairing,%20voice%20controls,%20and%20remotes%20with%20physical%20keyboards,%20but%20on-screen%20keyboards%20will%20likely%20remain%20a%20necessary%20fallback%20for%20quite%20a%20while.%20And%20no%20matter%20how%20cumbersome%20this%20fallback%20may%20be,%20we%20as%20designers%20need%20to%20consider%20it%20when%20building%20for%20TV.%0a&url=https://smashingmagazine.com%2f2025%2f09%2fdesigning-tv-principles-patterns-practical-guidance%2f)

“

### Players And Progress Bars

While all the different sections of a TV app serve a purpose, **the Player**
 takes center stage. It’s where all the roads eventually lead to, and
where viewers will spend the most time. It’s also one of the rare
instances where focus gets lost, allowing for the interface to get out
of the way of enjoying a piece of content.

Arguably, players are
the most complex features of TV apps, compacting all the different
functionalities into a single screen. Take YouTube, for example, its
player doesn’t just handle expected playback controls but also supports
content browsing, searching, reading comments, reacting, and navigating
to channels, all within a single screen.

[![YouTube TV player interface during video playback, displaying a range of controls including playback speed, quality, like/dislike, and related video thumbnails. This showcases the app’s extensive in-player functionality.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/29-youtube-android-player.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/29-youtube-android-player.jpg)The YouTube TV app features one of the most robust players out there. (Photo by [Rita El Khoury](https://www.androidpolice.com/2021/06/07/youtube-on-android-tv-just-added-the-feature-ive-been-wanting-for-years/)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/29-youtube-android-player.jpg))

Compared to YouTube, Netflix offers a very lightweight experience guided by the nature of the app.

Still, every player has a basic set of controls, the foundation of which is the **progress bar**.

[![Netflix TV app media player interface shown during playback, featuring a minimalist design with only essential controls: pause, back, subtitles, skip, and a progress bar with time indicators. Compared to the more complex YouTube player, this stripped-down layout prioritizes simplicity and keeps the focus on the content.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/30-netflix-player.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/30-netflix-player.jpg)Netflix TV app media player. (Photo by [Netflix](https://play.google.com/store/apps/details?id=com.netflix.ninja)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/30-netflix-player.jpg))

The
 progress bar UI element serves as a visual indicator for content
duration. During interaction, focus doesn’t get placed on the bar
itself, but on a movable knob known as the “scrubber.” It is by moving
the scrubber left and right, or stopping it in its tracks, that we can
control playback.

Another indirect method of invoking the progress bar is with the good old Play and Pause
 buttons. Rooted in the mechanical era of tape players, the universally
understood triangle and two vertical bars are as integral to the TV
legacy as the D-pad. No matter how minimalist and sleek the modern
player interface may be, these symbols remain a staple of the viewing
experience.

[![Close-up of a player showing physical playback control buttons: record (red dot), play (right-pointing triangle), stop (square), rewind (double left arrows), and fast forward (double right arrows). Japanese labels appear above each button. (Note: The pause button (two vertical bars) is not shown in the picture.)](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/31-physical-playback-controls.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/31-physical-playback-controls.jpg)Transcending language barriers, the simple symbols for playback controls are universally recognisable. (Photo by [TAKA@P.P.R.S](https://commons.wikimedia.org/wiki/File:SONY_ICZ-R50_025_(5434919279).jpg)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/31-physical-playback-controls.jpg))

The
 presence of a scrubber may also indicate the type of content. Video on
demand allows for the full set of playback controls, while live streams
(unless DVR is involved) will do away with the scrubber since viewers
won’t be able to rewind or fast-forward.

Earlier iterations of
progress bars often came bundled with a set of playback control buttons,
 but as viewers got used to the tools available, these controls often
got consolidated into the progress bar and scrubber themselves.

### Bringing It All Together

With
 the building blocks out of the box, we’ve got everything necessary for a
 basic but functional TV app. Just as the six core buttons make remote
navigation possible, the components and principles outlined above help
guide purposeful TV design. The more context you bring, the more you’ll
be able to expand and combine these basic principles, creating an
experience unique to your needs.

Before we wrap things up, I’d
like to share a few tips and tricks I discovered along the way — tips
and tricks which I wish I had known from the start. Regardless of how
simple or complex your idea may be, these may serve you as useful tools
to help add depth, polish, and finesse to any TV experience.

## Thinking Beyond The Basics

Like
 any platform, TV has a set of constraints that we abide by when
designing. But sometimes these norms are applied without question,
making the already limited capabilities feel even more restraining.
Below are a handful of less obvious ideas that can help you design more
thoughtfully and flexibly for the big screen.

### Long Press [#](https://www.smashingmagazine.com/2025/09/designing-tv-principles-patterns-practical-guidance/#long-press)

Most modern remotes support **press-and-hold gestures** as a subtle way to enhance the functionality, especially on remotes with fewer buttons available.

For example, holding directional buttons when browsing content speeds up scrolling, while holding Left/Right during playback speeds up timeline seeking. In many apps, a single press of the OK button opens a video, but holding it for longer opens a contextual menu with additional actions.

Example of long-press interaction on YouTube.

While
 not immediately apparent, press-and-hold is often used in many
instances of TV experiences, essentially doubling the capabilities of a
single button. Depending on context, you can map certain buttons to have
 an additional action and give more depth to the interface without
making it convoluted.

And speaking of *mapping*, let’s see how we can utilize it to our benefit.

### Remapping Keys And The Importance Of Context

While not as flexible as long-press, button functions can be contextually remapped. For example, Amazon’s Prime Video maps the Up
 button to open its X-Ray feature during playback. Typically, all
directional buttons open video controls, so repurposing one for a custom
 feature cleverly adds interactivity with little tradeoff.

[![A paused scene from The Lord of the Rings: The Rings of Power on Prime Video shows playback controls and the X-Ray feature. The screen highlights character information, bonus content, and book links at the bottom. A subtle hint suggests pressing the Up button to access the full X-Ray view.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/32-amazon-xray-button-mapping.jpg)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/32-amazon-xray-button-mapping.jpg)Upon opening playback controls, Prime Video allows opening the X-Ray feature with another press of the Up button. (Photo by [Amazon](https://www.amazon.com/salp/xray)) ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/32-amazon-xray-button-mapping.jpg))

[With
 limited input, context becomes a powerful tool. It not only declutters
the interface to allow for more focus on specific tasks, but also
enables the same set of buttons to trigger different actions based on
the viewer’s location within an app.](https://twitter.com/share?text=%0aWith%20limited%20input,%20context%20becomes%20a%20powerful%20tool.%20It%20not%20only%20declutters%20the%20interface%20to%20allow%20for%20more%20focus%20on%20specific%20tasks,%20but%20also%20enables%20the%20same%20set%20of%20buttons%20to%20trigger%20different%20actions%20based%20on%20the%20viewer%e2%80%99s%20location%20within%20an%20app.%0a&url=https://smashingmagazine.com%2f2025%2f09%2fdesigning-tv-principles-patterns-practical-guidance%2f)

“

Another great example is YouTube’s **scrubber interaction**.
 Once the scrubber is moved, every other UI element fades. This cleans
up the viewer’s working area, so to speak, narrowing the interface to a
single task. In this state — and only in this state — pressing Up one more time moves away from scrubbing and into browsing by chapter.

YouTube’s chaptering can only be utilized after initiating timeline seeking.

This is such an elegant example of expanding restraint, and adding *more* only *when necessary*. I hope it inspires similar interactions in your TV app designs.

### Efficient Movement On TV

At
 its best, every action on TV “costs” at least one click. There’s no
such thing as aimless cursor movement — if you want to move, you must
press a button. We’ve seen how cumbersome it can be inside a keyboard,
but there’s also something we can learn about efficient movement in
these restrained circumstances.

Going back to the Homescreen, we
can note that vertical and horizontal movement serve two distinct roles.
 Vertical movement switches between groups, while horizontal movement
switches items within these groups. No matter how far you’ve gone inside
 a group, a single vertical click will move you into another.

[![A grid of focusable items is organized into labeled groups (Group A, B, and C). Horizontal navigation moves between items within the same group (e.g., A1 to A2), while vertical navigation switches between groups (e.g., A1 to B1 to C1). Each group change requires only a single button press, illustrating an efficient and predictable movement model.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/33-horizontal-group-movement-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/34-horizontal-group-movement.gif)Every step on TV “costs” an action, so we might as well optimize movement. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/34-horizontal-group-movement.gif))

This
 subtle difference — two axes with separate roles — is the most
efficient way of moving in a TV interface. Reversing the pattern:
horizontal to switch groups, and vertical to drill down, will work like a
 charm as long as you keep the role of each axis well defined.

[![A vertically structured layout with three labeled groups (Group A, B, and C) arranged in columns. Navigating vertically moves within a group (e.g., A1 to A2 to A3), while horizontal input switches between groups (e.g., A1 to B1 to C1). This design maintains consistent and predictable movement, requiring only one directional press to traverse either within or across groups.](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/35-vertical-group-movement-800.gif)](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/36-vertical-group-movement.gif)Properly applied in a vertical layout, the principles of optimal movement remain the same. ([Large preview](https://files.smashing.media/articles/designing-tv-principles-patterns-practical-guidance/36-vertical-group-movement.gif))

Quietly
 brilliant and easy to overlook, this pattern powers almost every step
of the TV experience. Remember it, and use it well.

### Thinking Beyond JPGs

After covering in detail many of the technicalities, let’s finish with some visual polish.

Most
 TV interfaces are driven by tightly packed rows of cover and poster
art. While often beautifully designed, this type of content and layouts
leave little room for visual flair. For years, the flat JPG, with its
small file size, has been a go-to format, though contemporary
alternatives like [WebP](https://en.wikipedia.org/wiki/WebP) are slowly taking its place.

Meanwhile,
 we can rely on the tried and tested PNG to give a bit more shine to our
 TV interfaces. The simple fact that it supports transparency can help
the often-rigid UIs feel more sophisticated. Used strategically and
paired with simple focus effects such as background color changes, PNGs
can bring subtle moments of delight to the interface.\

Moreover,
 if transformations like scaling and rotating are supported, you can
really make those rectangular shapes come alive with layering multiple
assets.

As
 you probably understand by now, these little touches of finesse don’t
go out of bounds of possibility. They simply find more room to breathe
within it. But with such limited capabilities, it’s best to learn all
the different tricks that can help make your TV experiences stand out.

## Closing Thoughts

Rooted
 in legacy, with a limited control scheme and a rather “shallow”
interface, TV design reminds us to do the best with what we have at our
disposal. The restraints I outlined are not meant to induce
claustrophobia and make you feel limited in your design choices, but
rather to serve you as *guides*. It is by accepting that fact that we can find freedom and new avenues to explore.

This
 two-part series of articles, just like my experience designing for TV,
was not about reinventing the wheel with radical ideas. It was about
understanding its nuances and contributing to what’s already there with
my personal touch.

If you find yourself working in this design
field, I hope my guide will serve as a warm welcome and will help you do
 your finest work. And if you have any questions, do leave a comment,
and I will do my best to reply and help.

Good luck!

### Further Reading

- “[Design for TV](https://developer.android.com/design/ui/tv/guides/foundations/design-for-tv),” by Android Developers
*Great
 TV design is all about putting content front and center. It’s about
creating an interface that’s easier to use and navigate, even from a
distance. It’s about making it easier to find the content you love, and
to enjoy it in the best possible quality.*

- “[TV Guidelines: A quick kick-off on designing for Television Experiences](https://uxdesign.cc/guidelines-designing-for-television-experience-524f19ab6357),” by Andrea Pacheco
*Just
 like designing a mobile app, designing a TV application can be a fun
and complex thing to do, due to the numerous guidelines and best
practices to follow. Below, I have listed the main best practices to
keep in mind when designing an app for a 10-foot screen.*

- “[Designing for Television – TV Ui design](https://marvelapp.com/blog/designing-for-television/),” by Molly Lafferty
*We’re
 no longer limited to a remote and cable box to control our TVs; we’re
using Smart TVs, or streaming from set-top boxes like Roku and Apple TV,
 or using video game consoles like Xbox and PlayStation. And each of
these devices allows a user interface that’s much more powerful than
your old-fashioned on-screen guide.*

- “[Rethinking User Interface Design for the TV Platform](https://www.toptal.com/designers/ui/tv-ui-design),” by Pascal Potvin
*Designing
 for television has become part of the continuum of devices that require
 a rethink of how we approach user interfaces and user experiences.*

- “[Typography for TV](https://developer.android.com/design/ui/tv/guides/styles/typography),” by Android Developers
*As
 television screens are typically viewed from a distance, interfaces
that use larger typography are more legible and comfortable for users.
TV Design’s default type scale includes contrasting and flexible type
styles to support a wide range of use cases.*

- “[Typography](https://developer.apple.com/design/human-interface-guidelines/typography),” by Apple Developer docs
*Your
 typographic choices can help you display legible text, convey an
information hierarchy, communicate important content, and express your
brand or style.*

- “[Color on TV](https://developer.android.com/design/ui/tv/guides/foundations/color-on-tv),” by Android Developers
*Color
 on TV design can inspire, set the mood, and even drive users to make
decisions. It’s a powerful and tangible element that users notice first.
 As a rich way to connect with a wide audience, it’s no wonder color is
an important step in crafting a high-quality TV interface.*

- “[Designing for Television — TV UI Design](https://marvelapp.com/blog/designing-for-television/),” by Molly Lafferty (Marvel Blog)
*Today,
 we’re no longer limited to a remote and cable box to control our TVs;
we’re using Smart TVs, or streaming from set-top boxes like Roku and
Apple TV, or using video game consoles like Xbox and PlayStation. And
each of these devices allows a user interface that’s much more powerful
than your old-fashioned on-screen guide.*

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
