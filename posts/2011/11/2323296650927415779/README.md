# Using CSS3: Older Browsers And Common Considerations

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-09T03:11:00.000-08:00
- **Last updated:** 2014-10-13T05:28:13.072-07:00
- **Labels:** Browsers, CSS3
- **Original article:** [https://honeyvig.blogspot.com/2011/11/using-css3-older-browsers-and-common.html](https://honeyvig.blogspot.com/2011/11/using-css3-older-browsers-and-common.html)
- **Blogger post ID:** `2323296650927415779`

---

With the arrival of IE9, Microsoft has signalled its intent to work  more with standards-based technologies. With IE still the single most  popular browser and in many ways the browser for the uninitiated, this  is hopefully the long awaited start of us Web craftsmen embracing the  idea of using CSS3 as freely as we do CSS 2.1. However, with IE9 not  being supported on versions of Windows before Vista and a lot of  businesses still running XP and reluctant (or unable) to upgrade, it  might take a while until a vast majority of our users will see the new  technologies put to practice.

While plenty of people out there are using CSS3, many aren’t so keen  or don’t know where to start. This article will first look at the ideas  behind CSS3, and then consider some **good working practices for older browsers** and some new common issues.

[**Editor's note**: Have you already got your copy of the *Smashing Book #2*? The book shares valuable practical insight into design, usability and coding. [Have a look at the contents](http://auslieferung.commindo-media-ressourcen.de/www/delivery/ck.php?oaparams=2__bannerid=2862__zoneid=68__OXLCA=1__cb=bb5e6085f2__oadest=https%3A%2F%2Fshop.smashingmagazine.com%2Fsmashing-book-2.html%3Fpk_campaign%3Dsmashing-book-2%26pk_kwd%3Dsm-ta-01).]

![Article image](http://auslieferung.commindo-media-ressourcen.de/www/delivery/lg.php?bannerid=2862&campaignid=1018&zoneid=68&loc=1&referer=http%3A%2F%2Fcoding.smashingmagazine.com%2F2011%2F05%2F03%2Fusing-css3-older-browsers-and-common-considerations%2F&cb=bb5e6085f2)

### A Helpful Analogy

The best analogy to explain CSS3 that I’ve heard relates to the world  of film. Filmmakers can’t guarantee what platform their viewers will  see their films on. Some will watch them at the cinema, some will watch  them at home, and some will watch them on portable devices. Even among  these few viewing options, there is still a massive potential for  differences: IMAX, DVD, Blu-ray, surround sound — somebody may even opt  for VHS!

So, does that mean you shouldn’t take advantage of all the great  stuff that Blu-ray allows with sound and video just because someone  somewhere will not watch the film on a Blu-ray player? Of course not.  You **make the experience as good as you can make it**, and then people will get an experience that is suitable to what they’re viewing the movie on.

A lot about CSS3 can be compared to 3-D technology. They are both  leading-edge technologies that add a lot to the experience. But making a  film without using 3-D technology is still perfectly acceptable, and  sometimes even necessary. Likewise, you don’t need to splash CSS3  gradients everywhere and use every font face you can find. But if some  really do improve the website, then why not?

However, simply equating CSS3 to 3-D misses the point. In many cases,  CSS3 simply allows us to do the things that we’ve been doing for years,  but without all the hassle.

### To Gracefully Degrade or Progressively Enhance?

In film, you create the best film you can make and then tailor the  product to the viewing platform. Sound familiar? If you have dabbled in  or even taken a peek at CSS3, it should.

There are two schools of thought with CSS3 usage, and it would be  safe to say that the fundamental principle of both is to maintain a  website’s usability for those whose browsers do not support CSS3  capabilities, while providing CSS3 enhancements for those whose browsers  do. In other words, make sure the film still looks good even without  the 3-D specs. In many ways, the schools of thought are similar, and  regardless of which you adopt, you will face many of the same concerns  and issues, only from different angles.

#### Graceful Degradation

With **graceful degradation**, you **code for the best browsers**  and ensure that as the various layers of CSS3 are peeled away on older  browsers, those users still get a usable (even if not necessarily as  pleasing an) experience.

The approach is similar (although not identical) to using an IE6-only  style sheet, whereby you serve a certain set of styles to most users,  while serving alternate styles to users of IE6 and lower. Normally, the  IE6 version of a website removes or replaces styling properties that  don’t work in IE6, along with fixes for any layout quirks. Graceful  degradation differs in that it makes use of the natural fallbacks in the  browser itself, and fixes are determined by browser capabilities rather  than specific browser versions. Also, graceful degradation does not  normally require an entirely different set of styles. The result,  though, is that the majority of users get the normal view, and then  tweaks are applied for people who have yet to discover a better browser.

Aggressive graceful degradation is at the heart of Andy Clarke’s recent book, *Hardboiled Web Design*, and the [accompanying website](http://hardboiledwebdesign.com/) makes great use of graceful degradation. There are plenty of other examples, including [Do Websites Need to Look Exactly the Same in Every Browser.com](http://dowebsitesneedtolookexactlythesameineverybrowser.com/), which was built to showcase the technique, and Virgin Atlantic’s [vtravelled blog](http://blog.vtravelled.com/),  designed by John O’Nolan, which shows some great subtle fallbacks that  most users wouldn’t even notice. And if you’re a WordPress user, why not  compare your admin dashboard in IE to it in another browser?

#### Progressive Enhancement

Progressive enhancement follows the process in reverse: that is,  building for lower-support browsers and then using CSS3 to enhance the  experience of those with more capable browsers. This used to be done,  and still is by some, with separate enhancement style sheets.

As a starting point, most people will code for a sensible  standards-based browser, then add some code to support browsers such as  IE7 and 8, and then possibly thrown in some fixes for IE6 for good  measure, and then step back and think, “How can I improve this with  CSS3?” From there, they would add properties such as rounded corners,  gradients, `@font-face` text replacement and so on.

As browser makers add support, progressive enhancement appears to be  taking a back seat to graceful degradation. But progressive enhancement  is a very good approach for getting started with CSS3 properties and  learning how they work.

Examples of the technique include the personal websites of  [Sam Brown](http://sam.brown.tc/) and [Elliot Jay Stocks](http://elliotjaystocks.com/),  which both feature enrichment-type style sheets, Elliot has spoken on  the matter, and the slides from his 2009 Web Directions South talk, “[Stop Worrying and Get on With It (Progressive Enhancement and Intentional Degradation)](http://www.webdirections.org/resources/elliot-jay-stocks-progressive-enhancement/),” make for good reading.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2011/05/css3-102.jpg)](http://www.webdirections.org/resources/elliot-jay-stocks-progressive-enhancement/)

*Elliot Jay Stock’s presentation [‘Stop Worrying and Get on With It (Progressive Enhancement and Intentional Degradation)’](http://www.webdirections.org/resources/elliot-jay-stocks-progressive-enhancement/)*

Comparing the two, graceful degradation can be considered a top-down  approach, starting with browsers most capable of utilizing CSS3 and  working down to older browsers that lack support.

Progressive enhancement works the other way, bottom-up, using a  standards-based browser of choice as the baseline, along maybe with IE7,  and then adding CSS3 for browsers that support it. Its benefit is that  it is easy to work with when you’re just getting used to CSS3, and it’s  also a sensible approach when adding CSS3 to older websites.

Whichever approach you choose, there are a number of things to consider,  what with all the CSS3 properties that are coming out. Later on, we  will look at considerations for certain key properties.

### How To Do It?

Whatever your approach, you will no doubt find yourself thinking  through the common fallback process at some point: what would this  element look like with a certain property, and what would it look like  without it? Would it look fine or broken? If it would look broken,  there’s a good chance you will need to do something about it.

As a typical path, you would first implement a feature with CSS3,  then with CSS 2.1, then (maybe) with JavaScript, and then with whatever  hack you used to use for legacy browsers. You could argue that  progressive enhancement would slightly modify this path, using CSS 2.1  first, then CSS3.

At each stage, you should determine whether degrading or enhancing a  feature would become unnecessarily complex and whether simply providing  an alternative would be more sensible.

#### Ordering Properties

Let’s take a quick look at ordering properties and how browsers  interpret them. Browser makers initially offer CSS3 functionality via  browser prefixes: `-moz` for Mozilla, `-webkit` for Chrome and Safari, `-o`  for Opera, etc. Each browser then ignores any prefixes not meant for  it. The convention is to list the browser-specific prefixes first and  then the default property, as follows:

`1``.somediv {`

`2``    ``-moz-border-radius: ``5px``;`

`3``    ``-webkit-border-radius: ``5px``;`

`4``    ``border-radius: ``5px``; }`

Yes, this creates a little overhead, but when you consider how such effects were achieved before CSS3, it’s really not much.

Browsers that don’t support the property will ignore it. Any browser  that does support it will implement its browser-specific version; and  when it eventually supports the generic property, it will implement  that.

Why order it in this way? Once all of the browsers implement a  property the same way, then they will adopt the default version of the  property; until then, they will use the prefixed version. By listing the  properties in the order shown above, we ensure that the standard  version is implemented as the fallback once it is supported, hopefully  leading to more consistent rendering across browsers.

### JavaScript

JavaScript is the most common method of enabling cross-browser CSS3  features support, and it can either be used as a substitute for or to  enable CSS3 properties in older browsers or be used as an alternative.

#### Modernizr

A useful JavaScript tool for implementing CSS3 fallbacks is [Modernizr](http://www.modernizr.com/).  For anyone working with CSS3 in a production environment (as opposed to  merely as a proof of concept), it is essential. Modernizr enables you  to use CSS3 for properties where it is supported, and to provide  sensible alternatives where it isn’t.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2011/05/css3-103.jpg)](http://www.modernizr.com/)

Modernizr works by adding classes to the `html` element of the page, which you would then call in the style sheet.

For example, to display a different background when CSS3 gradients are not supported, your code would look something like this:

`1``.somediv {`

`2``    ``background``: -webkit-gradient(linear, ``0%` `0%``, ``0%` `100%``,`

`3``      ``from(``#660C0C``), to(``#616665``), color-stop(.``6``,``#0D0933``)); }`

`4` 

`5``.no-cssgradients .somediv {`

`6``    ``background``: ``url``(``'/images/gradient.jpg'``); }`

Conversely, to display a different background only where the CSS3 property is supported, you would do this:

`1``.cssgradients .somediv {`

`2``    ``background``: -webkit-gradient(linear, ``0%` `0%``, ``0%` `100%``,`

`3``      ``from(``#660C0C``), to(``#616665``), color-stop(.``6``,``#0D0933``));}`

`4` 

`5``.somediv {`

`6``    ``background``: ``url``(``'/images/gradient.jpg'``); }`

In this way, you control what is shown in the absence of a property,  and you tailor the output to what is sensible. In this case, you could  serve a gradient image in the absence of support for CSS3 gradients.

With this additional control, you can tailor the output quite  accurately and avoid any clashes that might arise from a missing  property.

#### CSS3 PIE

Sadly, this has nothing to do with the tasty dessert. [CSS3 PIE](http://css3pie.com/) stands for *progressive Internet Explorer*. As the official description says:

PIE makes Internet Explorer 6 to 8 capable of rendering several of the most useful CSS3 decoration features.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2011/05/css3-104.jpg)](http://css3pie.com/)

While it doesn’t support a myriad of features, it does allow you to use `box-shadow`, `border-radius`  and linear gradients in IE without doing much extra to the code. First,  upload the CSS PIE JavaScript file, and then when you want to apply the  functionality, you would include it in the CSS, like so:

`1``.somediv {`

`2``    ``-webkit-border-radius: ``5px``;`

`3``    ``-moz-border-radius: ``5px``;`

`4``    ``border-radius: ``5px``;`

`5``    ``behavior: ``url``(path/to/PIE.htc); }`

Fairly straightforward, and it can save you the hassle of having to use JavaScript hacks to achieve certain effects in IE.

#### Selectivzr

CSS3 has expanded its repertoire beyond advanced selectors such as `[rel="selector"]` and pseudo-selectors such as `:focus`, to include selectors such as `:nth-of-type`,  which give you much more control and focus and allow you to dispense  with a lot of presentational classes and IDs. Support for selectors  varies greatly, especially with the wide variety of additional selectors  being introduced.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2011/05/css3-105.jpg)](http://selectivizr.com/)

Therefore, the third weapon in your CSS3 arsenal will most likely be [Selectivzr](http://selectivizr.com/), which enables advanced CSS3 selectors to be used in older browsers and is aimed squarely at old IE versions.

Head over to the Selectivizr website and download and add the script.  You will have to pair it with a JavaScript framework such as jQuery or  MooTools, but chances are you’re working with one already. The home page  is worth a quick look because not all selectors are supported by all  JavaScript libraries, so make sure what you need is supported by your  library of choice.

#### Problems?

The main issue with all of the solutions above is that they’re based  on JavaScript, and some website owners will be concerned about users who  have neither CSS3 support nor JavaScript enabled. The best solution is  to code sensibly and make use of natural CSS fallbacks and allow the  browser to ignore CSS properties that it doesn’t recognize.

This may well make your website look a bit less like the all-singing,  all-dancing CSS3-based design that you had in mind, but remember that  the number of people without CSS3 support *and* without  JavaScript enabled will be low, and the best you can do is make sure  they get a usable, functional and practical experience of your website,  thus allowing you to continue tailoring the output to the user’s  platform.

### Some CSS3 Properties: Considerations And Fallbacks

Many CSS3 properties are being used, and by now we have gotten used  to the quirks and pitfalls of each iteration of the CSS protocol. To  give you a quick start on some of the more popular CSS3 properties,  we’ll look at some of the issues you may run into and some sensible ways  to fall back in older browsers.

All of the information in this article about browser support is  correct as of May 2011. You can keep up to date and check out further  information about support by visiting [findmebyIP](http://findmebyip.com/dotnet).  Support has not been checked in browser versions older than Chrome 7.0,  Firefox 2.0, Opera 9, Safari 2 and Internet Explorer 6.

#### Border Radius

**Support:** Google Chrome 7.0+, Firefox (2.0+ for standard corners, 3.5+ for elliptical corners), Opera 10.5+, Safari 3.0+, IE 9

**Property:** `border-radius`

**Vendor prefixes**: `-webkit-border-radius`, `-moz-border-radius`

**Example usage** (even corners with a radius of 5 pixels):

`1``.somediv {`

`2``    ``-moz-border-radius: ``5px``;`

`3``    ``-webkit-border-radius: ``5px``;`

`4``    ``border-radius: ``5px``; }`

**Fallback behavior:** rounded corners will display square.

[![Wordpress login button](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/borderradius.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/borderradius.jpg)

*WordPress log-in button in IE (left) and Google Chrome (right).*

Without the hassle of extra divs or JavaScript or a lot of  well-placed, well-sliced images, we can give elements rounded corners  with the use of the straightforward `border-radius` property.

What about browsers that don’t support `border-radius`?  The easiest answer is, don’t bother. Is having rounded corners in  unsupported browsers really worth the hassle? If it is, then you need  only do what you’ve been doing for years: JavaScript hacks and images.

Could this property trip you up? Actually, `border-radius`  is pretty straightforward. Be careful using it on background images,  because there are certainly some bugs in some browser versions that keep  the corners of images from appearing rounded. But aside from that, this  is one of the best-supported CSS3 properties so far.

#### Border Image

**Support:** Google Chrome 7.0+, Firefox 3.6+, Opera 11, Safari 3.0+, no support in IE

**Property:** `border-image`, `border-corner-image`

**Vendor prefixes:** `-webkit-border-image`, `-moz-border-image`

**Example usage** (a repeating image with a slice height and width of 10 pixels):

`1``.somediv {`

`2``    ``-webkit-border-image: ``url``(images/border-image.png) ``10` `10` `repeat``;`

`3``    ``-moz-border-image: ``url``(images/border-image.png) ``10` `10` `repeat``;`

`4``    ``border-image: ``url``(images/border-image.png) ``10` `10` `repeat``; }`

**Fallback behavior:** shows standard CSS border if property is set, or no border if not specified.

[![CSS3.info border image](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/borderimagefb.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/borderimagefb.jpg)

*A `border-image` demo on [CSS3.info](http://www.css3.info/preview/border-image/). The bottom paragraph shows a standard property of `border: double orange 1em`.*

The `border-image` property is less heralded among the new  properties, partly because it can be a bit hard to wrap your head  around. While we won’t go into detail here, consider the image you are  working with, and test a few variations before implementing the  property. What will the border look like if the content overflows? How  will it adjust to the content? Put some thought into your choice between  `stretch` and `repeat`.

Experiment with an image before applying a border to make sure that  everything is correct, and test different sizes and orientations to see  how a repeating border looks.

[![Border image example](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/borderimage.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/borderimage.jpg)

*A border image in use on [Blog.SpoonGraphics](http://blog.spoongraphics.co.uk/). The image on the left is the base image for the border.*

There isn’t much in the way of fallbacks, aside from the traditional  method of coding for eight slice-image borders, mapped out with extra  containing divs. This is a lot of work and is really unnecessary.  Selecting an appropriate border color and width should be a sensible  fallback for browsers without `border-image` support.

#### Box Shadow

**Support:** Google Chrome 7.0+, Firefox 3.6+, Safari 3.0+, IE 9

**Property:** `box-shadow`

**Vendor prefixes:** `-webkit-box-shadow`, `-moz-box-shadow` (`-moz` no longer needed as of Firefox 4)

**Example usage** (showing a black shadow, offset down by 10 pixels and right by 10 pixels, and with a blur radius of 5 pixels):

`1``.somediv {`

`2``    ``-moz-box-shadow: ``10px` `10px` `5px` `#000``;`

`3``    ``-webkit-box-shadow: ``10px` `10px` `5px` `#000``;`

`4``    ``box-shadow: ``10px` `10px` `5px` `#000``; }`

**Fallback behavior:** shadow is not displayed.

Box shadow allows you to quickly and easily add a little shadow to  your elements. For anyone who has used shadows in Photoshop, Fireworks  or the like, the principles of box shadow should be more than familiar.

[![CSS3 box shadow](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/boxshadow.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/boxshadow.jpg)

*A subtle box shadow on the left, and a selective borders fallback on the right.*

In its absence? You could use selective borders (i.e. a left and bottom border to imitate a thin box shadow).

`1``.somediv {`

`2``    ``-moz-box-shadow: ``1px` `1px` `5px` `#888``;`

`3``    ``-webkit-box-shadow: ``1px` `1px` `5px` `#888``;`

`4``    ``box-shadow: ``1px` `1px` `5px` `#888``; }`

`5` 

`6``.no-boxshadow .somediv {`

`7``    ``border-right``: ``1px` `solid` `#525252``;`

`8``    ``border-bottom``: ``1px` `solid` `#525252``; }`

#### RGBa and HSLa

**RGBa support:** Google Chrome 7.0+, Firefox 3.0+, Opera 10+, Safari 3.0+, IE 9

**HSLA support:** Google Chrome 7.0+, Firefox 3.0+, Opera 10+, Safari 3.0+

**Property:** `rgba`, `hsla`

**Fallback behavior:** the color declaration is ignored, and the browser falls back to the previously specified color, the default color or no color.

`1``.somediv {`

`2``    ``background``: ``#f00``;`

`3``    ``background``: rgba(``255``,``0``,``0``,``0.5``); }`

In the example above, both background declarations specify the color red. Where RGBa is supported, it will be shown at 50% (`0.5`), and in other cases the fallback will be to the solid red (`#f00`).

[![24ways.org](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/rgba.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/rgba.jpg)

*[24 Ways](http://24ways.org/) makes great creative use of RGBa.*

While there is broad support for opacity, its downside is that  everything associated with an element becomes transparent. But now we  have two new ways to define color: RGBa (red, green, blue, alpha) and  HSLa (hue, saturation, light, alpha).

Both offer new ways to define colors, with the added benefit of allowing you to specify the alpha channel value.

The obvious fallback for RGBa and HSLa is a solid color; not a  problem, but the main thing to watch out for is legibility. A  semi-transparent color can have quite a different tone to the original.  An RGB value shown as a solid color and the same value at .75 opacity  can vary massively depending on the background shade, so be sure to  check how your text looks against the background.

[![Text legibility with opacity](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/opacity.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/opacity.jpg)

*Changing transparency can affect the legibility of overlaid text.*

If transparency is essential, you could also use a background PNG  image. Of course, this brings with it the old IE6 problem, but that can  be solved with JavaScript.

#### Transform

**Support:** Google Chrome 7.0+, Firefox 3.6+, Opera 10.5+, Safari 3.0+

**3-D transforms support:** Safari

**Property:** `transform`

**Vendor prefixes:** `-o-transform`

**Example usage** (rotating a div 45° around the center, and scaling it to half the original size — for illustration only, so the `translate` and `skew` values are not needed):

`01``.somediv {`

`02``    ``-webkit-transform: scale(``0.50``) rotate(``45``deg)`

`03``       ``translate(``0px``, ``0px``) skew(``0``deg, ``0``deg);`

`04``    ``-webkit-transform-origin: ``50%` `50%``;`

`05``    ``-moz-transform: scale(``0.50``) rotate(``45``deg)`

`06``       ``translate(``0px``, ``0px``) skew(``0``deg, ``0``deg);`

`07``    ``-moz-transform-origin: ``50%` `50%``;`

`08``    ``-o-transform: scale(``0.50``) rotate(``45``deg)`

`09``       ``translate(``0px``, ``0px``) skew(``0``deg, ``0``deg);`

`10``    ``-o-transform-origin: ``50%` `50%``;`

`11``    ``transform: scale(``0.50``) rotate(``45``deg)`

`12``       ``translate(``0px``, ``0px``) skew(``0``deg, ``0``deg);`

`13``    ``transform-origin: ``50%` `50%``; }`

**Fallback behavior:** the transform is ignored, and the element displays in its original form.

[![Transforms on WestCiv](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/transform.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/transform.jpg)

*[Westciv](http://www.westciv.com/tools/transforms/index.html) offers a useful tool for playing around with transforms.*

The `transform` property gives you a way to rotate, scale  and skew an element and its contents. It’s a great way to adjust  elements on the page and give them a slightly different look and feel.

A simple fallback in the absence of an image-based transform is to  use an alternative image that is already rotated. And if you want to  rotate content? Well, you can always use JavaScript to rotate the  element. Another simple alternative is to rotate the background element  in an image editor beforehand and keep the content level.

We’ve gotten by with level elements for so many years, there’s no  reason why people on old browsers can’t continue to put up with them.

#### Animations and Transitions

**Transitions support:** Google Chrome 7.0+, Firefox 4.02, Opera 10.5+, Safari 3.0+

**Animations support:** Google Chrome 7.0+, Safari 3.0+

**Property:** `transition`

**Vendor prefixes:** `-webkit-transition`, `-moz-transition`, `-o-transition`

**Example usage** (a basic linear transition of text color, triggered on hover):

`1``.somediv:hover {`

`2``    ``color``: ``#000``;`

`3``    ``-webkit-transition: color ``1``s linear;`

`4``    ``-moz-transition: color ``1``s linear;`

`5``    ``-o-transition: color ``1``s linear;`

`6``    ``transition: color ``1``s linear; }`

A basic animation that rotates an element on hover:

`01``@-webkit-keyframes spin {`

`02``    ``from { -webkit-transform: rotate(``0``deg); }`

`03``    ``to { -webkit-transform: rotate(``360``deg); }`

`04``    ``}`

`05` 

`06``.somediv:hover {`

`07``    ``-webkit-animation-name: spin;`

`08``    ``-webkit-animation-iteration-count: infinite;`

`09``    ``-webkit-animation-timing-function: linear;`

`10``    ``-webkit-animation-duration: ``10``s; }`

**Fallback behavior:** both animations and transitions  are simply ignored by unsupported browsers. With animations, this means  that nothing happens, and no content is animated. With transitions, it  depends on how the transition is written; in the case of a hover, such  as the one above, the browser simply displays the transitioned state by  default.

[![Future of Web Design 404 page](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/animation.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/animation.jpg)

*[The 404 page](http://futureofwebdesign.com/london-2010/404)  for the 2010 Future of Web Design conference attracted attention for  its spinning background. Visit the website in IE and you’ll see a static  background image.*

Animations and transitions in CSS3 are slowly seeing more use, from  subtle hover effects to more elaborate shifting and rotating of elements  across the page. Most effects either start right at page load or (more  frequently) are used to enhance a hover effect. Once you get down and  dirty with animations, there’s great fun to be had, and they’re much  more accessible to designers now than before.

Starting off small with the CSS3 `transition` property is best, **subtly transitioning things such as link hovers before moving on to bigger things**.

Once you’re comfortable with basic transitions and transforms, you can get into the more involved `animation` property. To use it, you declare keyframes of an animation with `@-webkit-keyframes`  and then call this keyframe animation in other elements, declaring its  timing, iterations, etc. Note that animations work better with CSS3  transforms than with other properties, so stick to `transform` and `translate` rather than shifting margins or absolute positioning.

Of course, people have been animating with JavaScript for years. But  if you want to do something as simple as animating a hover state, then  it hardly seems worth the extra coding. The simplest thing to do for  unsupported browsers is to specify a state for hover, without any  transition to it.

#### Font Face (not new in CSS3)

**Support for different font formats:** Google Chrome 7.0+, Firefox 3.1+, Opera 10+, Safari 3.1+, IE 6+

**Property:** `@font-face`

**Example usage** (a `@font-face` declaration for Chunk Five, an OTF font, and calling it for `h1` headings):

`1``@font-face {`

`2``    ``font-family``: ChunkF; ``src``: ``url``(``'ChunkFive.otf'``); }`

`3` 

`4``h``1` `{`

`5``    ``font-family``: ChunkF, ``serif``; }`

**Fallback behavior:** just as when any declared font isn’t available, the browser continues down the font stack until it finds an available font.

[![New Adventures in Web Design](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/fontface.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/fontface.jpg)

*The [New Adventures in Web Design](http://newadventuresconf.com/) conference serves fonts from [Typekit](http://www.typekit.com/).*

Okay, this isn’t strictly new to CSS3. Many of you will point out  that this has been around as long as IE5. However, text replacement is  certainly starting to see increased usage as browser makers roll out  increased support for `@font-face`.

One issue that `@font-face` suffers from is that a font  isn’t displayed on the screen until the browser has downloaded it to the  user’s machine, which sometimes means that the user sees a “flash of  unstyled text” (FOUT). That is, the browser displays a font from further  down the stack or a default font until it has finished downloading the `@font-face` file; once the file has downloaded, the text flashes as it switches to the `@font-face`  version. So, minimizing the flash by stacking fonts of a similar size  and weight is important. If the stack is poorly compiled, then not only  could the text be resized, but so could containing elements, which will  confuse users who have started reading the page before the proper font  has loaded.

The good news is that Firefox 4 doesn’t has a FOUT any longer, IE9, however, does have a FOUT but WebInk has written a script [FOUT-B-GONE](http://www.extensis.com/en/WebINK/fout-b-gone/) which takes these facts into account and helps you hide the FOUT from your users in FF3.5-3.6 and IE.

[![TypeKit example](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/fut.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/fut.jpg)

*On his blog, Web designer [Florian Schroiff](http://blog.florianschroiff.com/) uses `@font-face` to serve the Prater font (bottom), falling back to Constina, Georgia (top) and Times New Roman.*

Many font delivery services, including TypeKit and [Google Web Fonts](http://www.google.com/webfonts),  deliver their fonts via JavaScript, which gives you control over what  is displayed while the font is being downloaded as well as what happens  when the font actually loads.

Because browsers wait until the full file of a font kit has loaded  before displaying it, plenty of services allow you to strip out  unnecessary parts of the kit to cut down on size. For example, if you’re  not going to be using small caps, then you can strip it out of the file  so that the font renders more quickly.

#### Advanced Selectors

**Support** (varies depending on the selector used): Google Chrome 7.0+, Firefox 3.6+, Opera 9.0+, Safari 2.0+, IE 6+

**Property:** many, including `:nth-of-type`, `:first-child`, `:last-child`, `[attr="…"]`

**Example usage** (coloring only links that point to Smashing Magazine, and coloring odd-numbered rows in tables):

`1``a[href*=smashingmagazine.com] {`

`2``    ``color``:``#f00``; }`

`3` 

`4``tr:nth-of-type(odd) {`

`5``    ``background``: ``#ddd``; }`

**Fallback behavior:** In the absence of support for  advanced selectors, the browser does not apply the targeted style to the  element and simply treats it as any other element of its type. In the  two examples above, the link would take on the standard link properties  but not the specified color, and the odd-numbered table rows would be  colored the same as other table rows.

Advanced selectors are a great tool for reducing the code on a  website. You will be able to get rid of many presentational classes and  gain more control of the selections in your style sheet.

Using Selectivzr, you can get older browsers to support these  advanced selectors, which makes the selectors easier to use and more  robust.

[![Using nth type selectors](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/nth.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/nth.jpg)

*We can easily assign styles using `nth-type` selectors.  However, because the styles in this example are tied directly to the  content, sticking to class names would be better, unless you are 100%  certain that the order of words won’t change.*

Abandoning classes and IDs altogether in favor of `nth-type`  is tempting. But don’t throw them away just yet. Use advanced selectors  when an element’s style is based on its location in the document or a  series; for example, using `nth-type(odd)` for table rows or using `last-of-type` to remove some padding at the bottom of a list.

If an element’s style is based on its content, then stick with  classes and IDs. That is, if inserting a new element or changing the  order of items would break the style, then stick with the old method.

However, if an element is already sufficiently styled, then you  probably don’t need an additional class or ID at all (nor an advanced  selector, for that matter).

#### Columns

**Support:** Google Chrome 7.0+, Firefox 2.0+, Safari 3.0+, Opera 11.10+

**Property:** `column-count`

**Vendor prefixes:** `-webkit-column-count`, `-moz-column-count`

**Example usage** (splitting content into three columns):

`1``.somediv {`

`2``    ``-moz-column-count: ``3``;`

`3``    ``-webkit-column-count: ``3``;`

`4``    ``column-count: ``3``; }`

**Fallback behavior:** in the absence of support for  multiple columns, the browser spreads the content across the full width  that the columns would have taken up.

[![CSS columns on yaili.com](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/columns.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/columns.jpg)

*Multiple columns and their fallback on [Inayaili de León](http://yaili.com/)’s website.*

This property give you a nice easy way to spread content across  multiple columns. The technique is standard in print, and on the Web it  makes it easy to read content without needing to scroll. But you didn’t  need me to tell you that, did you?

Because the property’s main purpose is to allow users to read  horizontally without scrolling, first make sure that your columns aren’t  too tall. Having to scroll up and down to read columns not only defeats  their purpose but actually makes the content harder to read.

There are some JavaScript solutions for multiple columns. For older  browsers, though, there’s generally no need to stick with a multi-column  layout; rather, you could consider sensible alternatives for fallbacks.

[![CSS columns tweetcc.com](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/columns2.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/columns2.jpg)

*Without support for multiple columns, the block quotes on [tweetCC](http://tweetcc.com/) change in style.*

In the absence of CSS3 support, the browser will flow content across  the full width of the container. You’ll want to be careful about  legibility. It can be very heard to read content that spans the width of  an area that is intended to be broken into three columns. In this case,  you’ll want to set a suitable line length. There are a few ways to do  so: increase the margins, change the font size or decrease the element’s  width. Floating elements such as images and block quotes out of the  flow of text can help to fill up any leftover space in the single  column.

#### Gradients

**Support:** Google Chrome 7.0+ for `-webkit-gradient`, Google 10+ for `-webkit-linear-gradient` and `-webkit-radial-gradient`, Firefox 3.6+, Safari

**Property:** `linear-gradient`, `radial-gradient`

**Vendor prefixes:** `-webkit-gradient`, `-webkit-linear-gradient`, `-webkit-radial-gradient`, `-moz-linear-gradient`, `moz-radial-gradient`

**Example usage** (a linear white-to-black gradient running from top to bottom — notice the lack of `-linear-` in the Webkit declaration):

`1``.somediv {`

`2``    ``background-image``: -webkit-gradient(linear, ``0%` `0%``, ``0%` `100%``,`

`3``      ``from(``#ffffff``), to(``#000000``));`

`4``    ``background-image``: -webkit-linear-gradient(``0%` `0%``, ``0%` `100%``,`

`5``      ``from(``#ffffff``), to(``#000000``));`

`6``    ``background-image``: -moz-linear-gradient(``0%` `0%` `270``deg,`

`7``      ``#ffffff``, ``#000000``);`

`8``    ``background-image``: linear-gradient(``0%` `0%` `270``deg,`

`9``      ``#ffffff``, ``#000000``); }`

A radial gradient running from white in the center to black on the outside:

`1``.somediv {`

`2``    ``background-image``: -moz-radial-gradient(``50%` `50%``, farthest-side,`

`3``      ``#ffffff``, ``#000000``);`

`4``    ``background-image``: -webkit-gradient(radial, ``50%` `50%``, ``0``, ``50%` `50%``, ``350``,`

`5``      ``from(``#ffffff``), to(``#000000``));`

`6``    ``background-image``: -webkit-radial-gradient(``50%` `50%``, ``0``, ``50%` `50%``, ``350``,`

`7``      ``from(``#ffffff``), to(``#000000``));`

`8``    ``background-image``: radial-gradient(``50%` `50%``, farthest-side,`

`9``      ``#ffffff``, ``#000000``); }`

**Fallback behavior:** the browser will show the same behavior as it would for a missing image file (i.e. either the background or default color).

[![CSS gradient generator](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/gradients.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/gradients.jpg)

*ColorZilla’s [Ultimate CSS Gradient Generator](http://www.colorzilla.com/gradient-editor/) offers a familiar interface for generating gradients.*

Ah, the good ol’ Web 2.0 look, but using nothing but CSS. Thankfully,  gradients have come a long way from being used for glossy buttons, and  this CSS3 property is the latest step in that evolution.

Gradients are applied the way background images are, and there are a few ways to do it: hex codes, RGBa and HSLa.

Be careful when applying a background with a height of 100% to an  element such as the body. In some browsers, this will limit the gradient  to the edge of the visible page, and so you’ll lose the gradient as you  scroll down (and if you haven’t specified a color, then the background  will be white). You can get around this by setting the `background-position` to `fixed`, which ensures that the background doesn’t move as you scroll.

Specifying a background color not only is a good fallback practice  but can prevent unforeseen problems. As a general rule, set it either to  one end of the gradient or to a color in the middle of the range.

Legibility is also a consideration. Making text readable against a  solid background color is easy. But if a gradient is dramatic (for  example, from very light to very dark), then choose a text color that  will work over the range of the gradient.

Radial gradients are a bit different, and getting used to the origins  and spreads can take a bit of playing around. But the same principles  apply. Note that Webkit browsers are switching from the `-webkit-gradient` property to `-webkit-linear-gradient` and `-webkit-radial-gradient`. To be safe, include both properties, but (as we have learned) put the old property before the new one.

These issues aren’t new; we’ve been using gradients for ages. If you  really need one, then the obvious fallback is simply to use an image.  While it won’t adapt to the dimensions of the container, you will be  able to set its exact dimensions as you see fit.

#### Multiple Backgrounds

**Support:** Google Chrome 7.0+, Firefox 3.6+, Safari 2.0+, IE 9

**Property:** `background`

**Example usage** (multiple backgrounds separated by a comma, the first on top, the second behind it, the third behind them, and so on):

`1``.somediv {`

`2``    ``background``: ``url``(``'background1.jpg'``) ``top` `left` `no-repeat``,`

`3``      ``url``(``'background2.jpg'``) ``bottom` `left` `repeat-y``,`

`4``      ``url``(``'background3.jpg'``) ``top` `right` `no-repeat``; }`

**Fallback behavior:** an unsupported browser will show only one image, the one on top (i.e. the first in the declaration).

[![Lost World’s Fairs](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/multiplebg.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/multiplebg.jpg)

*The fantastic [Lost World’s Fairs](http://lostworldsfairs.com/) website shows multiple backgrounds in its header and a solid color as a fallback.*

Being able to set multiple background images is very useful. You can  layer images on top of one another. And because CSS gradients can be  applied as backgrounds, you can layer multiple images and gradients with  ease.

You can also position background elements within dynamically sized  containers. For example, you could have an image appear 25% down the  container and then another at 75%, both of which move with any dynamic  content.

If multiple backgrounds are essential to your website, you could  insert additional elements and images into the DOM using JavaScript. But  again, is this worth doing? A single well-chosen background image might  work best. It could be a matter of picking the most important image or  blending the images into a composite (even if this makes for a less  dynamic background).

### Use Only Where Needed

It’s worth repeating that CSS3 is not a necessity. Just because you  can use CSS3 properties, doesn’t mean your website would be any worse  off without them. Applying these effects is now so simple, and so  getting carried away becomes all too easy. Do you really need to round  every corner or use multiple backgrounds everywhere? Just as a film can  work without 3-D, so should your design be able to work without CSS3  splashed everywhere indiscriminately. The technology is simply a tool to  make our lives easier and help us create better designs.

It is a testament to those who are already using CSS3 that there are  very few instances of its misuse at the moment. The websites that do  seem to misuse it suggest that their designers either used CSS3 for its  own sake or didn’t consider its implications on certain platforms.

In “[Web Design Trends 2010: Real-Life Metaphors and CSS3 Adaptation](http://www.smashingmagazine.com/2010/05/20/web-design-trends-2010-real-life-metaphors-and-css3-adaptation/),” Smashing Magazine’s Vitaly Friedman notes a number of misuses of the `text-shadow` property.

[![CSS text shadow](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/text-shadow.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2011/03/text-shadow.jpg)

*A less-than-ideal use of CSS3 on [SramekDesign.com](http://www.sramekdesign.com/).*

The `text-shadow` property has certainly become popular.  One-pixel white shadows are popping up in text everywhere for no  apparent reason. As Vitaly says:

… before adding a CSS3 feature to your website, make sure it is  actually an enhancement, added for the purpose of aesthetics and  usability, and not aesthetics at the cost of usability.

As you become familiar with CSS3’s new properties, you will learn to  recognize when and where problems occur and where the properties aren’t  really necessary.

### Using CSS3

CSS3 is the future of the Web, no argument about that. So, versing  yourself right now in the language of the future makes sense. While IE  is still the single most popular browser, it now has less than half of  the market share, meaning that the majority of people no longer use it  and it can no longer be used as an excuse not to explore new  possibilities and opportunities.

To use CSS3 means to embrace the principle that websites need not  look the same in every browser, but rather should be tailored to the  user’s browsing preferences via sensible fallbacks. It isn’t daunting or  inaccessible, and the best way to learn is by diving in.

#### Other Resources

If you would like to learn more, plenty is out there. Here are some selections to get you started.

- *[Hardboiled Web Design](http://hardboiledwebdesign.com/)*

Andy Clarke’s lauded book about CSS3 and HTML5.

- *[CSS3 for Web Designers](http://books.alistapart.com/products/css3-for-web-designers)*

Dan Cederholme’s book on using CSS3, what works and what doesn’t.

- [HTML5 & CSS3 Support](http://findmebyip.com/dotnet)

A page showing which browsers support which properties.

- [CSS.info](http://www.css3.info/)

Documents news and articles about CSS3.

- [CSS3 Working Group Blog](http://www.w3.org/blog/CSS)

Keeps you up to date on the progress of the CSS3 specification.

- “[Take Your Design to the Next Level With CSS3](http://www.smashingmagazine.com/2009/06/15/take-your-design-to-the-next-level-with-css3/)”

A Smashing Magazine article by Inyaili De Lyon that focuses on a few properties in more depth.

- “[Why We Should Start Using CSS3 and HTML5 Today](http://www.smashingmagazine.com/2010/12/10/why-we-should-start-using-css3-and-html5-today/)”

A Smashing Magazine article that discusses the reasons why people are holding off working with CSS3 and HTML5.

- “[CSS3 Mastery](http://net.tutsplus.com/sessions/css3-mastery/)”

A series of articles on Nettuts+ that give a good working introduction to various CSS3 properties.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
