# How Accessibility Standards Can Empower Better Chart Visual Design

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-02-28T03:38:00.000-08:00
- **Last updated:** 2024-09-04T21:53:52.461-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2024/02/how-accessibility-standards-can-empower.html](https://honeyvig.blogspot.com/2024/02/how-accessibility-standards-can-empower.html)
- **Blogger post ID:** `697900625007652184`

---

Accessibility
 for data visualization extends well beyond web standards, at least if
you’re trying to create an experience that’s actually useful. For the
past three years, Kent’s working group at Google has explored techniques
 for creating useful and accessible visualizations that extend well
beyond compliance. During their discussions with designers across the
industry, two specific requirements have repeatedly come up: accessible
chart colors and dual encodings or using something other than color to
convey meaning. This article focuses on WCAG 2.1 standards, and it
covers many techniques for embracing accessibility standards to empower
better, more accessible visual design.

Data visualizations are graphics that leverage our [visual system](https://en.wikipedia.org/wiki/Visual_system)
 and innate capabilities to gather, accumulate, and process information
in our environment, as shown in the animation in Figure 1.0.

[![When we see berries on a bush, we can quickly group them based on color and size because of our preattentive processing capability.](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-0-berries-preattentive-processing-800px.gif)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-berries-preattentive-processing.gif)Figure 1.0. An animation demonstrating our preattentive processing capability. Based on a lecture by Dr. Stephen Franconeri. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-berries-preattentive-processing.gif))

As
 a result, we’re able to quickly spot trends, patterns, and outliers in
all the images we see. Can you spot the visual patterns in Figure 1.1?

[![Size, borders, fills, and shape types all contribute to how we order data visually.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-1-gestalt-patterns.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-1-gestalt-patterns.png)Figure 1.1. Pattern groups defined by size, borders, fills, and shape types. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-1-gestalt-patterns.png))

In
 this example, there are patterns defined by the size of the shapes, the
 use of fills and borders, and the use of different types of shapes.
These characteristics, or visual encodings, are the building blocks of
visualizations. Good visualizations provide a glanceable view of a large
 data set we otherwise wouldn’t be able to comprehend.

## Accessibility Challenges With Data Visualizations [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#accessibility-challenges-with-data-visualizations)

Visualizations
 typically serve a wide array of use cases and can be quite complex. A
lot of care goes into choosing the right encodings to represent each
metric. Designers and engineers will use colors to draw attention to
more important metrics or information and highlight outliers.
Oftentimes, as these design decisions are made, considerations for
people with vision disabilities are missed.

Vision
 disabilities affect hundreds of millions of people worldwide. For
example, about 300 million people have color-deficient vision, and it’s a
 condition that affects 1 in 12 men.1

1 [Colour Blind Awareness (2023)](https://www.colourblindawareness.org/)

￼

Most
 people with these conditions don’t use assistive technology when
viewing the data. Because of this, the visual design of the chart needs
to meet them where they are.

Figure 1.2 is an example of a donut
chart. At first glance, it might seem like the categorical color palette
 matches the theme of digital wellbeing. It’s calm, it’s cool, and it
may even invoke a feeling of wellbeing.

[![Using a low contrast color palette can result in data that’s hard for someone with protanopia to read.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-2-donut-v1.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-2-donut-v1.png)Figure 1.2. DON’T: use low-contrast colors on your chart. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-2-donut-v1.png))

Figure
 1.3 highlights how this same chart will appear to someone with a
protanopia condition. You’ll notice that it is slightly less readable
because the Other and YouTube categories appearing at the top of the
donut are indistinguishable from one another.

[![Someone with protanopia won’t be able to distinguish between different data if the chart’s color palette is inaccessible](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-3-donut-protonopia.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-3-donut-protonopia.png)Figure 1.3. How someone with protanopia might see an inaccessible color palette. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-3-donut-protonopia.png))

For someone with achromatopsia, the chart will appear as it does in Figure 1.4

