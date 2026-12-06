# Recycling and animating icons with CSS

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-10-30T04:22:00.001-07:00
- **Last updated:** 2011-10-30T04:22:45.283-07:00
- **Labels:** CSS, How to, Icons
- **Original article:** [https://honeyvig.blogspot.com/2011/10/recycling-and-animating-icons-with-css.html](https://honeyvig.blogspot.com/2011/10/recycling-and-animating-icons-with-css.html)
- **Blogger post ID:** `6927085520686800602`

---

![Article image](http://netdna.webdesignerdepot.com/uploads/2011/08/recycleIcon.jpg)

In  the not so distant past, we were learning about revolutionary  techniques to save HTTP Request and KBs alike through the use of image  sprites. These sprites consisted of tens or even hundreds of icons  arranged in an image file that was later spliced and served in a variety  of ways throughout a website.

We’ve made good use of the technique, and virtually every site concerned with scalability employs it.

Thanks  to the advent of CSS3’s Transform and Transition properties, we can  take this a step further, and using a few concise lines of code,  transform base icon templates into new icons for future use – and even  throw animation into the mix for an added bonus!

The technique is  as simple and intuitive as was image sprites, and allows use to rapidly  deploy new icons without ever having to alter the image sprites.

## Recycling icons with CSS

Take a look at this sprite taken  from the jQuery UI library. As you browse through, you’ll notice that  many of the icons listed here are actually variations on base templates.  A single icon could be represented in a dozen different ways, and  placed in the same file. Many icons are literally just rotated versions  of their parents. The good news is while utilizing CSS we can employ the  exact same technique without having to include the variations in the  image sprite.

![Article image](http://netdna.webdesignerdepot.com/uploads/2011/08/jQuery-UI.jpg)

From  the example above, we can take a single icon and recreate it for our  own purposes, say a simple chevron from the second row down. With the  transform property, we are able to rotate this chevron 45deg, 90deg,  180deg, obviously and indefinitely to create many different forms from  the same template.

### Base template (up arrow):

The following code will pull the chevron facing up from the image sprite, and will serve as our base template.

```text
.icon {
 width: 20px;
 height: 20px;
 display: block;
 background: url('sprite.png') no-repeat -20px 0;
 }
```
![upArrow](http://netdna.webdesignerdepot.com/uploads/2011/08/upArrow.jpg)

### **Create right arr****ow**

Transforming our arrow 90deg will point the arrow to the right, as show below:

```text
-webkit-transform: rotate(90deg);
 -moz-transform: rotate(90deg);
 transform: rotate(90deg);
```
![rightArrow](http://netdna.webdesignerdepot.com/uploads/2011/08/rightArrow.jpg)

### **Create top-right arrow**

Rotate it just 45deg and you get a nice little top-right corner arrow:

```text
-webkit-transform: rotate(45deg);
 -moz-transform: rotate(45deg);
 transform: rotate(45deg);
```
![topRightArrow](http://netdna.webdesignerdepot.com/uploads/2011/08/topRightArrow.jpg)

It’s  that simple. Using this method, we can start with a simple two icon  sprite, and with very little effort create six times as many icons for  use in our interface, which of course is just the beginning of what can  be done.

A few transforms, some fancy positioning, and our icon family has grown quite a bit!

## Adding animation to the mix

For  a killer experience, we can add animation into the mix. Not only will  we transform the icons, we’ll transition them to make the transformation  visible to the user. Lets take a look at another example, starting with  the plus sign seen above.

```text
.icon {
 width: 20px;
 height: 20px;
 display: block;
 background: url('sprite.png') no-repeat 0 0;
 }
```
![plusIcon](http://netdna.webdesignerdepot.com/uploads/2011/08/plusIcon.jpg)

One easy 45deg rotation will transform our plus icon into a handy close icon.

```text
.icon {
 -webkit-transform: rotate(45deg);
 -moz-transform: rotate(45deg);
 transform: rotate(45deg);
 }
```
![closeIcon](http://netdna.webdesignerdepot.com/uploads/2011/08/closeIcon.jpg)

Now  that our transformation is working correctly, we can add a transition  into the mix. Imagine you have a feature on your site to share the  current page through a variety of social networks. Clicking the **plus** icon will open the list of share options, and while the list is opening, the **plus** transitions into a **close**  icon through a subtle animation. The best implementation I’ve found for  this is on FontBook’s iPad app. Check out their implementation:

![FontBookiPad](http://netdna.webdesignerdepot.com/uploads/2011/08/FontBookiPad.jpg)

It’s  stellar. Let’s take a look at how to make this beauty come to life.  Start by using our plus icon created above. To animate it, simply add  the transition property into your icon. In our transition, we specify  the property (transform), the duration (0.2s), and finally what timing  function we want to use (linear).

```text
.icon {
 width: 20px;
 height: 20px;
 display: block;
 background: url('sprite.png') no-repeat 0 0;
 -webkit-transition: -webkit-transform 0.2s linear;
 -moz-transition: -moz-transform 0.2s linear;
 transition: transform 0.2s linear;
 cursor: pointer;
 }
```
Again, it’s that simple. Not only can we create new icons for  our library with only CSS, we can animate and give life to any  particular element!

## Using opacity for more variety

The  final piece of icon recycling comes to play in the form of the opacity  property. Duplicating your core icons for black and white will allow you  to generate an infinite number of shades / variants for use all over  your site or application.

A four-image variant (as seen below) of  the sprite above could easily be used to create a dozen times as many  icons, and by increasing or decreasing the opacity you can place them  wherever needed, and still have them look great.

![fullSpriteInverted](http://netdna.webdesignerdepot.com/uploads/2011/08/fullSpriteInverted.jpg)

## It’s time to go green: recycle with CSS

** **

As  CSS3 has gained traction, my copy of Photoshop CS5 has started to  gather dust, and for good reason! This technique of recycling your icons  allows you to continuously deploy new versions and variants to your  interfaces without having to open up source files and add cumbersome  icons to ever-expanding sprites.

Maintenance time goes down, and your time spent reading books like the *4 Hour Work Week* goes up! It’s all gold.

Of course the most obvious downside to all this is browser support, however, with the recent push by, well, *everyone* to use modern browsers, we will be able to take advantage of new and exciting progressive techniques. Feel free to [browse some examples](http://www.calebogden.com/examplerecycling-animating-icons-css/) of this technique.

***What are some other ways you’ve been able to recycle your website’s assets?***

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
