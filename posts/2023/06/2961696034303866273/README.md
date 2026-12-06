# Solving Media Object Float Issues With CSS Block Formatting Contexts

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-06-23T17:36:00.002-07:00
- **Last updated:** 2023-07-24T07:21:55.414-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/06/solving-media-object-float-issues-with.html](https://honeyvig.blogspot.com/2023/06/solving-media-object-float-issues-with.html)
- **Blogger post ID:** `2961696034303866273`

---

This
 article covers common problems using CSS floats and how to solve them
using a block formatting context (BFC). By understanding the
disadvantages of using BFCs and how to minimize them, you can ensure
that your content is displayed correctly. Whether you are a beginner or
an experienced web developer, you will learn valuable insights and
practical solutions for dealing with CSS float issues.

Let’s imagine we’re making a small component. It can be anything, really, but let’s use a media object as an example. [Nicole Sullivan](https://front-end.social/@stubbornella) had a solid [definition of media objects](http://www.stubbornella.org/content/2010/06/25/the-media-object-saves-hundreds-of-lines-of-code/)
 from way back in 2010, and you probably already know the pattern well:
some form of media (often an image) on the left and text beside it on
the right. The media could be an image or a video, for example.

See the Pen [Media Object Sample [forked]](https://codepen.io/smashingmag/pen/WNaGKNo) by [Shoyombo Gabriel Ayomide](https://codepen.io/drprime01).

A media object is a mini layout. The most popular and easy-to-implement layout approaches these days involve [CSS Flexbox and Grid](https://www.smashingmagazine.com/2016/11/css-grids-flexbox-box-alignment-new-layout-standard/). Once upon a time, long ago, some developers might have gone for a [table display method](https://thehistoryoftheweb.com/tables-layout-absurd/) instead.

Although
 it was created to achieve a newspaper or magazine media display on
websites, floats were the gold standard for creating layouts before
Flexbox and Grid were introduced, even if it wasn’t specifically
designed for that use. Again, not the easiest — or the best — way to
approach a layout, even for something as small as a media object.

*Why are we talking about floats in 2023?*
 Flexbox and Grid are well-suited for the task of a media object, after
all. It’s really a matter of preference, but one reason to use floats in
 media objects is that they can be **more lightweight and require less markup**
 compared to other layout methods. The goal here is not to convince you
that floats are the single best approach for laying out media objects
but to help work around the challenges of using floats in a situation
like this. When a media element, like an image or video, interacts with
text, floats are a valid option.

Often, developers encounter **content-wrapping issues**
 while using floats, and that’s especially true for media objects where
one element is on one side and text is supposed to sit beside it on the
other. For example, what if the text on the right is super long? It will
 naturally wrap around the element on the left if it exceeds that
element’s height. Or it can overflow the container that contains it.

See the Pen [Untitled [forked]](https://codepen.io/smashingmag/pen/yLRaqyz) by [Geoff Graham](https://codepen.io/geoffgraham).

While
 some developers may see this kind of behavior as a bug, it is not.
That’s just the float behaving as it should. In this article, we will
discuss the concept of block formatting contexts in CSS and *how* to use it to eliminate media object float issues.

More after jump! Continue reading below ↓

Meet **[Smashing Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. On design systems, UX, web performance and CSS/JS. With Brad Frost, Christine Vallaure and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

## Block Formatting Contexts [#](https://www.smashingmagazine.com/2023/05/media-object-float-issues-css-block-formatting-contexts/#block-formatting-contexts)

A [block formatting context](https://developer.mozilla.org/en-US/docs/Web/Guide/CSS/Block_formatting_context)
 (BFC) can be defined with or without respect to floats. Following the
breakdown of the term into individual words, a BFC is a region (context)
 in which [block-level elements](https://developer.mozilla.org/en-US/docs/Web/HTML/Block-level_elements) are laid out (format). Referencing floats, a BFC is a section of a web page layout that **restricts the positioning and clearing attributes of floated items to the containing block**.
 This means that floated elements are contained within the block
formatting context and will not interfere with other elements outside.

Several ways exist to create a block formatting context, some of which include:

- Using the `float` property with a value other than `none`.

- Using the `overflow` property values other than `visible` or `clip`.

- Block containers with a `display` property value of `flex`, `inline-flex`, `grid`, `inline-grid`, `inline-block`, `table-cell`, or `table-caption`.

- [Multi-column containers](https://www.smashingmagazine.com/2019/01/css-multiple-column-layout-multicol/) with values not set to `auto`.

- Elements with a `contain` value of `content`, `paint`, or `layout`.

- Elements with the `position` property assigned to `absolute` or `fixed`.

- Elements with a `display` value of `flow-root`.

Using
 any of the above CSS methods creates a block formatting context that
contains floats within the container. Floats are merely one of them.

## Common Float-Related Issues

Going
 back to our example of a media object, we can get a good idea of the
sorts of “issues” that come up when working with floats. In this case,
let’s use a grid of testimonial cards as an example since all we really
need in each card is an image and a block of text.

[![A two-by-two grid of cards. Each card contains a square image floated to the left and text on the right](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/media-object-float-issues-css-block-formatting-contexts/1-grid-testimonial-cards.png)](https://files.smashing.media/articles/media-object-float-issues-css-block-formatting-contexts/1-grid-testimonial-cards.png)The images in this testimonial example are randomly generated using [picsum.photos](https://picsum.photos/). So, if you do not see a proper headshot in the demos, that’s why. ([Large preview](https://files.smashing.media/articles/media-object-float-issues-css-block-formatting-contexts/1-grid-testimonial-cards.png))

This is the basic HTML for the layout, minimized for brevity:

```text
`<section class="container">
  <article class="float-left">
    <img src="https://picsum.photos/100">
      <p>I've never had to cook or clean since I discovered Xyz. They perform all my tasks for me. I recommend them.</p>
      <h3>Dan Somore</h3>
  </article>

  <!-- more articles -->

</section>
`
```

This HTML gives us a `<section>` element that is the container for four `<article>` elements, where each one is a testimonial container that holds an `<img>` and a `<div>` with a block of text — our media objects.

Let’s apply some light styling in CSS:

```text
`/* Give the parent container breathing room */
.container {
  padding: 20px;
}

/*
  Styles for each testimonial container
  Each container is floated left
*/
.float-left {
  border: 2px solid blue;
  background-color: transparent;
  float: left;
  width: 45%;
  min-height: 150px;
  margin-bottom: 20px;
  margin-right: 20px;
}

/* Testimonial images are floated left */
img {
  float: left;
  margin-right: 10px;
}
`
```

This
 code is by no means perfect. In fact, it introduces the wrapping and
overflow issues we’re about to discuss. We will look at these issues
together before getting into solutions.

### Issue 1: Height Collapsing [#](https://www.smashingmagazine.com/2023/05/media-object-float-issues-css-block-formatting-contexts/#issue-1-height-collapsing)

When
 an element is floated in its container, it exits its normal document
flow and into a floated position, making no contributions to the
container’s height. In a container of many floated media objects, the
container element’s height is collapsed to contain only non-floated
elements. The collapsed height might be inconspicuous in containers
without a border or non-floated elements and could disrupt the layout of
 other elements after a media object container. However, this issue can
be easily discovered if there is a non-floated element in the container,
 among other floated elements.

Let’s add a `border` to the parent container to see the height-collapsing effect.

See the Pen [Float Issue: Height Collapse [forked]](https://codepen.io/smashingmag/pen/MWPjBQX) by [Geoff Graham](https://codepen.io/geoffgraham).

Yikes! The parent container that holds all of the testimonials isn’t actually tall enough to fit all of the testimonials.

### Issue 2: Overlapping Content [#](https://www.smashingmagazine.com/2023/05/media-object-float-issues-css-block-formatting-contexts/#issue-2-overlapping-content)

Since
 floats are removed from the document’s normal flow, they can overlap
with other elements on the page. This can cause unexpected spacing and
layout issues which, in turn, lead to broken interactions with the
element behind the floated element.

I’ve added a red border to the `<h2>` element that comes after the testimonials to see the issue more clearly.

See the Pen [Float Issue: Overlapping Elements [forked]](https://codepen.io/smashingmag/pen/bGmwjvR) by [Geoff Graham](https://codepen.io/geoffgraham).

Imagine
 if that was a form instead of a heading. Clicking on a media object
would actually put focus on the form instead of the media object! That
can be an annoying experience.

### Issue 3: Text Wrapping [#](https://www.smashingmagazine.com/2023/05/media-object-float-issues-css-block-formatting-contexts/#issue-3-text-wrapping)

It’s
 weird to call this an “issue” because wrapping around media elements is
 exactly what floats are designed to do. But, hey, having two elements
sit side-by-side is a [super common layout pattern](https://css-tricks.com/how-do-you-make-a-layout-with-pictures-down-one-side-of-a-page-matched-up-with-paragraphs-on-the-other-side/).
 This is where I’d advise you to look at Flexbox or Grid instead of
using floats, but we’ll press ahead because I know this comes up,
regardless of best practices.

Let’s add more text to the text content container and watch it wrap around the image.

See the Pen [Floats: Text Wrapping [forked]](https://codepen.io/smashingmag/pen/LYgRBmP) by [Geoff Graham](https://codepen.io/geoffgraham).

Again, the markup is pretty straightforward. It basically goes like this:

```text
`<article>
  <img src="image.jpg">
  <p></p>
  <h3></h3>
</article>
`
```

The
 image is floated left in the CSS, and you can see how the text wraps
around it. Again, this is how floats are expected to behave. But we’re
calling it an “issue” here for the sake of illustration.

## Common Solutions For Float Issues

All
 of the issues we’ve looked at are due to the fact that we introduced a
block formatting context by placing floats on the testimonial cards and
the images in them. The funny thing about that is we actually need to
create another block formatting context in order to fix the issues in
other block formatting contexts.

There are classic and popular ways to go about it, as well as a better way that we’ll get into.

### The Classic Solution: The “Clearfix” Hack [#](https://www.smashingmagazine.com/2023/05/media-object-float-issues-css-block-formatting-contexts/#the-classic-solution-the-clearfix-hack)

It is possible to resolve this issue using the [clearfix hack](https://css-tricks.com/clearfix-a-lesson-in-web-development-evolution/), which is like **resetting the float**.
 By “clearing” an element, it does not participate in the flow of the
float but rather adheres to the document flow. This could be achieved by
 creating an empty `<div>` element at the end of the media objects and setting it to `clear: both`.

See the Pen [Removed Overflow [forked]](https://codepen.io/smashingmag/pen/LYgRBBP) by [Geoff Graham](https://codepen.io/geoffgraham).

That’s the “classic” clearfix pattern, but another way to do it is with the parent container’s [`::after`](https://developer.mozilla.org/en-US/docs/Web/CSS/::after) pseudo-element. This way, there’s no need to add that empty `<div>` to the markup.

```text
`
.container::after {
  display: block;
  content: "";
  clear: both;
}
`
```

See the Pen [Removed Overflow [forked]](https://codepen.io/smashingmag/pen/zYmKLLb) by [Geoff Graham](https://codepen.io/geoffgraham).
### The Popular Solution: Removing Overflow

OK,
 we just looked at one way to solve the floating issues. Let’s look at
another, perhaps the most widely used way to go about it. But let’s also
 tweak the situation a bit just to make things more interesting.

This
 time, we’ll focus on float issues within the individual testimonial
media objects. Our testimonial media object has a floated image that’s
sized taller than the text surrounding it. The floated image exits the
container flow and, as a result, is no longer contained.

Let’s give the `<img>` element an explicit height of `300px` and a width of `100px`.
 This restricts the media object’s container height to make the float
issue more apparent. You can clearly see how the floated image overflows
 the testimonial media object’s container and runs into other
testimonials.

[![A two-by-two grid of cards containing a square image floated to the left and text on the right. Each image overflows the bottom of its container.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/media-object-float-issues-css-block-formatting-contexts/2-two-by-two-grid-cards.png)](https://files.smashing.media/articles/media-object-float-issues-css-block-formatting-contexts/2-two-by-two-grid-cards.png)Images overflow the media object container. ([Large preview](https://files.smashing.media/articles/media-object-float-issues-css-block-formatting-contexts/2-two-by-two-grid-cards.png))

The
 height of the content is what influences the height of the testimonial
container. If the image were in the container’s flow, it would be taller
 than the text, and the container would adjust to it. But, alas, that’s
not the case since we introduced a block formatting context when
floating the image.

The popular solution with a single line of CSS on the testimonial’s parent container:

```text
`
.container {
  overflow: auto;
}
`
```

The
 BFC this generates establishes a new document flow within the page’s
root element, containing all the container’s child elements, including
floated media objects. It effectively prevents the testimonial elements
from being displaced beyond the parent container’s borders — no extra `div`s or pseudo-elements are needed like the clearfix approach.

See the Pen [Float Solutions: overflow: auto [forked]](https://codepen.io/smashingmag/pen/jOeMpJx) by [Geoff Graham](https://codepen.io/geoffgraham).

That certainly gets the job done! But I want to show you *one more way* to do this because I believe it’s the best of the bunch.

### The Best Solution: `display: flow-root`

`display: flow-root` was introduced to address inconsistencies associated with using `overflow` for generating BFCs. In fact, `display: flow-root` was explicitly designed to produce BFC, while the `overflow` property is designed to manage content that surpasses its container. Consequently, `overflow` can induce unintended side effects, from unwanted scrollbars to [data loss](https://www.smashingmagazine.com/2019/09/overflow-data-loss-css/).

That’s why I recommend using `display: flow-root`. It is meant to create a BFC when you need it, whereas the other solutions are more like workarounds.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Conclusion

CSS
 block formatting contexts are great because they allow you to leave the
 main document flow, allowing elements to interact differently in a
layout. But, of course, those different interactions can feel like buggy
 behavior if you’re unaware that you’re actually working in a different
formatting context.

This is exactly why we have modern layout
techniques like Flexbox and Grid. Before we had them, floats were a nice
 trick for faking columns. But the BFC they created wasn’t so nice.
Hence clever workarounds like the clearfix to create a BFC to wrangle
the other BFC.

Perhaps the bigger takeaway from all this, though, is to **evaluate your layout strategy**.
 If you’re reaching for a float, is it really the best option for what
you’re trying to do? Because if so, you may as well embrace the natural
text-wrapping behavior rather than trying to fight it. And if you don’t
want to fight it, that’s a sure sign you ought to reach for a more
modern layout technique, like Flexbox or Grid.

### Resources [#](https://www.smashingmagazine.com/2023/05/media-object-float-issues-css-block-formatting-contexts/#resources)

- [*CSS in Depth*](https://www.manning.com/books/css-in-depth), Keith J. Grant

- [Block formatting context](https://developer.mozilla.org/en-US/docs/Web/Guide/CSS/Block_formatting_context) (Mozilla Developer Network)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
