# Five Useful Interactive CSS/jQuery Techniques Deconstructed

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-08T02:44:00.000-08:00
- **Last updated:** 2011-11-08T02:44:03.038-08:00
- **Labels:** CSS, jQuery
- **Original article:** [https://honeyvig.blogspot.com/2011/11/five-useful-interactive-cssjquery.html](https://honeyvig.blogspot.com/2011/11/five-useful-interactive-cssjquery.html)
- **Blogger post ID:** `7987863472429922040`

---

With the wide variety of CSS3 and JavaScript techniques available  today, it’s easier than ever to create unique interactive websites that  delight visitors and provide a more engaging user experience.

In this article, we’ll walk through five interactive techniques that you can start using right now. We’ll cover:

- Animated [text effects](http://coding.smashingmagazine.com/2011/06/16/five-useful-interactive-css-jquery-techniques-deconstruted/#extruded-text),

- [Animated images](http://coding.smashingmagazine.com/2011/06/16/five-useful-interactive-css-jquery-techniques-deconstruted/#animated-images) without GIFs,

- More engaging [drop-down menus](http://coding.smashingmagazine.com/2011/06/16/five-useful-interactive-css-jquery-techniques-deconstruted/#mega-dropdown),

- Fancier [slideshow navigation](http://coding.smashingmagazine.com/2011/06/16/five-useful-interactive-css-jquery-techniques-deconstruted/#slideshow-navigation),

- [Animated icons](http://coding.smashingmagazine.com/2011/06/16/five-useful-interactive-css-jquery-techniques-deconstruted/#animated-icons) for the hover state of buttons.

Besides learning how to accomplish these specific tasks, you’ll also master a variety of **useful CSS and jQuery tricks**  that you can leverage when creating your own interactive techniques.  The solutions presented here are certainly not perfect, so any thoughts,  ideas and suggestions on how you would solve these design problems  would be very appreciated.

So, let’s dive in and start building more exciting websites!

### 1. Extruded Text Effect

[![Extruded text effect on David DeSandro's site](http://www.smashingmagazine.com/wp-content/uploads/2011/05/extruded-text-effect.png)](http://desandro.com/)

The footer of [David DeSandro’s website](http://desandro.com/)  uses extruded text that animates on mouseover. This interactive text  effect is a quick and impressive way to add some flare to your website.  With only a few lines of CSS3, we can make the text appear to pop out of  the page in **three dimensions**.

- [View the demo](http://jonraasch.com/demo/extrude-on-hover)

First let’s set up some text (the code is copied from the original site):

`1``<``span` `class``=``"extruded"``>Extrude Me`span``>``

And some basic styling (the code is copied from the original site):

`01``body {`

`02``    ``background-color``: ``#444``;`

`03``    ``text-align``: ``center``;`

`04``}`

`05` 

`06``.extruded {`

`07``    ``color``: ``#888``;`

`08``    ``font-family``: proxima-nova``-1``, proxima-nova``-2``, ``'Helvetica Neue'``, ``Arial``, ``sans-serif``;`

`09``    ``font-size``: ``48px``;`

`10``    ``font-weight``: ``bold``;`

`11``    ``text-shadow``: ``#000` `3px` `3px``;`

`12``}`

Here, we’ve applied some basic styles and added a `text-shadow`. But this text-shadow doesn’t look three-dimensional; to accomplish the extruded effect, we’ll need to **add more text-shadows**:

`1``text-shadow``: ``#000` `1px` `1px``, ``#000` `2px` `2px``, ``#000` `3px` `3px``;`

This will add three different text-shadows to our text, stacked on  top of each other to create the three dimensional appearance we want.

#### Styling the Hover State

Next, let’s add a hover state with a bigger text-shadow:

`1``.extruded:hover {`

`2``    ``color``: ``#FFF``;`

`3``    ``text-shadow``: ``#58E` `1px` `1px``, ``#58E` `2px` `2px``, ``#58E` `3px` `3px``, ``#58E` `4px` `4px``, ``#58E` `5px` `5px``, ``#58E` `6px` `6px``;`

`4``}`

Here, we’ve added three more text-shadows to **increase the depth**  of the extrude effect. But this effect alone is too flat; we want the  text to look like it’s popping off the page. So, let’s reposition the  text to make it appear to grow taller from the base of the extruded  section:

`01``.extruded {`

`02``    ``position``: ``relative``;`

`03``}`

`04` 

`05``.extruded:hover {`

`06``    ``color``: ``#FFF``;`

`07``    ``text-shadow``: ``#58E` `1px` `1px``, ``#58E` `2px` `2px``, ``#58E` `3px` `3px``, ``#58E` `4px` `4px``, ``#58E` `5px` `5px``, ``#58E` `6px` `6px``;`

`08``    ``left``: ``-6px``;`

`09``    ``top``: ``-6px``;`

`10``}`

Now in the hover state, the extruded text moves up the same distance as our max `text-shadow` value. We also added `position: relative`, which must be attached to the base state, not just the hover state, or else it will cause problems when we animate it.

#### Animating the Transition

Next, we can add a [CSS3 transition](http://net.tutsplus.com/tutorials/html-css-techniques/css-fundametals-css-3-transitions/) to our text to animate the color change and extrude effect:

`1``.extruded {`

`2``     ``-moz-transition: ``all` `0.3``s ease-out; ``/* FF3.7+ */`

`3``       ``-o-transition: ``all` `0.3``s ease-out; ``/* Opera 10.5 */`

`4``  ``-webkit-transition: ``all` `0.3``s ease-out; ``/* Saf3.2+, Chrome */`

`5``          ``transition: ``all` `0.3``s ease-out;`

`6``}`

This triggers a smooth animation for our different CSS changes on  hover. While it doesn’t work in all browsers, it does degrade nicely to  the basic hover effect.

Bringing it all together:

`01``body {`

`02``    ``background-color``: ``#444``;`

`03``    ``text-align``: ``center``;`

`04``}`

`05` 

`06``.extruded {`

`07``    ``color``: ``#888``;`

`08``    ``font-family``: proxima-nova``-1``, proxima-nova``-2``, ``'Helvetica Neue'``, ``Arial``, ``sans-serif``; ``/* the original site doesn't use the @font-face attribute */`

`09``    ``font-size``: ``48px``;`

`10``    ``font-weight``: ``bold``;`

`11``    ``text-shadow``: ``#000` `1px` `1px``, ``#000` `2px` `2px``, ``#000` `3px` `3px``;`

`12``    ``position``: ``relative``;`

`13``    ``-moz-transition: ``all` `0.3``s ease-out; ``/* FF3.7+ */`

`14``       ``-o-transition: ``all` `0.3``s ease-out; ``/* Opera 10.5 */`

`15``  ``-webkit-transition: ``all` `0.3``s ease-out; ``/* Saf3.2+, Chrome */`

`16``          ``transition: ``all` `0.3``s ease-out;`

`17``}`

`18` 

`19``.extruded:hover {`

`20``    ``color``: ``#FFF``;`

`21``    ``text-shadow``: ``#58E` `1px` `1px``, ``#58E` `2px` `2px``, ``#58E` `3px` `3px``, ``#58E` `4px` `4px``, ``#58E` `5px` `5px``, ``#58E` `6px` `6px``;`

`22``    ``left``: ``-6px``;`

`23``    ``top``: ``-6px``;`

`24``}`

#### Shortcomings

While applying several CSS3 text-shadows works well when the text is  static, it falls a bit short when used alongside the transition  animation.

In short, the biggest text-shadow animates just fine, but the other  text-shadows aren’t applied until the animation completes. This causes a  quick correction: the browser stutters with a basic drop-shadow before  filling in the rest diagonally.

Fortunately, we can make this drawback relatively unnoticeable,  provided that we follow a few style guidelines. Basically, we want to  hide the bulk of the extruded portion with the top text. This means that  we should generally use this effect with bolder fonts, such as the  Proxima Nova family used by David DeSandro. Also, we should be careful  to avoid text-shadows that are too big for the font. Tweak your settings  with this in mind until the animated extrude looks believable.

Finally, this technique **will not work in IE**, because `text-shadow` is unsupported in all versions of IE (even IE9).

- [Download the complete example](https://gist.github.com/957199)

- [View the demo](http://jonraasch.com/demo/extrude-on-hover)

### 2. Animating A Background Image

[![Animated monster image from Love Nonsense](http://www.smashingmagazine.com/wp-content/uploads/2011/05/animated-images.png)](http://lovenonsense.com/)

While we can easily animate text with a few lines of code, animating  an image usually requires bigger and slower assets, such as [animated GIFs](http://www.gifmuseum.com/)  or Flash or HTML5 video. While complex animations will still depend on  these technologies, we can create a compelling illusion of animation  using CSS alone.

[Love Nonsense](http://lovenonsense.com/) uses a hover  effect to alter the color of the images on the website. The trick here  is to use a transparent PNG with a background color. The color of the  PNG should match the website’s background, so that all of the  transparent areas in the PNG show up when filled with a background  color. Thus, the PNG should contain the **negative space**  of the image you want to display (i.e. the shape you want should be  transparent, and everything else should be the same color as the  background).

Here’s an example of the Smashing Magazine logo with negative space:

[![Coloring the negative space of an image](http://www.smashingmagazine.com/wp-content/uploads/2011/05/inverse-negative-space.jpg)](http://jonraasch.com/demo/animated-image)

Notice [in the demo](http://jonraasch.com/demo/animated-image) how when the background color is set to orange, it starts to look more like the real thing.

#### The Code

- [View the demo](http://jonraasch.com/demo/animated-image)

First, let’s do some basic mark-up:

`1``<``div` `class``=``"post-wrapper"``>`

`2``    ``<``h2` `class``=``"post-title"``>`

`3``        ``This is the title you hover over`

`4` 

`5``        ``<``img` `src``=``"knockout-image.png"` `class``=``"post-image"` `alt``=``""` `/>`

`6``    ```h2``>``

`7` 

`8``    ``<``p``>Some more text here.`p``>``

`9```div``>``

Here we include a post with a title, our knock-out image and a paragraph of text.

Next, let’s set up some static styles:

`01``.post-wrapper {`

`02``    ``position``: ``relative``;`

`03``    ``padding-left``: ``240px``;`

`04``}`

`05` 

`06``.post-image {`

`07``    ``position``: ``absolute``;`

`08``    ``top``: ``0``;`

`09``    ``left``: ``0``;`

`10``    ``background-color``: ``#bbb``;`

`11``}`

`12` 

`13``.post-title {`

`14``    ``color``: ``#037072``;`

`15``}`

Here, we’ve set up the post’s wrapper with `position: relative`  and with enough padding on the left side to absolutely position the  image to the left of our post. We’ve also added a background color to  our image; so now the positive space in our PNG shows up as light gray.

Next, let’s add some hover effects:

`1``.post-title:hover {`

`2``    ``color``: ``#d63c25``;`

`3``}`

`4` 

`5``.post-title:hover .post-image {`

`6``    ``background-color``: ``#f04e36``;`

`7``}`

Now, when we hover over the title or the image, both will change color.

We can take this effect a step further by animating the transition:

`01``.post-image {`

`02``    ``-webkit-transition: background-color ``400``ms ease-in;`

`03``    ``-moz-transition: background-color ``400``ms ease-in;`

`04``    ``transition: background-color ``400``ms ease-in;`

`05``}`

`06` 

`07``.post-title {`

`08``    ``-webkit-transition: color ``400``ms ease-in;`

`09``    ``-moz-transition: color ``400``ms ease-in;`

`10``    ``transition: color ``400``ms ease-in;`

`11``}`

Here, we’ve added a [CSS3 transition](http://net.tutsplus.com/tutorials/html-css-techniques/css-fundametals-css-3-transitions/) to both the image and the title, which will make for a smooth color change animation.

Unfortunately, CSS3 transitions are not currently supported in IE9.  However, even in unsupported browsers, the color change will still  occur — it just won’t have a smooth animation.

If complete cross-browser support for the animation is important, you  could always provide a jQuery version of the animation for unsupported  browsers. Bear in mind, though, that jQuery’s [`animate()` method](http://api.jquery.com/animate/) does not support color animations, so you’ll need to use a [color plug-in](https://github.com/jquery/jquery-color).

Putting all the CSS together:

`01``.post-wrapper {`

`02``    ``position``: ``relative``;`

`03``    ``padding-left``: ``240px``;`

`04``}`

`05` 

`06``.post-image {`

`07``    ``position``: ``absolute``;`

`08``    ``top``: ``0``;`

`09``    ``left``: ``0``;`

`10``    ``background-color``: ``#bbb``;`

`11``    ``-webkit-transition: background-color ``400``ms ease-in;`

`12``    ``-moz-transition: background-color ``400``ms ease-in;`

`13``    ``transition: background-color ``400``ms ease-in;`

`14``}`

`15` 

`16``.post-title {`

`17``    ``color``: ``#037072``;`

`18``    ``-webkit-transition: color ``400``ms ease-in;`

`19``    ``-moz-transition: color ``400``ms ease-in;`

`20``    ``transition: color ``400``ms ease-in;`

`21``}`

`22` 

`23``/* add the hover states */`

`24` 

`25``.post-title:hover {`

`26``    ``color``: ``#d63c25``;`

`27``}`

`28` 

`29``.post-title:hover .post-image {`

`30``    ``background-color``: ``#f04e36``;`

`31``}`

- [Download the complete example](https://gist.github.com/957217)

- [View the demo](http://jonraasch.com/demo/animated-image)

### 3. Mega Dropdown

[![Mega dropdown menu on Bohemia](http://www.smashingmagazine.com/wp-content/uploads/2011/05/mega-dropdown-menu.jpg)](http://www.bohemiadesign.co.uk/)

One common design problem with dropdown menus is that they often  contain a lot of items. Instead of presenting all of its items in a long  single column, [Bohemia Design](http://www.bohemiadesign.co.uk/) uses a **multi-column dropdown**. This approach not only looks great, but provides an opportunity to group the links and highlight the most important ones.

Let’s recreate this menu using CSS and jQuery.

- [View the demo](http://jonraasch.com/demo/huge-dropdown-menu)

#### Building the Tabs

Ideally, we would start with a lean and simple mark-up…

`1``<``nav``>`

`2``    ``<``li``><``a` `href``=``"#"``>Tab 1`a``>`li``>```

`3``    ``<``li``><``a` `href``=``"#"``>Tab 2`a``>`li``>```

`4``    ``<``li``><``a` `href``=``"#"``>Tab 3`a``>`li``>```

`5``    ``<``li``><``a` `href``=``"#"``>Tab 4`a``>`li``>```

`6``    ``<``li``><``a` `href``=``"#"``>Tab 5`a``>`li``>```

`7```nav``>``

…and use `nav li a`, `nav > li` or `nav li` to style the list items in the navigation. The child selector doesn’t work in IE6 and `nav li`  would cause problems since there are additional LIs nested in the  content area of the dropdown. If you absolutely need the site to work  for IE6 users as well (and that’s what you sometimes will have to do),  you’ll need to have markup similar to the original mark-up in this  example:

`01``<``ul` `id``=``"main-nav"``>`

`02``    ``<``li` `class``=``"main-nav-item"``>`

`03``        ``<``a` `href``=``"#"` `class``=``"main-nav-tab"``>Tab 1`a``>``

`04``    ```li``>``

`05` 

`06``    ``<``li` `class``=``"main-nav-item"``>`

`07``        ``<``a` `href``=``"#"` `class``=``"main-nav-tab"``>Tab 2`a``>``

`08``    ```li``>``

`09` 

`10``    ``<``li` `class``=``"main-nav-item"``>`

`11``        ``<``a` `href``=``"#"` `class``=``"main-nav-tab"``>Tab 3`a``>``

`12``    ```li``>``

`13` 

`14``    ``<``li` `class``=``"main-nav-item"``>`

`15``        ``<``a` `href``=``"#"` `class``=``"main-nav-tab"``>Tab 4`a``>``

`16``    ```li``>``

`17` 

`18``    ``<``li` `class``=``"main-nav-item"``>`

`19``        ``<``a` `href``=``"#"` `class``=``"main-nav-tab"``>Tab 5`a``>``

`20``    ```li``>``

`21```ul``>``

Next, let’s style these five tabs:

`01``#main-nav {`

`02``    ``width``: ``800px``;`

`03``    ``height``: ``50px``;`

`04``    ``position``: ``relative``;`

`05``    ``list-style``: ``none``;`

`06``    ``padding``: ``0``;`

`07``}`

`08` 

`09``#main-nav .main-nav-item {`

`10``    ``display``: ``inline``;`

`11``}`

`12` 

`13``#main-nav .main-nav-tab {`

`14``    ``float``: ``left``;`

`15``    ``width``: ``140px``;`

`16``    ``height``: ``30px``;`

`17``    ``padding``: ``10px``;`

`18``    ``line-height``: ``30px``;`

`19``    ``text-align``: ``center``;`

`20``    ``color``: ``#FFF``;`

`21``    ``text-decoration``: ``none``;`

`22``    ``font-size``: ``18px``;`

`23``}`

Although a lot of the CSS is specific to our example, there are a few important styles to note.

First, we’ve defined a height and width for our overall tab area and  matched the total height and width of all five tabs, so that we can  position the dropdown correctly. Next, we’ve defined `position: relative` for the tab wrapper, which will allow us to position the dropdown absolutely.

Then, we added `list-style: none` to the list wrapper, and `display: inline` to each list item, to eliminate any list styling.

Finally, we floated all of the tab links to the left.

#### Building the Dropdown

Now, let’s build the dropdown mark-up in one of our tab wrappers:

`01``<``li` `class``=``"main-nav-item"``>`

`02``    ``<``a` `href``=``"#"` `class``=``"main-nav-tab"``>Tab 1`a``>``

`03` 

`04``    ``<``div` `class``=``"main-nav-dd"``>`

`05``        ``<``div` `class``=``"main-nav-dd-column"``>`

`06``        ``Column content here`

`07``        ```div``>``

`08``    ```div``>``

`09` 

`10``    ``<``div` `class``=``"main-nav-dd"``>`

`11``        ``<``div` `class``=``"main-nav-dd-column"``>`

`12``        ``Column content here`

`13``        ```div``>``

`14``    ```div``>``

`15` 

`16``    ``<``div` `class``=``"main-nav-dd"``>`

`17``        ``<``div` `class``=``"main-nav-dd-column"``>`

`18``        ``Column content here`

`19``        ```div``>``

`20``    ```div``>``

`21```li``>``

Next, let’s style this dropdown:

`01``#main-nav .main-nav-dd {`

`02``    ``position``: ``absolute``;`

`03``    ``top``: ``50px``;`

`04``    ``left``: ``0``;`

`05``    ``margin``: ``0``;`

`06``    ``padding``: ``0``;`

`07``    ``background-color``: ``#FFF``;`

`08``    ``border-bottom``: ``4px` `solid` `#f60``;`

`09``}`

`10` 

`11``#main-nav .main-nav-dd-column {`

`12``    ``width``: ``130px``;`

`13``    ``padding``: ``15px` `20px` `8px``;`

`14``    ``display``: ``table-cell``;`

`15``    ``border-left``: ``1px` `solid` `#ddd``;`

`16``    ``*``float``: ``left``;`

`17``    ``*``border-left``: ``0``;`

`18``}`

`19` 

`20``#main-nav .main-nav-dd-column:first-child {`

`21``    ``border-left``: ``0``;`

`22``}`

Here, we’ve positioned the dropdown absolutely, directly beneath the first tab.

Let’s set `display: table-cell` on all of the column wrappers, so that they display next to each other. But `table-cell` is not supported in IE6 or 7, so we’ve used an [attribute hack](http://paulirish.com/2009/browser-specific-css-hacks/) as an alternative for IE6 and 7. This hack places an asterisk (`*`) before each of the attributes that are specific to IE6 and 7.

Thus, we’ve defined a backup for unsupported IEs, which is simply `float: left`. This works almost as well as `display: table-cell`,  except that the floated elements don’t match each other’s height, so  the borders between columns don’t line up. To avoid this minor issue, we  simply remove the `border-left` using the same asterisk hack.

Finally, we remove the left border from the first column for all browsers. Although the `:first-child`  pseudo-class doesn’t work properly in IE6, fortunately it doesn’t make a  difference, because we’ve already hidden the borders in these browsers.

#### Adding the Interaction

We’ve built the mark-up and styles for our dropdown, but we still  need to make the menu interactive. Let’s use jQuery to add a class to  show and hide the dropdown:

`01``$(``function``() {`

`02``    ``var` `$mainNav = $(``'#main-nav'``);`

`03` 

`04``    ``$mainNav.children(``'.main-nav-item'``).hover(``function``(ev) {`

`05``        ``// show the dropdown`

`06``        ``$(``this``).addClass(``'main-nav-item-active'``);`

`07``    ``}, ``function``(ev) {`

`08``        ``// hide the dropdown`

`09``        ``$(``this``).removeClass(``'main-nav-item-active'``);`

`10``    ``});`

`11``});`

Here, we’ve attached a [hover listener](http://bavotasan.com/tutorials/a-simple-mouseover-hover-effect-with-jquery/) to each list item, which adds and removes the class `main-nav-item-active`.  Attach this to the list item rather than the tab itself, or else the  dropdown will disappear when the user mouses off the tab and into the  dropdown area.

Now we can use this class hook to hide and show the dropdown with CSS:

`1``#main-nav .main-nav-dd {`

`2``    ``display``: ``none``;`

`3``}`

`4` 

`5``#main-nav .main-nav-item-active .main-nav-dd {`

`6``    ``display``: ``block``;`

`7``}`

Let’s use the `active` class to style the active tab:

`01``#main-nav .main-nav-item-active .main-nav-tab {`

`02``    ``background-color``: ``#FFF``;`

`03``    ``color``: ``#f60``;`

`04``    ``-webkit-border-top-left-radius: ``5px``;`

`05``    ``-webkit-border-top-right-radius: ``5px``;`

`06``    ``-moz-border-radius-topleft: ``5px``;`

`07``    ``-moz-border-radius-topright: ``5px``;`

`08``    ``border-top-left-radius: ``5px``;`

`09``    ``border-top-right-radius: ``5px``;`

`10``}`

Here, we’ve changed the background and text colors and rounded the top corners (in supported browsers).

#### Positioning the Dropdown

Now the basic mouse interaction has been built and the dropdown  displays on mouseover. Unfortunately, it is still not positioned  correctly under each tab, so let’s add some more code to our hover  events:

`01``$(``function``() {`

`02``    ``var` `$mainNav = $(``'#main-nav'``);`

`03` 

`04``    ``$mainNav.children(``'.main-nav-item'``).hover(``function``(ev) {`

`05``        ``var` `$``this` `= $(``this``),`

`06``        ``$dd = $``this``.find(``'.main-nav-dd'``);`

`07` 

`08``        ``// get the left position of this tab`

`09``        ``var` `leftPos = $``this``.find(``'.main-nav-tab'``).position().left;`

`10` 

`11``        ``// position the dropdown`

`12` 

`13``        ``$dd.css(``'left'``, leftPos);`

`14` 

`15``        ``// show the dropdown`

`16``        ``$``this``.addClass(``'main-nav-item-active'``);`

`17``    ``}, ``function``(ev) {`

`18` 

`19``        ``// hide the dropdown`

`20``        ``$(``this``).removeClass(``'main-nav-item-active'``);`

`21``    ``});`

`22``});`

Here, we use jQuery’s [`position()` method](http://api.jquery.com/position/)  to get the left offset from the current tab. We then use this value to  position the dropdown directly beneath the appropriate tab.

However, with the tabs on the right side, the dropdown menu will end  up poking out of the tab area. Besides looking bad, this could lead to **overflow issues**, with portions of the dropdown falling outside of the browser window.

Let’s fix the positioning with some JavaScript:

`01``$(``function``() {`

`02``    ``var` `$mainNav = $(``'#main-nav'``),`

`03``    ``navWidth = $mainNav.width();`

`04` 

`05``    ``$mainNav.children(``'.main-nav-item'``).hover(``function``(ev) {`

`06``        ``var` `$``this` `= $(``this``),`

`07``        ``$dd = $``this``.find(``'.main-nav-dd'``);`

`08` 

`09``        ``// get the left position of this tab`

`10``        ``var` `leftPos = $``this``.find(``'.main-nav-tab'``).position().left;`

`11` 

`12``        ``// get the width of the dropdown`

`13``        ``var` `ddWidth = $dd.width(),`

`14``        ``leftMax = navWidth - ddWidth;`

`15` 

`16``        ``// position the dropdown`

`17``        ``$dd.css(``'left'``, Math.min(leftPos, leftMax) );`

`18` 

`19``        ``// show the dropdown`

`20``        ``$``this``.addClass(``'main-nav-item-active'``);`

`21``    ``}, ``function``(ev) {`

`22` 

`23``        ``// hide the dropdown`

`24``        ``$(``this``).removeClass(``'main-nav-item-active'``);`

`25``    ``});`

`26``});`

Here, we start by finding the overall width of the tab area. Because  recalculating the width for each tab is not necessary, we can define it  outside of our hover listener.

Next, we find the width of the dropdown and determine the maximum  left value, which is the overall tab width minus the width of the  dropdown.

Finally, instead of always positioning the dropdown directly beneath the tab, we use the [`Math.min()` method](http://www.tutorialspoint.com/javascript/math_min.htm) to pick the lowest between the tab offset and the maximum left value.

Thus, we confine the dropdown to the area beneath the tabs and avoid any content issues.

#### Other Approaches

While this script is fully functional, we could still improve the **user experience**. Currently, when the user mouses away from the dropdown, the menu hides immediately. You could build a delay using `setTimeout()`  to ensure that the dropdown remains visible when the user mouses away  and then quickly mouses back. This creates a better experience, because  it avoids hiding the dropdown during accidental movements.

If you’d rather avoid `setTimeout()`, you could also look into the [hoverIntent jQuery plug-in](http://cherne.net/brian/resources/jquery.hoverIntent.html), which makes fine-tuned control over mouse actions much easier.

Besides improving the user experience, you could also **avoid jQuery altogether** in all browsers except IE6.

Instead of using jQuery’s `hover()` listener, we could use the CSS pseudo-class `:hover` to hide and show the dropdown.

One downside with the CSS-only solution is that you can’t build a delay for the `:hover` pseudo-class.

Also, you will have to position the dropdown manually under each tab  to avoid the overflow issues. Alternatively, if you aren’t concerned  with overflow issues, you could attach `position: relative` to each list item and avoid setting any positions manually.

Finally, if you’re supporting IE6, make sure to include the script  above as a backup for IE6 (but don’t include it for other browsers).

- [Download the complete example](https://gist.github.com/957213)

- [View the demo](http://jonraasch.com/demo/huge-dropdown-menu)

### 4. Animated Slideshow Navigation

[![Animated slideshow navigation on McKinney](http://www.smashingmagazine.com/wp-content/uploads/2011/05/animated-slideshow-navigation.jpg)](http://mckinney.com/)

There are a lot of JavaScript slideshow techniques, but the animated navigation on [McKinney](http://mckinney.com/) is a fresh, subtle approach.

#### Basic jQuery Slideshow

- [View the demo](http://jonraasch.com/demo/fancy-slideshow-navigation)

Let’s build something similar. We’ll start with some mark-up for a basic slideshow:

`01``<``div` `id``=``"slideshow"``>`

`02``    ``<``div` `id``=``"slideshow-reel"``>`

`03``        ``<``div` `class``=``"slide"``>`

`04``            ``<``h1``>Slide 1`h1``>``

`05``        ```div``>``

`06` 

`07``        ``<``div` `class``=``"slide"``>`

`08``            ``<``h1``>Slide 2`h1``>``

`09``        ```div``>``

`10` 

`11``        ``<``div` `class``=``"slide"``>`

`12``            ``<``h1``>Slide 3`h1``>``

`13``        ```div``>``

`14` 

`15``        ``<``div` `class``=``"slide"``>`

`16``            ``<``h1``>Slide 4`h1``>``

`17``        ```div``>``

`18` 

`19``        ``<``div` `class``=``"slide"``>`

`20``            ``<``h1``>Slide 5`h1``>``

`21``        ```div``>``

`22` 

`23``        ``<``div` `class``=``"slide"``>`

`24``            ``<``h1``>Slide 6`h1``>``

`25``        ```div``>``

`26``    ```div``>``

`27```div``>``

Here we’ve set up six slides, which can be filled with any content we  need. Let’s set up some CSS to display the slides as a horizontal reel:

`01``#slideshow {`

`02``    ``width``: ``900px``;`

`03``    ``height``: ``500px``;`

`04``    ``overflow``: ``hidden``;`

`05``    ``position``: ``relative``;`

`06``}`

`07` 

`08``#slideshow-reel {`

`09``    ``width``: ``5400px``;`

`10``    ``height``: ``450px``;`

`11``    ``position``: ``absolute``;`

`12``    ``top``: ``0``;`

`13``    ``left``: ``0``;`

`14``}`

`15` 

`16``#slideshow-reel .slide {`

`17``    ``width``: ``900px``;`

`18``    ``height``: ``450px``;`

`19``    ``float``: ``left``;`

`20``    ``background-color``: ``gray``;`

`21``}`

Here, we’ve defined the dimensions of the slideshow, along with `overflow: hidden`  to hide the other slides in the reel. We’ve also defined the dimensions  of the reel: with six slides at 900 pixels each, it is 5400 pixels  wide. (You could also just set this to a really high number, like 10000  pixels.) Then, we absolutely positioned the reel inside the slideshow  (which has `position: relative`). Finally, we defined the dimensions for all of the individual slides and floated them to the left to fill up our reel.

#### Basic Slideshow Animation

Now, let’s add some jQuery to animate this slideshow:

`01``$(``function``() {`

`02``    ``function` `changeSlide( newSlide ) {`

`03``        ``// change the currSlide value`

`04``        ``currSlide = newSlide;`

`05` 

`06``        ``// make sure the currSlide value is not too low or high`

`07``        ``if` `( currSlide > maxSlide ) currSlide = 0;`

`08``        ``else` `if` `( currSlide < 0 ) currSlide = maxSlide;`

`09` 

`10``        ``// animate the slide reel`

`11``        ``$slideReel.animate({`

`12``            ``left : currSlide * -900`

`13``        ``}, 400, ``'swing'``, ``function``() {`

`14``            ``// set new timeout if active`

`15``            ``if` `( activeSlideshow ) slideTimeout = setTimeout(nextSlide, 1200);`

`16``        ``});`

`17``    ``}`

`18` 

`19``    ``function` `nextSlide() {`

`20``        ``changeSlide( currSlide + 1 );`

`21``    ``}`

`22` 

`23``    ``// define some variables / DOM references`

`24``    ``var` `activeSlideshow = ``true``,`

`25``    ``currSlide = 0,`

`26``    ``slideTimeout,`

`27``    ``$slideshow = $(``'#slideshow'``),`

`28``    ``$slideReel = $slideshow.find(``'#slideshow-reel'``),`

`29``    ``maxSlide = $slideReel.children().length - 1;`

`30` 

`31``    ``// start the animation`

`32``    ``slideTimeout = setTimeout(nextSlide, 1200);`

`33``});`

Here, we’ve started by creating the function `changeSlide()`,  which animates the slide reel. This function accepts an index for the  next slide to show, and it checks to make sure that the value isn't too  high or low to be in the reel.

Next, it animates the slide reel to the appropriate position, and then finishes by setting a new [timeout](http://www.elated.com/articles/javascript-timers-with-settimeout-and-setinterval/) to trigger the next iteration.

Finally, we’ve built the function `nextSlide()`, which simply triggers `changeSlide()` to show the next slide in the reel. This simple function is just a shortcut to be used with `setTimeout()`.

#### The Left and Right Navigation

Next, let's set up the left and right arrows in the slideshow, starting with the mark-up:

`1``<``a` `href``=``"#"` `id``=``"slideshow-prev"``>`a``>``

`2``<``a` `href``=``"#"` `id``=``"slideshow-next"``>`a``>``

For simplicity's sake, we've added the mark-up to the HTML source.  Appending it to the jQuery is often a better approach, to ensure that  the controls appear only when they are usable.

Let's style these arrows with CSS:

`01``#slideshow-prev, #slideshow-next {`

`02``    ``display``: ``block``;`

`03``    ``position``: ``absolute``;`

`04``    ``top``: ``190px``;`

`05``    ``width``: ``0``;`

`06``    ``height``: ``0``;`

`07``    ``border-style``: ``solid``;`

`08``    ``border-width``: ``28px` `21px``;`

`09``    ``border-color``: ``transparent``;`

`10``    ``outline``: ``none``;`

`11``}`

`12` 

`13``#slideshow-prev:hover, #slideshow-next:hover {`

`14``    ``opacity: .``5``;`

`15``    ``filter: alpha(opacity=``50``);`

`16``    ``-ms-filter:``"progid:DXImageTransform.Microsoft.Alpha(Opacity=50)"``;`

`17``}`

`18` 

`19``#slideshow-prev {`

`20``    ``left``: ``0``;`

`21``    ``border-right-color``: ``#fff``;`

`22``}`

`23` 

`24``#slideshow-next {`

`25``    ``right``: ``0``;`

`26``    ``border-left-color``: ``#fff``;`

`27``}`

We’ve positioned the arrows absolutely within the slideshow frame and  added an opacity change on hover. In our example, we’ve used a [CSS triangle trick](http://www.dinnermint.org/blog/css/creating-triangles-in-css/) to style the arrows with straight CSS, but feel free to use an image if you want richer graphics.

Finally, let's build the required interaction into our JavaScript:

`01``$(``function``() {`

`02``    ``function` `changeSlide( newSlide ) {`

`03``        ``// cancel any timeout`

`04``        ``clearTimeout( slideTimeout );`

`05` 

`06``        ``// change the currSlide value`

`07``        ``currSlide = newSlide;`

`08` 

`09``        ``// make sure the currSlide value is not too low or high`

`10``        ``if` `( currSlide > maxSlide ) currSlide = 0;`

`11``        ``else` `if` `( currSlide < 0 ) currSlide = maxSlide;`

`12` 

`13``        ``// animate the slide reel`

`14``        ``$slideReel.animate({`

`15``            ``left : currSlide * -900`

`16``        ``}, 400, ``'swing'``, ``function``() {`

`17``            ``// hide / show the arrows depending on which frame it's on`

`18``            ``if` `( currSlide == 0 ) $slidePrevNav.hide();`

`19``            ``else` `$slidePrevNav.show();`

`20` 

`21``            ``if` `( currSlide == maxSlide ) $slideNextNav.hide();`

`22``            ``else` `$slideNexNav.show();`

`23` 

`24``            ``// set new timeout if active`

`25``            ``if` `( activeSlideshow ) slideTimeout = setTimeout(nextSlide, 1200);`

`26``        ``});`

`27` 

`28``        ``// animate the navigation indicator`

`29``        ``$activeNavItem.animate({`

`30``            ``left : currSlide * 150`

`31``        ``}, 400, ``'swing'``);`

`32``    ``}`

`33` 

`34``    ``function` `nextSlide() {`

`35``        ``changeSlide( currSlide + 1 );`

`36``    ``}`

`37` 

`38``    ``// define some variables / DOM references`

`39``    ``var` `activeSlideshow = ``true``,`

`40``    ``currSlide = 0,`

`41``    ``slideTimeout,`

`42``    ``$slideshow = $(``'#slideshow'``),`

`43``    ``$slideReel = $slideshow.find(``'#slideshow-reel'``),`

`44``    ``maxSlide = $slideReel.children().length - 1,`

`45``    ``$slidePrevNav = $slideshow.find(``'#slideshow-prev'``),`

`46``    ``$slideNextNav = $slideshow.find(``'#slideshow-next'``);`

`47` 

`48``    ``// set navigation click events`

`49` 

`50``    ``// left arrow`

`51``    ``$slidePrevNav.click(``function``(ev) {`

`52``        ``ev.preventDefault();`

`53` 

`54``        ``activeSlideshow = ``false``;`

`55` 

`56``        ``changeSlide( currSlide - 1 );`

`57``    ``});`

`58` 

`59``    ``// right arrow`

`60``    ``$slideNextNav.click(``function``(ev) {`

`61``        ``ev.preventDefault();`

`62` 

`63``        ``activeSlideshow = ``false``;`

`64` 

`65``        ``changeSlide( currSlide + 1 );`

`66``    ``});`

`67` 

`68``    ``// start the animation`

`69``    ``slideTimeout = setTimeout(nextSlide, 1200);`

`70``});`

Here, we've added quite a bit of new interaction. First, look at the  bottom of this script, where we've added click event listeners to both  of our navigational items.

In these functions, we have first set `activeSlideshow` to `false`,  which disables the automatic animation of the reel. This provides a  better user experience by allowing the user to control the reel  manually. Then, we trigger either the previous or next slide using `changeSlide()`. Next, in the `changeSlide()` function, we've added a [clearTimeout()](http://programming.top54u.com/post/JavaScript-clearTimeout.aspx). This works in conjunction with the `activeSlideshow` value, cancelling any hanging iteration from a `setTimeout`.

Finally, in the callback of the `animate()` function,  we've added some code to hide and show the arrow navigation. This hides  the left arrow when the slideshow is showing the left-most slide, and  vice versa.

#### Animating the Bottom Navigation

The basic slideshow works with the previous and next arrows. Let's  take it to the next level by adding the animated navigation. Please note  that I am using a more complex markup because it avoids the use of  images and is ultimately simpler. It would have to use three background  images otherwise — one for the center sections and one for each cap to  allow the clickable areas to be larger). However, you could clean up the  bottom navigation with a background-image.

Here is the jQuery code for animation:

`01``$(``function``() {`

`02``    ``function` `changeSlide( newSlide ) {`

`03``        ``// cancel any timeout`

`04``        ``clearTimeout( slideTimeout );`

`05` 

`06``        ``// change the currSlide value`

`07``        ``currSlide = newSlide;`

`08` 

`09``        ``// make sure the currSlide value is not too low or high`

`10``        ``if` `( currSlide > maxSlide ) currSlide = 0;`

`11``        ``else` `if` `( currSlide < 0 ) currSlide = maxSlide;`

`12` 

`13``        ``// animate the slide reel`

`14``        ``$slideReel.animate({`

`15``            ``left : currSlide * -900`

`16``        ``}, 400, ``'swing'``, ``function``() {`

`17``            ``// hide / show the arrows depending on which frame it's on`

`18``            ``if` `( currSlide == 0 ) $slidePrevNav.hide();`

`19``            ``else` `$slidePrevNav.show();`

`20` 

`21``            ``if` `( currSlide == maxSlide ) $slideNextNav.hide();`

`22``            ``else` `$slideNextNav.show();`

`23` 

`24``            ``// set new timeout if active`

`25``            ``if` `( activeSlideshow ) slideTimeout = setTimeout(nextSlide, 1200);`

`26``        ``});`

`27` 

`28``        ``// animate the navigation indicator`

`29``        ``$activeNavItem.animate({`

`30``            ``left : currSlide * 150`

`31``        ``}, 400, ``'swing'``);`

`32``    ``}`

`33` 

`34``    ``function` `nextSlide() {`

`35``        ``changeSlide( currSlide + 1 );`

`36``    ``}`

`37` 

`38``    ``// define some variables / DOM references`

`39``    ``var` `activeSlideshow = ``true``,`

`40``    ``currSlide = 0,`

`41``    ``slideTimeout,`

`42``    ``$slideshow = $(``'#slideshow'``),`

`43``    ``$slideReel = $slideshow.find(``'#slideshow-reel'``),`

`44``    ``maxSlide = $slideReel.children().length - 1,`

`45``    ``$slidePrevNav = $slideshow.find(``'#slideshow-prev'``),`

`46``    ``$slideNextNav = $slideshow.find(``'#slideshow-next'``),`

`47``    ``$activeNavItem = $slideshow.find(``'#active-nav-item'``);`

`48` 

`49``    ``// set navigation click events`

`50` 

`51``    ``// left arrow`

`52``    ``$slidePrevNav.click(``function``(ev) {`

`53``        ``ev.preventDefault();`

`54` 

`55``        ``activeSlideshow = ``false``;`

`56` 

`57``        ``changeSlide( currSlide - 1 );`

`58``    ``});`

`59` 

`60``    ``// right arrow`

`61``    ``$slideNextNav.click(``function``(ev) {`

`62``        ``ev.preventDefault();`

`63` 

`64``        ``activeSlideshow = ``false``;`

`65` 

`66``        ``changeSlide( currSlide + 1 );`

`67``    ``});`

`68` 

`69``    ``// main navigation`

`70``    ``$slideshow.find(``'#slideshow-nav a.nav-item'``).click(``function``(ev) {`

`71``        ``ev.preventDefault();`

`72` 

`73``        ``activeSlideshow = ``false``;`

`74` 

`75``        ``changeSlide( $(``this``).index() );`

`76``    ``});`

`77` 

`78``    ``// start the animation`

`79``    ``slideTimeout = setTimeout(nextSlide, 1200);`

`80``});`

We've added a couple of things to our script.

First, we've included a second animation in `changeSlide()`, this time to animate the active indicator in the navigation. This `animate()` is basically the same as the one we built for the reel, the main difference being that we want to move it only `150px` per slide.

Finally, we added a click event listener to the items in the bottom  navigation. Similar to the arrow navigation, we start by disabling the  automatic animation, setting `activeSlideshow` to `false`. Next, we trigger `changeSlide()`, passing in the index of whichever slide was clicked, which is easy to determine using jQuery's [`index()`](http://api.jquery.com/index/) method.

Now the slideshow navigation animation is complete and ready to impress your visitors.

- [Download the complete example](https://gist.github.com/957203)

- [View the demo](http://jonraasch.com/demo/fancy-slideshow-navigation)

### 5. Animated Icons

[![Animated icons on CSS Tricks](http://www.smashingmagazine.com/wp-content/uploads/2011/05/animated-icons-on-css-tricks.png)](http://css-tricks.com/)

[CSS-Tricks](http://css-tricks.com/) has a simple but  elegant effect in its footer when the user mouses over various buttons.  Besides the color changing and an icon being added, the effect is  animated in browsers that support transition, making the icon appear to **slide into place**.

- [View the demo](http://jonraasch.com/demo/animated-icons)

Let's create a similar effect, starting with some mark-up:

`1``<``a` `href``=``"#"` `class``=``"hover-panel"``>`

`2``    ``<``h3``>Panel Title`h3``>``

`3` 

`4``    ``<``p``>Additional information about the panel goes in a paragraph here`p``>``

`5```a``>``

One thing to note about this mark-up is that it has block elements nested in an ``element, which makes sense semantically, but it's valid only if you're using the HTML5 doc type.

#### Styling the Buttons

Let's set up some basic CSS to style the block in its natural (non-hovered) state:

`01``.hover-panel {`

`02``    ``background-color``: ``#E6E2DF``;`

`03``    ``color``: ``#B2AAA4``;`

`04``    ``float``: ``left``;`

`05``    ``height``: ``130px``;`

`06``    ``width``: ``262px``;`

`07``    ``margin``: ``0` `10px` `10px` `0``;`

`08``    ``padding``: ``15px``;`

`09``}`

`10` 

`11``.hover-panel h``3` `{`

`12``    ``font-family``: tandelle``-1``, tandelle``-2``, Impact, ``Sans-serif``, ``sans``;`

`13``    ``font-size``: ``38px``;`

`14``    ``line-height``: ``1``;`

`15``    ``margin``: ``0` `0` `10px``;`

`16``    ``text-transform``: ``uppercase``;`

`17``}`

`18` 

`19``.hover-panel p {`

`20``    ``font-size``: ``12px``;`

`21``    ``width``: ``65%``;`

`22``}`

Now let's add a static hover effect to change some of the colors and add a drop shadow:

`01``.hover-panel:hover {`

`02``    ``background-color``: ``#237ABE``;`

`03``}`

`04` 

`05``.hover-panel:hover h``3` `{`

`06``    ``color``: ``#FFF``;`

`07``    ``text-shadow``: rgba(``0``, ``0``, ``0``, ``0.398438``) ``0px` `0px` `4px``;`

`08``}`

`09` 

`10``.hover-panel:hover p {`

`11``    ``color``: ``#FFF``:`

`12``}`

Finally, let's add a background image that pops into place on hover:

`1``.hover-panel {`

`2``    ``background-image``: ``url``(hover-panel-``icon``.png);`

`3``    ``background-position``: ``292px` `10px``;`

`4``    ``background-repeat``: ``no-repeat``;`

`5``}`

`6` 

`7``.hover-panel:hover {`

`8``    ``background-position``: ``180px` `10px``;`

`9``}`

Here, we've added a few important styles to accomplish the hover effect. First, we've attached the background image to our `.hover-panel`.  This is normally positioned outside of the button, but on mouseover, it  is placed correctly. Also, note that we've placed it off to the right  side of the panel, so that when we apply the transition animation, the  icon will slide in from the right.

#### Animating the Transition

Finally, let's add the transition:

`1``.hover-panel {`

`2``     ``-moz-transition: ``all` `0.2``s ease; ``/* FF3.7+ */`

`3``       ``-o-transition: ``all` `0.2``s ease; ``/* Opera 10.5 */`

`4``  ``-webkit-transition: ``all` `0.2``s ease; ``/* Saf3.2+, Chrome */`

`5``          ``transition: ``all` `0.2``s ease;`

`6``}`

The transition effect triggers the animation of the background image. Because we've flagged it to apply to `all` attributes, the transition will also be applied to the `background-color` change that we applied above.

Although this works in most modern browsers, it will not work in IE9.  But even in unsupported browsers, the user will see the color change  and icon; they just won't see the animation effect.On most websites, this enhancement wouldn't be necessary for all users. But if support is a priority, look into this[jQuery back-up](http://jonraasch.com/blog/graceful-degradation-with-css3#transitions).

Finally, let's bring all of the styles together:

`01``.hover-panel {`

`02``    ``background-color``: ``#E6E2DF``;`

`03``    ``background-image``: ``url``(hover-panel-``icon``.png);`

`04``    ``background-position``: ``292px` `10px``;`

`05``    ``background-repeat``: ``no-repeat``;`

`06``    ``color``: ``#B2AAA4``;`

`07``    ``display``: ``block``;`

`08``    ``float``: ``left``;`

`09``    ``height``: ``130px``;`

`10``    ``width``: ``262px``;`

`11``    ``margin``: ``0` `10px` `10px` `0``;`

`12``    ``padding``: ``15px``;`

`13``     ``-moz-transition: ``all` `0.2``s ease; ``/* FF3.7+ */`

`14``       ``-o-transition: ``all` `0.2``s ease; ``/* Opera 10.5 */`

`15``  ``-webkit-transition: ``all` `0.2``s ease; ``/* Saf3.2+, Chrome */`

`16``          ``transition: ``all` `0.2``s ease;`

`17``}`

`18` 

`19``.hover-panel h``3` `{`

`20``    ``font-family``: tandelle``-1``, tandelle``-2``, Impact, ``Sans-serif``, ``sans``;`

`21``    ``font-size``: ``38px``;`

`22``    ``line-height``: ``1``;`

`23``    ``margin``: ``0` `0` `10px``;`

`24``    ``text-transform``: ``uppercase``;`

`25``}`

`26` 

`27``.hover-panel p {`

`28``    ``font-size``: ``12px``;`

`29``    ``width``: ``65%``;`

`30``}`

`31` 

`32``.hover-panel:hover {`

`33``    ``background-color``: ``#237ABE``;`

`34``    ``background-position``: ``180px` `10px``;`

`35``}`

`36` 

`37``.hover-panel:hover h``3` `{`

`38``    ``color``: ``#FFF``;`

`39``    ``text-shadow``: rgba(``0``, ``0``, ``0``, ``0.398438``) ``0px` `0px` `4px``;`

`40``}`

`41` 

`42``.hover-panel:hover p {`

`43``    ``color``: ``#FFF``:`

`44``}`

- [Download the complete example](https://gist.github.com/957236)

- [View the demo](http://jonraasch.com/demo/animated-icons)

### Final Thoughts

In this article, we've walked through a variety of interactive  techniques that can add a bit of style and creativity to your website.  Used correctly, techniques like these enhance websites, creating a more  engaging and memorable user experience. But be subtle with the  interactivity, ensuring that the bells and whistles do not get in the  way of the website's primary function, which is to **providing meaningful content**.

What do you think of the techniques presented here?  Do you know of  any ways to improve these scripts?  What are some other interactive  techniques that you've seen around the Web?

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
