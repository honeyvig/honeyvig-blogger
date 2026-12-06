# 20 stunning examples of CSS 3D transforms

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-30T03:27:00.000-08:00
- **Last updated:** 2014-10-04T22:21:47.590-07:00
- **Labels:** CSS, CSS3
- **Original article:** [https://honeyvig.blogspot.com/2011/11/20-stunning-examples-of-css-3d.html](https://honeyvig.blogspot.com/2011/11/20-stunning-examples-of-css-3d.html)
- **Blogger post ID:** `1934611282149059749`

---

![20 stunning examples of CSS 3D transforms](http://media.netmagazine.com/files/imagecache/featured_main/articles/features/2011/11/cover-flow.jpg)

Rounded corners, gradients and drop shadows are well known features of  CSS3, but beyond these there lie CSS transitions, transforms and  animations. In combination they create effects never before achievable.

CSS  3D transforms are smooth, hardware accelerated and simple to implement,  with browsers taking on what would be very difficult perspective  calculations.

They have been around since 2009 and are supported  in Safari and Chrome, and shortly in Firefox 10 and Internet Explorer  10. They perform superbly on iOS devices, even on iPhone 3G and iPad.

Here are some fantastic examples to get you started and to illustrate CSS’s newfound power and gracefulness.

## 1. Understanding CSS 3D transforms

In his article [Understanding CSS 3D Transforms](http://www.eleqtriq.com/2010/05/understanding-css-3d-transforms/)  Dirk Weber explains the steps necessary to create something with 3D  transforms. With a beautifully simple butterfly animation and a sandbox  for messing with transform properties, this is a good place to get  started.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/01-butterfly.jpg)](http://www.eleqtriq.com/2010/05/understanding-css-3d-transforms/)
## 2. 3D cube

Starting with the basics, 3D transforms are often used to rearrange elements into geometric shapes. [In my experiment six cube faces form a cuboid](http://www.paulrhayes.com/2010-09/3d-css-cube-ii-touch-gestures-click-and-drag/). Bonuses include click and drag and gesture support to rotate the cube.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/02-paul-cube.jpg)](http://www.paulrhayes.com/2010-09/3d-css-cube-ii-touch-gestures-click-and-drag/)
## 3. Handling 3D geometry

You  may have noticed in the first cube that when it’s fully rotated the  mouse interactions are reversed and unintuitive, the cube moves the  wrong way. Joe Lambert explains how to avoid these pitfalls by using WebKitCSSMatrix to determine the correct rotation vector. Clever stuff!

![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/03-joe-cube.jpg)

## 4. Natural object-rotation

3D geometry is hard. [Dirk’s rotation example](http://www.eleqtriq.com/2010/11/natural-object-rotation-with-css3-3d/)  tackles natural 3D rotation by introducing the ‘virtual trackball’, an  imaginary sphere that maps mouse clicks to create smooth and intuitive  rotation of a 3D object. He demonstrates with a lovely pack-shot and  reflection.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/04-pack-shot.jpg)](http://www.eleqtriq.com/2010/11/natural-object-rotation-with-css3-3d/)
## 5. Poster Circle and Morphin’ Power Cubes

Almost as old as CSS 3D transforms themselves, [these examples](http://www.webkit.org/blog/386/3d-transforms/)  showcase their power and simplicity. The blog post introduces  transforms with an overview of the 3D transform specification, including  details of backface-visibility and transform-style.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/05-poster-circle.jpg)](http://www.webkit.org/blog/386/3d-transforms/)
## 6. 3D Sphere and Tetrahedron

Arranging  elements in 3D space can lead to a variety of shapes. A list of  elements arranged in a circle around the Y-axis and a set of these  arranged about the X-axis creates a [sphere](http://www.paulrhayes.com/2011-02/creating-a-sphere-with-3d-css/). CSS triangles can be built using a border-width/border-color trick, take four of these and you can build a [tetrahedron](http://www.paulrhayes.com/experiments/pyramid/).

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/06-sphere.jpg)](http://www.paulrhayes.com/2011-02/creating-a-sphere-with-3d-css/)
## 7. A 3D FPS concept

In [this experiment](http://www.keithclark.co.uk/labs/3dcss/demo/)  Keith Clark tests the feasibility of 3D environments using only HTML  and CSS. Use the W and S keys and mouse to move around an office in this  rudimentary but very cool first person shooter. It works best in  Safari. Make sure to check out the source code.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/07-keith-clark-3d-environment.jpg)](http://www.keithclark.co.uk/labs/3dcss/demo/)
## 8. VR

On a similar theme, Apple have their own [Safari technology demo](http://developer.apple.com/safaridemos/vr.php)  which positions a viewport inside a cube to create a virtual scene. Use  the mouse to click and drag and explore the Apple store. The demo links  to a number of useful Safari resources such as the excellent Visual  Effects guide.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/08-apple-vr.jpg)](http://developer.apple.com/safaridemos/vr.php)
## 9. Web Gallery

As part of Apple’s technology showcase they created an [image gallery complete with transitions and transforms](http://developer.apple.com/safaridemos/showcase/gallery/),  both 2D and 3D. Click next and previous on the images to rotate a 3D  image carousel. There are many subtle niceties to be found here, such as  images fading out and blurring when another is selected.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/09-apple-gallery.jpg)](http://developer.apple.com/safaridemos/showcase/gallery/)
## 10. Photo Transitions

As with all the Apple demos this is best viewed in Safari. [These transitions](http://developer.apple.com/safaridemos/showcase/transitions/)  really illustrate 3D CSS’s ability to create unique but intuitive user  interactions on your web page. Here images fold over, scale up and fade  out in an impressive slideshow. The CSS source contains is worth  studying.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/10-apple-transition.jpg)](http://developer.apple.com/safaridemos/showcase/transitions/)
## 11. Flux

Joe  Lambert has created many clever image to image transitions, with  several using 3D transforms. He has very kindly bundled these into a  useful WordPress plug-in named [Flux](http://www.joelambert.co.uk/flux/). Now you can quickly drop these cool animations into your blog.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/11-flux.jpg)](http://www.joelambert.co.uk/flux/)
## 12. Snow Stack

As an example of Snow Leopard’s hardware accelerated 3D transforms, Charles Ying released [this gorgeous image gallery called Snow Stack](http://www.satine.org/research/webkit/snowleopard/snowstack.html).  Use the arrow keys to move along the wall and the spacebar to highlight  an image. It performs beautifully and is an absolute pleasure to use.  This is 3D transforms at their best.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/12-snow-stack.jpg)](http://www.satine.org/research/webkit/snowleopard/snowstack.html)
## 13. CSS3 Time Machine

Joe Critchley has taken Apple’s time machine interface and reproduced it with HTML and CSS to create [an image slideshow](http://joecritchley.com/demos/time-machine/).  It nicely animates the view forwards, fading out the frontmost image to  reveal the one behind. Some keyboard interactions would go a long way  too.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/13-time-machine.jpg)](http://joecritchley.com/demos/time-machine/)
## 14. The Matrix Revolutions

In Dirk Weber’s 3D transform series he delves deep into the complicated world of [matrix transformations](http://www.eleqtriq.com/2010/05/css-3d-matrix-transformations/)  (-webkit-transform: matrix3d) to create a stylish cover flow effect. As  before, there’s a sandbox for playing with properties; this time matrix  values and perspective. Warning, some mathematics required.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/14-cover-flow.jpg)](http://www.eleqtriq.com/2010/05/css-3d-matrix-transformations/)
## 15. Wonder Webkit

Israel Pastrana has also used complex matrix transformations, this time to create a [wonder wall](http://www.is-real.net/experiments/css3/wonder-webkit/).  As you mouse over book covers the surface responds and distorts.  Clicking a book zooms into a detail view in style. The matrix libraries  and JavaScript here are especially worth delving into.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/15-wonderwall.jpg)](http://www.is-real.net/experiments/css3/wonder-webkit/)
## 16. BigText

Zach Leatherman has created the excellent [BigText jQuery plug-in](http://www.zachleat.com/web/bigtext-makes-text-big/)  which makes text fit a certain width for beautiful vertical alignment.  It comes bundled with 3D too, so your gorgeous type can fade into the  distance, just like the Star Wars preamble, if you so wish. Play with  the demo’s random 3D settings to see what’s possible.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/16-big-text.jpg)](http://www.zachleat.com/web/bigtext-makes-text-big/)
## 17. Reeder for Mac

Visit [Reeder](http://reederapp.com/mac/)’s  (the application giving new life to RSS feeds) site in Safari and use  their navigation. You’ll see their box-like logo magically bounce and  rotate to different views in a wonderfully smooth animation. A fantastic  example of 3D CSS in action.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/17-reeder.jpg)](http://reederapp.com/mac/)
## 18. Panic — Transmit

Another bastion of Mac app design, Panic, have used a quick but clever card flip effect to [switch between a screenshot and a list of Transmit 4 features](http://panic.com/transmit/). Here 3D transforms add that little touch of class, reproducing a native app effect on the web.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/18-transmit.jpg)](http://panic.com/transmit/)
## 19. Beercamp 2011

Built by nclud, [this Inception experience for SXSW Beercamp 2011](http://2011.beercamp.com/)  uses 3D transforms to travel through layers of content as you scroll or  navigate. A simple translation in the z-axis put to great effect, with a  clever 2D transform fallback for browsers that lack support. 3D  detection uses Modernizr.

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/19-beercamp.jpg)](http://2011.beercamp.com/)
## 20. 3D Rotating Molecules on the iPhone/iPad

A delightfully different application, jackadam have used 3D transforms to render complicated [molecular structures](http://blog.jackadam.net/2010/3d-rotating-molecules-on-the-iphoneipad/),  which can be rotated using a mouse or gestures. The article highlights  some of the advantages 3D CSS has over canvas, namely hardware  acceleration on the iPad (although iOS5 has improved this).

[![Article image](http://media.netmagazine.com/files/images/2011/11/CSS3%203D/20-molecules.jpg)](http://blog.jackadam.net/2010/3d-rotating-molecules-on-the-iphoneipad/)*What  kind of examples of CSS 3D transforms have impressed you most? Which  ones should have made our list? Let us know in the comments!*

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