[![Someone with achromatopsia won’t be able to distinguish between different chart data if the color palette isn't accessible](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-4-donut-grayscale.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-4-donut-grayscale.png)Figure 1.4. How someone with achromatopsia might see an inaccessible color palette. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-4-donut-grayscale.png))

In
 this case, I’d argue that the chart isn’t really telling us anything.
It’s nearly impossible to read, and swapping it out for a data table
would be arguably more useful. At this point, you might be wondering how
 to fix this. Where should you start?

## Start With Web Standards [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#start-with-web-standards)

Web
 standards can help us improve our design. In this case, Web Content
Accessibility Guidelines (WCAG) will provide the most comprehensive set
of requirements to start with. Guidelines call for two considerations.
First, all colors must achieve the **proper contrast ratio**
 with their neighboring elements. Second, visualizations need to use
something other than color to convey meaning. This can be accomplished
by including a **second encoding or adding text, images, icons, or patterns**. While this article focuses on achieving WCAG 2.1 standards, the same concepts can be used to achieve WCAG 2.2 standards.

Meet **[Smashing Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end, design & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. With Brad Frost, Stéph Walter and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

## Web Standards Challenges [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#web-standards-challenges)

Meeting
 the web standards is trickier than it might first seem. Let’s dive into
 a few examples showing how difficult it is to ensure data will be
understood at a glance while meeting the standards.

### Challenge 1: Color Contrast [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#challenge-1-color-contrast)

According to the [WCAG 2.1 (level AA) standards](https://www.w3.org/TR/WCAG21/#non-text-contrast), graphics such as chart elements (lines, bars, areas, nodes, edges, links, and so on) should all achieve a minimum [3:1 contrast ratio](https://www.w3.org/TR/WCAG21/#non-text-contrast)
 with their neighboring elements. Neighboring elements may include other
 chart elements, interaction states, and the chart’s background.
Incidentally, if you’re not sure your colors are achieving the correct
minimum ratio, [you can check your palette here](http://contrast-ratio.com). Additionally, all text elements should achieve a minimum [4.5:1](https://www.w3.org/TR/WCAG21/#contrast-minimum)
 contrast ratio with their background. Figure 1.5 depicts a sample
categorical color palette that follows the recommended standards.

[![WCAG recommended contrast ratios include shades of blue, orange, purple, green, and grey](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-5-wcag-swatches.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-5-wcag-swatches.png)Figure 1.5. Sample color palette that meets WCAG recommended contrast ratios. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-5-wcag-swatches.png))

This is quite a bold palette. When applying a compliant palette to a chart, it might look like the example in Figure 1.6.

[![Too many high-contrast colors, such as red and blue in this Logs events chart, can make data harder to read](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-6-stacked-bar-series-high-contrast.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-6-stacked-bar-series-high-contrast.png)Figure 1.6. A chart with WCAG-recommended contrast ratios. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-6-stacked-bar-series-high-contrast.png))

While
 this example meets the color contrast requirements, there’s a tradeoff.
 The chart’s focal point is now lost. The red segments at the bottom of
each stacked bar represent the most important metrics illustrated in
this chart. They represent errors or a count of items that need your
attention. Since the chart features bold colors, all of which are
equally competing for our attention, it’s now more difficult to see the
items that matter most.

### Challenge 2: Dual Encodings, Or Conveying Meaning Without Color [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#challenge-2-dual-encodings-or-conveying-meaning-without-color)

To minimize reliance on color to convey meaning, [WCAG 2.1 (level A) standards](https://www.w3.org/TR/WCAG21/#use-of-color)
 also call for the use of something other than color to convey meaning.
This may be a pattern, texture, icon, text overlay, or an entirely
different visual encoding.

It’s easy to throw a pattern on top of a
 categorical fill color and call it a day, as illustrated in Figure 1.7.
 But is the chart still readable? Is it glanceable? In this case, the
segments appear to run into one another. In his book, *The Visual Display of Quantitative Information*, Edward Tufte describes the importance of minimizing [chartjunk](https://en.wikipedia.org/wiki/Chartjunk)
 or unnecessary visual design elements that limit one’s ability to read
the chart. This begs the question, do the WCAG standards encourage us to
 add unnecessary [chartjunk](https://en.wikipedia.org/wiki/Chartjunk) to the visualization?

[![Digital wellbeing example showing how textures and too many other visual design elements make it harder to read charts](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-7-donut-textures.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-7-donut-textures.png)Figure 1.7. The added textures and chartjunk minimize the readability of this pie chart. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-7-donut-textures.png))

Following the standards verbatim can lead us down the path of creating a really noisy visualization.

## Let The Standards Empower vs Constrain Design [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#let-the-standards-empower-vs-constrain-design)

Over
 the past several years, my working group at Google has learned that
it’s easier to meet the WCAG visual design requirements when they’re
considered at the beginning of the design process instead of trying to
update existing charts to meet the standard. The latter approach leads
to charts with unnecessary chart junk, just like the one previously
depicted in Figure 1.7, and minimized usability. Considering
accessibility first will enable you to create a visualization that’s not
 only accessible but useful. We’re calling this our accessibility-first
approach to chart design. Now, let’s see some examples.

### Solving For Color Contrast [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#solving-for-color-contrast)

Let’s
 revisit the color contrast requirement via the example in Figure 1.8.
In this case, the most important metric is represented by the red
segments appearing at the bottom of each bar in the series. The red
color represents a count of items in a failing state. Since both colors
in this palette compete for our attention, it’s difficult to focus on
the metric that matters most. The chart is no longer glanceable.

[![Too many high-contrast colors, such as red and blue in this Logs events chart, can make data harder to read](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-8-stacked-bar-series-high-contrast.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-8-stacked-bar-series-high-contrast.png)Figure 1.8. CAUTION: High contrasting color palettes can reduce glanceability and focus. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-8-stacked-bar-series-high-contrast.png))
#### Focus On Essential Elements Only [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#focus-on-essential-elements-only)

By
 stretching the standards a bit, we can balance a11y and glanceability a
 lot better. Only the visual elements essential for interpreting the
visualization need to achieve the color contrast requirement. In the
case of Figure 1.8, we can use borders that achieve the required
contrast ratio while using lighter fills to the point of focus. In
Figure 1.9, you’ll notice your attention now shifts down to the metrics
that matter most.

[![Accessible borders with lighter fill in this logs events chart make the data a lot easier to distinguish from each other](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-9-animated-bar-demonstration-800px.gif)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-9-animated-bar-demonstration.gif)Figure
 1.9. ✅ DO: Consider using a combination of outlines and fills to meet
contrast requirements while maintaining a focal point. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/1-9-animated-bar-demonstration.gif))
#### Dark Themes For The Win [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#dark-themes-for-the-win)

Most
 designers I know love a good dark theme like the one used in Figure
2.0. It looks nice, and dark themes often result in visually stunning
charts.

More importantly, a dark theme offers an accessibility
advantage. When building on top of a dark background, we can use a wider
 array of color shades that will still achieve the minimum required
contrast ratio.

[![This chart denoting the number of people hospitalized and in the ICU easily meets contrast requirements because it uses a dark theme.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-0-dark-theme-sample.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-0-dark-theme-sample.png)Figure 2.0. ✅ DO: Consider a dark theme which will enable you to use a wider range of shades that meet contrast requirements. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-0-dark-theme-sample.png))

According
 to an audit conducted by Google’s Data Accessibility Working Group, the
 61 shades of the Google Material palette from 2018 achieved the minimum
 3:1 contrast ratio when placed on a dark background. This is depicted
in Figure 2.1. Only 40 shades of Google Material colors achieved the
same contrast ratio when placed on a white background. The 50% increase
in available shades when moving from a light background to a dark
background makes a huge difference. Having access to more shades enables
 us to draw focus to items that matter most.

[![Accessible contrast ratios are available both in light and dark themes using the Google Material color palette. More accessible contrast ratios are available when using a dark theme.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-1-light-dark-theme-study.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-1-light-dark-theme-study.png)Figure
 2.1. A comparison of accessible contrast ratios across a light theme
and a dark theme using the Google Material color palette. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-1-light-dark-theme-study.png))

