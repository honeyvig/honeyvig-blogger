# Optimising SVGs

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-08-21T01:45:00.000-07:00
- **Last updated:** 2025-09-23T06:12:24.161-07:00
- **Labels:** Animation, CSS, Design, SVG
- **Original article:** [https://honeyvig.blogspot.com/2025/08/optimising-svgs.html](https://honeyvig.blogspot.com/2025/08/optimising-svgs.html)
- **Blogger post ID:** `5129329101235398829`

---

What’s the best way to make your SVGs faster, simpler, and more manageable? In this article, pioneering author and web designer explains the process he relies on *to* prepare, optimise, and structure SVGs for animation and beyond.

SVG animations take me back to the Hanna-Barbera cartoons I watched as a kid. Shows like *Wacky Races*, *The Perils of Penelope Pitstop*, and, of course, [*Yogi Bear*](https://en.wikipedia.org/wiki/Yogi_Bear). They inspired me to lovingly recreate some classic [Toon Titles](https://stuffandnonsense.co.uk/toon-titles) using CSS, SVG, and SMIL animations.

But
 getting animations to load quickly and work smoothly needs more than
nostalgia. It takes clean design, lean code, and a process that makes
complex SVGs easier to animate. Here’s how I do it.

Whether for personal projects or commercial work, preparing SVGs well
 ensures they’re accessible. Optimising them ensures they load quickly,
especially on mobile, and thinking carefully about how they’re
structured makes maintaining them easier. I’ve developed a **process that balances visuals with accessibility and performance** and makes complex SVGs easier to work with.

So, to explain my process, I’ve chosen an episode of *The Yogi Bear Show*
 called “Bewitched Bear,” first broadcast in January 1960. In this
story, Yogi steals a witch’s broom to help him grab “pic-a-nic” baskets.

“Hey, hey, hey!”

## Start Clean And Design With Optimisation In Mind

Keeping
 things simple is key to making SVGs that are optimised and ready to
animate. Tools like Adobe Illustrator convert bitmap images to vectors,
but the output often contains too many extraneous groups, layers, and
masks. Instead, I start cleaning in Sketch, work from a reference image,
 and use the Pen tool to create paths.

**Tip**: [Affinity Designer](https://affinity.serif.com/en-gb/designer/) (UK) and [Sketch](https://www.sketch.com)
 (Netherlands) are alternatives to Adobe Illustrator and Figma. Both are
 independent and based in Europe. Sketch has been my default design app
since Adobe killed Fireworks.

## Beginning With Outlines

For
 these Toon Titles illustrations, I first use the Pen tool to draw black
 outlines with as few anchor points as possible. The more points a shape
 has, the bigger a file becomes, so simplifying paths and reducing the
number of points makes an SVG much smaller, often with no discernible
visual difference.

[![Two outlines with different anchor points](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/3-outlines-anchor-points.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/3-outlines-anchor-points.png)**Left**: 160 anchor points. **Right**: 80 points. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/3-outlines-anchor-points.png))

Bearing
 in mind that parts of this Yogi illustration will ultimately be
animated, I keep outlines for this Bewitched Bear’s body, head, collar,
and tie separate so that I can move them independently. The head might
nod, the tie could flap, and, like in those classic cartoons, Yogi’s
collar will hide the joins between them.

[![Separate outlines for body, head, collar and tie, and broom.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/4-separate-outlines.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/4-separate-outlines.png)Separate outlines for body, head, collar and tie, and broom. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/4-separate-outlines.png))
## Drawing Simple Background Shapes [#](https://www.smashingmagazine.com/2025/06/smashing-animations-part-4-optimising-svgs/#drawing-simple-background-shapes)

With
 the outlines in place, I use the Pen tool again to draw new shapes,
which fill the areas with colour. These colours sit behind the outlines,
 so they don’t need to match them exactly. The fewer anchor points, the
smaller the file size.

[![Original vector artwork and a simplified version with Adobe Illustrator](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/5-simple-background-shapes.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/5-simple-background-shapes.png)**Left**: Original vector artwork, 8 Kb. **Right**: Simplified using Adobe Illustrator, 2 Kb. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/5-simple-background-shapes.png))

