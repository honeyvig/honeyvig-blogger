# Fluid Typography: Predicting A Problem With Your User’s Zoom-In

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-01-04T23:48:00.000-08:00
- **Last updated:** 2023-09-02T01:23:19.363-07:00
- **Labels:** CSS, Techniques, Typography
- **Original article:** [https://honeyvig.blogspot.com/2023/01/fluid-typography-predicting-problem.html](https://honeyvig.blogspot.com/2023/01/fluid-typography-predicting-problem.html)
- **Blogger post ID:** `5479241753523038930`

---

In
 this article, Ruslan Yevych will show you an easy way how to predict
the appearance of a problem known as WCAG Failure Under 1.4.4 Resize
Text (AA) while zooming the page. You will have a clear understanding of
 the possible risks of using responsive typography at the stage of
development.

When I wrote [my previous tutorial](https://www.smashingmagazine.com/2022/08/fluid-sizing-multiple-media-queries/) about the extended use of the CSS `clamp` function, I was surprised by the drawback of zooming of text in fluid typography.Thanks to [Adrian Bece](https://www.smashingmagazine.com/2022/01/modern-fluid-typography-css-clamp/) and [Adrian Roselli](https://adrianroselli.com/2019/12/responsive-type-and-zoom.html), I now know that this problem is known as a WCAG Failure Under 1.4.4 Resize Text (AA).

But what does this exactly mean?

“When
 people zoom a page, it is typically because they want the text to be
bigger. When we anchor the text to the viewport size, even with a
(fractional) multiplier, we can take away their ability to do that. It
can be as much a barrier as disabling zoom. If a user cannot get the
text to 200% of the original size, you may also be looking at a WCAG
1.4.4 Resize text (AA) problem — check out Failure of Success Criterion
1.4.4 due to incorrect use of viewport units to resize text.”

— Adrian Roselli

The prominent example that demonstrates the problem is a [simple demo](https://codepen.io/pprg1996/pen/yLONLPv) from Adrian Roselli’s article, “[Responsive Type and Zoom](https://adrianroselli.com/2019/12/responsive-type-and-zoom.html).”
 Make the viewport width to 800px and see how text gets smaller while
zooming to 220%. If you continue zooming, the text will begin to
increase again, but will never reach its 2× increase in size (browsers
currently have a zoom limit of 500%).

[![Decreasing of text while zooming](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4837b218-b651-48b1-89b2-3b12ddf0ddf4/6-fluid-typography-predict-problem-users-zoom-in.gif)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7cfae04a-ad38-44c5-9982-f38a1dd6dce1/1-fluid-typography-predict-problem-users-zoom-in.gif)The text becomes smaller as the zoom increases. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7cfae04a-ad38-44c5-9982-f38a1dd6dce1/1-fluid-typography-predict-problem-users-zoom-in.gif))

When
 I started to study this question intently, I found out that there is no
 solution at the time as well as detailed explanation. The great
recommendation is:

“If you are going to use responsive
typography techniques anyway, you must test it by zooming. Zoom across
devices, across browsers, across viewport sizes (not everyone surfs
full-screen), and across viewport orientations.”

— Adrian Roselli

So,
 if you want to be sure that the user will be able to zoom in the text
to at least 200% of original size, you should make a huge amount of
tests. In this article I propose the solution **how to predict**
 the mentioned WCAG Failure at the stage of development. And I am not
sure that my findings will guarantee the 100% absence of the problem,
but I am sure that it will be helpful to avoid developers from rough
errors in the real use cases.

## Not Responsive Typography [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#not-responsive-typography)

So, what is really going on when users try to zoom the web page? The answer to this question is very simple: **All modern browsers assume that pixel is stretchable**. Therefore, the screen size “effectively” decreases on zooming.

**Note**:
 This article was written a few months ago, and OMG, Firefox now zooms
pages correctly. The screen size doesn’t “effectively” decrease as you
zoom in, but it is constant. Thus, the problem described in the article
is still relevant for Chrome, Opera, but not for Firefox. So, while
reading, you may find different behavior of the examples depending on
the browser.

When we try to zoom the page to 200% of its
original size, the pixel becomes twice as large in height and width. So,
 look at the code below:

```text
`p {
  font-size: 16px;
}
`
```

Without zooming, we will see a text of this paragraph as text of some *“visual-size”*. Due to different physical size of pixels for different devices, this *“visual-size”*
 will change from one device to another. Really, if your 42-inch TV has a
 resolution of 1920×1080 pixels, then it contains 2073600 pixels, and
your 6.1-inch iPhone 13, for example, has a resolution of 2532×1170
pixels and contains a whopping 2962440 pixels. Let introduce some
coefficient *k* that is proportional coefficient between *“visual-size”* (what we see on screen) and *“font-size”* (what we set in CSS):

This coefficient depends on type of screen. But as we will see below, it does not effect on a final result.

Now let’s try zoom in and see what happens.

[![Increasing of text while zooming](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d56d77eb-f7f6-44ec-aa9a-eb0f9513d875/2-fluid-typography-predict-problem-users-zoom-in.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d56d77eb-f7f6-44ec-aa9a-eb0f9513d875/2-fluid-typography-predict-problem-users-zoom-in.png)Fig.2. Increasing of “visual-size” of text while zooming. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d56d77eb-f7f6-44ec-aa9a-eb0f9513d875/2-fluid-typography-predict-problem-users-zoom-in.png))

