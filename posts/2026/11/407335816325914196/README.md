# CSS Background – Everything You Need To Know

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-11-04T22:41:38.975-08:00
- **Last updated:** 2026-11-04T22:41:38.975-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/11/css-background-everything-you-need-to.html](https://honeyvig.blogspot.com/2026/11/css-background-everything-you-need-to.html)
- **Blogger post ID:** `407335816325914196`

---

**Backgrounds** are a core part of CSS. They are one of the fundamentals that you simply need to know. In this article, we will cover the basics of using CSS backgrounds, including properties such as `background-attachment`. We’ll show some common tricks that can be done with the background as well as what’s in store for **backgrounds in CSS 3** (including four new background properties!).

The CSS Background is one of the fundamentals that you simply need to know. We will cover the basics of using CSS backgrounds, including properties such as `background-attachment`. We’ll show some common tricks that can be done with the background as well as what’s in store for **background in CSS 3** (including four new background properties!).

## Working With Background in CSS 2 

### Overview 

We have five main background properties to use in CSS 2. They are as follows:

- `background-color`: specifies the solid color to fill the background with.

- `background-image`: calls an image for the background.

- `background-position`: specifies where to place the image in the element’s background.

- `background-repeat`: determines whether the image is tiled.

- `background-attachment`: determines whether the image scrolls with the page.

These properties can all be merged into one **short-hand** property: `background`. One important thing to note is that the background accounts for the contents of the element, including the padding and border. It does not include an element’s margin. This works as it should in Firefox, Safari and Opera, and now in IE8. But in IE7 and IE6 the background does not include the border, as illustrated below.

![css background](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1a7fd475-24d3-4213-a8f2-4f73c8ec9088/css-background-border.jpg)

*Background does not extend to the borders in IE7 and IE6.*

### Basic Properties 

**Background color**
The `background-color` property fills the background with a **solid color**. There are a number of ways to specify the color. The follow commands all have the same output:

```text
`background-color: blue;
background-color: rgb(0, 0, 255);
background-color: #0000ff;`
```

Copy

The `background-color` property can also be set to `transparent`, which makes any elements underneath it visible instead.

**Background image**
The `background-image` property allows you to **specify an image** to be displayed in the background. This can be used in conjunction with `background-color`, so if your image is not tiled, then any space that the image doesn’t cover will be set to the background color. Again, the code is very simple. Just remember that the path is relative to the style sheet. So, in the following snippet, the image is in the same directory as the style sheet:

```text
`background-image: url(image.jpg);`
```

Copy

But if the image was in a sub-folder named *images*, then it would be:

```text
`background-image: url(images/image.jpg);`
```

Copy

**Background repeat**
By default, when you set an image, the image is repeated both horizontally and vertically until the entire element is filled. This may be what you want, but sometimes you want an image to be displayed only once or to be tiled in only one direction. The possible values (and their results) are as follows:

```text
`background-repeat: repeat;  /* The default value. Will tile the image in both directions. */
background-repeat: no-repeat;   /* No tiling. The image will be used only once. */
background-repeat: repeat-x;  /* Tiles horizontally (i.e. along the x-axis) */
background-repeat: repeat-y;  /* Tiles vertically (i.e. along the y-axis) */
background-repeat: inherit; /* Uses the same background-repeat property of the element's parent. */`
```

Copy

**Background position**
The `background-position` property controls where a background image is located in an element. The trick with `background-position` is that you are actually specifying where the top-left corner of the image will be positioned, relative to the top-left corner of the element.

In the examples below, we have set a background image and are using the `background-position` property to control it. We have also set `background-repeat` to `no-repeat`. The measurements are all in pixels. The first digit is the x-axis position (horizontal) and the second is the y-axis position (vertical).

```text
`/* Example 1: default. */
background-position: 0 0; /* i.e. Top-left corner of element. */

/* Example 2: move the image to the right. */
background-position: 75px 0;

/* Example 3: move the image to the left. */
background-position: -75px 0;

/* Example 4: move the image down. */
background-position: 0 100px;`
```

Copy

![css background](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ebbeb757-92d2-4108-9bee-9f32d51209bd/css-background-position.jpg)

*The image can be set to any position you like.*

The `background-position` property also works with other values, **keywords and percentages**, which can be useful, especially when an element’s size is not set in pixels.

The keywords are self-explanatory. For the x-axis:

- left

- center

- right

And for the y-axis:

- top

- center

- bottom

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
