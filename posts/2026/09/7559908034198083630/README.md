# Connecting The Dots With CSS3

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-09-01T03:17:00.000-07:00
- **Last updated:** 2026-11-17T02:17:43.485-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/09/connecting-dots-with-css3.html](https://honeyvig.blogspot.com/2026/09/connecting-dots-with-css3.html)
- **Blogger post ID:** `7559908034198083630`

---

As a web community, we’ve made a lot of exciting progress in regards to CSS3. We’ve put properties like `text-shadow` & `border-radius` to good use while stepping into `background-clip` and visual effects like transitions and animations. We’ve also spent a great deal of time debating how and when to implement these properties. Just because a property isn’t widely supported by browsers or fully documented at the moment, it doesn’t mean that we shouldn’t be working with it.

In fact, I’d argue the opposite.

Best practices for CSS3 usage need to be hashed out in blog posts, during spare time, and outside of client projects. Coming up with creative and sensible ways to get the most out of CSS3 will require the kind of experimentation wherein developers gladly trade ten failures for a single success. Right now, there are tons of property combinations and uses out there waiting to be discovered. All we have to do is connect the dots. It’s time to get your hands dirty and innovate!

![CSS Three: Connecting The Dots](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/af117f71-6219-43d7-a014-e11cf5e9171a/connectingthedots1.png)

## Where Do I Start? 

One of my favorite things to do is to scan a list of CSS properties and consider which ones might work well together. What would be possible if I was to connect @font-face to `text-shadow` and the `bg-clip:text` property? How could I string a `webkit-transition` and `opacity` together in a creative way? Here are a few results from experiments I’ve done recently. While some may be more practical than others, the goal here is to spark creativity and encourage you to connect a few dots of your own.

*Note: While Opera and Firefox may soon implement specs for many of the CSS3 properties found here, some of these experiments will currently only work in Webkit-browsers like Google Chrome or Safari.*

## Example #1: CSS3 Transitions 

A safe place to start with CSS3 visual effects is transitioning a basic CSS property like `color`, `background-color`, or `border` on hover. To kick things off, let’s take a link color CSS property and connect it to a .4 second transition.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/54bf5fbd-5d01-4166-8b39-4feb9940e06c/example-1a.jpg)](https://trentwalton.com/css3/connecting_the_dots)

Start with your link CSS, including the hover state:

```text
`a { color: #e83119; }
a:hover { color:#0a99ae; }`
```

Copy

Now, bring in the CSS3 to set and define which property you’re transitioning, duration of transition and how that transition will proceed over time. In this case we’re setting the color property to fade over .4 seconds with an `ease-out` timing effect, where the pace of the transition starts off quickly and slows as time runs out. To learn more about timing, check out the [Surfin’ Safari Blog post on CSS animations](https://webkit.org/blog/138/css-animation/). I prefer `ease-out` most of the time simply because it yields a more immediate transition, giving users a more immediate cue that something is changing.

```text
`a {
-webkit-transition-property: color;
-webkit-transition-duration:.4s;
-webkit-transition-timing:ease-out;
}`
```

Copy

You can also combine these into a single CSS property by declaring the property, duration, and timing function in that order:

```text
`a { -webkit-transition: color .4s ease-out; }`
```

Copy

[View the live example here](https://trentwalton.com/css3/connecting_the_dots)

The final product should be a red text link that subtly transitions to blue when users hover with their mouse pointer. This basic transitioning technique can be connected to an infinite amount of properties. Next, let’s let’s create a menu bar hover effect where border-thickness is combined with a .3 second transition.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/116e1b8a-3e64-4d76-84da-b34f756a5379/example-1b.jpg)](https://trentwalton.com/css3/connecting_the_dots)

To start, we’ll set a series of navigation links with a 3 pixel bottom border, and a 50 pixel border on hover:

```text
`border-nav a { border-bottom: 3px solid #e83119 }
border-nav a:hover { border-bottom: 50px solid #e83119 }`
```

Copy

To bring the transition into the mix, let’s set a transition to gradually extend the border thickness over .3 seconds in a single line of CSS:

```text
`border-nav a { -webkit-transition: border .3s ease-out; }`
```

Copy

[View the live example here](https://trentwalton.com/css3/connecting_the_dots)

### Examples 

This is just one example of how to use these transitions to enhance links and navigation items. Here are a few other sites with similar creative techniques:

[Team Excellence](https://teamexcellence.com)
The webkit transition on all navigation items, including the main navigation set at .2s provides a nice effect without making visitors wait too long for the hover state.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/601065a1-c878-449d-8c4e-7d6a4beb9d6e/team-excellence-transition.jpg)](https://teamexcellence.com/)

[Ackernaut](https://www.ackernaut.com)
Ackernaut has subtle transitions on all link hovers, and extends the property to fade the site header in/out.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4a30a7aa-40db-4407-92fb-f2fd461c80e6/ackernaut-transitions.jpg)](https://www.ackernaut.com/)

[SimpleBits](https://simplebits.com)
The SimpleBits main navigation transitions over .2 seconds with linear timing.

[![screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/fdcc7fe4-d12d-4c46-a9a3-3338bc6d5ce6/simplebits-transition.jpg)](https://simplebits.com/)

DesignSwap
On DesignSwap, all text links have a .2 second transitions on hover and the swapper profiles fade out to real details about the latest designs.

![Design Swap](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/717a9976-fbfc-4adc-b64f-3a115fee3e2a/designswap-transitions.jpg)

[Jack Osborne](https://jackosborne.co.uk)
Jack Osborne transitions all of the blue links as well as the post title link on his home page.

[![Jack Osborne](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/84bdc7c7-26ec-4b76-b0b6-3a024c6ce1eb/jackosborne-transitions.jpg)](https://jackosborne.co.uk/)

[Eric E. Anderson](https://esquareda.com)
Eric E. Andersion has taken CSS3 implementation even further by implementing a transition on his main navigation for background color and color alongside `border-radius` and `box-shadow`.

[![E2A](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/69ee08b6-7f3f-4b03-a2b8-958e10cd6e11/ericeanderson.jpg)](https://esquareda.com/)

## Example #2: Background Clip 

When connected to properties like `text-shadow` and @font-face, the `background-clip` property makes all things possible with type. To keep things simple, we’ll start with taking a crosshatch image and masking it over some text. The code here is pretty simple. Start by wrapping some HTML in a div class called *bg-clip*:

```text
`<div class="bg-clip">
<h3>kablamo!</h3>
</div>`
```

Copy

[![example 2a](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0be38ba8-47a3-40c9-9b82-ba28337ea3ea/example-2a.jpg)](https://trentwalton.com/css3/connecting_the_dots/#2)

Now to the CSS. First, set the image you will be masking the text with as the background-image. Then, set the `-webkit-text-fill-color` to transparent and define the `-webkit-background-clip` property for the text.

```text
`.bg-clip {
background: url(../img/clipped_image.png) repeat;
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}`
```

Copy

[View the live example here](https://trentwalton.com/css3/connecting_the_dots/#2)

This opens the door for you to start adding texture or other graphic touches to your type without resorting to using actual image files. For even more CSS3 text experimentation, we can add the transform property to rotate the text (or any element for that matter) to any number of degrees. All it takes is a single line of CSS code:

```text
`-webkit-transform: rotate(-5deg);
-moz-transform: rotate(-5deg);
-o-transform: rotate (-5deg);`
```

Copy

[![example 2b](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c9790fc4-053b-4863-ae7a-50029d67da8d/example-2b.jpg)](https://trentwalton.com/css3/connecting_the_dots/#2)

*Note: While `background-clip` isn’t available in Firefox or Opera, the transform property is, so we’ll set this for each browser.*

[View the live example here](https://trentwalton.com/css3/connecting_the_dots/#2)

### Examples [#](https://www.smashingmagazine.com/2010/05/css-three-connecting-the-dots/#examples-1)

This is a fairly simple implementation, but there are quite a few really interesting and innovative examples of this technique:

[Trent Walton](https://trentwalton.com/css3/type)
An experiment of my own, combining `bg-clip` and @font-face to recreate a recent design.

[![Trent Walton](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ea69b679-8558-4c89-8327-1f12a01d76b2/trentwalton-bgclip.jpg)](https://trentwalton.com/css3/type)

[Neography](https://neography.com/experiment/type1/)
An excellent example of what is possible when you throw `rotate`, `bg-clip` and @font-face properties together.

[![neography rotate](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b9ea6c41-f4bd-4c6d-b4e7-c0b19a3d1b3f/neography-rotate.jpg)](https://neography.com/experiment/type1/)

[Everyday Works](https://www.everydayworks.com/?p=318)
One of the earliest innovative implementations of CSS text rotation I’ve seen.

[![EveryDayWorks](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4471b035-7cd4-4a39-a1d7-998f3a98baf4/everydayworks-rotate.jpg)](https://www.everydayworks.com/?p=318)

[Panic Blog](https://www.panic.com/blog)
The Panic blog randomly rotates `div`s / posts. Be sure to refresh to see subtle changes in the degree of rotation.

[![panic blog](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/045d054b-99ff-4f11-9c39-40bc1150403a/panic-rotate.jpg)](https://www.panic.com/blog)

[Sam Brown](https://sam.brown.tc/)
Sam’s got a really nice text-rotate hover effect on the “stalk” sidebar links.

[![Sam Brown](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/61fbbfa1-64ea-4f64-a891-4a8744970448/sambrown-rotate.jpg)](https://sam.brown.tc/)

## Example #3: CSS Transforms, Box Shadow and RGBa [#](https://www.smashingmagazine.com/2010/05/css-three-connecting-the-dots/#example-3-css-transforms-box-shadow-and-rgba)

What used to take multiple `div`s, pngs and extra markup can now be accomplished with a few lines of CSS code. In this example we’ll be combining the transform property from example 2 with `box-shadow` and RGBa color. To start things off, we’ll create 4 image files, each showing a different version of the Smashing Magazine home page over time with a class for the shadow and a specific class to achieve a variety of rotations.

[![3](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0b2059e7-7120-4f77-9606-e692034a0d14/example-3.jpg)](https://trentwalton.com/css3/connecting_the_dots/#3)

Here’s the HTML:

```text
`<div class="boxes">
<img class="smash1 shadowed" src="../img/smash1.jpg" alt="2007"/>
<img class="smash2 shadowed" src="../img/smash2.jpg" alt="2008"/>
<img class="smash3 shadowed" src="../img/smash3.jpg" alt="2009"/>
<img class="smash4 shadowed" src="../img/smash4.jpg" alt="2010"/>
</div>`
```

Copy

Let’s set up the CSS for the RGBA Shadow:

```text
`.shadowed {
border: 3px solid #fff;
-o-box-shadow: 0 3px 4px rgba(0,0,0,.5);
-moz-box-shadow: 0 3px 4px rgba(0,0,0,.5);
-webkit-box-shadow: 0 3px 4px rgba(0,0,0,.5);
box-shadow: 0 3px 4px rgba(0,0,0,.5);
}`
```

Copy

Before moving forward, let’s be sure we understand each property here. The `box-shadow` property works just like any drop shadow. The first two numbers define the shadow’s offset for the X and Y coordinates. Here we’ve set the shadow to 0 for the X, and 3 for the Y. The final number is the shadow blur size, in this case it’s 4px.

RGBa is defined in a similar manner. RGBa stands for red, green, blue, alpha. Here we’ve taken the RGB value for black as 0,0,0 and set it with a 50% alpha level at .5 in the CSS.

Now, let’s finish off the effect by adding a little CSS Transform magic to rotate each screenshot:

```text
`.smash1 { margin-bottom: -125px;
-o-transform: rotate(2.5deg);
-moz-transform: rotate(2.5deg);
-webkit-transform: rotate(2.5deg);
}`
```

Copy

```text
`.smash2 {
-o-transform: rotate(-7deg);
-moz-transform: rotate(-7deg);
-webkit-transform: rotate(-7deg);
}`
```

Copy

```text
`.smash3 {
-o-transform: rotate(2.5deg);
-moz-transform: rotate(2.5deg);
-webkit-transform: rotate(2.5deg);
}`
```

Copy

```text
`.smash4 {
margin-top: -40px;
-o-transform: rotate(-2.5deg);
-moz-transform: rotate(-2.5deg);
-webkit-transform: rotate(-2.5deg);
}`
```

Copy

[View the live example here](https://trentwalton.com/css3/connecting_the_dots/#3)

### Examples 

Here are a few additional sites with these properties implemented right now:

[Butter Label](https://butterlabel.com)
This site is jam packed with well-used CSS3. Notice the `transform` and `box-shadow` properties on the subscribe form.

[![Butter Label](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/dd7b99c3-be78-4785-a45d-6c0c705ae33f/butter-boxshadow.jpg)](https://butterlabel.com/)

Hope 140
Another site with plenty of CSS3 enhancements, Hope 140’s End Malaria campaign site features a collage of photographs that all have the same shadow & `transform` properties outlined in our example.

![Hope 140](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/a8b89b50-2efd-4c93-b514-fb42c88d3562/hope140-boxshadow.jpg)

[For A Beautiful Web](https://forabeautifulweb.com)
For A Beautiful Web utilizes RGBa and `box-shadow` for the overlay video clips boxes linked from their 3 master-class DVDs. While you’re there, be sure to note the transforms paired with the DVD packaging links.

[![For A Beautiful Web](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e368294d-3899-43cd-bea3-a39a2fdc57b9/forabeautifulweb-boxshadow.jpg)](https://forabeautifulweb.com/)

[Simon Collison](https://colly.com/)
Simon Collison has implemented RGBa and `box-shadow` on each of the thumbnail links for his new website.

[![Colly](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6dc7f488-916b-420d-9bea-b00bf3696374/colly1.png)](https://colly.com/)

## Example #4: CSS3 Animations 

If you really want to push the envelope and truly experiment with the latest CSS3 properties, you’ve got to try creating a CSS3 keyframe animation. As a simple introduction, let’s animate a circle .png image to track the outer edges of a rectangle. To begin, let’s wrap circle.png in a `div` class:

```text
`<div class="circle_motion">
<img src="/img/circle.png" alt="circle"/>
</div>`
```

Copy

[![4](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6a0088ef-6715-407c-a153-41f2ac8caa4f/example-4a.jpg)](https://trentwalton.com/css3/connecting_the_dots/#4)

The first step in the CSS will be to set the properties for .circle_motion, including giving it an animation name:

```text
`.circle_motion {
-webkit-animation-name: track;
-webkit-animation-duration: 8s;
-webkit-animation-iteration-count: infinite;
}`
```

Copy

Now, all that remains is to declare properties for each percentage-based keyframe. To keep things simple here, I’ve just broken down the 8 second animation into 4 quarters:

```text
`@-webkit-keyframes track {
0% {
margin-top:0px;
}
25% {
margin-top:150px;
}
50% {
margin-top:150px;
margin-left: 300px;
}
75% {
margin-top:0px;
margin-left: 300px;
}
100% {
margin-left:0px;
}
}`
```

Copy

[View the live example here](https://trentwalton.com/css3/connecting_the_dots/#4)

### Examples 

A few examples of CSS3 animations online now:

Hope 140
Hope 140 subtly animates their yellow “Retweet to Donate $10” button’s box shadow.

![Hope 140](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d6f43d7f-e0ec-4850-b520-cd4b90cb5f8d/hope-140-animation.jpg)

[Hardboiled Web Design](https://hardboiledwebdesign.com)
Andy Clarke puts iteration count, timing function, duration and delay properties to good use when animating a detective shadow across the background of Hardboiled Web Design.

[![Hard Boiled Web Design](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/19d5edb2-cc7f-4b94-9ebf-1218731e1dbd/hbwd-animation.jpg)](https://hardboiledwebdesign.com/)

[Optimum7](https://www.optimum7.com/css3-man/animation.html)
Anthony Calzadilla has recreated the Spider Man opening credits using CSS3 with JQuery and HTML5. You can also learn more about the process in his article [“Pure CSS3 Spiderman Cartoon w/ jQuery and HTML5 – Look Ma, No Flash!”](https://www.optimum7.com/internet-marketing/web-development/pure-css3-spiderman-ipad-cartoon-jquery-html5-no-flash.html).

[![optimum7_animation](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/26497c1d-348a-404c-a4c1-11295b0a4c24/optimum7-animation.jpg)](https://www.optimum7.com/css3-man/animation.html)

[The Many Faces Of…](https://themanyfacesof.com/four-oh-four/rickman.html)
The Many Faces Of… animates the background position of a `div` to create an effect where characters creep up from the bottom of the page.

[![The Many Faces Of...](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/13200a33-98c1-4be6-97f4-64852c58a73e/themanyfacesof-animation.jpg)](https://themanyfacesof.com/four-oh-four/rickman.html)

[Trent Walton](https://trentwalton.com/2010/03/22/css3-in-transition/)
I recently wrote a post about CSS3 usage, and animated a blue to green to yellow background image for the masthead.

[![CSS Three In Transition](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ed1d9e18-aead-4f81-b660-c8bba7be1941/cssthree-in-transition.png)](https://trentwalton.com/2010/03/22/css3-in-transition/)

## OK, Dots Connected! Now What? 

Yes, all of this CSS3 stuff is insanely exciting. If you’re like me, you’ll want to start finding places to use it in the real world immediately. With each new experimental usage come even more concerns about implementation. Here are a few of my ever-evolving opinions about implementing these properties online for your consideration.

- CSS3 enhancements will never take the place of solid user-experience design.

- Motion and animation demands attention. Think about a friend waving to get your attention from across a crowded room or a flashing traffic light. Heavy-handed or even moderate uses of animation can significantly degrade user experience. If you are planning on implementing these techniques on a site with any sort of A to B conversion goals, be sure to consider the psychology of motion.

- Don’t make people wait on animations. Especially when it comes to hover links, be sure there is an immediate state-change cue.

- Many of these effects can be used in a bonus or easter-egg type of application. Find places to go the extra mile.

This is a group effort. Don’t be afraid of failure, enlist the help of other developers, join the online discussions, and above all, have fun!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