Sadly,
 neither Affinity Designer nor Sketch has tools that can simplify paths,
 but if you have it, using Adobe Illustrator can shave a few extra
kilobytes off these background shapes.

[![An illustration how to simplify paths with Adobe Illustrator](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/6-adobe-illustrator-simplify-paths.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/6-adobe-illustrator-simplify-paths.png)Adobe Illustrator: Object → Path → Simplify. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/6-adobe-illustrator-simplify-paths.png))
## Optimising The Code [#](https://www.smashingmagazine.com/2025/06/smashing-animations-part-4-optimising-svgs/#optimising-the-code)

It’s not just metadata that makes SVG bulkier. The way you export from your design app also affects file size.

[![Vector artwork ready for optimisation.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/7-vector-artwork-ready-optimisation.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/7-vector-artwork-ready-optimisation.png)Vector artwork ready for optimisation. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/7-vector-artwork-ready-optimisation.png))

Exporting
 just those simple background shapes from Adobe Illustrator includes
unnecessary groups, masks, and bloated path data by default. Sketch’s
code is barely any better, and there’s plenty of room for improvement,
even in its SVGO Compressor code. I rely on Jake Archibald’s [SVGOMG](https://jakearchibald.github.io/svgomg/), which uses SVGO v3 and consistently delivers the best optimised SVGs.

[![Jake Archibald’s SVGOMG online optimisation tool.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/8-jake-archibald-svgomg-online-optimisation-tool.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/8-jake-archibald-svgomg-online-optimisation-tool.png)Jake Archibald’s SVGOMG online optimisation tool. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/8-jake-archibald-svgomg-online-optimisation-tool.png))
## Layering SVG Elements [#](https://www.smashingmagazine.com/2025/06/smashing-animations-part-4-optimising-svgs/#layering-svg-elements)

My process for preparing SVGs for animation goes well beyond drawing vectors and optimising paths — it also includes how I **structure the code**
 itself. When every visual element is crammed into a single SVG file,
even optimised code can be a nightmare to navigate. Locating a specific
path or group often feels like searching for a needle in a haystack.

[![Toon Titles recreation of the Yogi Bear title card](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/9-yogi-bear-title-card-toon-titles-recreation.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/9-yogi-bear-title-card-toon-titles-recreation.png)Yogi Bear title card design by Lawrence Goble (1958). Toon Titles recreation. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/9-yogi-bear-title-card-toon-titles-recreation.png))

That’s
 why I develop my SVGs in layers, exporting and optimising one set of
elements at a time — always in the order they’ll appear in the final
file. This lets me build the master SVG gradually by pasting it in each
cleaned-up section. For example, I start with backgrounds like this
gradient and title graphic.

[![Gradient background and title graphic.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/10-gradient-background-title-graphic.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/10-gradient-background-title-graphic.png)Gradient background and title graphic. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/10-gradient-background-title-graphic.png))

Instead of facing a wall of SVG code, I can now easily identify the background gradient’s path and its associated `linearGradient`,
 and see the group containing the title graphic. I take this opportunity
 to add a comment to the code, which will make editing and adding
animations to it easier in the future:

```text
`<svg ...>
  <defs>
    <!-- ... -->
  </defs>
  <path fill="url(#grad)" d="…"/>
  <!-- TITLE GRAPHIC -->
  <g>
    <path … />
    <!-- ... -->
  </g>
</svg>
`
```

[![Trail with Gaussian Blur.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/11-trail-gaussian-blur.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/11-trail-gaussian-blur.png)Trail with Gaussian Blur. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/11-trail-gaussian-blur.png))

Next,
 I add the blurred trail from Yogi’s airborne broom. This includes
defining a Gaussian Blur filter and placing its path between the
background and title layers:

```text
`<svg ...>
  <defs>
    <linearGradient id="grad" …>…</linearGradient>
    <filter id="trail" …>…</filter>
  </defs>
  <!-- GRADIENT -->
  <!-- TRAIL -->
  <path filter="url(#trail)" …/>
  <!-- TITLE GRAPHIC -->
</svg>
`
```

[![Yogi Bear’s magical stars.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/12-yogi-bear-magical-stars.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/12-yogi-bear-magical-stars.png)Yogi Bear’s magical stars. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/12-yogi-bear-magical-stars.png))