With
 this in mind, let’s revisit the earlier donut chart example in Figure
2.2. For now, let’s keep the white background, as it’s a core part of
Google’s brand.

[![Using a combination of fills and borders in the digital wellbeing chart helps achieve the minimum contrast ratios in a more readable way](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/minimum-contrast-ratios-800px.gif)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/minimum-contrast-ratios.gif)Figure
 2.2. ✅ DO: Use a combination of fills and borders that achieve the
minimum contrast ratios to improve the readability of your chart. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/minimum-contrast-ratios.gif))

While this is a great first step, there’s still more work to do. Let’s take a closer look.

### Solving For Dual Encodings And Minimizing Chartjunk [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#solving-for-dual-encodings-and-minimizing-chartjunk)

As
 shown in Figure 2.3, color is our only way of connecting segments in
the donut to the corresponding categories in the legend. Despite our
best efforts to follow color contrast standards, the chart can still be
difficult to read for people with certain vision disabilities. We need a
 dual encoding, or something other than color, to convey meaning.

How might we do this without adding noise or reducing the chart’s readability or glanceability? Let’s start with the text.

[![A version of the digital wellbeing chart that is not accessible because it relies on color to identify time spent online](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-3-color-as-only-encoding.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-3-color-as-only-encoding.png)Figure 2.3. DONT: let color be your only encoding for identifying categories and metrics. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-3-color-as-only-encoding.png))
#### Integrating Text And Icons [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#integrating-text-and-icons)