As we can see, the `"visual-siz"e` of the text monotonically increases while zooming, and we can describe this by introducing the `"zoom-coefficient"` (browser zoom) as the following:

The `"zoom-coefficient"` is equal to 1 for the original size (without zoom in), 2 — for 200% of browser zoom, 3 — for 300%, and so on, and `"zoom-coefficient"` < 1 when we zoom out. Now we can introduce and calculate a `"visible-zoom"` coefficient, which is a measure of the real visible increasing (decreasing) of a size of the text, as ratio:

As we can see from equation (3), the `"visible-zoom"` is equal to browser `"zoom-coefficient"`. That is, to double the text size (`"visible-size"`
 of text), we need to simple apply browser 200% zoom in. So, the
mentioned WCAG Failure Under 1.4.4 Resize Text (AA) will never be
observed in the case of not responsive typography (constant font size).

More after jump! Continue reading below ↓

Meet **[Smashing Online Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. On design systems, UX, web performance and CSS/JS. With Brad Frost, Stephanie Troeth and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

## Fluid Typography [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#fluid-typography)

So, what happens in the case of responsive typography? In the mentioned [simple demo](https://codepen.io/pprg1996/pen/yLONLPv) one can find the following record in CSS stylesheet:

```text
`h1{
   font-size: clamp(1rem, -0.875rem + 8.333333vw, 3.5rem);
(*)
}
`
```

It
 is an example of fluid (responsive) typography. Fluid typography give
us the possibility to change text smoothly with viewport width. The
widespread implementation of such concept in CSS stylesheet is to use a `clamp` function. Using `clamp` you can smoothly change `"font-size"` between `"min-value"` and `"max-value"` in the given range of viewport width (from `"start-width"` to `"end-width"`).

[![Visualization of CSS clamp function](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0d0130d1-26b3-47df-b7de-e70c0ffb6268/3-fluid-typography-predict-problem-users-zoom-in.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0d0130d1-26b3-47df-b7de-e70c0ffb6268/3-fluid-typography-predict-problem-users-zoom-in.png)Fig.3. Behavior of font size with viewport width defined by `clamp` function. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0d0130d1-26b3-47df-b7de-e70c0ffb6268/3-fluid-typography-predict-problem-users-zoom-in.png))

In
 such the case, when font-size value depends on viewport width,
equations (2) and (3) can be easily modified. In these equations we
should take into account two facts:

- `"font-size"` depends on (function of) `"viewport-width"`, so `"font-size"` = `"font-size"("viewport-width")`;

- The value of viewport width depends on `"zoom-coefficient"`.

The
 second fact is not so obvious like the first one. But we should
remember that under zooming the viewport width “effectively” decreases.
So, we will have the following transformation when zooming:

Using relation (4), equation (3) take the following form:

Equation (5) and a simple criterion (“minimum 200% zoom requirement”):

can
 be used to check whatever users can get text to 200% of its original
size for the available range of browser zoom (up to 5 or 500% nowadays)
for the any value of viewport width. On a practice, it is better to
create some 3D plot in coordinates `"visible-zoom"` — `"viewport-width"` — `"zoom-coefficient"` or corresponding contour map. Such visualization is an easy way to estimate the extent of the problem if it exists.

**Example**: Let’s apply equation (5) to analyze the [simple demo](https://codepen.io/pprg1996/pen/yLONLPv) from Introduction. At first, we can reassemble the `(*)`
 record for better understanding of the parent behavior (what developer
specified in). Here we will assume that browser’s default font size is `16px`. The influence of browser default font size on our conclusion will be discussed latter. Keeping in the mind `clamp("min-value", "responsive-value", "max-value")` function record form, we have from `(*)"min-value" = 1rem = 16px`, `"max-value" = 3.5rem = 56px`. Taken into account that viewport width is equal to `100vw`, we can write two equations to determine `"start-width"` and `"end-width"`:

```text
`-0.875rem + 0.08333333 \* "start-width" = 1rem;
-0.875rem + 0.08333333 \* "end-width" = 3.5rem.
`
```

From these equations one can find that `"start-width"= 22.5rem= 360px`, and `"end-width" = 52.5rem=840px`, or represent the result graphically:

[![Visualization of CSS clamp function with certain parameters](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8b95b206-9327-4b56-b6e7-661b1bffcc99/4-fluid-typography-predict-problem-users-zoom-in.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8b95b206-9327-4b56-b6e7-661b1bffcc99/4-fluid-typography-predict-problem-users-zoom-in.png)Behavior of font size with viewport width defined by `clamp(16px, -14px + 8.333333vw, 56px)` function from [simple demo](https://codepen.io/pprg1996/pen/yLONLPv). ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8b95b206-9327-4b56-b6e7-661b1bffcc99/4-fluid-typography-predict-problem-users-zoom-in.png))

To obtain the calculated dependency of `"visible-zoom"` on `"zoom-coefficient"` at 800px of viewport width where anomalous behavior is observed, we can use equation (5) with fixed value of *“viewport-width”* = 800px and plot the corresponding curve (by [Plotly JavaScript Open Source Graphing Library](https://plotly.com/javascript/)). Here you can see the result:

See the Pen [zoom(ex-2) [forked]](https://codepen.io/smashingmag/pen/ZEoMrjB) by [Ruslan](https://codepen.io/ryevych).

The `"visible-zoom"` and `"zoom-coefficient"`
 are represented on graphics by percentage. So the 100% value mean the
original size. As you can see, the observed anomalous behavior, when
text becomes smaller as the zoom increases, is well reproduced.
Moreover, it is shown that `"visible-zoom"` coefficient will
never reach the value of 200%. Its maximum value is about 150% by
applying the maximum possible 500% browser zoom.

But what happens
at other values of the viewport width? To explore this question one can
create a 3D plot or corresponding projected contours:

See the Pen [zoom(ex-3) [forked]](https://codepen.io/smashingmag/pen/GRdXQBz) by [Ruslan](https://codepen.io/ryevych).

As you can see, when the font size of the text is determined by the `(*)` record, `"visible-zoom"`
 is less than 200% (grey color) when zooming for the wide range of the
viewport values — from about 650 to 1680px. According to the [data](https://www.w3schools.com/browsers/browsers_display.asp),
 this range for screen resolution is still very popular. Given the
above, it is very likely that users will have a problem while zooming. `MinValue`, `maxValue`, `startWidth`, `endWidth` constants in Codepen define the behavior of font size shown in Fig.4. You can change it to test your own cases.

So,
 using the equation (5) and the graphs built with it, we were able to
easily explain the observed anomalous behavior of the font size while
zooming.

-
          [![Article image](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e60c3636-2f5c-452d-bc3a-d5cc1a9c00e6/progresskendoui-primarylogo-stackedalternate.svg)

JavaScript UI
libraries built natively for jQuery, Angular, React and Vue. Consistent
API and theming for building fast and modern UI.

            Start Free Trial](https://bit.ly/kendo_ui_1)

## Browser Default Font Size [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#browser-default-font-size)

Let’s analyze the influence of browser default font size on the fulfillment of *“minimum 200% zoom requirement”* on the example of [simple demo](https://codepen.io/pprg1996/pen/yLONLPv). [Here](https://codepen.io/ryevych/pen/YzYbjBq) one can change a value for `browserDefaultFontSize` variable from 16 to another values and see the changes. Figure 5 shows the result for `browserDefaultFontSize = 16, …, 28 (px)`.

[![Fig.5. Fulfillment of “minimum 200% zoom requirement” when browser default font size changes](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/3c925362-38dd-4af6-81c8-678fcc520924/5-fluid-typography-predict-problem-users-zoom-in.gif)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/3c925362-38dd-4af6-81c8-678fcc520924/5-fluid-typography-predict-problem-users-zoom-in.gif)Influence of browser default font size on the fulfillment of “minimum 200% zoom requirement”.

As you can see there is nothing but a “stretching” along *“viewport-width”*-axis only. By increasing of browser default font size, we just move the area of viewport widths where *“minimum 200% zoom requirement”* is failed. The main peculiarities of the text font size changing when zooming remain the same.

## Media Queries [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#media-queries)

Above
 we considered the case where there no media queries influent on text
font size. It is time to analyze what will change in the opposite case?
It is strongly recommended to use relative units in media query
condition (read [this article by Zell](https://zellwk.com/blog/media-query-units/),
 for example). In such the cases, there will no difference how to define
 the fluid typography — using media queries or not. (You can find the
algorithm how to specify an any complicated behavior of responsive font
size without media queries in [my previous tutorial](https://www.smashingmagazine.com/2022/08/fluid-sizing-multiple-media-queries/).)

Now we can describe a usage of equation (5) for different cases:

- Without media queries — one can directly apply the equation (5).

- With media query/queries (features are in *e*In
 this article, Ruslan Yevych will show you an easy way how to predict
the appearance of a problem known as WCAG Failure Under 1.4.4 Resize
Text (AA) while zooming the page. You will have a clear understanding of
 the possible risks of using responsive typography at the stage of
development.

When I wrote [my previous tutorial](https://www.smashingmagazine.com/2022/08/fluid-sizing-multiple-media-queries/) about the extended use of the CSS `clamp` function, I was surprised by the drawback of zooming of text in fluid typography.Thanks to [Adrian Bece](https://www.smashingmagazine.com/2022/01/modern-fluid-typography-css-clamp/) and [Adrian Roselli](https://adrianroselli.com/2019/12/responsive-type-and-zoom.html), I now know that this problem is known as a WCAG Failure Under 1.4.4 Resize Text (AA).

But what does this exactly mean?

“When
 people zoom a page, it is typically because they want the text to be
bigger. When we anchor the text to the viewport size, even with a
(fractional) multiplier, we can take away their ability to do that. It
can be as much a barrier as disabling zoom. If a user cannot get the
text to 200% of the original size, you may also be looking at a WCAG
1.4.4 Resize text (AA) problem — check out Failure of Success Criterion
1.4.4 due to incorrect use of viewport units to resize text.”

— Adrian Roselli

The prominent example that demonstrates the problem is a [simple demo](https://codepen.io/pprg1996/pen/yLONLPv) from Adrian Roselli’s article, “[Responsive Type and Zoom](https://adrianroselli.com/2019/12/responsive-type-and-zoom.html).”
 Make the viewport width to 800px and see how text gets smaller while
zooming to 220%. If you continue zooming, the text will begin to
increase again, but will never reach its 2× increase in size (browsers
currently have a zoom limit of 500%).

[![Decreasing of text while zooming](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4837b218-b651-48b1-89b2-3b12ddf0ddf4/6-fluid-typography-predict-problem-users-zoom-in.gif)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7cfae04a-ad38-44c5-9982-f38a1dd6dce1/1-fluid-typography-predict-problem-users-zoom-in.gif)The text becomes smaller as the zoom increases. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7cfae04a-ad38-44c5-9982-f38a1dd6dce1/1-fluid-typography-predict-problem-users-zoom-in.gif))

When
 I started to study this question intently, I found out that there is no
 solution at the time as well as detailed explanation. The great
recommendation is:

“If you are going to use responsive
typography techniques anyway, you must test it by zooming. Zoom across
devices, across browsers, across viewport sizes (not everyone surfs
full-screen), and across viewport orientations.”

— Adrian Roselli

So,
 if you want to be sure that the user will be able to zoom in the text
to at least 200% of original size, you should make a huge amount of
tests. In this article I propose the solution **how to predict**
 the mentioned WCAG Failure at the stage of development. And I am not
sure that my findings will guarantee the 100% absence of the problem,
but I am sure that it will be helpful to avoid developers from rough
errors in the real use cases.

## Not Responsive Typography [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#not-responsive-typography)

So, what is really going on when users try to zoom the web page? The answer to this question is very simple: **All modern browsers assume that pixel is stretchable**. Therefore, the screen size “effectively” decreases on zooming.

**Note**:
 This article was written a few months ago, and OMG, Firefox now zooms
pages correctly. The screen size doesn’t “effectively” decrease as you
zoom in, but it is constant. Thus, the problem described in the article
is still relevant for Chrome, Opera, but not for Firefox. So, while
reading, you may find different behavior of the examples depending on
the browser.

When we try to zoom the page to 200% of its
original size, the pixel becomes twice as large in height and width. So,
 look at the code below:

```text
`p {
  font-size: 16px;
}
`
```

Without zooming, we will see a text of this paragraph as text of some *“visual-size”*. Due to different physical size of pixels for different devices, this *“visual-size”*
 will change from one device to another. Really, if your 42-inch TV has a
 resolution of 1920×1080 pixels, then it contains 2073600 pixels, and
your 6.1-inch iPhone 13, for example, has a resolution of 2532×1170
pixels and contains a whopping 2962440 pixels. Let introduce some
coefficient *k* that is proportional coefficient between *“visual-size”* (what we see on screen) and *“font-size”* (what we set in CSS):

This coefficient depends on type of screen. But as we will see below, it does not effect on a final result.

Now let’s try zoom in and see what happens.

[![Increasing of text while zooming](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d56d77eb-f7f6-44ec-aa9a-eb0f9513d875/2-fluid-typography-predict-problem-users-zoom-in.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d56d77eb-f7f6-44ec-aa9a-eb0f9513d875/2-fluid-typography-predict-problem-users-zoom-in.png)Fig.2. Increasing of “visual-size” of text while zooming. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d56d77eb-f7f6-44ec-aa9a-eb0f9513d875/2-fluid-typography-predict-problem-users-zoom-in.png))

As we can see, the `"visual-siz"e` of the text monotonically increases while zooming, and we can describe this by introducing the `"zoom-coefficient"` (browser zoom) as the following:

The `"zoom-coefficient"` is equal to 1 for the original size (without zoom in), 2 — for 200% of browser zoom, 3 — for 300%, and so on, and `"zoom-coefficient"` < 1 when we zoom out. Now we can introduce and calculate a `"visible-zoom"` coefficient, which is a measure of the real visible increasing (decreasing) of a size of the text, as ratio:

As we can see from equation (3), the `"visible-zoom"` is equal to browser `"zoom-coefficient"`. That is, to double the text size (`"visible-size"`
 of text), we need to simple apply browser 200% zoom in. So, the
mentioned WCAG Failure Under 1.4.4 Resize Text (AA) will never be
observed in the case of not responsive typography (constant font size).

More after jump! Continue reading below ↓

Meet **[Smashing Online Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. On design systems, UX, web performance and CSS/JS. With Brad Frost, Stephanie Troeth and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

## Fluid Typography [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#fluid-typography)

So, what happens in the case of responsive typography? In the mentioned [simple demo](https://codepen.io/pprg1996/pen/yLONLPv) one can find the following record in CSS stylesheet:

```text
`h1{
   font-size: clamp(1rem, -0.875rem + 8.333333vw, 3.5rem);
(*)
}
`
```

It
 is an example of fluid (responsive) typography. Fluid typography give
us the possibility to change text smoothly with viewport width. The
widespread implementation of such concept in CSS stylesheet is to use a `clamp` function. Using `clamp` you can smoothly change `"font-size"` between `"min-value"` and `"max-value"` in the given range of viewport width (from `"start-width"` to `"end-width"`).

[![Visualization of CSS clamp function](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0d0130d1-26b3-47df-b7de-e70c0ffb6268/3-fluid-typography-predict-problem-users-zoom-in.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0d0130d1-26b3-47df-b7de-e70c0ffb6268/3-fluid-typography-predict-problem-users-zoom-in.png)Fig.3. Behavior of font size with viewport width defined by `clamp` function. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0d0130d1-26b3-47df-b7de-e70c0ffb6268/3-fluid-typography-predict-problem-users-zoom-in.png))

In
 such the case, when font-size value depends on viewport width,
equations (2) and (3) can be easily modified. In these equations we
should take into account two facts:

- `"font-size"` depends on (function of) `"viewport-width"`, so `"font-size"` = `"font-size"("viewport-width")`;

- The value of viewport width depends on `"zoom-coefficient"`.

The
 second fact is not so obvious like the first one. But we should
remember that under zooming the viewport width “effectively” decreases.
So, we will have the following transformation when zooming:

Using relation (4), equation (3) take the following form:

Equation (5) and a simple criterion (“minimum 200% zoom requirement”):

can
 be used to check whatever users can get text to 200% of its original
size for the available range of browser zoom (up to 5 or 500% nowadays)
for the any value of viewport width. On a practice, it is better to
create some 3D plot in coordinates `"visible-zoom"` — `"viewport-width"` — `"zoom-coefficient"` or corresponding contour map. Such visualization is an easy way to estimate the extent of the problem if it exists.

**Example**: Let’s apply equation (5) to analyze the [simple demo](https://codepen.io/pprg1996/pen/yLONLPv) from Introduction. At first, we can reassemble the `(*)`
 record for better understanding of the parent behavior (what developer
specified in). Here we will assume that browser’s default font size is `16px`. The influence of browser default font size on our conclusion will be discussed latter. Keeping in the mind `clamp("min-value", "responsive-value", "max-value")` function record form, we have from `(*)"min-value" = 1rem = 16px`, `"max-value" = 3.5rem = 56px`. Taken into account that viewport width is equal to `100vw`, we can write two equations to determine `"start-width"` and `"end-width"`:

```text
`-0.875rem + 0.08333333 \* "start-width" = 1rem;
-0.875rem + 0.08333333 \* "end-width" = 3.5rem.
`
```

From these equations one can find that `"start-width"= 22.5rem= 360px`, and `"end-width" = 52.5rem=840px`, or represent the result graphically:

[![Visualization of CSS clamp function with certain parameters](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8b95b206-9327-4b56-b6e7-661b1bffcc99/4-fluid-typography-predict-problem-users-zoom-in.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8b95b206-9327-4b56-b6e7-661b1bffcc99/4-fluid-typography-predict-problem-users-zoom-in.png)Behavior of font size with viewport width defined by `clamp(16px, -14px + 8.333333vw, 56px)` function from [simple demo](https://codepen.io/pprg1996/pen/yLONLPv). ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8b95b206-9327-4b56-b6e7-661b1bffcc99/4-fluid-typography-predict-problem-users-zoom-in.png))

To obtain the calculated dependency of `"visible-zoom"` on `"zoom-coefficient"` at 800px of viewport width where anomalous behavior is observed, we can use equation (5) with fixed value of *“viewport-width”* = 800px and plot the corresponding curve (by [Plotly JavaScript Open Source Graphing Library](https://plotly.com/javascript/)). Here you can see the result:

See the Pen [zoom(ex-2) [forked]](https://codepen.io/smashingmag/pen/ZEoMrjB) by [Ruslan](https://codepen.io/ryevych).

The `"visible-zoom"` and `"zoom-coefficient"`
 are represented on graphics by percentage. So the 100% value mean the
original size. As you can see, the observed anomalous behavior, when
text becomes smaller as the zoom increases, is well reproduced.
Moreover, it is shown that `"visible-zoom"` coefficient will
never reach the value of 200%. Its maximum value is about 150% by
applying the maximum possible 500% browser zoom.

But what happens
at other values of the viewport width? To explore this question one can
create a 3D plot or corresponding projected contours:

See the Pen [zoom(ex-3) [forked]](https://codepen.io/smashingmag/pen/GRdXQBz) by [Ruslan](https://codepen.io/ryevych).

As you can see, when the font size of the text is determined by the `(*)` record, `"visible-zoom"`
 is less than 200% (grey color) when zooming for the wide range of the
viewport values — from about 650 to 1680px. According to the [data](https://www.w3schools.com/browsers/browsers_display.asp),
 this range for screen resolution is still very popular. Given the
above, it is very likely that users will have a problem while zooming. `MinValue`, `maxValue`, `startWidth`, `endWidth` constants in Codepen define the behavior of font size shown in Fig.4. You can change it to test your own cases.

So,
 using the equation (5) and the graphs built with it, we were able to
easily explain the observed anomalous behavior of the font size while
zooming.

-
          [![Article image](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e60c3636-2f5c-452d-bc3a-d5cc1a9c00e6/progresskendoui-primarylogo-stackedalternate.svg)

JavaScript UI
libraries built natively for jQuery, Angular, React and Vue. Consistent
API and theming for building fast and modern UI.

            Start Free Trial](https://bit.ly/kendo_ui_1)

## Browser Default Font Size [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#browser-default-font-size)

Let’s analyze the influence of browser default font size on the fulfillment of *“minimum 200% zoom requirement”* on the example of [simple demo](https://codepen.io/pprg1996/pen/yLONLPv). [Here](https://codepen.io/ryevych/pen/YzYbjBq) one can change a value for `browserDefaultFontSize` variable from 16 to another values and see the changes. Figure 5 shows the result for `browserDefaultFontSize = 16, …, 28 (px)`.

[![Fig.5. Fulfillment of “minimum 200% zoom requirement” when browser default font size changes](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/3c925362-38dd-4af6-81c8-678fcc520924/5-fluid-typography-predict-problem-users-zoom-in.gif)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/3c925362-38dd-4af6-81c8-678fcc520924/5-fluid-typography-predict-problem-users-zoom-in.gif)Influence of browser default font size on the fulfillment of “minimum 200% zoom requirement”.

As you can see there is nothing but a “stretching” along *“viewport-width”*-axis only. By increasing of browser default font size, we just move the area of viewport widths where *“minimum 200% zoom requirement”* is failed. The main peculiarities of the text font size changing when zooming remain the same.

## Media Queries [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#media-queries)

Above
 we considered the case where there no media queries influent on text
font size. It is time to analyze what will change in the opposite case?
It is strongly recommended to use relative units in media query
condition (read [this article by Zell](https://zellwk.com/blog/media-query-units/),
 for example). In such the cases, there will no difference how to define
 the fluid typography — using media queries or not. (You can find the
algorithm how to specify an any complicated behavior of responsive font
size without media queries in [my previous tutorial](https://www.smashingmagazine.com/2022/08/fluid-sizing-multiple-media-queries/).)

Now we can describe a usage of equation (5) for different cases:

- Without media queries — one can directly apply the equation (5).

- With media query/queries (features are in *em*, recommended), *“font-size”* depends on viewport width as:

- You can exclude it by using the algorithm proposed in [my previous article](https://www.smashingmagazine.com/2022/08/fluid-sizing-multiple-media-queries/) and return to pt. 1;

- For given `"viewport-width"` and `"zoom-coefficient"`, we should transform the equation (7) to use as numerator in equation (5) like:

It is your choice how to use equation (5), but I recommend to reduce the task to pt. 1⁄2(i).

It
 should be noted that we did not consider operating system zoom here.
When user applied it this will also affect on “effective” screen size.
As a result, the `"zoom-coefficient"` should be represented
as a product of browser and operating system zoom. Such influence on
final prediction will be similar to the case of changing browser default
 font size.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Conclusion [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#conclusion)

Now
 we are able to predict the behavior of text size changing while zooming
 to avoid the WCAG Failure Under 1.4.4 Resize Text (AA). Equation (5)
and *“minimum 200% zoom requirement”* (6) give us an easy way to
anticipate a problem on the stage of development and analyze it. Due to a
 variety of possible dependencies for a text font size on viewport width
 that developer can implement, there is no general solution of a
problem. But you can slightly change the input parameters and view the
predictions. In most cases, such corrections will give the desired
result. We should make a choice in favor of completely eliminating
possible problems with text scaling.

- *m*, recommended), *“font-size”* depends on viewport width as:

- You can exclude it by using the algorithm proposed in [my previous article](https://www.smashingmagazine.com/2022/08/fluid-sizing-multiple-media-queries/) and return to pt. 1;

- For given `"viewport-width"` and `"zoom-coefficient"`, we should transform the equation (7) to use as numerator in equation (5) like:

It is your choice how to use equation (5), but I recommend to reduce the task to pt. 1⁄2(i).

It
 should be noted that we did not consider operating system zoom here.
When user applied it this will also affect on “effective” screen size.
As a result, the `"zoom-coefficient"` should be represented
as a product of browser and operating system zoom. Such influence on
final prediction will be similar to the case of changing browser default
 font size.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Conclusion [#](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/#conclusion)

Now
 we are able to predict the behavior of text size changing while zooming
 to avoid the WCAG Failure Under 1.4.4 Resize Text (AA). Equation (5)
and *“minimum 200% zoom requirement”* (6) give us an easy way to
anticipate a problem on the stage of development and analyze it. Due to a
 variety of possible dependencies for a text font size on viewport width
 that developer can implement, there is no general solution of a
problem. But you can slightly change the input parameters and view the
predictions. In most cases, such corrections will give the desired
result. We should make a choice in favor of completely eliminating
possible problems with text scaling.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
