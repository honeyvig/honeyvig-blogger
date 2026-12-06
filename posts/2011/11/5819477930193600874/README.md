# Responsive Web Design: What It Is and How To Use It

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-09T07:00:00.000-08:00
- **Last updated:** 2014-10-13T04:49:54.679-07:00
- **Labels:** CSS, Responsive Web design
- **Original article:** [https://honeyvig.blogspot.com/2011/11/responsive-web-design-what-it-is-and.html](https://honeyvig.blogspot.com/2011/11/responsive-web-design-what-it-is-and.html)
- **Blogger post ID:** `5819477930193600874`

---

Almost every new client these days wants a mobile version of their  website. It’s practically essential after all: one design for the  BlackBerry, another for the iPhone, the iPad, netbook, Kindle — and all  screen resolutions must be compatible, too. In the next five years,  we’ll likely need to design for a number of additional inventions. When  will the madness stop? It won’t, of course.

In the field of Web design and development, we’re quickly getting to  the point of being unable to keep up with the endless new resolutions  and devices. For many websites, creating a website version for each  resolution and new device would be impossible, or at least impractical.  Should we just suffer the consequences of losing visitors from one  device, for the benefit of gaining visitors from another? Or is there  another option?

**Responsive Web design** is the approach that suggests  that design and development should respond to the user’s behavior and  environment based on screen size, platform and orientation. The practice  consists of a mix of flexible grids and layouts, images and an  intelligent use of CSS media queries. As the user switches from their  laptop to iPad, the website should automatically switch to accommodate  for resolution, image size and scripting abilities. In other words, the  website should have the technology to automatically *respond* to  the user’s preferences. This would eliminate the need for a different  design and development phase for each new gadget on the market.

### The Concept Of Responsive Web Design

[Ethan Marcotte](http://ethanmarcotte.com/) wrote an introductory article about the approach, “[Responsive Web Design](http://www.alistapart.com/articles/responsive-web-design/),”  for A List Apart. It stems from the notion of responsive architectural  design, whereby a room or space automatically adjusts to the number and  flow of people within it:

“Recently, an emergent discipline called “responsive architecture”  has begun asking how physical spaces can respond to the presence of  people passing through them. Through a combination of embedded robotics  and tensile materials, architects are experimenting with art  installations and wall structures that bend, flex, and expand as crowds  approach them. Motion sensors can be paired with climate control systems  to adjust a room’s temperature and ambient lighting as it fills with  people. Companies have already produced “smart glass technology” that  can automatically become opaque when a room’s occupants reach a certain  density threshold, giving them an additional layer of privacy.”

Transplant this discipline onto Web design, and we have a similar yet  whole new idea. Why should we create a custom Web design for each group  of users; after all, architects don’t design a building for each group  size and type that passes through it? Like responsive architecture, Web  design should automatically adjust. It shouldn’t require countless  custom-made solutions for each new category of users.

Obviously, we can’t use motion sensors and robotics to accomplish  this the way a building would. Responsive Web design requires a more  abstract way of thinking. However, some ideas are already being  practiced: fluid layouts, media queries and scripts that can reformat  Web pages and mark-up effortlessly (or *automatically*).

But responsive Web design is **not only about adjustable screen resolutions and automatically resizable images**,  but rather about a whole new way of thinking about design. Let’s talk  about all of these features, plus additional ideas in the making.

### Adjusting Screen Resolution

With more devices come varying screen resolutions, definitions and  orientations. New devices with new screen sizes are being developed  every day, and each of these devices may be able to handle variations in  size, functionality and even color. Some are in landscape, others in  portrait, still others even completely square. As we know from the  rising popularity of the iPhone, iPad and advanced smartphones, many new  devices are able to switch from portrait to landscape at the user’s  whim. How is one to design for these situations?

![Portrait Landscape](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/portrait-landscape.jpg)

In addition to designing for both landscape and portrait (and  enabling those orientations to possibly switch in an instant upon page  load), we must consider the hundreds of different screen sizes. Yes, it  is possible to group them into major categories, design for each of  them, and make each design as flexible as necessary. But that can be  overwhelming, and who knows what the usage figures will be in five  years? Besides, [many users do not maximize their browsers](http://www.456bereastreet.com/archive/200704/poll_results_504_of_respondents_maximise_windows/), which itself leaves far too much room for variety among screen sizes.

Morten Hjerde and a few of his colleagues [identified statistics on about 400 devices](http://sender11.typepad.com/sender11/2008/04/mobile-screen-s.html) sold between 2005 and 2008. Below are some of the most common:

[![Sizes](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/sizes.jpg)](http://sender11.typepad.com/sender11/2008/04/mobile-screen-s.html)

Since then even [more devices have come out](http://www.quirksmode.org/mobile/mobilemarket.html). It’s obvious that we can’t keep creating custom solutions for each one. So, how do we deal with the situation?

#### Part of the Solution: Flexible Everything

A few years ago, when flexible layouts were almost a “luxury” for  websites, the only things that were flexible in a design were the layout  columns (structural elements) and the text. Images could easily break  layouts, and even flexible structural elements broke a layout’s form  when pushed enough. Flexible designs weren’t really that flexible; they  could give or take a few hundred pixels, but they often couldn’t adjust  from a large computer screen to a netbook.

Now we can make things more flexible. Images can be automatically  adjusted, and we have workarounds so that layouts never break (although  they may become squished and illegible in the process). While it’s not a  complete fix, the solution gives us far more options. It’s perfect for  devices that switch from portrait orientation to landscape in an instant  or for when users switch from a large computer screen to an iPad.

In Ethan Marcotte’s article, he created a sample Web design that features this better flexible layout:

[![More Flexible](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/moreflexible.jpg)](http://www.alistapart.com/d/responsive-web-design/ex/ex-site-flexible.html)

The entire design is a lovely mix of [fluid grids](http://www.alistapart.com/articles/fluidgrids/), [fluid images](http://unstoppablerobotninja.com/entry/fluid-images)  and smart mark-up where needed. Creating fluid grids is fairly common  practice, and there are a number of techniques for creating fluid  images:

- [Hiding and Revealing Portions of Images](http://zomigi.com/blog/hiding-and-revealing-portions-of-images/)

- [Creating Sliding Composite Images](http://zomigi.com/blog/creating-sliding-composite-images/)

- [Foreground Images That Scale With the Layout](http://zomigi.com/blog/foreground-images-that-scale-with-the-layout/)

For more information on creating fluid websites, be sure to look at  the book “Flexible Web Design: Creating Liquid and Elastic Layouts with  CSS” by Zoe Mickley Gillenwater, and download the sample chapter “[Creating Flexible Images](http://www.flexiblewebbook.com/bonus.html).”  In addition, Zoe provides the following extensive list of tutorials,  resources, inspiration and best practices on creating flexible grids and  layouts: “[Essential Resources for Creating Liquid and Elastic Layouts](http://zomigi.com/blog/essential-resources-for-creating-liquid-and-elastic-layouts/).”

While from a technical perspective this is all easily possible, it’s  not just about plugging these features in and being done. Look at the  logo in this design, for example:

[![Cropping Logo](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/croppinglogo.jpg)](http://www.alistapart.com/d/responsive-web-design/ex/ex-site-flexible.html)

If resized too small, the image would appear to be of low quality,  but keeping the name of the website visible and not cropping it off was  important. So, the image is divided into two: one (of the illustration)  set as a background, to be cropped and to maintain its size, and the  other (of the name) resized proportionally.

```text

# [![The Baker Street Inquirer](site/logo.png)](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

```
Above, the `h1` element holds the illustration as a background, and the image is aligned according to the container’s background (the heading).

This is just one example of the kind of thinking that makes  responsive Web design truly effective. But even with smart fixes like  this, a layout can become too narrow or short to look right. In the logo  example above (although it works), the ideal situation would be to not  crop half of the illustration or to keep the logo from being so small  that it becomes illegible and “floats” up.

### Flexible Images

One major problem that needs to be solved with responsive Web design  is working with images. There are a number of techniques to resize  images proportionately, and many are easily done. The most popular  option, noted in Ethan Marcotte’s article on [fluid images](http://unstoppablerobotninja.com/entry/fluid-images/) but first experimented with by [Richard Rutter](http://clagnut.com/sandbox/imagetest3/), is to use CSS’s `max-width` for an easy fix.

```text
img { max-width: 100%; }

```
As long as no other width-based image styles override this rule,  every image will load in its original size, unless the viewing area  becomes narrower than the image’s original width. The **maximum width**  of the image is set to 100% of the screen or browser width, so when  that 100% becomes narrower, so does the image. Essentially, as Jason  Grigsby [noted](http://www.cloudfour.com/css-media-query-for-mobile-is-fools-gold/),   “The idea behind fluid images is that you deliver images at the  maximum size they will be used at. You don’t declare the height and  width in your code, but instead let the browser resize the images as  needed while using CSS to guide their relative size”. It’s a great and  simple technique to resize images beautifully.

Note that `max-width` is **not supported in IE**, but a good use of `width: 100%`  would solve the problem neatly in an IE-specific style sheet. One more  issue is that when an image is resized too small in some older browsers  in Windows, the rendering isn’t as clear as it ought to be. There is a  JavaScript to fix this issue, though, found in [Ethan Marcotte’s article](http://unstoppablerobotninja.com/entry/fluid-images/).

While the above is a great quick fix and good start to responsive  images, image resolution and download times should be the primary  considerations. While resizing an image for mobile devices can be very  simple, if the original image size is meant for large devices, it could  significantly slow download times and take up space unnecessarily.

#### Filament Group’s Responsive Images

This technique, presented by the Filament Group, takes this issue  into consideration and not only resizes images proportionately, but  shrinks image resolution on smaller devices, so very large images don’t  waste space unnecessarily on small screens. Check out [the demo page here.](http://filamentgroup.com/examples/responsive-images/)

[![Filament Group Image Resizing](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/filamentgroup.jpg)](http://filamentgroup.com/lab/responsive_images_experimenting_with_context_aware_image_sizing/)

This technique requires a few files, all of which are available on [Github](https://github.com/filamentgroup/Responsive-Images). First, a JavaScript file (*rwd-images.js*), the *.htaccess* file and an image file (*rwd.gif*).  Then, we can use just a bit of HTML to reference both the larger and  smaller resolution images: first, the small image, with an *.r* prefix to clarify that it should be responsive, and then a reference to the bigger image using `data-fullsrc`.

```text
![Article image](smallRes.jpg)

```
The `data-fullsrc` is a custom HTML5 attribute, defined in  the files linked to above. For any screen that is wider than 480  pixels, the larger-resolution image (*largeRes.jpg*) will load; smaller screens wouldn’t need to load the bigger image, and so the smaller image (*smallRes.jpg*) will load.

The JavaScript file inserts a base element that allows the page to  separate responsive images from others and redirects them as necessary.  When the page loads, all files are rewritten to their original forms,  and only the large or small images are loaded as necessary. With other  techniques, all higher-resolution images would have had to be  downloaded, even if the larger versions would never be used.  Particularly for websites with a lot of images, this technique can be a  great saver of bandwidth and loading time.

This technique is fully supported in modern browsers, such as **IE8+, Safari, Chrome and Opera, as well as mobile devices that use these same browsers**  (iPad, iPhone, etc.). Older browsers and Firefox degrade nicely and  still resize as one would expect of a responsive image, except that both  resolutions are downloaded together, so the end benefit of saving space  with this technique is void.

#### Stop iPhone Simulator Image Resizing

One nice thing about the iPhone and iPod Touch is that Web designs  automatically rescale to fit the tiny screen. A full-sized design,  unless specified otherwise, would just shrink proportionally for the  tiny browser, with no need for scrolling or a mobile version. Then, the  user could easily zoom in and out as necessary.

There was, however, one issue this simulator created. When responsive  Web design took off, many noticed that images were still changing  proportionally with the page even if they were specifically made for (or  could otherwise fit) the tiny screen. This in turn scaled down text and  other elements.

[![iPhone Scale](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/iphonescale.jpg)](http://thinkvitamin.com/design/responsive-design-image-gotcha/)

*(Image: [Think Vitamin](http://thinkvitamin.com/design/responsive-design-image-gotcha/) | Website referenced: [8 Faces](http://8faces.com/))*

Because this works only with Apple’s simulator, we can use an Apple-specific meta tag to fix the problem, placing it *below* the website’s `` section. Thanks to [Think Vitamin’s article on image resizing](http://thinkvitamin.com/design/responsive-design-image-gotcha/), we have the meta tag below:

```text

```
Setting the `initial-scale` to `1` overrides  the default to resize images proportionally, while leaving them as is if  their width is the same as the device’s width (in either portrait or  lanscape mode). Apple’s documentation has a lot more information on the [viewport meta tag](http://developer.apple.com/library/safari/#documentation/appleapplications/reference/safarihtmlref/Articles/MetaTags.html).

### Custom Layout Structure

For extreme size changes, we may want to change the layout  altogether, either through a separate style sheet or, more efficiently,  through a CSS media query. This does not have to be troublesome; most of  the styles can remain the same, while specific style sheets can inherit  these styles and move elements around with floats, widths, heights and  so on.

For example, we could have one main style sheet (which would also be  the default) that would define all of the main structural elements, such  as `#wrapper`, `#content`, `#sidebar`, `#nav`, along with colors, backgrounds and typography. Default flexible widths and floats could also be defined.

If a style sheet made the layout too narrow, short, wide or tall, we  could then detect that and switch to a new style sheet. This new child  style sheet would adopt everything from the default style sheet and then  just redefine the layout’s structure.

Here is the ***style.css* (default) content:**

```text
/* Default styles that will carry to the child style sheet */

html,body{
   background...
   font...
   color...
}

h1,h2,h3{}
p, blockquote, pre, code, ol, ul{}

/* Structural elements */
#wrapper{
 width: 80%;
 margin: 0 auto;

 background: #fff;
 padding: 20px;
}

#content{
 width: 54%;
 float: left;
 margin-right: 3%;
}

#sidebar-left{
 width: 20%;
 float: left;
 margin-right: 3%;
}

#sidebar-right{
 width: 20%;
 float: left;
}

```
Here is the ***mobile.css* (child)** content:

```text
#wrapper{
 width: 90%;
}

#content{
 width: 100%;
}

#sidebar-left{
 width: 100%;
 clear: both;

 /* Additional styling for our new layout */
 border-top: 1px solid #ccc;
 margin-top: 20px;
}

#sidebar-right{
 width: 100%;
 clear: both;

 /* Additional styling for our new layout */
 border-top: 1px solid #ccc;
 margin-top: 20px;
}

```
![Moving Content](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/movingcontent.jpg)

#### Media Queries

CSS3 supports all of the same media types as CSS 2.1, such as `screen`, `print` and `handheld`, but has added dozens of new media features, including `max-width`, `device-width`, `orientation` and `color`.  New devices made after the release of CSS3 (such as the iPad and  Android devices) will definitely support media features. So, calling a  media query using CSS3 features to target these devices would work just  fine, and it will be ignored if accessed by an older computer browser  that does not support CSS3.

In Ethan Marcotte’s article, we see an example of a media query in action:

```text

```
This media query is fairly self-explanatory: if the browser displays  this page on a screen (rather than print, etc.), and if the width of the  screen (not necessarily the viewport) is 480 pixels or less, then load *shetland.css*.

New CSS3 features also include `orientation` (portrait vs. landscape), `device-width`, `min-device-width` and more. Look at “[The Orientation Media Query](http://www.quirksmode.org/blog/archives/2010/04/the_orientation.html)” for more information on setting and restricting widths based on these media query features.

One can create multiple style sheets, as well as basic layout  alterations defined to fit ranges of widths — even for landscape vs.  portrait orientations. Be sure to look at the section of Ethan  Marcotte’s article entitled “[Meet the media query](http://www.alistapart.com/articles/responsive-web-design/)” for more examples and a more thorough explanation.

Multiple media queries can also be dropped right into a single style sheet, which is the most efficient option when used:

```text
/* Smartphones (portrait and landscape) ----------- */
@media only screen
and (min-device-width : 320px)
and (max-device-width : 480px) {
/* Styles */
}

/* Smartphones (landscape) ----------- */
@media only screen
and (min-width : 321px) {
/* Styles */
}

/* Smartphones (portrait) ----------- */
@media only screen
and (max-width : 320px) {
/* Styles */
}

```
The code above is from a free template for multiple media queries  between popular devices by Andy Clark. See the differences between this  approach and including different style sheet files in the mark-up as  shown in the post “[Hardboiled CSS3 Media Queries](http://stuffandnonsense.co.uk/blog/about/hardboiled_css3_media_queries).”

#### CSS3 Media Queries

Above are a few examples of how media queries, both from CSS 2.1 and  CSS3 could work. Let’s now look at some specific how-to’s for using CSS3  media queries to create responsive Web designs. Many of these uses are  relevant today, and all will definitely be usable in the near future.

The **min-width and max-width** properties do exactly what they suggest. The `min-width`  property sets a minimum browser or screen width that a certain set of  styles (or separate style sheet) would apply to. If anything is below  this limit, the style sheet link or styles will be ignored. The `max-width`  property does just the opposite. Anything above the maximum browser or  screen width specified would not apply to the respective media query.

Note in the examples below that we’re using the syntax for media  queries that could be used all in one style sheet. As mentioned above,  the most efficient way to use media queries is to place them all in one  CSS style sheet, with the rest of the styles for the website. This way,  multiple requests don’t have to be made for multiple style sheets.

```text
@media screen and (min-width: 600px) {
     .hereIsMyClass {
          width: 30%;
          float: right;
     }
}

```
The class specified in the media query above (`hereIsMyClass`) will work only if the browser or screen width is above 600 pixels. In other words, this media query will run only if the **minimum width is 600 pixels** (therefore, 600 pixels or wider).

```text
@media screen and (max-width: 600px) {
     .aClassforSmallScreens {
          clear: both;
    font-size: 1.3em;
     }
}

```
Now, with the use of `max-width`, this media query will apply only to browser or screen widths with a maximum width of 600 pixels or narrower.

While the above `min-width` and `max-width` can  apply to either screen size or browser width, sometimes we’d like a  media query that is relevant to device width specifically. This means  that even if a browser or other viewing area is minimized to something  smaller, the media query would still apply to the size of the actual  device. The **min-device-width and max-device-width** media  query properties are great for targeting certain devices with set  dimensions, without applying the same styles to other screen sizes in a  browser that mimics the device’s size.

```text
@media screen and (max-device-width: 480px) {
     .classForiPhoneDisplay {
          font-size: 1.2em;
     }
}

```

```text
@media screen and (min-device-width: 768px) {
     .minimumiPadWidth {
          clear: both;
    margin-bottom: 2px solid #ccc;
     }
}

```
For the iPad specifically, there is also a media query property called **orientation**. The value can be either landscape (horizontal orientation) or portrait (vertical orientation).

```text
@media screen and (orientation: landscape) {
     .iPadLandscape {
          width: 30%;
    float: right;
     }
}

```

```text
@media screen and (orientation: portrait) {
     .iPadPortrait {
          clear: both;
     }
}

```
Unfortunately, this property works only on the iPad. When [determining the orientation for the iPhone](http://www.thecssninja.com/css/iphone-orientation-css) and other devices, the use of `max-device-width` and `min-device-width` should do the trick.

There are also many media queries that **make sense when combined**. For example, the `min-width` and `max-width` media queries are combined all the time to set a style specific to a certain range.

```text
@media screen and (min-width: 800px) and (max-width: 1200px) {
     .classForaMediumScreen {
          background: #cc0000;
          width: 30%;
          float: right;
     }
}
```
The above code in this media query applies only to screen and browser  widths between 800 and 1200 pixels. A good use of this technique is to  show certain content or entire sidebars in a layout depending on how  much horizontal space is available.

Some designers would also prefer to **link to a separate style sheet**  for certain media queries, which is perfectly fine if the  organizational benefits outweigh the efficiency lost. For devices that  do not switch orientation or for screens whose browser width cannot be  changed manually, using a separate style sheet should be fine.

You might want, for example, to place media queries all in one style  sheet (as above) for devices like the iPad. Because such a device can  switch from portrait to landscape in an instant, if these two media  queries were placed in separate style sheets, the website would have to  call each style sheet file every time the user switched orientations.  Placing a media query for both the horizontal and vertical orientations  of the iPad in the same style sheet file would be far more efficient.

Another example is a flexible design meant for a standard computer  screen with a resizable browser. If the browser can be manually resized,  placing all variable media queries in one style sheet would be best.

Nevertheless, organization can be key, and a designer may wish to define media queries in a standard HTML link tag:

```text

```

#### JavaScript

Another method that can be used is JavaScript, especially as a  back-up to devices that don’t support all of the CSS3 media query  options. Fortunately, there is already a pre-made JavaScript library  that makes older browsers (IE 5+, Firefox 1+, Safari 2) support CSS3  media queries. If you’re already using these queries, just grab a copy  of the library, and include it in the mark-up: [*css3-mediaqueries.js*](http://code.google.com/p/css3-mediaqueries-js/).

In addition, below is a sample jQuery snippet that detects browser  width and changes the style sheet accordingly — if one prefers a more  hands-on approach:

```text

 $(document).ready(function(){
  $(window).bind("resize", resizeWindow);
  function resizeWindow(e){
   var newWindowWidth = $(window).width();

   // If width width is below 600px, switch to the mobile stylesheet
   if(newWindowWidth < 600){     $("link[rel=stylesheet]").attr({href : "mobile.css"});     }    // Else if width is above 600px, switch to the large stylesheet    else if(newWindowWidth > 600){
    $("link[rel=stylesheet]").attr({href : "style.css"});
   }
  }
 });

```
There are many solutions for pairing up JavaScript with CSS media  queries. Remember that media queries are not an absolute answer, but  rather are fantastic options for responsive Web design when it comes to  pure CSS-based solutions. With the addition of JavaScript, we can  accomodate far more variations. For detailed information on using  JavaScript to mimic or work with media queries, look at “[Combining Media Queries and JavaScript](http://www.quirksmode.org/blog/archives/2010/08/combining_media.html).”

### Showing or Hiding Content

It is possible to shrink things proportionally and rearrange elements  as necessary to make everything fit (reasonably well) as a screen gets  smaller. It’s great that that’s possible, but making every piece of  content from a large screen available on a smaller screen or mobile  device isn’t always the best answer. We have best practices for mobile  environments: simpler navigation, more focused content, lists or rows  instead of multiple columns.

[![Digg Mobile](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/diggmobile.jpg)](http://digg.com/)

Responsive Web design shouldn’t be just about how to create a  flexible layout on a wide range of platforms and screen sizes. It should  also be about the user being able to pick and choose content.  Fortunately, CSS has been allowing us to show and hide content with ease  for years!

```text
display: none;

```
Either declare `display: none` for the HTML block element  that needs to be hidden in a specific style sheet or detect the browser  width and do it through JavaScript. In addition to hiding content on  smaller screens, we can also hide content in our default style sheet  (for bigger screens) that should be available only in mobile versions or  on smaller devices. For example, as we hide major pieces of content, we  could replace them with navigation to that content, or with a different  navigation structure altogether.

Note that we haven’t used `visibility: hidden` here; this just hides the content (although it is still there), whereas the `display`  property gets rid of it altogether. For smaller devices, there is no  need to keep the mark-up on the page — it just takes up resources and  might even cause unnecessary scrolling or break the layout.

![Showing Hiding Content](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/showinghidingcontent.jpg)

Here is **our mark-up**:

```text

[Left Sidebar Content](http://www.blogger.com/post-create.g?blogID=9165069509664255576#) | [Right Sidebar Content](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

## Main Content

## A Left Sidebar

## A Right Sidebar

```
In our default style sheet below, we have hidden the links to the  sidebar content. Because our screen is large enough, we can display this  content on page load.

Here is the ***style.css* (default)** content:

```text
#content{
 width: 54%;
 float: left;
 margin-right: 3%;
}

#sidebar-left{
 width: 20%;
 float: left;
 margin-right: 3%;
}

#sidebar-right{
 width: 20%;
 float: left;
}
.sidebar-nav{display: none;}

```
Now, we hide the two sidebars (below) and show the links to these  pieces of content. As an alternative, the links could call to JavaScript  to just cancel out the `display: none` when clicked, and the sidebars could be realigned in the CSS to float below the content (or in another reasonable way).

Here is the ***mobile.css* (simpler)** content:

```text
#content{
 width: 100%;
}

#sidebar-left{
 display: none;
}

#sidebar-right{
 display: none;
}
.sidebar-nav{display: inline;}

```
With the ability to easily show and hide content, rearrange layout  elements and automatically resize images, form elements and more, a  design can be transformed to fit a huge variety of screen sizes and  device types. As the screen gets smaller, rearrange elements to fit  mobile guidelines; for example, use a script or alternate style sheet to  increase white space or to replace image navigation sources on mobile  devices for better usability (icons would be more beneficial on smaller  screens).

Below are a couple of relevant resources:

- [Mobile Web Design Trends For 2009](http://www.smashingmagazine.com/2009/01/13/mobile-web-design-trends-2009/)

- [7 Usability Guidelines for Websites on Mobile Devices](http://www.webcredible.co.uk/user-friendly-resources/web-usability/mobile-guidelines.shtml)

#### Touchscreens vs. Cursors

Touchscreens are becoming increasingly popular. Assuming that smaller  devices are more likely to be given touchscreen functionality is easy,  but don’t be so quick. Right now touchscreens are mainly on smaller  devices, but many laptops and desktops on the market also have  touchscreen capability. For example, the [HP Touchsmart tm2t](http://www.shopping.hp.com/webapp/shopping/store_access.do?template_type=series_detail&category=notebooks&series_name=tm2t_series&aoid=51320&keyword=hp+touchsmart+tm2&tafcjnef=fy10&DS_KWID=p117477087) is a basic touchscreen laptop with traditional keyboard and mouse that can transform into a tablet.

[![Touchscreen](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/touchscreen.jpg)](http://www.flickr.com/photos/rrrrred/5134202846/)

Touchscreens obviously come with different design guidelines than  purely cursor-based interaction, and the two have different capabilities  as well. Fortunately, making a design work for both doesn’t take a lot  of effort. Touchscreens have no capability to display CSS hovers because  there is no cursor; once the user touches the screen, they click. So,  don’t rely on CSS hovers for link definition; they should be considered  an additional feature only for cursor-based devices.

Look at the article “[Designing for Touchscreen](http://www.whatcreative.co.uk/blog/tips/designing-for-touch-screen/)”  for more ideas. Many of the design suggestions in it are best for  touchscreens, but they would not necessarily impair cursor-based  usability either. For example, sub-navigation on the right side of the  page would be more user-friendly for touchscreen users, because most  people are right-handed; they would therefore not bump or brush the  navigation accidentally when holding the device in their left hand. This  would make no difference to cursor users, so we might as well follow  the touchscreen design guideline in this instance. Many more guidelines  of this kind can be drawn from touchscreen-based usability.

### A Showcase Of Responsive Web Design

Below we have a few examples of responsive Web design in practice  today. For many of these websites, there is more variation in structure  and style than is shown in the pairs of screenshots provided. Many have  several solutions for a variety of browsers, and some even adjust  elements dynamically in size without the need for specific browser  dimensions. Visit each of these, and adjust your browser size or change  devices to see them in action.

[Art Equals Work](http://artequalswork.com/)

Art Equals Work is a simple yet great example of responsive Web design.  The first screenshot below is the view from a standard computer screen  dimension. The website is flexible with browser widths by traditional  standars, but once the browser gets too narrow or is otherwise switched  to a device with a smaller screen, then the layout switches to a more  readable and user-friendly format. The sidebar disappears, navigation  goes to the top, and text is enlarged for easy and simple vertical  reading.

[![Art Equals Work](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/artequalswork1.jpg)](http://artequalswork.com/)

[![Art Equals Work](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/artequalswork2.jpg)](http://artequalswork.com/)

[Think Vitamin](http://thinkvitamin.com/)

With Think Vitamin, we see a similar approach. When on a smaller screen  or browser, the sidebar and top bar are removed, the navigation  simplifies and moves directly above the content, as does the logo. The  logo keeps its general look yet is modified for a more vertical  orientation, with the tagline below the main icon. The white space  around the content on larger screens is also more spacious and  interesting, whereas it is simplified for practical purposes on smaller  screens.

[![Think Vitamin](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/thinkvitamin1.jpg)](http://thinkvitamin.com/)

[![Think Vitamin](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/thinkvitamin2.jpg)](http://thinkvitamin.com/)

[8 Faces](http://8faces.com/)

8 Faces’ website design is flexible, right down to a standard netbook or  tablet device, and expands in content quantity and layout width when  viewed on wider screens or expanded browsers. When viewed on narrower  screens, the featured issue on the right is cut out, and the content  below is shortened and rearranged in layout, leaving only the essential  information.

[![8 Faces](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/8faces1.jpg)](http://8faces.com/)

[![8 Faces](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/8faces2.jpg)](http://8faces.com/)

[Hicksdesign](http://hicksdesign.co.uk/)

The Hicksdesign website has three columns when viewed on a conventional  computer screen with a maximized browser. When minimized in width, the  design takes on a new layout: the third column to the right is  rearranged above the second, and the logo moves next to the introductory  text. Thus, no content needs to be removed for the smaller size. For  even narrower screens and browser widths, the side content is removed  completely and a simplified version is moved up top. Finally, the font  size changes with the screen and browser width; as the browser gets  narrower, the font size throughout gets smaller and remains  proportional.

[![Hicksdesign](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/hicksdesign1.jpg)](http://hicksdesign.co.uk/)

[![Hicksdesign](http://coding.smashingmagazine.com/wp-content/uploads/2010/12/hicksdesign2.jpg)](http://hicksdesign.co.uk/)

[Information Architects](http://www.informationarchitects.jp/en/)

Here is a great example of a flexible image. The image in this design  automatically resizes after certain “break” points, but in between those  width changes, only the side margins and excess white space are  altered. On smaller screens and minimized browsers, the navigation  simplifies and the columns of navigation at the top fall off. At the  design’s smallest version, the navigation simplifies to just a drop-down  menu, perfect for saving space without sacrificing critical navigation  links.

[![Information Architects](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/informationarchitects1.jpg)](http://www.informationarchitects.jp/en/)

[![Information Architects](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/informationarchitects2.jpg)](http://www.informationarchitects.jp/en/)

[Garret Keizer](http://garretkeizer.com/)

The website for Garret Keizer is fully flexible in wider browsers and on  larger screens: the photo, logo and other images resize proportionally,  as do the headings and block areas for text. At a few points, some  pieces of text change in font size and get smaller as the screen or  browser gets narrower. After a certain break point, the layout  transforms into what we see in the second screenshot below, with a  simple logo, introductory text and a simple vertical structure for the  remaining content.

[![Garrent Keizer](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/garretkeizer1.jpg)](http://garretkeizer.com/)

[![Garrent Keizer](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/garretkeizer2.jpg)](http://garretkeizer.com/)

[Simon Collison](http://colly.com/)

With four relatively content-heavy columns, it’s easy to see how the  content here could easily be squished when viewed on smaller devices.  Because of the easy organized columns, though, we can also collapse them  quite simply when needed, and we can stack them vertically when the  space doesn’t allow for a reasonable horizontal span. When the browser  is minimized or the user is on a smaller device, the columns first  collapse into two and then into one. Likewise, the horizontal lines for  break points also change in width, without changing the size or style of  each line’s title text.

[![Simon Collison](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/colly1.jpg)](http://colly.com/)

[![Simon Collison](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/colly2.jpg)](http://colly.com/)

[CSS Tricks](http://css-tricks.com/)

On the CSS Tricks website, like many other collapsible Web designs, the  sidebars with excess content are the first to fall off when the screen  or browser gets too narrow. On this particular website, the middle  column or first sidebar to the left was the first to disappear; and the  sidebar with the ads and website extras did the same when the browser  got even narrower. Eventually, the design leaves the posts, uses less  white space around the navigation and logo and moves the search bar to  below the navigation. The remaining layout and design is as flexible as  can be because of its simplicity.

[![CSS Tricks](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/csstricks1.jpg)](http://css-tricks.com/)

[![CSS Tricks](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/csstricks2.jpg)](http://css-tricks.com/)

[Tee Gallery](http://teegallery.com/)

As one can see, the main navigation here is the simple layout of t-shirt  designs, spanning both vertically and horizontally across the screen.  As the browser or screen gets smaller, the columns collapse and move  below. This happens at each break point when the layout is stressed, but  in between the break points, the images just change proportionally in  size. This maintains balance in the design, while ensuring that any  images (which are essential to the website) don’t get so small that they  become unusable.

[![Tee Gallery](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/teegallery1.jpg)](http://teegallery.com/)

[![Tee Gallery](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/teegallery2.jpg)](http://teegallery.com/)

[City Crawlers: Berlin](http://citycrawlers.eu/berlin/)

When varied between larger screen sizes and browser widths, this design  remains flexible. It also remains flexible after a few layout pieces  collapse into a more vertical orientation for small screens and narrow  browsers. At first, the introductory image, logo and navigation image  links resize proportionally to accommodate variations in screen and  browser widths, as do the blocks of content below. The bottom columns of  content eventually collapse and rearrange above or below other pieces,  until (at the narrowest point) they are all stacked vertically. In the  layout for the smallest screen and narrowest browser, the slideshow is  left out altogether, the navigation is moved below the logo and other  images are also removed.

[![Berlin](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/berlin1.jpg)](http://citycrawlers.eu/berlin/)

[![Berlin](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/berlin2.jpg)](http://citycrawlers.eu/berlin/)

[Ten by Twenty](http://www.tenbytwenty.com/)

Ten by Twenty is another design that does not resort to changing layout  structure at all after certain break points, but rather simplifies  responsive Web design by making everything fully flexible and  automatically resizing, no matter what the screen or browser width.  After a while, the design does stress a bit and could benefit from some  rearrangement of content. But overall, the image resizing and flexible  content spaces allow for a fairly simple solution that accommodates a  wide range of screen sizes.

[![Ten by Twenty](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/tenbytwenty1.jpg)](http://www.tenbytwenty.com/)

[![Ten by Twenty](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/tenbytwenty2.jpg)](http://www.tenbytwenty.com/)

Hardboiled Web Design

On wide screens and browsers, all of the content on this simply designed  website is well organized into columns, sidebar and simple navigation  up top. It’s a fairly standard and efficient layout. On smaller screens,  the sidebar is the first to drop off, and its content is moved below  the book previews and essential information. Being limited in space,  this design preserves its important hierarchy. Whereas on a wider screen  we’d look left to right, on a narrower screen we’d tend to look from  top to bottom. Content on the right is moved below content that would  appear on the left on a wider screen. Eventually, when the horizontal  space is fully limited, the navigation is simplified and stacked  vertically, and some repeated or inessential elements are removed.

![Hard Boiled](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/hardboiled1.jpg)

![Hard Boiled](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/hardboiled2.jpg)

[Teixido](http://teixido.co/)

This design features a complex layout that looks inspired by a print  style. When viewed on a standard wide computer screen, more portfolio  pieces are featured and spanned horizontally across the page. As one  moves down the page, more graphics and imagery span the space. On a  smaller screen, the portfolio piece is cut down to one, and then  eventually left out altogether for very small screens and narrow  browsers. The visualizations below collapse into fewer columns and more  rows, and again, some drop off entirely for very small screens. This  design shows a creative and intelligent way to make a not-so-common  layout work responsively.

[![Teixido](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/teixido1.jpg)](http://teixido.co/)

[![Teixido](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/teixido2.jpg)](http://teixido.co/)

[Stephen Caver](http://stephencaver.com/)

This design has three main stages at which the design and layout  collapse into a more user-friendly form, depending on how wide the  screen or browser is. The main image (featuring type) is scaled  proportionally via a flexible image method. Each “layout structure” is  fully flexible until it reaches a breaking point, at which point the  layout switches to something more usable with less horizontal space. The  bottom four columns eventually collapse into two, the logo moves above  the navigation, and the columns of navigation below are moved on top or  below each other. At the design’s narrowest stage, the navigation is  super-simplified, and some inessential content is cut out altogether.

[![Sephen Caver](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/stephancaver1.jpg)](http://stephencaver.com/)

[![Stephen Caver](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/stephancaver2.jpg)](http://stephencaver.com/)

[Unstoppable Robot Ninja](http://unstoppablerobotninja.com/)

This layout does not change at all; no content is dropped or rearranged;  and the text size does not change either. Instead, this design keeps  its original form, no matter what the change in horizontal and vertical  space. Instead, it automatically resizes the header image and the images  for the navigation. The white space, margins and padding are also  flexible, giving more room as the design expands and shrinks.

[![Unstoppable Robot Ninja](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/unstoppablerobotninja1.jpg)](http://unstoppablerobotninja.com/)

[![Unstoppable Robot Ninja](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/unstoppablerobotninja2.jpg)](http://unstoppablerobotninja.com/)

[Bureau](http://bureau.tsailly.net/)

This is perhaps the simplest example of a responsive Web design in this  showcase, but also one of the most versatile. The only piece in the  layout that changes with the browser width is the blog post’s date,  which moves above the post’s title or to the side, depending on how much  horizontal space is available. Beyond this, the only thing that changes  is the width of the content area and the margin space on the left and  right. Everything is centered, so a sense of balance is maintained  whatever the screen or browser width. Because of this design’s  simplicity, switching between browser and screen widths is quick and  easy.

[![Bureu](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/bureu1.jpg)](http://bureau.tsailly.net/)

[![Bureu](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/bureu2.jpg)](http://bureau.tsailly.net/)

[CSS Wizardry](http://csswizardry.com/)

Harry Roberts shows that responsive design can also have quite humble  uses. If the user has a large viewport, the website displays three  columns with a navigation menu floating on the left. For users with a  viewport between 481px and 800px, a narrow version is displayed: the  navigation jumps to the top of the site leaving the area for the content  column and the sidebar. Finally, the iPhone view displays the sidebar  under the content area. Harry also wrote a detailed article about the  CSS styles he added to the stylesheet in his article “[Media queries, handier than you think](http://csswizardry.com/2010/12/media-queries-handier-than-you-think/)“. A nice example of how a couple of simple CSS adjustments can improve the website’s appearance across various devices.

[![CSS Wizardry](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/css-wizardry.jpg)](http://csswizardry.com/)

[![CSS Wizardry](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/css-wizardry2.jpg)](http://csswizardry.com/)

[Bryan James](http://www.bryanjamesdesign.co.uk/)

This last design by Bryan James shows that responsive Web design need  not apply only to static HTML and CSS websites. Done in Flash, this one  features a full-sized background image and is flexible up to a certain  width and height. As a result of the design style, on screens that are  too small, the background image gets mostly hidden and the content can  become illegible and squished. Instead of just letting it be, though, a  message pops up informing the user that the screen is too small to  adequately view the website. It then prompts the user to switch to a  bigger screen. One can discuss if the design solution is good or bad in  terms of usability, but the example shows that Flash websites can  respond to user’s viewport, too.

[![Bryan James](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/bryanjames1.jpg)](http://www.bryanjamesdesign.co.uk/)

[![Bryan James](http://coding.smashingmagazine.com/wp-content/uploads/2011/01/bryanjames2.jpg)](http://www.bryanjamesdesign.co.uk/)

### Conclusion

We are indeed entering a new age of Web design and development. Far  too many options are available now, and there will be far too many in  the future to continue adjusting and creating custom solutions for each  screen size, device and advancement in technology. We should rather  start a new era today: creating websites that are future-ready right  now. Understanding how to make a design responsive to the user doesn’t  require too much learning, and it can definitely be a lot less stressful  and more productive than learning how to design and code properly for  every single device available.

Responsive Web design and the techniques discussed above are **not the final answer to the ever-changing mobile world.** Responsive Web design is a mere concept that when implemented correctly can *improve*  the user experience, but not completely solve it for every user, device  and platform. We will need to constantly work with new devices,  resolutions and technologies to continually improve the user experience  as technology evolves in the coming years.

Besides saving us from frustration, responsive Web design is also  best for the user. Every custom solution makes for a better user  experience. With responsive Web design, we can create custom solutions  for a wider range of users, on a wider range of devices. A website can  be tailored as well for someone on an old laptop or device as it can for  the vast majority of people on the trendiest gadgets around, and  likewise as much for the few users who own the most advanced gadgets now  and in the years to come. Responsive Web design creates a great custom  experience for everyone. As Web designers, we all strive for that every  day on every project anyway, right?

### Further Resources

- [Responsive Web Design](http://www.alistapart.com/articles/responsive-web-design/), A List Apart

- [CSS Media Query for Mobile is Fool’s Gold](http://www.cloudfour.com/css-media-query-for-mobile-is-fools-gold/), Cloud Four

- [Designing for a Responsive Web with Heuristic Methods](http://designreviver.com/articles/designing-for-a-responsive-web-with-heuristic-methods/), Design Reviver

- [Examples Of Flexible Layouts With CSS3 Media Queries](http://zomigi.com/blog/examples-of-flexible-layouts-with-css3-media-queries/), Zoe Mickley Gillenwater

- [The Big Web Show #9: Responsive Web Design](http://5by5.tv/bigwebshow/9), 5by5 Studios

- [How to Use CSS3 Media Queries to Create a Mobile Version of Your Website](http://www.smashingmagazine.com/2010/07/19/how-to-use-css3-media-queries-to-create-a-mobile-version-of-your-website/), Smashing Magazine

- [Application: Rapid Prototyping of Adaptive CSS and Responsive Design](http://protofluid.com/), ProtoFluid

- [Handcrafted CSS: More Bulletproof Web Design](http://www.amazon.com/exec/obidos/ASIN/0321643380/hivelogic-20), Dan Cederholm (printed book)

- [Flexible Web Book](http://www.flexiblewebbook.com/), Zoe Mickley Gillenwater (printed book)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
