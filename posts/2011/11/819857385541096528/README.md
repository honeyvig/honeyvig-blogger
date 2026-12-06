# Transparent CSS Sprites

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-09T08:11:00.000-08:00
- **Last updated:** 2014-10-13T07:06:38.010-07:00
- **Labels:** CSS
- **Original article:** [https://honeyvig.blogspot.com/2011/11/transparent-css-sprites.html](https://honeyvig.blogspot.com/2011/11/transparent-css-sprites.html)
- **Blogger post ID:** `819857385541096528`

---

One of the most useful front-end development techniques of recent  years is the humble “CSS Sprites”. The technique was popularised by Dave  Shea on A List Apart in 2004 with his article [CSS Sprites: Image Slicing’s Kiss of Death](http://www.alistapart.com/articles/sprites).  CSS Sprites are a relatively simple technique once you understand the  fundamentals and it can be applied in all manner of ways. A common use  is for a graphic intensive navigation, but it can also be useful for  buttons or even styling headings with the corporate font.

Sprites are simply a collection of images which are merged together to create a single file. You then use CSS, changing the `background-position`  the image, to display the correct part of the image you need. I often  use the analogy of a large object passing a window — you only see what  is within the frame.

Over the last couple of years CSS Sprites has been one of the most  widely adopted CSS-related techniques. Popularised by the Yahoo’s  research and documentation around [speeding up your website](http://developer.yahoo.com/performance/), many high profile websites implement the technique, including Google and Amazon. There are numerous tutorials which help you get to grips with the techniques and [sprite generators](http://spritegen.website-performance.org/) which help you create the graphics themselves.

### The Benefits and Potential Problems

CSS Sprites have become a de-facto way of improving the speed of your  website or web application. Merging multiple images in to a single file  can quickly reduce the number of HTTP requests needed on a typical  website. Most browsers only allow for two concurrent connections to a  single domain so although individual files can be large, the overall  request and response times are considerably lower. Combining images with  similar hues also means the colour and compression information is only  need once, instead of per file, which can mean an overall reduced file  size when compared to the files individually.

The benefits of reduced file size and HTTP requests are often  publicised, but potential problems are rarely ever discussed. One of the  main techinical issues with CSS Sprites is memory usage which is  explained in the article “To Sprite Or Not To Sprite”. Another issue is the maintenance of the sprites, the images and the CSS, both of which can become rather complicated.

### A Technological Solution

A common practice in solving slow-down in computing seems to simply **throw in more hardware**.  We all know hardware prices are dropping all the time, so this seems  like a reasonable solution. However, I feel there is a fundamental flaw  with this philosophy and ingrained mentality. Developers have access to  more computing power and as such they code their applications to be  handled in these environments. With each new feature the application  becomes slower and slower, but this problem has already has a solution —  upgrade your hardware. *This is an endless cycle*.

Many of the user interfaces people come across today are on the Web.  This means the user has to download most of the related material  (images, CSS, JavaScript) before interacting with the content, so the  same philosophy must be applied to the Web. Websites, or more recently  web applications, are becoming more complex, even replacing many desktop  applications, therefore the user must first download more and more  information before beginning their experience.

Although file sizes required to view a website have increased  dramatically over recent years, more and more people are upgrading their  Internet connections, with broadband becoming the norm in many  countries. This cycle conforms to the hardware upgrade philosophy and in  theory should negate any potential user experience problems.

However, web developers are falling in to the same trap which many  application developers have before. As layouts become more complex, more  images are required and so the developer creates more images —  even if  they are sprites. This seems like a reasonable assertion, but it  doesn’t mean it is the best solution.

### A Twist on the Technique

Due to the limitations of the Web, there have been many inventive  solutions to problems. But the Web isn’t the only place where there can  be very tight limitations. Innovation strives on limitation. A great  example of this was in the iconic game [Super Mario Brothers where the bushes were just recoloured clouds](http://www.neogaf.com/forum/showpost.php?p=9490699&postcount=70).

This very simple but extremely effective implementation made me think  about how to reuse common interface elements, trick the user to believe  something the same is different!

Now on to the twist, this idea is to **create a transparent sprite** allowing the `background-color` to show through. If you are familiar with CSS Sprites, you should be able to grasp this twist relatively easily.

Simply, an image with a transparent “knocked-out” transparent center  is placed over a background colour. Changing the background colour  changes the appearance of the element. The only thing you need to pay  attention to is that the colour surrounding the transparent part of the  image matches the background in which you are using the techinque. This  stops the background colour bleeding in to other parts of your image.

Anyway, this technique is much easier to understand in an example…

### Example

The following example is only made up of three images. One for all  the font samples, one image for both sets of droplets, including hover  and active states, and one for the all buttons.

- [Black](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=000000)

- [Grey](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=c4c4c4)

- [Red](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=ea1d22)

- [Green](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=309721)

- [Blue](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=005aa9)

Font examples

- [Add](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Update](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Delete](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Enable](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Disable](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Black](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=000000)

- [Grey](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=c4c4c4)

- [Red](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=ea1d22)

- [Green](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=309721)

- [Blue](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/?hex=005aa9)

#### The Images

**Fonts**

The font image contains transparent typefaces on a white background, meaning they aren’t viewable on a white background. [Save the file from the example](http://coding.smashingmagazine.com/wp-content/uploads/2010/01/transparent-sprite-fonts.png), open it in your favourite graphics editor and you will see the transparent typefaces.

**Drops**

The drops image is used on the example  above as the colour picker. A single graphic containing the gradient  drop on the two different backgrounds, so the `background-color`  is masked out correctly. The image contains all three states used in  modern interactive interfaces — static, hover/focus, pressed/active.

**Button**

The button technique is the most flexible  and probably most useful way to use this technique. A simple sprite  image containing two states — static and hover/focus — which is then  placed over text to create the button. Simply adding a `background-color` will make every use of this button the same style across your application or website.

Below is some CSS which styles simple fixed width buttons with a grey  background colour, but also has two different treatments, “warning” and  “go”, which have red and green background colours respectively.

```text
a.button {
  display: block;
  width: 80px; height: 30px;
  margin: 0 20px;
  font-size: 14px; line-height: 30px; color: #fff;
  text-align: center; text-decoration: none;
  background: #4a4a4a url(button.png) no-repeat 0 0;
}
a.button:hover,
a.button:focus,
a.button:active {
  background-position: 0 -40px;
}
a.button.warning {
  background-color: #ea1d22;
}
a.button.go {
  background-color: #309721;
}

```
The CSS above produces the following buttons:

- [Normal](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Button](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Continue](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Go!](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

- [Stop!](http://coding.smashingmagazine.com/2010/10/31/transparent-css-sprites/#)

### Conclusion

This techinque could be useful when providing a range of themes for a  website. You could create one set of buttons and icons then add the  background colour which best suits the selected theme.

Although this technique will never be as broadly useful as the  original CSS Sprites, the idea can be useful for websites which allow  user theming. The technique could also be used when creating HTML  mockups, allowing you to easily update colours based on client feedback.

The main benefit this technique has is that it reduces the number of  HTTP requests. But it also reduces browser memory usage compared with  what would be needed if you created a larger sprite to handle all the  colours you need.

I would like to mention one caveat though, IE6, because it does not  natively support transparent PNGs. There are PNG fixes, but none1 of these support `background-position`  which is needed if you are using this technique with CSS sprites, such  as with the buttons and droplets above. However, you could provide a  slightly less optimal experience using GIFs instead.

1. The [IE PNG Fix from TwinHelix](http://www.twinhelix.com/css/iepngfix/) *does* include support for `background-position`, but the solution requires JavaScript.

#### Further Resources

If you are interested in any aspect of CSS Sprites, check out the following extra resources.

- [Fast Rollovers Without Preload](http://wellstyled.com/css-nopreload-rollovers.html) – the initial inspiration for CSS Sprites.

- [SpriteMe](http://spriteme.org/) – a bookmarklet to generate sprites based on an existing website.

Below are a list of links used within the article:

- [CSS Sprites: Image Slicing’s Kiss of Death](http://www.alistapart.com/articles/sprites) – the A List Apart article by Dave Shea.

- [Yahoo! Performance Guideliness](http://developer.yahoo.com/performance/) – best practices, tools and research from Yahoo!

- [CSS Sprite Generator](http://spritegen.website-performance.org/) – a tool to help you create your sprites by Ed Eliot.

- [To Sprite Or Not To Sprite](http://blog.vlad1.com/2009/06/22/to-sprite-or-not-to-sprite/) – an article about some potential system performance caveats with sprites.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
