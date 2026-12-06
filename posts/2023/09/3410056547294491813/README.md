# The Path To Awesome CSS Easing With The linear() Function

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-09-23T08:42:00.000-07:00
- **Last updated:** 2023-11-04T02:26:48.865-07:00
- **Labels:** Animation, Coding, CSS
- **Original article:** [https://honeyvig.blogspot.com/2023/09/the-path-to-awesome-css-easing-with.html](https://honeyvig.blogspot.com/2023/09/the-path-to-awesome-css-easing-with.html)
- **Blogger post ID:** `3410056547294491813`

---

With the new CSS `linear()`
 easing function on the horizon, the possibilities of what we can do to
create natural-feeling animations and transitions in the future are
greatly expanded. Jhey Tompkins looks at the current state of CSS easing
 in this article and demonstrates what we can expect from `linear()`, including handy tools to get your hands on it today.

To paraphrase a saying that has always stuck with me: *“The best animation is that which goes unnoticed.”*
 One of the most important concepts of motion design on the web is
making motion “feel right.” At the same time, CSS has been fairly
limited when it comes to creating animations and transitions that feel
natural and are unobtrusive to the user experience.

Fortunately,
that’s changing. Today, let’s look at new easing capabilities arriving
in CSS. Specifically, I want to demonstrate the easing superpowers of `linear()`
 — a new easing function that is currently defined in the CSS Easing
Level 2 specification in the Editor’s Draft. Together, we’ll explore its
 ability to craft custom easing curves that lead to natural-feeling UI
movement.

The fact that `linear()` is in the Editor’s
Draft status means we’re diving into something still taking shape and
could change by the time it reaches the Candidate Recommendation. As you
 might imagine, that means `linear()` has [limited support](https://caniuse.com/mdn-css_types_easing-function_linear-function) at this moment in time. **It is supported in Chrome and Firefox**, however, so be sure to bear that in mind as we get into some demos.

Before
 we jump straight in, there are a couple of articles I recommend
checking out. They’ve really influenced how I approach UI motion design
as a whole:

- “[Good to great UI animation tips](https://uxdesign.cc/good-to-great-ui-animation-tips-7850805c12e5),” Pablo Stanley

- “[Disney’s Motion Principles in designing interface animations](https://medium.com/@ruthiran_b/disneys-motion-principles-in-designing-interface-animations-9ac7707a2b43),” Ruthiran Babu

There
 are plenty of great resources for designing motion in UI, but those are
 two that I always keep within reach in my browser’s bookmarks, and they
 have certainly influenced this article.

## The Current State Of Easing In CSS [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#the-current-state-of-easing-in-css)

We define CSS easing with either the `animation-timing-function` or `transition-timing-function` properties, depending on whether we are working with an animation or transition respectively.

[Duration is all about timing, and timing has a big impact on the movement’s naturalness.](https://twitter.com/share?text=%0aDuration%20is%20all%20about%20timing,%20and%20timing%20has%20a%20big%20impact%20on%20the%20movement%e2%80%99s%20naturalness.%0a&url=https://smashingmagazine.com%2f2023%2f09%2fpath-css-easing-linear-function%2f)

“

But, until recently, CSS has limited us to the following easing functions:

- `linear`,

- `steps`,

- `ease`,

- `ease-in`,

- `ease-out`,

- `ease-in-out`,

- `cubic-bezier()`.

For a refresher, check out this demo that shows the effect of different timings on how this car travels down the track.

See the Pen [Traditional CSS Easing Options [forked]](https://codepen.io/smashingmag/pen/PoXmRJQ) by [Jhey](https://codepen.io/jh3y).

The `cubic-bezier()` function has traditionally provided the most flexibility for creating easing with a little character. The site [cubic-bezier.com](https://cubic-bezier.com) is a great resource for creating bespoke easing functions. Otherwise, figuring out the exact curve values can be a chore.

This
 is the current state of easing in CSS. We’ll get to the shiny, new
stuff in a bit. But first, I think it’s a good idea to revisit how
easing functions influence easing behavior in curvatures.

Meet **[Smashing Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end, design & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. With Brad Frost, Stéph Walter and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

## Visualizing Easing Curves [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#visualizing-easing-curves)

We can visualize different easings with a graphical curve. The site [easings.net](https://easings.net/) does a good job of providing options that can be used with the `cubic-bezier()` timing function.

[![Easing curves which represent movement’s behavior](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/path-css-easing-linear-function/1-easing-curve-represents-movement-behavior.png)](https://files.smashing.media/articles/path-css-easing-linear-function/1-easing-curve-represents-movement-behavior.png)An
 easing curve represents the movement’s behavior. The left end is the
start of the movement, and the segments in blue represent faster
movement. ([Large preview](https://files.smashing.media/articles/path-css-easing-linear-function/1-easing-curve-represents-movement-behavior.png))

Easing curves can also be viewed in Chromium DevTools, allowing you to inspect any curve applied to a transition or animation.

[![A screenshot showing how to edit the curves](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/path-css-easing-linear-function/2-editable-curves.png)](https://files.smashing.media/articles/path-css-easing-linear-function/2-editable-curves.png)The curves are directly editable with the toggles on each endpoint. ([Large preview](https://files.smashing.media/articles/path-css-easing-linear-function/2-editable-curves.png))
## Getting “Extra” Easing With `linear()` [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#getting-extra-easing-with-linear)

But
 what if you need something a little extra than what’s available? For
example, what about a bounce? Or a spring? These are the types of easing
 functions that we are unable to achieve with a `cubic-bezier()` curve.

**This is where the new `linear()` easing function comes into play,** [pioneered](https://github.com/w3c/csswg-drafts/pull/6533) by [Jake Archibald](https://twitter.com/jaffathecake) and defined in the [CSS Easing Level 2 specification](https://drafts.csswg.org/css-easing-2/#linear-easing-function-examples), which is currently in the Editor’s Draft. MDN describes it well:

The `linear()`
 function defines a piecewise linear function that interpolates linearly
 between its points, allowing you to approximate more complex animations
 like bounce and elastic effects.

In other words, it’s a
way to plot a graph with as many points as you like to define a custom
easing curve. That’s pretty special and opens new possibilities we could
 not do before with CSS animations and transitions.

For example, the easing for a bounce could look like this:

```text
`:root {
  --bounce-easing: linear(
    0, 0.004, 0.016, 0.035, 0.063, 0.098, 0.141 13.6%, 0.25, 0.391, 0.563, 0.765,
    1, 0.891 40.9%, 0.848, 0.813, 0.785, 0.766, 0.754, 0.75, 0.754, 0.766, 0.785,
    0.813, 0.848, 0.891 68.2%, 1 72.7%, 0.973, 0.953, 0.941, 0.938, 0.941, 0.953,
    0.973, 1, 0.988, 0.984, 0.988, 1
  );
}
`
```

Here’s how that looks in action:

See the Pen [Bounce Easing 🏀 [forked]](https://codepen.io/smashingmag/pen/KKbmeeQ) by [Jhey](https://codepen.io/jh3y).

A gentle reminder that [browser support](https://caniuse.com/mdn-css_types_easing-function_linear-function) is limited to Chrome and Firefox, so be sure to view the demo in one of those browsers. We’re only [waiting on Safari](https://webkit.org/standards-positions/#position-130) at the moment, so we’re almost there!

## “I’m not working all that out.” [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#i-m-not-working-all-that-out)

That
 easing example sure looks like a lot of numbers plucked straight out of
 thin air, doesn’t it? As far as complexity goes, we’re looking at
something that’s as scary as `cubic-bezier()` at first
glance. The good thing is, once you’ve defined an ease, you’re unlikely
to have to touch it again… at least for a while. It’s pretty much a
set-it-and-forget-it sort of thing.

But how do we get the numbers in the first place? Jake, the clever mind behind `linear()`, put together an [online generator](https://linear-generator.netlify.app)
 that does all the heavy lifting for us. In fact, I got the easing
values for the bounce demo straight from Jake’s handy tool. Here is a [permalink to the output](https://linear-easing-generator.netlify.app/?codeType=js&code=self.bounce+%3D+function%28pos%29+%7B%0A++const+n1+%3D+7.5625%3B%0A++const+d1+%3D+2.75%3B%0A%0A++if+%28pos+%3C+1+%2F+d1%29+%7B%0A++++return+n1+*+pos+*+pos%3B%0A++%7D+else+if+%28pos+%3C+2+%2F+d1%29+%7B%0A++++return+n1+*+%28pos+-%3D+1.5+%2F+d1%29+*+pos+%2B+0.75%3B%0A++%7D+else+if+%28pos+%3C+2.5+%2F+d1%29+%7B%0A++++return+n1+*+%28pos+-%3D+2.25+%2F+d1%29+*+pos+%2B+0.9375%3B%0A++%7D+else+%7B%0A++++return+n1+*+%28pos+-%3D+2.625+%2F+d1%29+*+pos+%2B+0.984375%3B%0A++%7D%0A%7D&simplify=0.0017&round=3).

[![linear() generator app](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/path-css-easing-linear-function/3-linear-generator-app.png)](https://files.smashing.media/articles/path-css-easing-linear-function/3-linear-generator-app.png)`linear()` generator app. ([Large preview](https://files.smashing.media/articles/path-css-easing-linear-function/3-linear-generator-app.png))

-
          [![Article image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e60c3636-2f5c-452d-bc3a-d5cc1a9c00e6/progresskendoui-primarylogo-stackedalternate.svg)

Add advanced JavaScript components such as data grids, charts, schedulers, and calendars with just a few lines of code.

            30-day free trial](https://bit.ly/kendo_ui_march)

## Where’s All Of This Going? [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#where-s-all-of-this-going)

For
 as long as I can remember, if I’ve needed some special easing for the
work I’m doing, GreenSock has been my go-to solution. Its [ease visualizer](https://greensock.com/docs/v3/Eases) is one of my favorite examples of interactive documentation.

[![GreenSock’s Ease Visualizer which demonstrates different easing curves](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/path-css-easing-linear-function/4-greensock-ease-visualizer.png)](https://files.smashing.media/articles/path-css-easing-linear-function/4-greensock-ease-visualizer.png)GreenSock’s
 Ease Visualizer demonstrates different easing curves — including custom
 curves — and provides a snippet to use with its library. ([Large preview](https://files.smashing.media/articles/path-css-easing-linear-function/4-greensock-ease-visualizer.png))

As soon as I heard about the `linear()` function, my mind went straight to: *“How can I convert GreenSock eases to CSS?”*
 Imagine how awesome it would be to have access to a popular set of
eases that can be used directly in CSS without reaching for JavaScript.

GreenSock’s
 visualizer accepts JavaScript or an SVG path. So, my first thought was
to open DevTools, grab the SVG paths from the visualizer, and drop them
into the tool. However, I encountered a hurdle because I needed to scale
 down the path coordinates for a `viewBox` of `0 0 1 1`. GreenSock’s visualizer has a `viewBox` set to `0 0 500 500`.
 I wrote a function to convert the coordinates and reverse the path to
go in the right direction. Then, I reached out to Jake with some
questions about the generator. The code is available [on GitHub](https://github.com/jakearchibald/linear-easing-generator).

In my head, I thought the SVG route made sense. But, then I [created a path](https://linear-easing-generator.netlify.app/?codeType=svg&code=M1%2C0%2C0.996%2C0.02400000000000002%2C0.99%2C0.04800000000000004%2C0.986%2C0.06999999999999995%2C0.98%2C0.09199999999999997%2C0.976%2C0.11399999999999999%2C0.97%2C0.136%2C0.966%2C0.15800000000000003%2C0.96%2C0.17800000000000005%2C0.956%2C0.19999999999999996%2C0.95%2C0.21999999999999997%2C0.946%2C0.24%2C0.94%2C0.26%2C0.9359999999999999%2C0.28%2C0.9299999999999999%2C0.30000000000000004%2C0.926%2C0.31799999999999995%2C0.92%2C0.33799999999999997%2C0.916%2C0.356%2C0.91%2C0.374%2C0.906%2C0.392%2C0.9%2C0.41000000000000003%2C0.896%2C0.42800000000000005%2C0.89%2C0.44399999999999995%2C0.886%2C0.45999999999999996%2C0.88%2C0.478%2C0.876%2C0.494%2C0.87%2C0.51%2C0.866%2C0.526%2C0.86%2C0.54%2C0.856%2C0.556%2C0.85%2C0.5720000000000001%2C0.846%2C0.5860000000000001%2C0.84%2C0.6%2C0.836%2C0.614%2C0.83%2C0.628%2C0.8260000000000001%2C0.642%2C0.8200000000000001%2C0.656%2C0.8160000000000001%2C0.6679999999999999%2C0.81%2C0.6819999999999999%2C0.806%2C0.694%2C0.8%2C0.706%2C0.796%2C0.718%2C0.79%2C0.73%2C0.786%2C0.742%2C0.78%2C0.754%2C0.776%2C0.766%2C0.77%2C0.776%2C0.766%2C0.788%2C0.76%2C0.798%2C0.756%2C0.808%2C0.75%2C0.8180000000000001%2C0.746%2C0.8280000000000001%2C0.74%2C0.838%2C0.736%2C0.848%2C0.73%2C0.856%2C0.726%2C0.866%2C0.72%2C0.874%2C0.716%2C0.884%2C0.71%2C0.892%2C0.706%2C0.9%2C0.7%2C0.908%2C0.696%2C0.916%2C0.69%2C0.924%2C0.6859999999999999%2C0.9299999999999999%2C0.6799999999999999%2C0.938%2C0.6759999999999999%2C0.946%2C0.6699999999999999%2C0.952%2C0.6659999999999999%2C0.958%2C0.6599999999999999%2C0.966%2C0.656%2C0.972%2C0.65%2C0.978%2C0.646%2C0.984%2C0.64%2C0.99%2C0.636%2C0.996%2C0.63%2C1%2C0.626%2C1.004%2C0.62%2C1.008%2C0.616%2C1.014%2C0.61%2C1.018%2C0.606%2C1.024%2C0.6%2C1.028%2C0.596%2C1.032%2C0.5900000000000001%2C1.036%2C0.5860000000000001%2C1.04%2C0.5800000000000001%2C1.044%2C0.5760000000000001%2C1.048%2C0.5700000000000001%2C1.052%2C0.5660000000000001%2C1.054%2C0.56%2C1.058%2C0.556%2C1.062%2C0.55%2C1.064%2C0.546%2C1.066%2C0.54%2C1.07%2C0.536%2C1.072%2C0.53%2C1.074%2C0.526%2C1.076%2C0.52%2C1.08%2C0.516%2C1.082%2C0.506%2C1.084%2C0.496%2C1.088%2C0.486%2C1.09%2C0.476%2C1.094%2C0.46599999999999997%2C1.096%2C0.45599999999999996%2C1.096%2C0.44599999999999995%2C1.098%2C0.43600000000000005%2C1.098%2C0.42600000000000005%2C1.098%2C0.41600000000000004%2C1.098%2C0.406%2C1.098%2C0.396%2C1.098%2C0.386%2C1.096%2C0.376%2C1.096%2C0.366%2C1.094%2C0.35%2C1.092%2C0.33599999999999997%2C1.088%2C0.31999999999999995%2C1.084%2C0.30000000000000004%2C1.08%2C0.28%2C1.074%2C0.25%2C1.064%2C0.14600000000000002%2C1.026%2C0.126%2C1.02%2C0.10599999999999998%2C1.014%2C0.08999999999999997%2C1.01%2C0.07599999999999996%2C1.008%2C0.06000000000000005%2C1.004%2C0.050000000000000044%2C1.002%2C0.040000000000000036%2C1.002%2C0.030000000000000027%2C1%2C0.020000000000000018%2C1%2C0.010000000000000009%2C1%2C0%2C1&simplify=0.0117803221483705&round=5) that wouldn’t work in the tool. So, I reached back out to Jake, and we both thought the issue was a bug in the tool.

Jake
 then asked, “Why do you need to go via SVG?”. His question was spot on!
 The JavaScript input for the tool expects an easing function. An easing
 function maps time to a progress value. And we can get the easing
functions straight out of GreenSock and pass them to the generator. Jake
 managed to dig the `back` easing function out of [the GreenSock GitHub repo](https://github.com/greensock/GSAP/blob/6032c54a21981b389a5f5603a45083f38ed5acf9/src/gsap-core.js#L1059) and [create the easing](https://linear-easing-generator.netlify.app/?codeType=js&code=console.clear%28%29%0Aconst+_configBack+%3D+%28type%2C+overshoot+%3D+1.70158%29+%3D%3E+%7B%0A++let+easeOut+%3D+p+%3D%3E+%7B%0A++++const+result+%3D+p+%3F+%28%28--p%29+*+p+*+%28%28overshoot+%2B+1%29+*+p+%2B+overshoot%29+%2B+1%29+%3A+0%0A++++console.info%28%7B+p%2C+result+%7D%29%0A++++return+result%0A++%7D%3B%0A++let+ease+%3D+type+%3D%3D%3D+%22out%22+%3F+easeOut+%3A+type+%3D%3D%3D+%22in%22+%3F+p+%3D%3E+1+-+easeOut%281+-+p%29+%3A+_easeInOutFromOut%28easeOut%29%3B%0A++ease.config+%3D+overshoot+%3D%3E+_configBack%28type%2C+overshoot%29%3B%0A++return+ease%3B%0A%7D%3B%0A%0Aself.back+%3D+_configBack%28%27out%27%29%3B&simplify=0.0026660145798495&round=3) I was originally after.

## Generating GSAP Eases For CSS [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#generating-gsap-eases-for-css)

Now
 that I’ve given you a bunch of context, we have all the parts of the
puzzle we need to make something that can convert GSAP easing to CSS
code.

First, we extract the parts from Jake’s `linear()` generator tool into a script. The idea is to loop over a set of keys and generate a block of CSS with `linear()` easings. GreenSock has a lovely utility method called `parseEase`. It takes a string and returns the easing function. The accepted strings are the GreenSock easing functions.

```text
`const ease = gsap.parseEase('power1.in')
ease(0.5) // === 0.25
`
```

As
 this loops over an object with different easing functions, we can pass
them into the extracted code from the tool. We modify that extracted
code to our needs.

```text
`const easings = ''
const simplified = 0.0025
const rounded = 4
const EASES = {
  'power-1--out': gsap.parseEase('power1.out')
  // Other eases
}
// Loop over the easing keys and generate results.
for (const key of Object.keys(EASES)) {
  // Pass the easing function through the linear-generator code.
  const result = processEase(key, EASES[key])
  const optimised = useOptimizedPoints(result.points, simplified, rounded)
  const linear = useLinearSyntax(optimised, rounded)
  const output = useFriendlyLinearCode(linear, result.name, 0)
  easings += output
}
// Generate an output CSS string.
let outputStart = ':root {'
let outputEnd = '}'
let styles = `
  ${outputStart}
  ${easings}
  ${outputEnd}
`
// Write it to the body.
document.body.innerHTML = styles
`
```

The functions we extracted from the linear generator do different things:

- `processEase`
This is a modified version of [`processScriptData`](https://github.com/jakearchibald/linear-easing-generator/blob/b263bdbfda190aa2b0c4de622c621f121e2d924c/src/workers/process-script/index.ts#L23). It takes the easing functions and returns points for our graph.

- `useOptimizedPoints`
This optimizes those points based on the `simplied` and `rounded` values. This was where I learned about the [Douglas Peucker](https://en.wikipedia.org/wiki/Ramer%E2%80%93Douglas%E2%80%93Peucker_algorithm) algorithm from Jake.

- `useLinearSyntax`
This takes the optimized points and returns the values for the `linear()` function.

- `useFriendlyLinearCode`
This takes the `linear` values and returns a CSS string that we can use with the ease’s custom property name.

It’s worth noting that I’ve tried not to touch these too much. But it’s also [worth digging in](https://codepen.io/jh3y/pen/yLGOaLG) and dropping in a breakpoint or `console.info` at various spots to understand how things are working.

After running things, the result gives us CSS variables containing the `linear()` easing functions and values. The following example shows the elastic and bounce eases.

```text
`:root {
  --elastic-in: linear( 0, 0.0019 13.34%, -0.0056 27.76%, -0.0012 31.86%, 0.0147 39.29%, 0.0161 42.46%, 0.0039 46.74%, -0.0416 54.3%, -0.046 57.29%, -0.0357, -0.0122 61.67%, 0.1176 69.29%, 0.1302 70.79%, 0.1306 72.16%, 0.1088 74.09%, 0.059 75.99%, -0.0317 78.19%, -0.3151 83.8%, -0.3643 85.52%, -0.3726, -0.3705 87.06%, -0.3463, -0.2959 89.3%, -0.1144 91.51%, 0.7822 97.9%, 1 );
  --elastic-out: linear( 0, 0.2178 2.1%, 1.1144 8.49%, 1.2959 10.7%, 1.3463 11.81%, 1.3705 12.94%, 1.3726, 1.3643 14.48%, 1.3151 16.2%, 1.0317 21.81%, 0.941 24.01%, 0.8912 25.91%, 0.8694 27.84%, 0.8698 29.21%, 0.8824 30.71%, 1.0122 38.33%, 1.0357, 1.046 42.71%, 1.0416 45.7%, 0.9961 53.26%, 0.9839 57.54%, 0.9853 60.71%, 1.0012 68.14%, 1.0056 72.24%, 0.9981 86.66%, 1 );
  --elastic-in-out: linear( 0, -0.0028 13.88%, 0.0081 21.23%, 0.002 23.37%, -0.0208 27.14%, -0.023 28.64%, -0.0178, -0.0061 30.83%, 0.0588 34.64%, 0.0651 35.39%, 0.0653 36.07%, 0.0514, 0.0184 38.3%, -0.1687 42.21%, -0.1857 43.04%, -0.181 43.8%, -0.1297 44.93%, -0.0201 46.08%, 1.0518 54.2%, 1.1471, 1.1853 56.48%, 1.1821 57.25%, 1.1573 58.11%, 0.9709 62%, 0.9458, 0.9347 63.92%, 0.9349 64.61%, 0.9412 65.36%, 1.0061 69.17%, 1.0178, 1.023 71.36%, 1.0208 72.86%, 0.998 76.63%, 0.9919 78.77%, 1.0028 86.12%, 1 );
    --bounce-in: linear( 0, 0.0117, 0.0156, 0.0117, 0, 0.0273, 0.0468, 0.0586, 0.0625, 0.0586, 0.0468, 0.0273, 0 27.27%, 0.1093, 0.1875 36.36%, 0.2148, 0.2343, 0.2461, 0.25, 0.2461, 0.2344, 0.2148 52.28%, 0.1875 54.55%, 0.1095, 0, 0.2341, 0.4375, 0.6092, 0.75, 0.8593, 0.9375 90.91%, 0.9648, 0.9843, 0.9961, 1 );
  --bounce-out: linear( 0, 0.0039, 0.0157, 0.0352, 0.0625 9.09%, 0.1407, 0.25, 0.3908, 0.5625, 0.7654, 1, 0.8907, 0.8125 45.45%, 0.7852, 0.7657, 0.7539, 0.75, 0.7539, 0.7657, 0.7852, 0.8125 63.64%, 0.8905, 1 72.73%, 0.9727, 0.9532, 0.9414, 0.9375, 0.9414, 0.9531, 0.9726, 1, 0.9883, 0.9844, 0.9883, 1 );
  --bounce-in-out: linear( 0, 0.0078, 0, 0.0235, 0.0313, 0.0235, 0.0001 13.63%, 0.0549 15.92%, 0.0938, 0.1172, 0.125, 0.1172, 0.0939 27.26%, 0.0554 29.51%, 0.0003 31.82%, 0.2192, 0.3751 40.91%, 0.4332, 0.4734 45.8%, 0.4947 48.12%, 0.5027 51.35%, 0.5153 53.19%, 0.5437, 0.5868 57.58%, 0.6579, 0.7504 62.87%, 0.9999 68.19%, 0.9453, 0.9061, 0.8828, 0.875, 0.8828, 0.9063, 0.9451 84.08%, 0.9999 86.37%, 0.9765, 0.9688, 0.9765, 1, 0.9922, 1 );
}
`
```

We’re
 able to adjust this output to our heart’s desire with different keys or
 accuracy. The really cool thing is that we can now [drop these GreenSock eases](https://gist.github.com/jh3y/1b3afdfa7af3ebc5668bf169cea17d09) into CSS!

## How To Get Your Very Own CSS `linear()` Ease [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#how-to-get-your-very-own-css-linear-ease)

Here’s a little tool I put together. It allows you to select the type of animation you want, apply a `linear()` ease to it, and determine its speed. From there, flip the card over to view and copy the generated code.

See the Pen [GreenSock Easing with CSS linear() ⚡️ [forked]](https://codepen.io/smashingmag/pen/zYywLXB) by [Jhey](https://codepen.io/jh3y).

In cases where `linear()` isn’t supported by a browser, we could use a fallback value for the ease using `@supports`:

```text
`:root {
  --ease: ease-in-out;
}
@supports(animation-timing-function: linear(0, 1)) {
  :root {
    --ease: var(--bounce-easing);
  }
}
`
```

And just for fun, here’s a demo that takes the GreenSock ease string as an input and gives you the `linear()` function back. Try something like `elastic.out(1, 0.1)` and see what happens!

See the Pen [Convert GSAP Ease to CSS linear() [forked]](https://codepen.io/smashingmag/pen/RwEVBmM) by [Jhey](https://codepen.io/jh3y).

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Bonus: Linear Eases For Tailwind [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#bonus-linear-eases-for-tailwind)

You
 don’t think we’d leave out those of you who use Tailwind, do you? Not a
 chance. In fact, extending Tailwind with our custom eases isn’t much
trouble at all.

```text
`/** @type {import('tailwindcss').Config} */
const plugin = require('tailwindcss/plugin')
const EASES = {
  "power1-in": "linear( 0, 0.0039, 0.0156, 0.0352, 0.0625, 0.0977, 0.1407, 0.1914, 0.2499, 0.3164, 0.3906 62.5%, 0.5625, 0.7656, 1 )",
  /* Other eases */
}
const twease = plugin(
  function ({addUtilities, theme, e}) {
    const values = theme('transitionTimingFunction')
    var utilities = Object.entries(values).map(([key, value]) => {
      return {
        [`.${e(`animation-timing-${key}`)}`]: {animationTimingFunction: `${value}`},
      }
    })
    addUtilities(utilities)
  }
)
module.exports = {
  theme: {
    extend: {
      transitionTimingFunction: {
        ...EASES,
      }
    },
  },
  plugins: [twease],
}
`
```

I’ve [put something together in Tailwind Play](https://play.tailwindcss.com/T3w72VmyPj?file=config) for you to see this in action and do some experimenting. This will give you classes like `animation-timing-bounce-out` and `ease-bounce-out`.

## Conclusion [#](https://www.smashingmagazine.com/2023/09/path-css-easing-linear-function/#conclusion)

CSS
 has traditionally only provided limited control over the timing of
animations and transitions. The only way to get the behavior we wanted
was to reach for JavaScript solutions. Well, that’s soon going to
change, thanks to the **easing superpowers of the new `linear()` timing function**
 that’s defined in the CSS Easing Level 2 draft specification. Be sure
to drop those transitions into your demos, and I look forward to seeing
what you do with them!

Stay awesome. ┬┴┬┴┤•ᴥ•ʔ├┬┴┬┴

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
