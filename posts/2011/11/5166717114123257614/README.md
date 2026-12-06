# Cross-Browser CSS Gradient

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-26T04:32:00.000-08:00
- **Last updated:** 2011-11-26T04:34:15.164-08:00
- **Labels:** CSS3
- **Original article:** [https://honeyvig.blogspot.com/2011/11/cross-browser-css-gradient.html](https://honeyvig.blogspot.com/2011/11/cross-browser-css-gradient.html)
- **Blogger post ID:** `5166717114123257614`

---

The CSS gradient feature was introduced by Webkit for about two  years but was rarely used due to incompatibility with most browers. But  now with the Firefox 3.6+, which supports gradient, we can style create  gradient without having to create an image. This post will show you how  to code for the CSS gradient to be supported by the major browsers: IE,  Firefox 3.6+, Safari, and Chrome. Also, check out this [dropdown menu](http://www.webdesignerwall.com/tutorials/css3-dropdown-menu/) ([demo](http://www.webdesignerwall.com/demo/css3-dropdown-menu/css-gradient-dropdown.html)) I found while google-ing using CSS gradient.

### For Webkit Browsers

The following line of code is for webkit browsers such as Safari,  Chrome, etc. It will display a linear gradient from top (#ccc) to bottom  (#000).

```text
`background: -webkit-gradient(linear, left top, left bottom, from(#ccc), to(#000));`
```

![webkit gradient](http://www.webdesignerwall.com/wp-content/uploads/2010/04/webkit-gradient.gif)

### For Firefox 3.6+

```text
`background: -moz-linear-gradient(top,  #ccc,  #000);`
```

![firefox gradient](http://www.webdesignerwall.com/wp-content/uploads/2010/04/moz-gradient.gif)

### For Internet Explorer

The following filter will only be read by IE:

```text
`filter: progid:DXImageTransform.Microsoft.gradient(startColorstr='#cccccc', endColorstr='#000000');`
```

![ie gradient filter](http://www.webdesignerwall.com/wp-content/uploads/2010/04/ie-gradient-filter.gif)

### Cross-Browser CSS Gradient ([demo](http://www.webdesignerwall.com/demo/gradient-box.html))

Put the three lines of code from above together and the result is a  cross-browser gradient box. Note: I added a background rule at the very  top in case the user is using a browser that doesn't support the  feature.

```text
`background: #999; /* for non-css3 browsers */

filter: progid:DXImageTransform.Microsoft.gradient(startColorstr='#cccccc', endColorstr='#000000'); /* for IE */
background: -webkit-gradient(linear, left top, left bottom, from(#ccc), to(#000)); /* for webkit browsers */
background: -moz-linear-gradient(top,  #ccc,  #000); /* for firefox 3.6+ */ `
```

```text
` `
```

```text
`,  #000); /* for firefox 3.6+ */
`

```

[![gradient box](http://www.webdesignerwall.com/wp-content/uploads/2010/04/css-gradient-box.gif)](http://www.webdesignerwall.com/demo/gradient-box.html)

### CSS Gradient Dropdown Menu

Below is a pure CSS gradient dropdown menu using  CSS3 text-shadow, radius-border, and box-shadow (no Javascript or image)

[![css gradient dropdown](http://www.webdesignerwall.com/wp-content/uploads/2010/04/css-gradient-dropdown-menu.gif)](http://www.webdesignerwall.com/demo/css3-dropdown-menu/css-gradient-dropdown.html)

### Internet Explorer Limitations

Internet Explorer gradient filter doesn't support color-stop,  gradient angle, and radial gradient. That means you can only specify  either horizontal or vertical linear gradient with 2 colors:  StartColorStr and EndColorStr.

### Final Remarks

Please note not all browsers support CSS gradient. To be safe, you  shouldn't rely on CSS gradient when coding the layout. It should only be  used for enhancing the layout.

```text
`
`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