Then come the magical stars, added in the same sequential fashion:

```text
`<svg ...>
  <!-- GRADIENT -->
  <!-- TRAIL -->
  <!-- STARS -->
  <!-- TITLE GRAPHIC -->
</svg>
`
```

To keep everything organised and animation-ready, I create an empty group that will hold all the parts of Yogi:

```text
`<g id="yogi">...</g>
`
```

[![Added Yogi Bear’s component parts](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/13-yogi-bear-component-parts.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/13-yogi-bear-component-parts.png)Sequentially adding Yogi Bear’s component parts. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/13-yogi-bear-component-parts.png))

Then I build Yogi from the ground up — starting with background props, like his broom:

```text
`<g id="broom">...</g>
`
```

Followed by grouped elements for his body, head, collar, and tie:

```text
`<g id="yogi">
  <g id="broom">…</g>
  <g id="body">…</g>
  <g id="head">…</g>
  <g id="collar">…</g>
  <g id="tie">…</g>
</g>
`
```

[![Toon Titles recreation of the Yogi Bear title card](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/14-yogi-bear-title-card-toon-titles-recreation.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/14-yogi-bear-title-card-toon-titles-recreation.png)Yogi Bear title card design by Lawrence Goble (1958). Toon Titles recreation. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/14-yogi-bear-title-card-toon-titles-recreation.png))

Since
 I export each layer from the same-sized artboard, I don’t need to worry
 about alignment or positioning issues later on — they’ll all slot into
place automatically. I keep my code **clean**, **readable**, and **ordered logically** by layering elements this way. It also makes animating smoother, as each component is easier to identify.

## Reusing Elements With `<use>`

When
 duplicate shapes get reused repeatedly, SVG files can get bulky fast.
My recreation of the “Bewitched Bear” title card contains 80 stars in
three sizes. Combining all those shapes into one optimised path would
bring the file size down to 3KB. But I want to animate individual stars,
 which would almost double that to 5KB:

```text
`<g id="stars">
 <path class="star-small" fill="#eae3da" d="..."/>
 <path class="star-medium" fill="#eae3da" d="..."/>
 <path class="star-large" fill="#eae3da" d="..."/>
 <!-- ... -->
</g>
`
```

Moving the stars’ `fill` attribute values to their parent group reduces the overall weight a little:

```text
`<g id="stars" fill="#eae3da">
 <path class="star-small" d="…"/>
 <path class="star-medium" d="…"/>
 <path class="star-large" d="…"/>
 <!-- ... -->
</g>
`
```

[![Yogi Bear’s sparkling stars.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/15-yogi-bear-sparkling-stars.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/15-yogi-bear-sparkling-stars.png)Yogi Bear’s sparkling stars. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/15-yogi-bear-sparkling-stars.png))

But a more efficient and manageable option is to define each star size as a reusable template:

```text
`<defs>
  <path id="star-large" fill="#eae3da" fill-rule="evenodd" d="…"/>
  <path id="star-medium" fill="#eae3da" fill-rule="evenodd" d="…"/>
  <path id="star-small" fill="#eae3da" fill-rule="evenodd" d="…"/>
</defs>
`
```

With
 this setup, changing a star’s design only means updating its template
once, and every instance updates automatically. Then, I reference each
one using `<use>` and position them with `x` and `y` attributes:

```text
`<g id="stars">
  <!-- Large stars -->
  <use href="#star-large" x="1575" y="495"/>
  <!-- ... -->
  <!-- Medium stars -->
  <use href="#star-medium" x="1453" y="696"/>
  <!-- ... -->
  <!-- Small stars -->
  <use href="#star-small" x="1287" y="741"/>
  <!-- ... -->
</g>
`
```

This
 approach makes the SVG easier to manage, lighter to load, and faster to
 iterate on, especially when working with dozens of repeating elements.
Best of all, it keeps the markup clean **without compromising on flexibility or performance**.

## Adding Animations

The
 stars trailing behind Yogi’s stolen broom bring so much personality to
the animation. I wanted them to sparkle in a seemingly random pattern
against the dark blue background, so I started by defining a keyframe
animation that cycles through different `opacity` levels:

```text
`@keyframes sparkle {
  0%, 100% { opacity: .1; }
  50% { opacity: 1; }
}
`
```

