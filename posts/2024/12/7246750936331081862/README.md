# Mastering SVG Arcs

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-12-28T05:05:00.000-08:00
- **Last updated:** 2025-01-13T01:43:08.636-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2024/12/mastering-svg-arcs.html](https://honeyvig.blogspot.com/2024/12/mastering-svg-arcs.html)
- **Blogger post ID:** `7246750936331081862`

---

SVG
 arcs demystified! Akshay Gupta explains how to master radii, rotation,
and arc direction to create stunning curves. Make arcs a powerful part
of your SVG toolkit for creating more dynamic, intricate designs with
confidence.

So, **I love drawing birds with code.**
 Inspired by my brother’s love for birdwatching, I admire the uniqueness
 of their feathers, colors, and sounds. But what I notice most is the
way their bodies curve and different birds can have dramatically
different curves! So, I took my love for drawing with SVG graphics and
used it to experiment with bird shapes. Over time, I’ve drawn enough to
become incredibly adept at working with arc shapes.

[![Five examples of birds drawn in SVG, including a peacock, robin, parakeet, parrot, and toucan.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mastering-svg-arcs/1-birds-with-code-svg.jpg)](https://files.smashing.media/articles/mastering-svg-arcs/1-birds-with-code-svg.jpg)([Large preview](https://files.smashing.media/articles/mastering-svg-arcs/1-birds-with-code-svg.jpg))

Here are a few of my recent works. Inspired by designs I came across on [Dribbble](https://dribbble.com), I created my versions with code. You can browse through the code for each on my [CodePen](https://codepen.io/akshaygpt).

But before we dive into creating curves with arcs, please pause here and check out Myriam Frisano’s recent article, “[SVG Coding Examples: Useful Recipes For Writing Vectors By Hand](https://www.smashingmagazine.com/2024/09/svg-coding-examples-recipes-writing-vectors-by-hand/).”
 It’s an excellent primer to the SVG syntax and it will give you solid
context heading into the concepts we’re covering here when it comes to
mastering **SVG arcs**.

## A Quick SVG Refresher [#](https://www.smashingmagazine.com/2024/12/mastering-svg-arcs/#a-quick-svg-refresher)

You
 probably know that SVGs are crisp, infinitely scalable illustrations
without pixelated degradation — vectors for the win! What you might not
know is that **few developers write SVG code.** Why? Well,
the syntax looks complicated and unfamiliar compared to, say, HTML. But
trust me, once you break it down, it’s not only possible to hand-code
SVG but also quite a bit of fun.

Let’s make sure you’re up to speed on the SVG `viewBox` because it’s a key concept when it comes to the *scalable*
 part of *SVG. We’ll use the analogy of a camera, lens, and canvas to
explain this concept. Think of your browser window as a camera and the
SVG `viewBox` as the camera lens focusing on the painting of a
 bird you’ve created (the SVG). Imagine the painting on a large canvas
that may stretch far beyond what the camera captures. The `viewBox` defines which part of this canvas is visible through the camera.

[![Illustrating the viewBox in green, like a camera lens.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mastering-svg-arcs/2-svg-viewbox.png)](https://files.smashing.media/articles/mastering-svg-arcs/2-svg-viewbox.png)([Large preview](https://files.smashing.media/articles/mastering-svg-arcs/2-svg-viewbox.png))

Let’s say we have an SVG element that we’re sizing at `600px` square with `width` and `height` attributes directly on the `<svg>` element.

```text
`<svg width="600px" height="600px">
`
```

Let’s turn our attention to the `viewBox` attribute:

```text
`<svg width="600px" height="600px" viewBox="-300 -300 600 600">
`
```

The `viewBox`
 attribute defines the internal coordinate system for the SVG, with four
 values mapping to the SVG’s x, y, width, and height in that order.

Here’s how this relates to our analogy:

- **Camera Position and Size**
The `-300, -300` represents the camera lens’ left and top edge position. Meanwhile, `600 x 600` is like the camera’s frame size, showing a specific portion of that space.

- **Unchanging Canvas Size**
Changing the `x` and `y` values adjusts where the camera points, and `width` and `height` govern how much of the canvas it frames. It doesn’t resize the actual canvas (the SVG element itself, which remains at `600`×`600` pixels). No matter where the camera is positioned or zoomed, the canvas itself remains fixed.

So, when you adjust the `viewBox`
 coordinates, you’re simply choosing a new area of the canvas to focus
on without resizing the canvas itself. This lets you control the visible
 area without changing the SVG’s actual display dimensions.

You now have the context you need to learn how to work with `<path>` elements in SVG, which is where we start working with arcs!

## The `<path>` Element

We have an `<svg>` element. And we’re viewing the element’s contents through the “lens” of a `viewBox`.

A `<path>` allows us to draw shapes. We have other elements for drawing shapes — namely `<circle>`, `<line>`, and `<polygon>` — but imagine being restricted to strict geometrical shapes as an artist. That’s where the custom `<path>` element comes in. It’s used to draw complex shapes that cannot be created with the basic ones. Think of `<path>` as a flexible container that lets you mix and match different drawing commands.

With a single `<path>`,
 you can combine multiple drawing commands into one smooth, elegant
design. Today, we’re focusing on a super specific path command: **arcs.** In other words, what we’re doing is drawing arc shapes with `<path>`.

Here’s a quick, no-frills example that places a `<path>` inside the `<svg>` example we looked at earlier:

```text
`<svg width="600px" height="600px" viewBox="-300 -300 600 600">`
  `<path d="M 0 0 A 100 100 0 1 1 200 0"`
    `fill="transparent"
    stroke="black"
    stroke-width="24"
  />
</svg>
`
```

See the Pen [Arc path animation [forked]](https://codepen.io/smashingmag/pen/bNbeQQy) by [akshaygpt](https://codepen.io/akshaygpt).

Now,
 I get it. Looking at that string of numbers for the first time is like
staring into the Matrix, right? But once you get the hang of it, you’ll
see that arcs aren’t as scary as they look.

Let’s break down the `<path>` in that example. We’ll break it down even further in the next section, but for now:

- `M 0 0` moves the path to the center of the `viewBox` but doesn’t actually “draw” anything just yet.

- `A 100 100 0 1 1 200 0` draws an arc with a radius of `100` in both the X and Y axes, ending at `(200, 0)`.

You can visualize the coordinate positions in red resulting from different `M` commands in the following demo:

See the Pen [Arc Possibilities b/w 2 points [forked]](https://codepen.io/smashingmag/pen/EaYyOGW) by [akshaygpt](https://codepen.io/akshaygpt).

See that? We have two points along the X-axis that are relative to the `viewBox`’s center, and a curved line connects them. Now, know that the numbers in an `M` command are setting coordinates, and the numbers in an `A` command draw a line along the SVG’s axes. You just drew a curve in SVG!

## Dissecting An Arc

We can zoom into the `M` and `A` commands even further to better understand what’s happening.

```text
`<path d="M 0 0 A 100 100 0 1 1 200 0" />
`
```

First off, we’re working with an arc, or more accurately, an **elliptical arc**, which is a curved line. We know that a perfect circle is merely an *ellipse*
 with equal radii in both the X and Y directions. We can change the
shape of the circle by giving it different, unmatching radii values.

This is what we know so far:

- `M`

- **`0`:** Coordinate along the X-axis.

- **`0`:** Coordinate along the Y-axis.

- `A`

- **`100`:** Radius value in the X direction.

- **`100`:** Radius value in the Y direction.

- **`200`:** The arc’s endpoint in the X-direction.

- **`0`:** The arc’s endpoint in the Y-direction.

There are three values in the `A`
 command that we sort of skipped. These are like “switches” in the sense
 that they are Boolean values that enable or disable certain things
about the arc.

- **`0`:** Rotates the arc along the X-axis.

- **`1`:** Determines whether this is a “small” arc (`0`) with a span greater than 180° or a “large” arc (`1`) with a span greater than 180°.

- **`1`:** Sets whether the arc “sweeps” in a clockwise direction or a counter-clockwise direction, where `0` equals clockwise and `1` equals counter-clockwise.

If we take this information and re-write the `<path>` with these definitions, then it starts to come together more clearly:

```text
`<path d="
  M <x-coordinate> <y-coordinate>
  A <radius-x> <radius-y> <rotation-x> <large-arc-flag> <sweep-flag> <endpoint-x> <endpoint-y>
" />
`
```

Maybe we can simplify that a bit using abbreviations:

```text
`<path d="
  M <x> <y>
  A <rx> <ry> <rotation> <arc> <sweep> <ex> <ey>
" />
`
```

[![Illustrating an arc’s X and Y radii, as well as the amount of its rotation.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/mastering-svg-arcs/4-illustrating-arc-x-y-radii.png)](https://files.smashing.media/articles/mastering-svg-arcs/4-illustrating-arc-x-y-radii.png)([Large preview](https://files.smashing.media/articles/mastering-svg-arcs/4-illustrating-arc-x-y-radii.png))

Let’s take this information and start playing with values to see how it behaves.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Visualizing The Possibilities

Again, if this is the `<path>` we’re starting with:

```text
`<path d="M 0 0 A 100 100 0 1 1 200 0"/>
`
```

Then,
 we can manipulate it in myriad ways. Mathematically speaking, you can
create an infinite number of arcs between any two points by adjusting
the parameters. Here are a few variations of an arc that we get when all
 we do is change the arc’s endpoints in the X (`<ex>`) and Y (`<ey>`) directions.

See the Pen [Arc Possibilities b/w 2 points [forked]](https://codepen.io/smashingmag/pen/WbexYLV) by [akshaygpt](https://codepen.io/akshaygpt).

Or, let’s control the arc’s width and height by updating its radius in the X direction (`<rx>`) and the Y direction (`<ry>`). If we play around with the `<rx>` value, we can manipulate the arc’s height:

See the Pen [Rx [forked]](https://codepen.io/smashingmag/pen/xbKOQMr) by [akshaygpt](https://codepen.io/akshaygpt).

Similarly, we can manipulate the arc’s width by updating the `<ry>` value:

See the Pen [Ry [forked]](https://codepen.io/smashingmag/pen/mybEQvG) by [akshaygpt](https://codepen.io/akshaygpt).

Let’s see what happens when we rotate the arc along its X-axis (`<rotation>`). This parameter rotates the arc’s ellipse around its center. It won’t affect circles, but it’s a game-changer for ellipses.

See the Pen [x-axis-rotation [forked]](https://codepen.io/smashingmag/pen/VYZjVRx) by [akshaygpt](https://codepen.io/akshaygpt).

Even with a fixed set of endpoints and radii (`<rx>` and `<ry>`), and a given angle of rotation, four distinct arcs can connect them. That’s because we have the `<arc>` flag value that can be one of two values, as well as the `<sweep>` flag that is also one of two values. Two boolean values, each with two arguments, give us four distinct possibilities.

See the Pen [4 cases [forked]](https://codepen.io/smashingmag/pen/wBwWQOb) by [akshaygpt](https://codepen.io/akshaygpt).

And lastly, adjusting the arc’s endpoint along the X (`<ex>`) and Y (`<ey>`) directions shifts the arc’s location without changing the overall shape.

See the Pen [endx, endy [forked]](https://codepen.io/smashingmag/pen/xbKOQeL) by [akshaygpt](https://codepen.io/akshaygpt).
## Wrapping Up

And
 there you have it, SVG arcs demystified! Whether you’re manipulating
radii, rotation, or arc direction, you now have all the tools to master
these beautiful curves. With practice, arcs will become just another
part of your SVG toolkit, one that gives you the power to create **more dynamic, intricate designs** with confidence.

So
 keep playing, keep experimenting, and soon you’ll be bending arcs like a
 pro — making your SVGs not just functional but beautifully artistic. If
 you enjoyed this dive into arcs, drop a like or share it with your
friends. Let’s keep pushing the boundaries of what SVG can do!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