Adding
 text to a visualization is a great way to solve the dual encoding
problem. Let’s use our donut chart as an example. If we move the legend
labels into the graph, as illustrated in Figure 2.4, we can visually
connect them to their corresponding segments. As a result, there is no
longer a need for a legend, and the labels become the second encoding.

[![A version of the digital wellbeing chart that improves accessibility by using labels to denote time spent on specific online platforms](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-4-text-as-encoding.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-4-text-as-encoding.png)Figure 2.4. ✅ DO: consider using labels as a second encoding. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-4-text-as-encoding.png))

Let’s
 look at a few other ways to provide a dual encoding while maximizing
readability. This will prevent us from running in the direction of
applying unnecessary chart junk like the example previously highlighted
in Figure 1.7.

Depending on the situation, shape of the data, or
the available screen real estate, we may not have the luxury of
overlaying text on top of a visualization. In cases like in Figure 2.5,
it’s still okay to use iconography. For example, if we’re dealing with a
 very limited number of categories, the added iconography can still act
as a dual encoding.

[![Compute Engine CPU usage chart that uses shapes to represent categories like countries](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-5-stacked-area-with-icons.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-5-stacked-area-with-icons.png)Figure 2.5. ✅ DO: Use shapes to represent categories in a stacked area chart. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-5-stacked-area-with-icons.png))

Some
 charts can have upwards of hundreds of categories, which makes it
difficult to add iconography or text. In these cases, we must revisit
the purpose of the chart and decide if we need to differentiate
categories. Perhaps color, along with a dual encoding, can be used to
highlight other aspects of the data. The example in Figure 2.6 shows a
line chart with hundreds of categories.

We did a few things with color to convey meaning here:

- Bright colors are used to depict outliers within the data set.

- A neutral gray color is applied to all nominal categories.

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-react.svg)

120+ native React UI components fully compatible with Next.js

            Try KendoReact](https://bit.ly/progress_dec23)

In this scenario, we can once again use a very limited set of shapes for differentiating specific categories.

[![Bright colors help make outlier data in this Compute Engine CPU usage chart stand out](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-6-neutral-color-usage.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-6-neutral-color-usage.png)Figure 2.6. ✅ DO: Rely on bright colors to represent outliers instead of individual categories in a line chart. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-6-neutral-color-usage.png))
#### The Benefits Of Small Multiples And Sparklines [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#the-benefits-of-small-multiples-and-sparklines)