Next, I applied this looping animation to every `use` element inside my stars group:

```text
`#stars use {
  animation: sparkle 10s ease-in-out infinite;
}
`
```

The secret to creating a convincing twinkle lies in **variation**. I staggered animation delays and durations across the stars using `nth-child` selectors, starting with the quickest and most frequent sparkle effects:

```text
`/* Fast, frequent */
#stars use:nth-child(n + 1):nth-child(-n + 10) {
  animation-delay: .1s;
  animation-duration: 2s;
}
`
```

From
 there, I layered in additional timings to mix things up. Some stars
sparkle slowly and dramatically, others more randomly, with a variety of
 rhythms and pauses:

```text
`/* Medium */
#stars use:nth-child(n + 11):nth-child(-n + 20) { ... }

/* Slow, dramatic */
#stars use:nth-child(n + 21):nth-child(-n + 30) { ... }

/* Random */
#stars use:nth-child(3n + 2) { ... }

/* Alternating */
#stars use:nth-child(4n + 1) { ... }

/* Scattered */
#stars use:nth-child(n + 31) { ... }
`
```

By
 thoughtfully structuring the SVG and reusing elements, I can build
complex-looking animations without bloated code, making even a simple
effect like changing `opacity` sparkle.

[![Yogi Bear](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/16-subtle-movements-yogi-bear.png)](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/16-subtle-movements-yogi-bear.png)Subtle movements bring Yogi Bear to life. ([Large preview](https://files.smashing.media/articles/smashing-animations-part-4-optimising-svgs/16-subtle-movements-yogi-bear.png))

Then, for added realism, I make Yogi’s head wobble:

```text
`@keyframes headWobble {
  0% { transform: rotate(-0.8deg) translateY(-0.5px); }
  100% { transform: rotate(0.9deg) translateY(0.3px); }
}

#head {
  animation: headWobble 0.8s cubic-bezier(0.5, 0.15, 0.5, 0.85) infinite alternate;
}
`
```

His tie waves:

```text
`@keyframes tieWave {
  0%, 100% { transform: rotateZ(-4deg) rotateY(15deg) scaleX(0.96); }
  33% { transform: rotateZ(5deg) rotateY(-10deg) scaleX(1.05); }
  66% { transform: rotateZ(-2deg) rotateY(5deg) scaleX(0.98); }
}

#tie {
  transform-style: preserve-3d;
  animation: tieWave 10s cubic-bezier(0.68, -0.55, 0.27, 1.55) infinite;
}
`
```

His broom swings:

```text
`@keyframes broomSwing {
  0%, 20% { transform: rotate(-5deg); }
  30% { transform: rotate(-4deg); }
  50%, 70% { transform: rotate(5deg); }
  80% { transform: rotate(4deg); }
  100% { transform: rotate(-5deg); }
}

#broom {
  animation: broomSwing 4s cubic-bezier(0.5, 0.05, 0.5, 0.95) infinite;
}
`
```

And, finally, Yogi himself gently rotates as he flies on his magical broom:

```text
`@keyframes yogiWobble {
  0% { transform: rotate(-2.8deg) translateY(-0.8px) scale(0.998); }
  30% { transform: rotate(1.5deg) translateY(0.3px); }
  100% { transform: rotate(3.2deg) translateY(1.2px) scale(1.002); }
}

#yogi {
  animation: yogiWobble 3.5s cubic-bezier(.37, .14, .3, .86) infinite alternate;
}
`
```

All
 these subtle movements bring Yogi to life. By developing structured
SVGs, I can create animations that feel full of character without
writing a single line of JavaScript.

Try this yourself:

See the Pen [Bewitched Bear CSS/SVG animation [forked]](https://codepen.io/smashingmag/pen/bNdwJBN) by [Andy Clarke](https://codepen.io/malarkey).
## Conclusion

Whether you’re recreating a classic title card or animating icons for an interface, the principles are the same:

- Start clean,

- Optimise early, and

- Structure everything with animation in mind.

SVGs offer incredible creative freedom, but only if kept **lean** and **manageable**.
 When you plan your process like a production cell — layer by layer,
element by element — you’ll spend less time untangling code and more
time bringing your work to life.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
