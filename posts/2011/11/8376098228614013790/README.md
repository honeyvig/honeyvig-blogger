# 10 Smart Javascript Techniques For Manipulating Content

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-27T04:25:00.000-08:00
- **Last updated:** 2014-10-11T08:44:12.640-07:00
- **Labels:** Ajax, javascript
- **Original article:** [https://honeyvig.blogspot.com/2011/11/10-smart-javascript-techniques-for.html](https://honeyvig.blogspot.com/2011/11/10-smart-javascript-techniques-for.html)
- **Blogger post ID:** `8376098228614013790`

---

Delivering informative structure is the primary task an interactive  user interface should be able to cope with. The more intuitive layout  structure is designed, the better users can understand the content.

Whatever content you have to present, you can present them in a more  interactive & more responsive ways. In this article we’d like to  present **10 11 smart javascript techniques** you should always have handy when creating your next layout design.

“Page Sliders”, “Hiding Content”, “Image or Content Sliders”,  “Animated Slideshows”, “Carousels”, “Tabbed content” as well as  “resizable, draggable & slidable” & “lightboxes” modules that  you can use for effective presentations of your content (text or  images).

##### 1. [jQuery pageSlide](http://halobrite.com/blog/jquery-pageslide/)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript1.jpg)](http://halobrite.com/blog/jquery-pageslide/)

**jQuery pageSlide** is a plugin for jQuery that slides  the viewable webpage off-screen, revealing and populating a secondary  interaction pane. It may be used in a similar manner to Lightbox, where  screen real estate and centralization of the user experience are a  concern.

- The primary window is reserved for content; secondary interactions  do not require additional space on the page — the area they need is  created and removed on demand.

-  Because the user can see the original window, they have a greater  likelihood of retaining focus, and can easily return to the previous  task.

[Check OUt the Demo Here](http://halobrite.com/demos/jquery-pageslide/secondary_page.htm)

##### 2. [Create a simple ul list with a nice slide-out effect for](http://woork.blogspot.com/2008/12/simple-list-with-nice-slide-effect-for.html)

- [elements](http://woork.blogspot.com/2008/12/simple-list-with-nice-slide-effect-for.html)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript2.jpg)](http://woork.blogspot.com/2008/12/simple-list-with-nice-slide-effect-for.html)

We want to obtain this effect: when an user clicks on a link  ("Hide"), the related

-  element disappear with a nice animated  slide out effect. A simple way to implement an animated "disappear"  effect using **MooTools slideOut()** for an element of a  list when an user clicks on a link contained into a

-  element  of that list. This tutorial explains how to implement that using “five”  lines of JavaScript code.

First we need to implement a simple list of products with ID="myList"  and some

-  elements with a progressive ID: l1, l2, l3, l5, l5   and add a link “Hide”:

[view plain](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[copy to clipboard](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[print](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[?](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)

- <ul id="myList">  

- <li id="l1">Playstation | <a href="#">Hidea>li>  

- <li id="l2">iPod Touch | <a href="#">Hidea>li>  

- <li id="l3">XBOX 360 | <a href="#">Hidea>li>  

- <li id="l4">Nokia N97| <a href="#">Hidea>li>  

- <li id="l5">Dell Inspiron | <a href="#">Hidea>li>  

- ul>  

Here is the javascript code to enable slideOut() effect:

[view plain](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[copy to clipboard](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[print](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[?](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)

-
  </span></span></li>
<li class=""><span>window.addEvent(<span class="string">'domready'</span><span>, </span><span class="keyword">function</span><span>() {  </span></span></li>
<li class="alt"><span><span class="comment">/* From the list with ID myList, for each li element of the list...: */</span><span>  </span></span></li>
<li class=""><span>$(<span class="string">'myList'</span><span>).getElements(</span><span class="string">'li'</span><span>).each(</span><span class="keyword">function</span><span>(e){  </span></span></li>
<li class="alt"><span><span class="comment">/* ...get the ID of the selected item */</span><span>  </span></span></li>
<li class=""><span>e.getElement(<span class="string">'a'</span><span>).addEvent(</span><span class="string">'click'</span><span>, </span><span class="keyword">function</span><span>(listID){  </span></span></li>
<li class="alt"><span><span class="comment">/* Enable Fx.Slide effect for the selected item */</span><span>  </span></span></li>
<li class=""><span><span class="keyword">var</span><span> list_element = </span><span class="keyword">new</span><span> Fx.Slide(listID);  </span></span></li>
<li class="alt"><span><span class="comment">/* Enable slideOut() effect */</span><span>  </span></span></li>
<li class=""><span>list_element.slideOut()  </span></li>
<li class="alt"><span>}.pass(e.id));  </span></li>
<li class=""><span>});  </span></li>
<li class="alt"><span>});  </span></li>
<li class=""><span>
  

[Check it out here](http://woork.blogspot.com/2008/12/simple-list-with-nice-slide-effect-for.html)

##### 3. [Portfolio Layout Idea Using jQuery](http://benjaminsterling.com/portolio-layout-idea-using-jquery/)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript3.jpg)](http://benjaminsterling.com/portolio-layout-idea-using-jquery/)

Let’s say you want to create a portfolio layout with different  thumbnails of your projects and have a middle panel to show the details  and a picture of the selected project. [Benjamin Sterling](http://benjaminsterling.com/) created an interesting **portfolio layout** and added a nice easing method to the main content panel using easeOutQuad and easeInQuad using  jQuery[easing plugin](http://gsgd.co.uk/sandbox/jquery/easing/).

[Check it out here](http://www.benjaminsterling.com/wp-content/files/porfolio1/)

##### 4. [Creating a Slick Auto-Playing Featured Content Slider](http://css-tricks.com/creating-a-slick-auto-playing-featured-content-slider/)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript4.jpg)](http://css-tricks.com/creating-a-slick-auto-playing-featured-content-slider/)

Niall Doherty’s Coda Slider inspired lot of designers and got them started quickly designing around it. [Chris Coyier](http://css-tricks.com/) created a **Slick Auto-Playing Featured Content Slider** using Coda Slider plugin pretty much “out of the box” and added the following features to it’s functionality:

- *Different types of custom content in the panels. *We can  already put whatever we want in the panels, but to make it easier on  ourselves, there will be a couple of different formats ready to go. The  main one being an image the size of the entire panel, but featuring a  text-overlay.

- *Auto-play.* You can still click the thumbnails to jump to any panel, but left onto itself, the slider will slowly cycle through the panels.

- *Arrow indicator. *To serve as a visual indication of which  panel you are currently viewing, a small arrow will display above the  thumbnail pointing into the panel.

In essence, to achieve the “auto-play” effect, Chris triggered a  click event on the next thumbnail in line every 3 seconds and handled a  manual click event for the thumbnails to be fired when the DOM is ready.

[Check out the Demo Here](http://css-tricks.com/examples/FeaturedContentSlider/)

##### 5. [Easy Image or Content Slider](http://cssglobe.com/post/3783/jquery-plugin-easy-image-or-content-slider)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript5.jpg)](http://cssglobe.com/post/3783/jquery-plugin-easy-image-or-content-slider)

**Easy Slider** enables images or any content to slide  horizontally or vertically on click. It is configurable with css alone.  So, basically you link to plugin file, set the content up and style it  with css. The appearance is totally editable with css so all of you  afraid of getting their hands dirty with JS code can easily use this.

Content should be wrapped inside a div containing an ordered list  where each list item represents one slide. You can add text content or  an image inside each list item. Script automatically adds “previous” and  “next” buttons just after the content element that calculates the  current “position” and makes a one step in requested direction. So, the  slider jumps from one slide to another.

Here are some blank, non styled demos. Check out the script in action:

- **[Default non-styled image slider](http://cssglobe.com/lab/easyslider/01.html)**

- **[Non-styled vertical image slider](http://cssglobe.com/lab/easyslider/02.html)**

- **[Non-styled vertical content slider](http://cssglobe.com/lab/easyslider/03.html)**

##### 6. mooSlide

![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript7.jpg)

**mooSlide **is nice replacement of the common  “lightbox” module. It has some interesting options to influence the look  and behaviour of the sliding box. You can also have more than one box  on your page! In addition you can now define, from where the box should  fly in: from top or from bottom. Furthermore it allows you to load  content from other pages that you define, or to execute a function when  the slider disappears.

##### 7. [jQuery.SerialScroll](http://flesler.blogspot.com/2008/02/jqueryserialscroll.html)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript8.jpg)](http://flesler.blogspot.com/2008/02/jqueryserialscroll.html)

**jQuery.SerialScroll **allows you to easily animate any series of elements, by sequentially scrolling them. It uses [jQuery.ScrollTo](http://flesler.blogspot.com/2007/10/jqueryscrollto.html) to achieve the scrolling animation. This plugin can be used for navigation purposes.

Features include:

- You can use horizontal or vertical scroll, also combined.

-  You can decide how many to show at a time with CSS.

- The items don’t need to be aligned, you can spread them as much as you want, it will always find them.

- You can use it as text scroller, news ticker or slideshows.

[Check out the demo here](http://demos.flesler.com/jquery/serialScroll/)

##### 8. [Agile Carousel](http://plugins.jquery.com/project/agile-carousel)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript9.jpg)](http://plugins.jquery.com/project/agile-carousel)

**Agile Carousel** allows you to easily create a custom  carousel. Call Jquery UI to enable many different additional transition  types and easing methods. Uses PHP to draw images from the folder you  specify. Configure many different options including controls, slide  timer length, easing type, transition type and more!

It can be used with or without jQuery UI for more effects to provides full control.

Options include:

- transition_easing: enter easing type

- transition_duration: enter length in milliseconds for all slide transition

- slide_captions: enter list of slide captions

- number_slides_visible: enter the number of slides that should be visible on the stage

- water_mark: enter text that will appear in the carousel and not be affected by transitions.

##### 9. Animated JavaScript Slideshow

![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript6.jpg)

This extremely lightweight JavaScript** animated slideshow script**  includes a number of cool features to to style your content:  description support, link support, no naming restrictions, portrait  image support, graceful degradation and active thumbnail status. The  markup is pretty simple:

[view plain](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[copy to clipboard](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[print](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)[?](http://www.noupe.com/javascript/10-smart-javascript-techniques-for-manipulating-content.html#)

- <ul id="slideshow">  

- <li>  

- <h3>Image Oneh3>  

- <span>photos/image-one.jpgspan>  

- <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Aliquam ut urna. Mauris nulla. Donec nec mauris. Proin nulla dolor, bibendum et, dapibus in, euismod ut, felis.p>  

- <a href="#"><img src="thumbnails/image-one.jpg" alt="Image One" />a>  

- li>  

- <li>  

- <h3>Image Twoh3>  

- <span>photos/image-two.jpgspan>  

- <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Aliquam ut urna. Mauris nulla. Donec nec mauris. Proin nulla dolor, bibendum et, dapibus in, euismod ut, felis.p>  

- <img src="thumbnails/image-two.jpg" alt="Image Two" />  

- li>  

- ul>  

Each “li” above represents an image. The “h3” content becomes the  title for the image and the “p” the description. The “span” content is  the path to the fullsize image. You can set different parameters like  image speed, opacity, required color for letterbox on portrait images,  set slideshow to auto or not, etc…

##### 10. [Sexy Lightbox 2](http://www.coders.me/web-html-js-css/javascript/sexy-lightbox-2)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript10.jpg)](http://www.coders.me/web-html-js-css/javascript/sexy-lightbox-2)

Sexy Lightbox 2 is a sexier and lighter clone of the classic  Lightbox. Supports displaying images and HTML elements. Sexy Lightbox is  compatible with HTML, means that you can display items, pages, videos,  and all you want to display within the lightbox. Large Images  automatically adjusted to the size of the browser window. Requires  Mootools framework.

[Check out the demo here](http://www.coders.me/ejemplos/sexy-lightbox-2/)

##### 11. [UI.Layout](http://layout.jquery-dev.net/)

[![20 Smart Content Saving Javascript Techniques](http://noupe.com/img/layout-javascript11.jpg)](http://layout.jquery-dev.net/)

Was was inspired by the [extJS border-layout](http://extjs.com/deploy/dev/examples/layout/complex.html).  The UI.Layout plug-in can create any UI look you want – from simple  headers or sidebars, to a complex application with toolbars, menus,  help-panels, status bars, sub-forms, etc.

Features include:

- unlimited layout capabilities: up to 5 regions per layout – unlimited regions using nesting

- total CSS control: dozens of auto-generated classes let you recreate ANY UI look

- use any elements: use divs, iframes or any elements you want as ‘panes’

- collapsable: each pane can be closed, using any UI animation you want

- resizable, hidable & slidable

[Check out the demos here](http://layout.jquery-dev.net/demos.html)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