There
 are still times when it’s important to differentiate between all
categories depicted in a visualization. For example, the tangled mess of
 a chart is depicted in Figure 2.7.

[![Compute Engine CPU usage chart that is hard to read because it uses too many colors and shapes](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-7-too-many-categories.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-7-too-many-categories.png)Figure 2.7. DON’T: Overuse of colors and shapes in a categorical line chart. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-7-too-many-categories.png))

In
 this case, a more accessible solution would include breaking the charts
 into their own mini charts or sparklines, as depicted in Figure 2.8.
This solution is arguably better for everyone because it makes it easier
 to see the individual trend for each category. It’s more accessible
because we’ve completely removed the reliance on color and appended text
 to each of the mincharts, which is better for the screen reader
experience.

[![Sparklines help make it easier to see what Compute Engine CPA usage data is different](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-8-sparklines.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-8-sparklines.png)Figure 2.8. ✅ DO: consider using sparklines as a more readable alternative. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-8-sparklines.png))
#### Reserve Fills For Items That Need Your Attention [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#reserve-fills-for-items-that-need-your-attention)

Earlier,
 we examined using a combination of fills and outlines to achieve color
contrast requirements. Red and green are commonly used to convey status.
 For someone who is red/green colorblind, this can be very problematic.
As an alternative, the status icons in Figure 2.9 reserve fills for the
items that need your attention. We co-designed this solution with some
help from customers who are colorblind. It’s arguably more scannable for
 people who are fully sighted, too.

[![Icon fills can bring attention to errors on the page as long as they aren't overused](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-9-table.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-9-table.png)Figure 2.9. ✅ DO: use icon fills sparingly to highlight items that need your attention. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/2-9-table.png))
#### Embracing Relevant Metaphors [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#embracing-relevant-metaphors)

In
 2022, we launched a redesigned Fitbit mobile app for the masses. One of
 my favorite visualizations from this launch is a chart showing your
heart rate throughout the day. As depicted in Figure 3.0, this chart
shows when your heart rate crosses into different zones. Dotted lines
were used to depict each of these zone thresholds. We used the spacing
between the dots as our dual encoding, which invokes a feeling of a
“visual” heartbeat. Threshold lines with closely spaced dots imply a
higher heart rate.

Continuing the theme of using fun, relevant metaphors, we even based our threshold spacing on the [Fibonacci Sequence](https://en.wikipedia.org/wiki/Fibonacci_sequence).
 This enabled us to represent each threshold with a noticeably different
 visual treatment. For this example, we knew we were on the right track
as these accessibility considerations tested well with people who have
color-deficient vision.

[![Dotted lines playfully highlight that the focus of this chart is on heart rate measurements ](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-0-heart-rhythm-chart.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-0-heart-rhythm-chart.png)Figure 3.0. ✅ DO: Use relatable metaphors. In this case, dotted lines can represent a visual heart rhythm. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-0-heart-rhythm-chart.png))
#### Accessible Interaction States [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#accessible-interaction-states)

Color
 contrast and encodings also need to be considered when showing
interactions like mouse hover, selection, and keyboard focus, like the
examples in Figure 3.1. The same rules apply here. In this example, the
hover, focus, and clicked state of each bar is delineated by elements
that appear above and below the bar. As a result, these elements only
need to achieve a 3:1 contrast ratio with the white background and not
the bars themselves. Not only did this pattern test well in multiple
usability studies, but it was also designed so that the states could
overlap. For example, the hover state and selected state can appear
simultaneously and still meet accessibility requirements.

[![Interaction patterns like hover and focus states can be shown above and below UI elements to make it easier to meet color contrast standards](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-1-interaction-states.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-1-interaction-states.png)Figure 3.1. ✅ DO: Consider how the requirements apply to interaction states. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-1-interaction-states.png))
#### Finding Your Inspiration [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#finding-your-inspiration)

For some more challenging projects, we’ve taken inspiration from unexpected areas.

For
 example, we looked to nature (Figure 3.2) to help us consider methods
for visualizing the effects of cloud moisture on an LTE network, as
sketched in Figure 3.3.

[![Starlings in the sky call to mind the effects of cloud moisture on an LTE network](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/starlings-sky.jpg)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/starlings-sky.jpg)Figure 3.2. Taking inspiration from nature and the flight patterns of starlings. (Photo credit: Tanya Hart) ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/starlings-sky.jpg))[![This representation of rain patterns was inspired by starlings swirling in the sky](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-3-weather-vis-sketch.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-3-weather-vis-sketch.png)Figure 3.3. Applying inspiration from nature to a visualization of precipitation in a geographic region. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-3-weather-vis-sketch.png))

