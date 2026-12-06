# 50 New Useful CSS Techniques, Tutorials and Tools

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-10T20:52:00.000-08:00
- **Last updated:** 2014-10-13T07:27:06.271-07:00
- **Labels:** CSS, Resources
- **Original article:** [https://honeyvig.blogspot.com/2011/11/50-new-useful-css-techniques-tutorials.html](https://honeyvig.blogspot.com/2011/11/50-new-useful-css-techniques-tutorials.html)
- **Blogger post ID:** `5189624277575776095`

---

These are great times for front-end developers. After months of [exaggerated excitement](http://matthewjamestaylor.com/blog/css3-starbursts)  about HTML5 and CSS3, the web design community now starts coming up  with CSS techniques that actually put newly available technologies to  practical use instead of [abusing them for pure aesthetic purposes](http://farukat.es/journal/2010/08/469-pure-css-icons-make-madness-stop).  We see fewer “pure CSS images” and more advanced, clever CSS techniques  that can actually improve the Web browsing experience of users. And  that’s a good thing!

In this post we present **recently released CSS techniques, tutorials and tools**  for you to use and enhance your workflow, thus improving your skills.  Please don’t hesitate to comment on this post and let us know how  exactly you are using them in your workflow. However, please avoid link  dropping, but share your insights and your experience instead. Also,  notice that some techniques are not only CSS-based, but use JavaScript,  or JavaScript-libraries as well.

### CSS Techniques

[Now Playing: transitions and animations with CSS](http://maxvoltar.com/temp/nowplaying/)

Tim  Van Damme showcases a fairly simple CSS design that uses transitions,  animations and subtle hover-effects to produce an engaging user  experience. Also, notice the use of favicons as background-images for  attribute selectors. Unfortunately, the demo works best in  Webkit-browsers, but it degrades gracefully in other modern browsers.  Unfortunately, we didn’t find the documentation of the technique.

[![Now Playing](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-394.jpg)](http://maxvoltar.com/temp/nowplaying/)

CSS3 range slider, checkbox + radio button

A  demo of HTML input elements made with CSS3. They include realistic  range sliders, checkboxes and radio buttons. The designer used minimal  markup, no JavaScript and no images. Downside: there is a ton of messy  CSS3 code, and Safari renders the page best. Chrome is close, but the 3D  perspective doesn’t quite work.

![umbrUI - CSS3 range slider, checkbox + radio button](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-409.jpg)

[CSS3 Media Queries](http://www.webdesignerwall.com/tutorials/css3-media-queries/)

CSS2  allows you to specify stylesheet for specific media type such as screen  or print. Now CSS3 makes it even more efficient by adding media  queries. You can add expressions to media type to check for certain  conditions and apply different stylesheets. For example, you can have  one stylesheet for large displays and a different stylesheet  specifically for mobile devices. It is quite powerful because it allows  you to tailor to different resolutions and devices without changing the  content. Continue on this post to read the tutorial and see some  websites that make good use of media queries.

[![CSS3 Media Queries](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-323.jpg)](http://www.webdesignerwall.com/tutorials/css3-media-queries/)

[Proportional leading with CSS3 Media Queries](http://stuffandnonsense.co.uk/blog/about/proportional_leading_with_css3_media_queries/)

A  fluid layout should be responsive to the width of the columns of text.  This problem, of proportional leading, is what holds many designers back  from adopting fluid layouts. In this article, Andy Clarke explains how  you can achieve proportional leading for your typography using CSS3  Media Queries.

[![Proportional Leading](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-408.jpg)](http://stuffandnonsense.co.uk/blog/about/proportional_leading_with_css3_media_queries/)

[Responsive Web Design](http://www.alistapart.com/articles/responsive-web-design)

This  article by Ethan Marcotte explains how to use fluid grids, flexible  images, and media queries to create elegant user experiences with  responsive web design. Check out the [demo](http://www.alistapart.com/d/responsive-web-design/ex/ex-site-FINAL.html) — of course, don’t forget to resize the browser window.

[![Responsive Web Design](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-414.jpg)](http://www.alistapart.com/articles/responsive-web-design)

Popout Details on Hover with CSS

This tutorial describes a technique that presents details of a content item on hover. The solution is quite simple and uses `position: relative` and `z-index` to achieve the effect.

![HTML/CSS Tutorials](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/htmldemo2.jpg)

[CSS3 Border-Radius and Rounded Avatars](http://trentwalton.com/2010/08/03/css3-border-radius-rounded-avatars/)

Trent Walton came up with a clever technique to create rounded images (in this case, rounded avatars) with the `border-radius`  property. The solution is simple: create a frame class for your image,  and give it a border. Then, round both the frame and image with the `border-radius`  property, and you’re done: a simple technique with no additional images  or scripts — just an extra line of code. You may want to check [Tim Van Damme’s similar CSS technique](http://maxvoltar.com/archive/rounded-corners-on-images-css-only), too.

[![CSS3 Border-Radius & Rounded Avatars](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-108.jpg)](http://trentwalton.com/2010/08/03/css3-border-radius-rounded-avatars/)

[CSS3 Rounded Image With jQuery](http://www.webdesignerwall.com/tutorials/css3-rounded-image-with-jquery/)

“The other day I was trying to style CSS3 border-radius to image element and I realized that Firefox doesn’t display `border-radius` on images. Then I figured a way to work around it — wrap a `span` tag around with the original image as a `background-image`.”

[![CSS3 Rounded Image With jQuery](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-379.jpg)](http://www.webdesignerwall.com/tutorials/css3-rounded-image-with-jquery/)

[The Simpler CSS Grid](http://www.webdesignerwall.com/tutorials/the-simpler-css-grid/)

Why  restrict your layout so that it can fit into this 960gs? A grid is  supposed to help you in design, not to limit your creativity. The 978  grid is not just about increasing the page width, but to loosen the  gutter space, so users can read it more comfortably.

[![The Simpler CSS Grid](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-321.jpg)](http://www.webdesignerwall.com/tutorials/the-simpler-css-grid/)

Correcting Orphans with CSS Overflow

When  typesetting, designers try to avoid leaving just one or a few words  hanging on a line at the end of a paragraph. Doing so is considered poor  typography because it leaves too much white space between paragraphs  and interrupts the reader’s eye movement (see the example below). A  simple typographic solution is to rework the line by adding indented  paragraph endings. But the problem is particularly annoying when  aligning a paragraph next to an image that exceeds the paragraph’s  height. Soh Tanaka has come up with a simple and quick solution to this  problem with CSS.

![ Web Design Tutorials and Front-end Development Blog by Soh Tanaka](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-412.jpg)

[Apple-like Retina Effect With jQuery](http://tutorialzine.com/2010/06/apple-like-retina-effect-jquery-css/)

This tutorial explain how you can recreate the effect displayed on the image below, using jQuery and CSS.

[![Apple-like Retina Effect With jQuery](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-500.jpg)](http://tutorialzine.com/2010/06/apple-like-retina-effect-jquery-css/)

[How to create a kick-ass CSS3 progress bar](http://www.catswhocode.com/blog/how-to-create-a-kick-ass-css3-progress-bar)

New  features introduced in CSS3 allows developers to create stunning visual  effects: this post exaplains how you can create a fancy progress bar  using CSS3 and jQuery, without Flash or images.

[![How to create a kick-ass CSS3 progress bar](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-335.jpg)](http://www.catswhocode.com/blog/how-to-create-a-kick-ass-css3-progress-bar)

[CSS pseudo-element Solar System using semantic HTML](http://nicolasgallagher.com/css-pseudo-element-solar-system/)

This  is a complete reworking of another author’s basic reproduction of the  classic model of our solar system using CSS. By using pseudo-elements  (again) I wanted to reproduce as much as possible without presentational  HTML and JavaScript. In addition, by hooking into HTML microdata I’ve  put together a rough scale model of the solar system that demonstrates  some further uses of CSS generated content.

[![CSS pseudo-element Solar System using semantic HTML](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-415.jpg)](http://nicolasgallagher.com/css-pseudo-element-solar-system/)

Advanced Columns using the :nth-child(N)

Imagine  this task: you have to display product listings as columns laid out in a  zig zag pattern. The first instinct is to split each section into its  own list, but if the site is running on a CMS, all products had to be  spit out in one giant list. Given this scenario, you can use  pseudo-selectors `:nth-child(N)` and a bit of jQuery to help with IE support.

![Advanced Columns using the :nth-child(N)](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-324.jpg)

[Lost World’s Fairs](http://trentwalton.com/2010/09/15/lost-worlds-fairs/)

Trent Walton explains the workflow and design techniques used to create the [Lost World’s Fairs](http://lostworldsfairs.com/) website to celebrate the launch of Internet Explorer 9. The result is truly remarkable.

[![Now Playing](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-404.jpg)](http://trentwalton.com/2010/09/15/lost-worlds-fairs/)

[New Twitter Design with CSS and JQuery.](http://www.9lessons.info/2010/10/new-twitter-design-css-jquery.html)

This post explains the techniques used by Twitter’s new web interface and re-creates its interactivity using CSS and jQuery.

[![New Twitter Design with CSS and JQuery.](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-314.jpg)](http://www.9lessons.info/2010/10/new-twitter-design-css-jquery.html)

[Europe, CSS & jQuery clickable map](http://winstonwolf.pl/css,europe.html)

CSS  converts a simple list of countries into the fully clickable map. Works  with disabled style sheets and JavaScript, as well as on mobile  devices. A simple code does not require Flash Player or other plug-ins!

[![Europe, CSS & jQuery clickable map](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-413.jpg)](http://winstonwolf.pl/css,europe.html)

Simple Tooltip w/ jQuery & CSS

There  are a lot of tooltip plugins out there, but not many of them explain  what exactly goes on in the logic of a tooltip. I would like to share  how I’ve created mine today, and am also open to any critiques and  suggestions for those jQuery ninjas out there. Lets take a look.

![Simple Tooltip w/ jQuery & CSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-325.jpg)

[Super Cool CSS Flip Effect with Webkit Animation](http://line25.com/articles/super-cool-css-flip-effect-with-webkit-animation)

Webkit  support some fancy transform and animation effects that can really  spice up the web experiences for users with Safari or Chrome browsers.  Here’s a quick look at how the rotateY property can produce a flip  effect, and how it can be used to create a Transformers themed top  trumps design.

[![Super Cool CSS Flip Effect with Webkit Animation](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-399.jpg)](http://line25.com/articles/super-cool-css-flip-effect-with-webkit-animation)

[CSS3 Border Images for Beautiful, Flexible Boxes](http://articles.sitepoint.com/article/css3-border-images)

The  CSS3 buzz is in full swing, and many of CSS3′s most useful properties  are receiving a fair bit of attention. Properties like border-radius,  text-shadow, custom gradients, and even CSS3 transitions have been shown  to be quite practical, resolving real-world design issues with minimal  markup and maintainable code.

[![CSS3 Border Images for Beautiful, Flexible Boxes](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-199.jpg)](http://articles.sitepoint.com/article/css3-border-images)

[Animated wicked CSS3 3D bar chart](http://www.marcofolio.net/css/animated_wicked_css3_3d_bar_chart.html)

Create  a beautiful 3D bar chart. But instead of creating a “stacked” one,  several bars are placed under each other. When hovering, the animation  shows and the bar grows to the appropriate size.

[![Animated wicked CSS3 3d bar chart](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-411.jpg)](http://www.marcofolio.net/css/animated_wicked_css3_3d_bar_chart.html)

CSS Border Tricks

Since  I released my new redesigned blog, a lot of people have asked me how I  styled the pressed effect on my category navigation. I would like to  share some simple border style tricks to get various effects for your  next project.

![CSS Border Tricks](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/beveled.gif)

[The Background Trick With CSS](http://www.designmadeingermany.de/blog/der-backgroundtrick/)

This page provides links to a couple of examples for the trick used on [Design Made In Germany 5](http://www.designmadeingermany.de/magazin/5/)  where a couple of layers are used and the middle layer has a fixed  background, while other layers have absolute positioning. The visual  effect is unique and interesting. Unfortunately, the explanations are in  German, but the demos are self-explanatory.

[![Der Backgroundtrick](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-403.jpg)](http://www.designmadeingermany.de/blog/der-backgroundtrick/)

[Footnotes With CSS](http://ignorethecode.net/blog/2010/04/20/footnotes/)

in their simplest implementation — using `sup`  tags and linking within the page — footnotes aren’t very user-friendly.  They interrupt the experience, requiring the user to click the link,  read the information and then return to the page with the browser’s  “Back” button.” Lukas Mathis has come up with an elegant solution to  improve this user experience: his jQuery script shows the content of  footnotes as soon as the user indicates that they are interested in it —  i.e. when they move the cursor over the footnote symbol.

[![ignore the code: Footnotes](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-166.jpg)](http://ignorethecode.net/blog/2010/04/20/footnotes/)

[Why and how to create Microsoft Office Minibar with jQuery and CSS3](http://www.jankoatwarpspeed.com/post/2010/05/23/microsoft-office-minibar-jQuery-CSS3.aspx)

Although  many will argue that Microsoft products are an example of a good  design, Minibar was one of design refreshments that came out with the  Office 2007. It is a variation of a toolbar that exposes context-related  functionality. In case of MS Word, context is a text selection. Since  Minibar always pops up near the mouse pointer it enables users to  quickly perform actions related to a selection.

[![Why and how to create Microsoft Office Minibar with jQuery and CSS3](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-388.jpg)](http://www.jankoatwarpspeed.com/post/2010/05/23/microsoft-office-minibar-jQuery-CSS3.aspx)

[CSS image replacement with pseudo-elements (NIR)](http://nicolasgallagher.com/css-image-replacement-with-pseudo-elements/)

An  accessible image replacement method using pseudo-elements and  generated-content. This method works with images and/or CSS off; works  with semi-transparent images; doesn’t hide text from screen-readers or  search engines; and provides fallback for IE6 and IE7.

[![CSS image replacement with pseudo-elements (NIR)](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-416.jpg)](http://nicolasgallagher.com/css-image-replacement-with-pseudo-elements/)

[Diagonal CSS Sprites – Aaron Barker](http://www.aaronbarker.net/2010/07/diagonal-sprites/)

So  you’ve got your sprite created, and it’s working great. 30+ icons in  one image, and major HTTP connections saved. You have made your little  corner of the interwebs a little happier and faster. Steve Souders would  be proud.

[![Diagonal CSS Sprites - Aaron Barker](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-110.jpg)](http://www.aaronbarker.net/2010/07/diagonal-sprites/)

[Sneak  —  Fixing the background ‘bleed’](http://tumble.sneak.co.nz/post/928998513/fixing-the-background-bleed)

I  recently came up with an issue in Safari where the background colour of  an element seemed to “bleed’ through the edge of the corners when  applying both borders and a border-radius (see the image above). I then  found a solution, and it came in the form of the `-webkit-background-clip` property.

[![Sneak  —  Fixing the background 'bleed'](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-121.jpg)](http://tumble.sneak.co.nz/post/928998513/fixing-the-background-bleed)

[Zebra-striping rows and columns](http://csswizardry.com/2010/08/zebra-striping-rows-and-columns/)

Zebra-striping  tables is certainly not a new thing; it has been done and discussed for  years. They (allegedly) aid usability in reading tabular data by  offering the user a coloured means of separating and differentiating  rows from one another. We can create zebra-stripes using the `nth-of-type` selector — but we can apply it not only to rows but also columns.

[![Zebra-striping rows and columns](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-341.jpg)](http://csswizardry.com/2010/08/zebra-striping-rows-and-columns/)

[Feature Table Design](http://css-tricks.com/feature-table-design/)

“I  ran into the feature table design and I was inspired to try and  replicate it. First in Photoshop, then in HTML/CSS. Recreating cool  stuff you find on the web is definitely an excise I recommend (a few  days after, I read this – couldn’t agree more). As these exercises  typically do, it lead me down some interesting paths.”

[![Feature Table Design](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-372.jpg)](http://css-tricks.com/feature-table-design/)

ShineTime – A jQuery & CSS3 Gallery With Animated Shine Effects

This  article shows how you can create an animated Shine Effect with jQuery  & CSS3 and then use it to create your very own Shiny Gallery  ‘ShineTime’. This effect is useful in making your user interface  elements look like they’re a real polaroid photo (or made of glass)  and  the best part is, it’s not that difficult to achieve.

![ShineTime – A Kick-Ass New jQuery & CSS3 Gallery With Animated Shine Effects](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-373.jpg)

[The Mac-style Skype Application Menu with CSS3 and jQuery](http://www.marcofolio.net/webdesign/the_mac_skype_app_menu_with_css3_and_jquery.html)

This  tutorial re-creates the Skype application menu in the web browser. The  final design mimics not the full layout — only the menu where all your  friends are listed. For the nifty layout CSS3 is used and jQuery is used  for the extra functionality.

[![The Mac-style Skype Application Menu with CSS3 and jQuery](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-381.jpg)](http://www.marcofolio.net/webdesign/the_mac_skype_app_menu_with_css3_and_jquery.html)

#### Further Interesting Techniques

[Object-oriented CSS](http://oocss.org/)

All the  resources you need to get started are linked from the left navigation.  Start by downloading the base files. Exercises one and two can be  completed in Firebug if you are comfortable with it. Then you can  download the finished file at the beginning of Exercise 3.

[![Object-oriented CSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-326.jpg)](http://oocss.org/)

[clearfix Reloaded +

clearfix and `overflow:hidden`  may be the two most popular techniques to clear floats without  structural markup. This short article is about enhancing the first  method and shedding some light on the real meaning of the second.](http://www.yuiblog.com/blog/2010/09/27/clearfix-reloaded-overflowhidden-demystified/)

[http://www.yuiblog.com/blog/2010/09/27/clearfix-reloaded-overflowhidden-demystified/](http://www.yuiblog.com/blog/2010/09/27/clearfix-reloaded-overflowhidden-demystified/)[CSS3 text-shadow and box-shadow trick](http://mezzoblue.com/archives/2010/07/27/a_css3_tip/)

All browsers that support the CSS `text-shadow` and `box-shadow`  properties also support the new CSS3 RGBa syntax. Which means you can  safely combine them today. That’s handy, because it means no worrying  about matching a precise hex colour shadow to a specific hex colour  background. Instead just let the browser blend.

[Data theft with CSS](http://www.owlfolio.org/htmletc/css-data-theft/)

Mozilla  has released security updates to Firefox 3.5 and 3.6 that include  defenses for an old, little-known, but serious security hole: cross-site  data theft using CSS. These defenses have a small but significant  chance of breaking websites that rely on “quirks mode” rendering and  use a server in another DNS domain (e.g. a CDN) for their style sheets.

[Show Markup in CSS Comments](http://css-tricks.com/show-markup-in-css-comments/)

“Let’s  say you are creating a CSS file for a modular bit of a webpage. Perhaps  you are the type that separates your CSS files into bits like `header.css`, `sidebar.css`, `footer.css`,  etc. I just ran across an idea I thought was rather clever where you  include the basic markup you will be styling as a comment at the top of  your CSS file.”

[![Show Markup in CSS Comments](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-114.jpg)](http://css-tricks.com/show-markup-in-css-comments/)

[How to Micro-Optimize Your CSS](http://perishablepress.com/press/2010/06/21/how-to-micro-optimize-your-css/)

Minification  shrinks file size significantly, by as much as 30% or more (depending  on input code). This size-reduction is the net result of numerous  micro-optimization techniques applied to your stylesheet. By learning  these techniques and integrating them into your coding practice, you’ll  create better-optimized CSS during the development process. Sharper  skills, cleaner code, faster downloads — it’s a “win-win” for everyone.

[![How to Micro-Optimize Your CSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-157.jpg)](http://perishablepress.com/press/2010/06/21/how-to-micro-optimize-your-css/)

[Transparent Borders with background-clip](http://css-tricks.com/transparent-borders-with-background-clip/)

Have  you ever seen an element on a page with transparent borders? I think  Facebook originally popularized it giving birth to lightbox plugins like  Facebox. I don’t think Facebook sports the look anymore, but it’s still  rather neat.

[![Transparent Borders with background-clip](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-130.jpg)](http://css-tricks.com/transparent-borders-with-background-clip/)

[Showing and hiding content with CSS 3](http://dev.opera.com/articles/view/css3-show-and-hide/)

One  very common feature is the expanding/collapsing or shown/hidden box,  whether this is a tabbed interface, a content “tray” on the side that  can be slid out and then put away again, or a complex tree menu with  expanding/collapsing sub-menus.  Generally, these features are  implemented via JavaScript, however using CSS3 it is possible to create  such content using only HTML and CSS  —  no JavaScript required.

[CSS for Blockin’ Stuff](http://css-tricks.com/css-for-blockin-stuff/)

If  you want to use user stylesheets, ad blockers, flash blockers, or  whatever else, more power to you. Here are some CSS projects intended  for blockin’ stuff.

### CSS Tools and Services

ProCSSor: Advanced CSS Prettifier

This  online tool allows you to submit your CSS (either copy and paste the  code, upload the file or point to a URL) and choose your formatting  options. You can save options and reuse them every time you run code  through ProCSSor. You can separate properties and selectors across  multiple lines, indent up to four levels with either the space bar or  tab key and even sort properties. The tool also has a “Columnize” mode,  which groups elements into columns, making for a more elegant style  sheet; you need to deactivate “Fail-safe mode” to use it.

![ProCSSor - Advanced CSS Prettifier](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-417.jpg)

[Selectivizr – CSS3 selectors for IE 6-8](http://selectivizr.com/)

selectivizr  is a JavaScript utility that emulates CSS3 pseudo-classes and attribute  selectors in Internet Explorer 6-8. Simply include the script in your  pages and selectivizr will do the rest. Selectivizr adds support for 19  CSS3 pseudo-classes, 2 pseudo-elements and every attribute selector to  older versions of IE. It can also fix a few of the browsers native  selector implementations.

[![Selectivizr - CSS3 selectors for IE 6-8](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-127.jpg)](http://selectivizr.com/)

[CSS Desk](http://www.cssdesk.com/)

CSSDesk is an  online HTML/CSS sandbox. The tool allows you too experiment with CSS  online, see the results live, and share your code with others. You may  want to check [Rendera](http://rendera.heroku.com/), too.

[![CSS Desk](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-423.jpg)](http://www.cssdesk.com/)

[The Square Grid](http://thesquaregrid.com/)

A quite  simple CSS framework that is based on 35 equal-width columns. It aims to  cut down on development time and help you create well-structured  websites. The total width of the grid is 994 pixels – which the majority  of modern monitors support. You can use the grid in a variety of  columns: 18, 12, 9, 6, 4, 3 and 2. The pack contains sketch sheets for  printing (PDF), design layout templates for Photoshop, InDesign and  Illustrator and source code files with explanations.

[![The Square Grid - A simple CSS framework for designers and developers](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-188.jpg)](http://thesquaregrid.com/)

[Instant Blueprint](http://instantblueprint.com/)

Instant  Blueprint allows you to quickly create a web project framework with  valid HTML/XHTML and CSS in only a matter of seconds, allowing you to  get your project up and running faster. You may want to check [Project Deploy](http://projectdeploy.org/index.php), too.

[![Instant Blueprint - Create a web project framework in seconds.](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-418.jpg)](http://instantblueprint.com/)

[HTML5 Boilerplate](http://html5boilerplate.com/)

HTML5  Boilerplate is the professional base HTML/CSS/JS template for a fast,  robust and future-proof site.  You get the best of the best practices  baked in: cross-browser normalization, performance optimizations, even  optional features like cross-domain ajax and flash. A starter apache  .htaccess config file hooks you the eff up with caching rules and preps  your site to serve HTML5 video, use @font-face, and get your gzip zipple  on. You may want to check [HTML5 Reset](http://html5reset.org/), too.

[![HTML5 Boilerplate - A rock-solid default for HTML5 awesome.](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-421.jpg)](http://html5boilerplate.com/)

[HTML5 Starter Pack](http://sickdesigner.com/resources/HTML5-starter-pack/index.html)

A  a very basic HTML5 starter pack with a clean and ordered directory  structure that will fit for most projects. The pack contains the most  common files (HTML, CSS, JavaScript), as well as a basic Photoshop web  design template, again with a group’s structure that would fit for most  projects.

[![HTML5 Starter Pack](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-419.jpg)](http://sickdesigner.com/resources/HTML5-starter-pack/index.html)

[PrimerCSS](http://www.primercss.com/)

Primer  undercoats your CSS by pulling out all of your classes and id’s and  placing them into a starter stylesheet. Paste your HTML in to get  started.

[![PrimerCSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-363.jpg)](http://www.primercss.com/)

[Hardboiled CSS3 Media Queries](http://stuffandnonsense.co.uk/blog/about/hardboiled_css3_media_queries)

These  hardboiled CSS3 Media Queries are empty placeholders for targeting the  devices and attributes that you may be interested in making responsive  designs for. The stylesheet covers smartphones in portrait and landscape  modes, iPads, iPhone and large screens.

[![Hardboiled CSS3 Media Queries](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-422.jpg)](http://stuffandnonsense.co.uk/blog/about/hardboiled_css3_media_queries)

Grid Generator

This tool  allows you treate your own custom CSS grids. You can select base unit,  number of columns, column width, gutter width and margins and download  PNG as well as a CSS source code.

![Grid Generator - build your own custom css grid](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-382.jpg)

[Baseline framework](http://baselinecss.com/)

Baseline  makes it easy to develop a website with a pleasing grid and good  typography. Baseline starts with several files to reset the browser’s  default behavior, build a basic typographic layout — including style for  HTML forms and new HTML 5 elements — and build a simple grid system.

[![Baseline - a designer framework](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-426.jpg)](http://baselinecss.com/)

[Gridulator](http://gridulator.com/)

Gridulator is a  quick and easy grid calculator for web designers and developers. You can  choose the overall width and number of columns, select the column width  and gutter width and download the PNG of the grid.

[![Gridulator: Make pixel grids, lickety-split](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-309.jpg)](http://gridulator.com/)

[Dust-Me Selectors](https://addons.mozilla.org/en-US/firefox/addon/5392/)

Dust-Me  Selectors is a Firefox extension (for v1.5 or later) that finds unused  CSS selectors.  It extracts all the selectors from all the stylesheets  on the page you’re viewing, then analyzes that page to see which of  those selectors are not used. The data is then stored so that when  testing subsequent pages, selectors can be crossed off the list as  they’re encountered.

[![Dust-Me Selectors](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-330.jpg)](https://addons.mozilla.org/en-US/firefox/addon/5392/)

[zen-coding – Project Hosting on Google Code](http://code.google.com/p/zen-coding/)

Zen  Coding is an editor plugin for high-speed HTML, XML, XSL (or any other  structured code format) coding and editing. The core of this plugin is a  powerful abbreviation engine which allows you to expand expressions —  similar to CSS selectors — into HTML code.

[![zen-coding - Project Hosting on Google Code](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-356.jpg)](http://code.google.com/p/zen-coding/)

[Turbine](http://turbine.peterkroener.de/)

Turbine is a  collection of PHP-powered tools that are designed to decrease CSS  development time. It includes packing, gzipping and automatic  minification of multiple style files, “CSS variables”, selector aliases  as well as nested css selectors and OOP-like inheritance, extensions and  templating features.

[![Turbine](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-338.jpg)](http://turbine.peterkroener.de/)

[CSS Usage](https://addons.mozilla.org/de/firefox/addon/10704/)

CSS  Coverage is an extension for Firebug which allows you to scan multiple  pages of your site to see which CSS rules are actually used in your  site.

[![CSS Usage](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-331.jpg)](https://addons.mozilla.org/de/firefox/addon/10704/)

[CSS Reloader](https://addons.mozilla.org/de/firefox/addon/46211/)

CSS  Reloader is a browser extension for Mozilla Firefox and Google Chrome,  that allows you to reload all the CSS of any site without you have to  reload the page itself. The goal for this browser extension is to enable  developers to become more productive.

[![CSS Reloader](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-332.jpg)](https://addons.mozilla.org/de/firefox/addon/46211/)

[CSS Frame Generator](http://lab.xms.pl/css-generator/)

This  tool returns corresponding CSS in a line-by-line way indented with  spaces to reflect XHTML structure — each selector and all of its  properties and values in one line. This may be a bit strange for you at  the beginning, but if you get used to it you’ll find it much better.  It’s essential to use a predefined properties order, such as this one:

[![CSS Frame Generator](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-327.jpg)](http://lab.xms.pl/css-generator/)

[Switch CSS](http://sourceforge.net/projects/switchcss/)

Switch is a full featured, production ready CSS preprocessor. It runs  under Apache with mod_python, or as an environment-agnostic command line  tool.

[![Switch CSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-317.jpg)](http://sourceforge.net/projects/switchcss/)

[CSS Tools: Diagnostic CSS](http://meyerweb.com/eric/tools/css/diagnostics/)

Validation  is great, but it won’t catch everything. For example, if you have a  link where you forgot to add a URL value to the href attribute, the  validator won’t complain. The syntax is valid, even if it’s a broken  experience. Similarly, the validator will be happy to let through empty  class and id values.

[![CSS Tools: Diagnostic CSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-301.jpg)](http://meyerweb.com/eric/tools/css/diagnostics/)

[IE Print Protector – ieCSS](http://www.iecss.com/print-protector/)

IE  Print Protector is a piece of javascript that allows you to print HTML5  pages in Internet Explorer. IE Print Protector helps IE render HTML5  elements correctly, both on screen and in print.

[![IE Print Protector - ieCSS](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-302.jpg)](http://www.iecss.com/print-protector/)

[CSS reset, CSS framework, Toucan CSS reset](http://borderleft.com/labs/)

It  is a reset stylesheet. Unlike Meyer’s or YUI’s, it not only removes the  default styling of HTML elements, but also rebuilds the new generic  rules for the typography, headings, paragraphs, lists, forms, tables  etc. It’s light-weight, flexible and browser-friendly.

[![CSS reset, CSS framework, Toucan CSS reset](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-359.jpg)](http://borderleft.com/labs/)

[PHP CSS Browser Selector](http://bastian-allgeier.de/css_browser_selector/)

CSS  Browser Selector is a very small javascript with just one line php  function which empower CSS selectors. It gives you the ability to write  specific CSS code for each operating system and each browser.

[![PHP CSS Browser Selector](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-362.jpg)](http://bastian-allgeier.de/css_browser_selector/)

[CSS3Machine for iPad](http://numerosign.com/software/css3machine/#info)

CSS3Machine  makes the most advanced CSS3 styles simple. Easily create stunning  gradients, drop-shadows, and 3D transforms. CSS3Machine also builds,  edits, and exports WebKit animations.

[![CSS3Machine for iPad - CSS3 Styles and Animations in Seconds Â· numerosign](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-391.jpg)](http://numerosign.com/software/css3machine/#info)

[minify](http://code.google.com/p/minify/)

Minify is a  PHP5 app that helps you follow several of Yahoo!’s Rules for High  Performance Web Sites.  It combines multiple CSS or Javascript files,  removes unnecessary whitespace and comments, and serves them with gzip  encoding and optimal client-side cache headers.

[![minify](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-186.jpg)](http://code.google.com/p/minify/)

[Modernizr](http://www.modernizr.com/)

Modernizr adds  classes to the  element which allow you to target specific browser  functionality in your stylesheet. You don’t actually need to write any  Javascript to use it.

[![Modernizr](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-149.jpg)](http://www.modernizr.com/)

[Spritebaker: Easy Base64 encoding for designers](http://www.spritebaker.com/)

This  free tool parses your CSS and returns a copy with all external media  “baked” right into it as Base64 encoded datasets. The number of time  consuming http-requests on your website is decreased significantly,  resulting in a massive speed-boost (server-side gzip-compression must be  enabled).

[![Spritebaker - Ridiculous easy Base64 encoding for Designers](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-427.jpg)](http://www.spritebaker.com/)

[My DebugBar](http://www.my-debugbar.com/wiki/IETester/HomePage)

IETester  is a free application that allows you to have the rendering and  JavaScript engines of IE9 preview, IE8, IE7 IE 6 and IE5.5 on Windows 7,  Vista and XP, as well as the installed IE at the same time.

[![My DebugBar](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-311.jpg)](http://www.my-debugbar.com/wiki/IETester/HomePage)

[Less Framework 2](http://lessframework.com/)

This  framework is a CSS framework for cross-device layouts. The framework has  a minimal set of features, and does away with things like predefined  classes. All it really contains are a set of media-queries, typography  presets aligned to a 24 px baseline grid and a grid, with its column  sizes noted down within CSS comments. You can select what features you  want to have in your framework files, and the tool will provide you with  a zipped archive right away. Note that this framework isn’t related  with [LESS CSS](http://lesscss.org/), another framework that extends CSS with variables, mixins, operations and nested rules.

[![Less Framework 2](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-technique-428.jpg)](http://lessframework.com/)

### Last Click

[Never Mind the Bullets](http://www.nevermindthebullets.com/)

HTML5  is coming to modern browsers, and developers are already pushing its  limits. To this end, Microsoft has created an online comic to show off  HTML5/CSS3’s features (SVG background, JavaScript acceleration, etc.) as  they function on IE9. It’s a fully interactive experience, complete  with animations and other features that were until now possibly only  with JavaScript or Flash.

[![Never Mind the Bullets - BEAUTY OF THE WEB](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/css-196.jpg)](http://www.nevermindthebullets.com/)

The comic is a Western in a fairly traditional comic-book style, but  with a lot of extras. It’s viewable in other browsers, but not as fully  as with all of the features built into IE9. There’s also a feature that  lets you create your own comic strip using the same characters. We  never thought we’d say these words, but the website is actually best  viewed in Internet Explorer 9.

#### Have something useful? Get in touch with us!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
