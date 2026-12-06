# The Basics of CSS3

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-26T04:44:00.000-08:00
- **Last updated:** 2011-11-26T04:44:12.415-08:00
- **Labels:** CSS Basics, CSS3
- **Original article:** [https://honeyvig.blogspot.com/2011/11/basics-of-css3.html](https://honeyvig.blogspot.com/2011/11/basics-of-css3.html)
- **Blogger post ID:** `5265838119409861944`

---

Well, here is a post on the basics of the new properties:  text-shadow, box-shadow, and border-radius. These CSS3 properties are  commonly used to enhance layout and good to know.

### RGBA

The first three values are RGB color values and the last value is the  level of the transparency (0 = transparent and 1 = opaque).

[![RGBA](http://www.webdesignerwall.com/wp-content/uploads/2010/03/rgba.gif)](http://www.webdesignerwall.com/demo/css3-basics/rgba.html)

RBGA can be applied to any properties associated with color such as  font color, border color, background color, shadow color, etc.

[![RGBA 2](http://www.webdesignerwall.com/wp-content/uploads/2010/03/rgba2.gif)](http://www.webdesignerwall.com/demo/css3-basics/rgba.html)

### Text Shadow

Text shadow is structured in the following order: x-offset, y-offset, blur, and color;

[![screenshot](http://www.webdesignerwall.com/wp-content/uploads/2010/03/text-shadow.gif)](http://www.webdesignerwall.com/demo/css3-basics/text-shadow.html)

Set a negative value for x-offset to shift the shadow to the left.  Set a negative value for y-offset to shift the shadow to the top. Don't  forget you can use RGBA values for the shadow color.

[![text shadow 2](http://www.webdesignerwall.com/wp-content/uploads/2010/03/text-shadow-example2.gif)](http://www.webdesignerwall.com/demo/css3-basics/text-shadow.html)

You can also specify a list of text-shadow (separated by a comma).  The following example uses two text-shadow declarations to make a letter  press effect (1px top and 1px bottom).

`text-shadow: 0 1px 0 #fff, 0 -1px 0 #000;`

[![text shadow 3](http://www.webdesignerwall.com/wp-content/uploads/2010/03/text-shadow-example3.gif)](http://www.webdesignerwall.com/demo/css3-basics/text-shadow.html)

### Border Radius

The shorthand for border radius is similar to the padding and margin property (eg. `border-radius: 20px`). In order for the browsers to render the border radius, add "`-webkit-`" in font of the property name for webkit browsers and "`-moz-`" for Firefox.

[![border radius](http://www.webdesignerwall.com/wp-content/uploads/2010/03/border-radius.gif)](http://www.webdesignerwall.com/demo/css3-basics/border-radius.html)

You can specify each corner with a different value. Note Firefox and Webkit has different property names for the corners.

[![border radius](http://www.webdesignerwall.com/wp-content/uploads/2010/03/border-radius-corners.gif)](http://www.webdesignerwall.com/demo/css3-basics/border-radius.html)

### Box Shadow

The structure for box shadow is same as the `text-shadow` property: x-offset, y-offset, blur, and color.

[![box shadow](http://www.webdesignerwall.com/wp-content/uploads/2010/03/box-shadow.gif)](http://www.webdesignerwall.com/demo/css3-basics/box-shadow.html)

Again, you can apply more than one box shadow. The following example is a list of three box shadow declarations.

`-moz-box-shadow:

-2px -2px 0 #fff,

2px 2px 0 #bb9595,

2px 4px 15px rgba(0, 0, 0, .3);`

[![box shadow 2](http://www.webdesignerwall.com/wp-content/uploads/2010/03/box-shadow2.gif)](http://www.webdesignerwall.com/demo/css3-basics/box-shadow.html)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