We’ve
 taken inspiration from halftone printing processes (Figure 3.4) to
think about how we might reimagine a heatmap with a dual encoding, as
depicted in Figure 3.5.

[![Halftone printing processes use patterns of dots to create images](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-4-halftone-sample-new.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-4-halftone-sample-new.png)Figure 3.4. Taking inspiration from halftone printing processes. (Image source: [Magica](https://commons.wikimedia.org/wiki/File:Halftone_screen.jpg)) ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-4-halftone-sample-new.png))[![Halftone printing processes can be used to inspire encodings in a heatmap](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-5-dual-encoding-heatmap-new.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-5-dual-encoding-heatmap-new.png)Figure 3.5. Applying inspiration from half-tone printing processes. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-5-dual-encoding-heatmap-new.png))

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

We’ve also [taken inspiration from architecture](https://www.smashingmagazine.com/2014/12/frank-lloyd-wright-approach-digital-design/)
 and how people move through buildings (Figure 3.6) to consider methods
for showing the scope and flow of data into a donut chart as depicted in
 Figure 3.7.

[![An intricate, radial atrium and skylight that inspired data visualizations](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-6-architectural-inspiration-sample.jpeg)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-6-architectural-inspiration-sample.jpeg)Figure 3.6. Taking inspiration from architecture and a building’s flow. (Image credit: [Evan-Amos](https://en.wikipedia.org/wiki/File:Solomon-R-Guggenheim-Museum-Skylight.jpg)) ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-6-architectural-inspiration-sample.jpeg))[![The animated ring of this loading indicator looks a lot like the skylight shown earlier](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-7-animated-donut-800px.gif)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-7-animated-donut.gif)Figure 3.7. Applying inspiration from architecture and a building’s flow. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-7-animated-donut.gif))

In
 this case, the animated inner ring highlights the scope of the donut
chart when it’s empty and indicates that it will fill up to 100%.
Animation is a great technique, but it presents other accessibility
challenges and should either time out or have a stop control.

In
some cases, we were even inspired to explore new versions of existing
visualization types, like the one depicted in Figure 3.8. [This case study](https://www.smashingmagazine.com/2022/07/accessibility-first-approach-chart-visual-design/) highlights a step-by-step guide to how we landed on this example.

[![A scorecard showing how heat lanes, which are part heat maps and part histograms, can meet WCAG standards](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-8-heatlane.png)](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-8-heatlane.png)Figure 3.8. A heatlane visualization that meets WCAG standards. ([Large preview](https://files.smashing.media/articles/accessibility-standards-empower-better-chart-visual-design/3-8-heatlane.png))
## Getting People On Board With Accessibility [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#getting-people-on-board-with-accessibility)

One
 key lesson is that it’s important to get colleagues on board with
accessibility as soon as possible. Your compliant designs may not look
quite as pretty as your non-compliant designs and may be open to
criticism.

So, how can you get your colleagues on board? For
starters, evangelism is key. Provide examples like the ones included
here, which can help your colleagues build empathy for people with
vision disabilities. Find moments to share the work with your company’s
leadership team, spreading awareness. Team meetings, design critiques,
AMA sessions, organization forums, and all-hands are a good start.
Oftentimes, colleagues may not fully understand how accessibility
requirements apply to charting or how their visualizations are used by
people with disabilities.

While share-outs are a great start,
communication is one way. We found that it’s easier to build momentum
when you invite others to participate in the design process. Invite them
 into brainstorming meetings, design reviews, codesign sessions, and the
 problem space to help them appreciate how difficult these challenges
are. Enlist their help, too.

By engaging with colleagues, we were
able to pinpoint our champions within the group or those people who were
 so passionate about the topic they were willing to spend extra time
building demos, prototypes, design specs, and research repositories. For
 example, at Google, we were able to publish our [Top Tips for Data Accessibility](https://material.io/blog/blog/blog/data-visualization-accessibility) on the Material Design blog.

Aside
 from good citizenship and building a grassroots start, there are ways
to get the business on board. Pointing to regulations like [Section 508](https://www.section508.gov/) in America and the [European Accessibility Act](https://ec.europa.eu/social/main.jsp?catId=1202#:~:text=The%20European%20accessibility%20act%20is,EU%20leading%20to%20costs%20reduction)
 are other good ways to encourage your business to dive deeper into your
 product’s accessibility. It’s also an effective mechanism for getting
funding and ensuring accessibility is on your product’s roadmap. Once
you’ve made the business case and you’ve identified the accessibility
champions on your team, it’s time to start designing.

## Conclusion [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#conclusion)

Accessibility
 is more than compliance. Accessibility considerations can and will
benefit everyone, so it’s important not to shove them into a special
menu or mode or forget about them until the end of the design process.
When you consider accessibility from the start, the WCAG standards also
suddenly seem a lot less constraining than when you try to retrofit
existing charts for accessibility.

The examples here were built
over the course of 3 years, and they’re based on valuable lessons
learned along the way. My hope is that you can use the tested designs in
 this article to get a head start. And by taking an accessibility-first
approach, you’ll end up with overall better data visualizations — ones
that fully take into account how *all* people gather, accumulate, and process information.

### Resources [#](https://www.smashingmagazine.com/2024/02/accessibility-standards-empower-better-chart-visual-design/#resources)

To get started thinking about data accessibility, check out some of these resources:

**Getting started**

- [Google’s Top Tips for Data Accessibility](https://material.io/blog/data-visualization-accessibility)

- [Color and contrast](https://colorandcontrast.com/)
A comprehensive guide for exploring and learning about the theory, science, and perception of color and contrast.

- [Introduction to accessible contrast and color for data visualization](https://observablehq.com/@frankelavsky/chartability-contrast-series)
A series of Observable notebooks on using contrast and patterns to distinguish marks in accessible data visualizations.

**ACM**

- [Color blind accessibility manifesto](https://cacm.acm.org/magazines/2022/8/262908-color-blind-accessibility-manifesto/fulltext)

**Contrast checking tool**

- [Contrast-Ratio.com](http://contrast-ratio.com/)

**WCAG requirements**

- [Guidelines for text contrast contrast](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- [Guidelines for graphic color contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

**Material design best practices and specs**

- [Accessibility with Material 3](https://m3.material.io/foundations/accessible-design/overview)

- “[Google’s Six Principles for Designing Any Chart](https://medium.com/google-design/redefining-data-visualization-at-google-9bdcf2e447c6),” Manuel Lima

- [Data Visualization in Material Design](https://material.io/design/communication/data-visualization.html)

*We’re
 incredibly proud of our colleagues who contributed to the research and
examples featured in this article. This includes Andrew Carter, Ben
Wong, Chris Calo, Gerard Rocha, Ian Hill, Jenifer Kozenski Devins,
Jennifer Reilly, Kai Chang, Lisa Kaggen, Mags Sosa, Nicholas Cottrell,
Rebecca Plotnick, Roshini Kumar, Sierra Seeborn, and Tyler Williamson.
Without everyone’s contributions, we wouldn’t have been able to advance
our knowledge of accessible chart visual design.*

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
