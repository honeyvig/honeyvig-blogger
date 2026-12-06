# Rich Typography On The Web: Techniques and Tools

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-11-02T23:29:09.248-08:00
- **Last updated:** 2026-11-02T23:29:09.248-08:00
- **Labels:** Design, Fonts, Techniques, Typography, Web Design
- **Original article:** [https://honeyvig.blogspot.com/2026/11/rich-typography-on-web-techniques-and.html](https://honeyvig.blogspot.com/2026/11/rich-typography-on-web-techniques-and.html)
- **Blogger post ID:** `4999205276921382048`

---

In addition to font stacks, we can replace the heading text with an image, embedded font, or bit of Flash? The methods described below are easier than they sound. And the end result is that the vast majority of users will see the beautiful typography you want them to see.

Let’s face it: Web-safe fonts are very limiting. Maybe a dozen fonts are out there that are widely enough adopted to be considered “Web safe,” and those ones aren’t exactly spectacular for much other than body type. Sure, Georgia, Arial or Times New Roman work just fine for the bulk of the text on your website, but what if you want something different for, let’s say, headings? Or pull quotes? What then?

You have a few options. Many people just opt for more elaborate [CSS font stacks](https://www.smashingmagazine.com/2009/09/22/complete-guide-to-css-font-stacks/), with their preferred fonts up front. But that still leaves a big chunk of your visitors seeing the same old Web-safe fonts.

Enter **dynamic text replacement**. In addition to font stacks, why not replace the heading text with an image, embedded font, or bit of Flash? The methods described below are easier than they sound. And the end result is that the vast majority of users will see the beautiful typography you want them to see. A word of warning, though: **don’t use dynamic text replacement for all of the text on your page**. All that would do is slow it down and frustrate your visitors. Instead, save it for headings, menu items, pull quotes and other small bits of text.

## 1. sIFR 2.0 

[sIFR](https://www.mikeindustries.com/blog/sifr/) (Scalable Inman Flash Replacement) was one of the first dynamic text replacement methods, developed in the spring of 2005. It uses JavaScript and Flash to convert any text you designate on a page to any typeface you choose and has been released as open source under the [CC-GNU LGPL license](https://creativecommons.org/choose/cc-lgpl), so it’s free for anyone to use.

[![sIFR 2.0](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7d1ebd4a-31d9-4273-a9bc-f54c69915e64/sifr2pic.jpg)](https://www.mikeindustries.com/blog/sifr/)

sIFR is fully accessible to screen readers, because it simply displays the original text if JavaScript or Flash isn’t enabled. And because of the way text is rendered, if your visitors zoom in using a browser’s text-zoom option, the replaced text will also zoom in (only when the page loads, though, not if they zoom in afterward).

### How sIFR Works 

While sIFR is a rather complex system, its basic concept is simple: JavaScript checks to see whether Flash is installed in your browser. If it isn’t (or if JavaScript isn’t installed), it stops there and the visitor sees your text in whatever font you’ve specified in your style sheet. If Flash is installed, then the JavaScript measures each element on the page that you’ve designated to be converted.

Once JavaScript has measured all the elements, it replaces each with a Flash movie that is the same size as the original element. The original text is passed into the Flash movie as a variable, then some ActionScript code in the Flash file draws the text in the typeface you’ve chosen and scales it to fill the area occupied by the Flash movie.

### Benefits of sIFR 

- Works with virtually any font

- Degrades gracefully in most instances to the original HTML or (X)HTML file if the person doesn’t have Flash or JavaScript installed

- Cross-browser and cross-platform compatible

- Because the original (X)HTML document remains unchanged, the SEO, accessibility and other concerns people usually have with Flash aren’t really issues

### Drawbacks/Disadvantages of sIFR

- Requires both JavaScript and Flash to be installed

- Will not be visible if a Flash ad blocker is used

- Firefox does not easily deselect sIFR text

## 2. P+C DTR (With Word-Wrapping and Inner Tags) 

[![sIFR 2.0](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7d1ebd4a-31d9-4273-a9bc-f54c69915e64/sifr2pic.jpg)](https://www.mikeindustries.com/blog/sifr/)

sIFR is fully accessible to screen readers, because it simply displays the original text if JavaScript or Flash isn’t enabled. And because of the way text is rendered, if your visitors zoom in using a browser’s text-zoom option, the replaced text will also zoom in (only when the page loads, though, not if they zoom in afterward).

### How sIFR Works 

While sIFR is a rather complex system, its basic concept is simple: JavaScript checks to see whether Flash is installed in your browser. If it isn’t (or if JavaScript isn’t installed), it stops there and the visitor sees your text in whatever font you’ve specified in your style sheet. If Flash is installed, then the JavaScript measures each element on the page that you’ve designated to be converted.

Once JavaScript has measured all the elements, it replaces each with a Flash movie that is the same size as the original element. The original text is passed into the Flash movie as a variable, then some ActionScript code in the Flash file draws the text in the typeface you’ve chosen and scales it to fill the area occupied by the Flash movie.

### Benefits of sIFR 

- Works with virtually any font

- Degrades gracefully in most instances to the original HTML or (X)HTML file if the person doesn’t have Flash or JavaScript installed

- Cross-browser and cross-platform compatible

- Because the original (X)HTML document remains unchanged, the SEO, accessibility and other concerns people usually have with Flash aren’t really issues

### Drawbacks/Disadvantages of sIFR 

- Requires both JavaScript and Flash to be installed

- Will not be visible if a Flash ad blocker is used

- Firefox does not easily deselect sIFR text

## 2. P+C DTR (With Word-Wrapping and Inner Tags) 

[P+C DTR (with word-wrapping and inner tags)](https://www.joaomak.net/util/dtr/) (the “P” and “C” standing for PHP and CSS) is a text replacement method that works with PHP and CSS rather than Flash or JavaScript. Considering that PHP is a server-side language, and every modern browser automatically supports CSS, this method has some advantages over those that use Flash or JavaScript. This version of P+C DTR is based on the [original P+C DTR method](https://artypapers.com/csshelppile/pcdtr/), but with the addition of word-wrapping and inner tags.

[![P+C DTR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b1c79162-5e28-40e5-ad0a-6e56dff7e55a/pcdtrpic.jpg)](https://www.joaomak.net/util/dtr/)

### How P+C DTR Works 

P+C DTR uses PHP’s output buffering functions to extract the heading text and give it an inline style that points to the script that replaces the text with an image. Therefore, the only requirement on the back end is that the host server supports [PHP image generation](https://br.php.net/manual/en/ref.image.php).

The CSS comes into play in designating the heading’s font color, size and background color. The styling for the heading is kept in a separate CSS file, but the file is called only once per browser session, so it doesn’t have a noticeable impact on page load time.

### Benefits of P+C DTR 

- Doesn’t require Flash or JavaScript

- Not affected by ad blockers

- Output is valid XHTML and CSS

### Drawbacks/Disadvantages of P+C DTR 

- Will not work if images are disabled in the browser

- headings have to be uniform throughout the website; you can’t have one style of heading on one page and another on a different page (unless you use a different style sheet for each page)

- Although it does seem possible to select the text in the headings, it is difficult to do so

## 3. Cufón 

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

Cufón was created as an sIFR alternative. It uses JavaScript to replace text, without Flash, making it more widely compatible than sIFR.

![Cufon](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/85cda506-5309-49e7-a6ed-abeb4ab41c11/cufonpic.jpg)

### How Cufón Works [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#how-cufón-works)

Using Cufón is a bit more involved than a lot of other DTR methods. You have to go through an extra step: converting whatever fonts you want to use to a format that Cufón can work with. An [automated tool](https://cufon.shoqolate.com/generate/) can do this, though, so technically it is not more complicated than the other methods.

Once you’ve converted the fonts, Cufón simply replaces the text in your browser with the font you’ve designated via the JavaScript. Activating Cufón is as simple as uploading the script and putting a couple of lines of code in the head of your document.

### Benefits of Cufón 

- Doesn’t require Flash

- Technically, it’s quite easy to use — even with the extra step of converting fonts

- In general, the embedded text can be copied and pasted in any application, but it doesn’t always work – e.g. there are problems in Chrome 3 and Firefox 3.5.2

- Because text is rendered using only JavaScript, it’s **quicker than many other methods**

- Degrades gracefully if JavaScript isn’t supported

### Drawbacks/Disadvantages of Cufón 

- Converts your text to image files, which means it’s not as accessible as plain (X)HTML

- Does not seem to work in IE8 unless the page is viewed in compatibility mode It *does* work in IE 8.

- Requires JavaScript

- Accessibility issues: Cufón wraps the text inside canvases and spans and so Because. Each. Word. Is. In. Its. Own. Span. Some. Screen. Readers. Will. Read. The. Text. Like. This.

- In Firefox, if CSS is disabled, a bizarre text duplication occurs

- Sometimes has problems with text selection

## 4. Typeface.js 

Typeface.js is a JavaScript-based dynamic text replacement method that embeds fonts on your page rather than converting them to images. This means that visitors are presented with a page that acts (and really is) like a regular HTML and CSS page.

![Typeface.js](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/055899cd-b9ff-4c8a-b832-fba4bf8eaceb/typefacejspic.jpg)

### How Typeface.js Works 

Whereas most of the methods mentioned so far either replace the text with Flash or turn the text into an image, Typeface.js styles text with an embedded font using JavaScript. So, your text stays as accessible as it was before, without the need for Flash.

Typeface.js uses the browser’s **vector drawing capabilities** to draw the text in your HTML documents. All modern browsers support this (Firefox, Opera and Safari use the <canvas> element and SVG, and Internet Explorer supports VML).

### Benefits of Typeface.js 

- Leaves the text on your page as text, making it more accessible

- Flash is not required

- Not affected by ad blockers

### Drawbacks/Disadvantages of Typeface.js 

- Copyright issues prevent many fonts from being embedded in this manner, so only free and open source fonts can be used

- Requires JavaScript

- A tool is available to convert OpenType and TrueType fonts to Typeface.js’s required format

- Font embedding causes larger page size and more HTTP requests

- Doesn’t work in Internet Explorer when images are disabled

## 5. Facelift v1.2 (FLIR) 

Facelift Image Replacement (FLIR) is another DTR alternative that uses PHP and JavaScript. Flir lets you replace any element (h1, h2, spans, etc.) with dynamically generated text and has extensive documentation available as well as a forum for getting help.

![FLIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/5a0d5fb0-573f-401f-8c85-f560acc54e76/flirpic.jpg)

### How FLIR Works [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#how-flir-works)

FLIR is relatively straightforward. JavaScript finds the parts of your page that need to be replaced. It then sends the text for each of those parts to a PHP script that generates an image with the desired fonts, and then it plugs them back in where they belong on the page.

### Benefits of FLIR [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#benefits-of-flir)

- Doesn’t require Flash

- Supports word wrapping, so long headers aren’t a problem

- Works with almost any font you choose

- Degrades gracefully if JavaScript is not available

### Drawbacks/Disadvantages of FLIR

- Requires JavaScript

- Text selection in Internet Explorer is virtually impossible

- Will not work if images are disabled

## 6. sIFR 3 

[sIFR 3](https://novemberborn.net/sifr3) is the newest version of sIFR. It’s currently in development, so bugs still need to be worked out. A number of new features have been added, and using sIFR is now easier.

[![sIFR 3](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/af98c856-a1b5-4db5-bed0-757ebc777888/sifr3pic.jpg)](https://novemberborn.net/sifr3)

### How sIFR 3 Works [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#how-sifr-3-works)

sIFR 3 works much like sIFR 2.0. It uses Flash and JavaScript to replace text on the page with a Flash movie, while retaining accessibility features.

### Benefits of sIFR 3

- Same benefits as sIFR 2, mentioned above

- Allows control of kerning, leading and line-height properties

- Has the ability to ignore specific elements during replacement

- Supports pixel fonts

- Allows the use of background images within the Flash file

### Drawbacks/Disadvantages of sIFR 3 

- Same drawbacks as sIFR 2, mentioned above

## 7. SIIR (Scalable Inline Image Replacement)

[SIIR](https://www.whaleofadive.com/misc/siir/about.php) is another technique that replaces your original text with an image file in whatever font you choose. It includes a caching program to reduce the load on your server from all of the dynamically generated content, and it also includes some accessibility features. SIIR works with virtually any TrueType font.

[![SIIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/682e9575-b674-4e16-a19f-9f59dc59e7bb/siirpic.jpg)](https://www.whaleofadive.com/misc/siir/about.php)

### How SIIR Works 

SIIR works like most other dynamic text replacement techniques that use images to replace the original text. A mixture of JavaScript and PHP code finds the individual elements that need to be replaced; it pulls text from the website to generate dynamic images in the desired font, and then inserts those images in place of the text.

### Benefits of SIIR 

- Can be used to generate text with any TrueType font

- Documentation is very thorough and easy to understand and includes explanations of modifications you can make

- Uses the `alt` attribute in images to display the original text if the browser has images turned off

- Does not require Flash

- Doesn’t detract from SEO, because the original text is still displayed in your code

### Drawbacks/Disadvantages of SIIR 

- Replaced text does not change when a user increases text size in their browser (but most browsers now use “zoom”, so this is less of a concern)

- Can be processor-intensive, though the caching does help

- Copying and pasting the text in Internet Explorer is not possible

## 8. sIFR Lite 

Based on the original sIFR technique, [sIFR Lite](https://www.allcrunchy.com/Web_Stuff/sIFR_lite/) is a simpler, more user-friendly technique. The result is much more light-weight than the original and entirely object-oriented. It has been tested on Safari, Firefox, Camino, IE and Opera.

[![sIFR Lite](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1328bc00-f9e8-47da-aa25-48213bf293db/sifrlitepic.jpg)](https://www.allcrunchy.com/Web_Stuff/sIFR_lite/)

### How sIFR Lite Works [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#how-sifr-lite-works)

Like sIFR, sIFR Lite uses a combination of Flash and JavaScript to replace the original text with a Flash file. JavaScript searches the page for elements that need to be replaced, then Flash scripts create the dynamic images, and JavaScript replaces the original text with the new Flash files.

### Benefits of sIFR Lite 

- Same as sIFR 2, mentioned above

- Much smaller file size than original sIFR (3.7 KB vs. 22 KB)

- Will automatically detect text color in your original file, which is an improvement over the original method that requires the developer to enter the color manually

### Drawbacks/Disadvantages of sIFR Lite 

- Same drawbacks as sIFR 2, mentioned above

- Uses tag names and classes instead of CSS selectors, which does affect usability (although it does make it faster and more maintainable)

## 9. Dynamic Text Replacement (DTR) 

This is the original [Dynamic Text Replacement](https://www.alistapart.com/articles/dynatext/) technique that appeared on A List Apart in June of 2004. It uses a combination of JavaScript and PHP to replace plain text on your page with a dynamically generated image. It is the precursor to all of the techniques discussed above. If it weren’t for this technique, many of the other ones may not have been developed. It should also be noted that the demo page for this method now redirects to the P+C DTR method mentioned above, so it seems that the original method is viewed as obsolete.

[![Dynamic Text Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e2b9e5d5-f766-4ff5-88d9-7cdf0996ff06/dtrpic.jpg)](https://www.alistapart.com/articles/dynatext/)

### How DTR Works 

A small PHP script generates and renders a PNG image whenever it’s requested by a JavaScript file. The JavaScript file is largely based on Peter-Paul Koch’s [JavaScript Image Replacement](https://www.quirksmode.org/dom/fir.html) method. Basically, once the HTML on a page has finished loading, a JavaScript file tests for image support, and if images are supported, it finds the elements that need to be replaced and sends them to the PHP script. Using it is fairly straightforward, and only a couple of lines of code need to be configured.

### Benefits of DTR

- Doesn’t require Flash

- If the font you’re replacing supports foreign characters, this method will work, even if the page is translated (e.g. through Google or another service)

### Drawbacks/Disadvantages of DTR 

- Requires images and JavaScript

- Text selection is difficult

- Method is obsolete, and so is not supported

## 10. PHP Image Replacement 

[PHP Image Replacement](https://www.xanthir.com/pir/) (also known as PIR) is based at least in part on the method originally outlined by A List Apart but modified to be used with jQuery for better control over the end images produced.

[![PHP Image Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0a3e138d-24b0-4537-aef1-c0f1a8015c28/pir.jpg)](https://www.xanthir.com/pir/)

### How PIR Works 

PHP Image Replacement uses a modified version of the PHP script from A List Apart to dynamically create the replacement images and then uses jQuery to dynamically replace pieces of the page text with images generated by the PHP script.

### Benefits of PIR 

- Claims to be the simplest script of this type currently available.

- Takes relevant information about background, size, color, etc. from the document itself.

- Very lightweight.

- Maintains accessibility and degrades gracefully.

### Drawbacks/Disadvantages of PIR 

- Requires JavaScript.

- Setup requires some basic PHP and JavaScript knowledge.

## 11. FontJazz 

[FontJazz](https://fontjazz.com/) is a JavaScript typography engine that works entirely on the client-side and requires no server-side processes. It works with any typeface.

[![FontJazz](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8755f13c-6a09-4e10-81c1-ef62cbbf2598/fontjazz.jpg)](https://fontjazz.com)

### How FontJazz Works 

FontJazz uses JavaScript to render headlines in the user’s browser, rather than as images on your site’s server.

### Benefits of FontJazz 

- Compatible with a wide variety of browsers, including IE5+, Firefox 2+ and Google Chrome.

- Uses only client-side scripting.

- Degrades gracefully, showing the original type if FontJazz isn’t supported.

- Works with any typeface.

- SEO friendly.

### Drawbacks/Disadvantages of FontJazz 

- Requires JavaScript.

- Doesn’t support kerning.

## 12. WordPress Plug-Ins For Dynamic Text Replacement [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#12-wordpress-plug-ins-for-dynamic-text-replacement)

A few WordPress plug-ins are available for some of the dynamic text replacement methods mentioned above, as well as two that are unique to WordPress. The biggest advantage of plug-ins is that less coding is usually required, and you’re less likely to run into bugs from conflicting scripts.

### Facelift Image Replacement (FLIR) for WordPress [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#facelift-image-replacement-flir-for-wordpress)

[![WP FLIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/64fa6a8b-b431-444b-a2b7-96caf4888f35/wpflirpic.jpg)](https://www.23systems.net/plugins/facelift-image-replacement-flir/)

[FLIR](https://www.23systems.net/plugins/facelift-image-replacement-flir/) for WordPress is still in development but is close to being completed. It works just like the FLIR method mentioned above. The main bug currently present is that automatic updates don’t always work. Almost all of the configuration for FLIR can be done from the admin panel, though you’ll still need to do some things manually (such as upload and configure fonts).

### WP sIFR 

![WP sIFR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/29f51e37-9908-41e4-adf2-0393378febb7/wpsifrpic.jpg)

WP sIFR works like sIFR 2.0. The only configuration you have to do is upload your SWF font file to the plug-in directory and activate the plug-in. All of the other configuration is done from within the WordPress admin panel.

### Benefits of sIFR Lite 

- Same as sIFR 2, mentioned above

- Much smaller file size than original sIFR (3.7 KB vs. 22 KB)

- Will automatically detect text color in your original file, which is an improvement over the original method that requires the developer to enter the color manually

### Drawbacks/Disadvantages of sIFR Lite 

- Same drawbacks as sIFR 2, mentioned above

- Uses tag names and classes instead of CSS selectors, which does affect usability (although it does make it faster and more maintainable)

## 9. Dynamic Text Replacement (DTR) 

This is the original [Dynamic Text Replacement](https://www.alistapart.com/articles/dynatext/) technique that appeared on A List Apart in June of 2004. It uses a combination of JavaScript and PHP to replace plain text on your page with a dynamically generated image. It is the precursor to all of the techniques discussed above. If it weren’t for this technique, many of the other ones may not have been developed. It should also be noted that the demo page for this method now redirects to the P+C DTR method mentioned above, so it seems that the original method is viewed as obsolete.

[![Dynamic Text Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e2b9e5d5-f766-4ff5-88d9-7cdf0996ff06/dtrpic.jpg)](https://www.alistapart.com/articles/dynatext/)

### How DTR Works 

A small PHP script generates and renders a PNG image whenever it’s requested by a JavaScript file. The JavaScript file is largely based on Peter-Paul Koch’s [JavaScript Image Replacement](https://www.quirksmode.org/dom/fir.html) method. Basically, once the HTML on a page has finished loading, a JavaScript file tests for image support, and if images are supported, it finds the elements that need to be replaced and sends them to the PHP script. Using it is fairly straightforward, and only a couple of lines of code need to be configured.

### Benefits of DTR 

- Doesn’t require Flash

- If the font you’re replacing supports foreign characters, this method will work, even if the page is translated (e.g. through Google or another service)

### Drawbacks/Disadvantages of DTR 

- Requires images and JavaScript

- Text selection is difficult

- Method is obsolete, and so is not supported

## 10. PHP Image Replacement 

[PHP Image Replacement](https://www.xanthir.com/pir/) (also known as PIR) is based at least in part on the method originally outlined by A List Apart but modified to be used with jQuery for better control over the end images produced.

[![PHP Image Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0a3e138d-24b0-4537-aef1-c0f1a8015c28/pir.jpg)](https://www.xanthir.com/pir/)

### How PIR Works 

PHP Image Replacement uses a modified version of the PHP script from A List Apart to dynamically create the replacement images and then uses jQuery to dynamically replace pieces of the page text with images generated by the PHP script.

### Benefits of PIR 

- Claims to be the simplest script of this type currently available.

- Takes relevant information about background, size, color, etc. from the document itself.

- Very lightweight.

- Maintains accessibility and degrades gracefully.

### Drawbacks/Disadvantages of PIR 

- Requires JavaScript.

- Setup requires some basic PHP and JavaScript knowledge.

## 11. FontJazz 

[FontJazz](https://fontjazz.com/) is a JavaScript typography engine that works entirely on the client-side and requires no server-side processes. It works with any typeface.

[![FontJazz](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8755f13c-6a09-4e10-81c1-ef62cbbf2598/fontjazz.jpg)](https://fontjazz.com)

### How FontJazz Works 

FontJazz uses JavaScript to render headlines in the user’s browser, rather than as images on your site’s server.

### Benefits of FontJazz 

- Compatible with a wide variety of browsers, including IE5+, Firefox 2+ and Google Chrome.

- Uses only client-side scripting.

- Degrades gracefully, showing the original type if FontJazz isn’t supported.

- Works with any typeface.

- SEO friendly.

### Drawbacks/Disadvantages of FontJazz [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#drawbacks-disadvantages-of-fontjazz-1)

- Requires JavaScript.

- Doesn’t support kerning.

## 12. WordPress Plug-Ins For Dynamic Text Replacement 

A few WordPress plug-ins are available for some of the dynamic text replacement methods mentioned above, as well as two that are unique to WordPress. The biggest advantage of plug-ins is that less coding is usually required, and you’re less likely to run into bugs from conflicting scripts.

### Facelift Image Replacement (FLIR) for WordPress 

[![WP FLIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/64fa6a8b-b431-444b-a2b7-96caf4888f35/wpflirpic.jpg)](https://www.23systems.net/plugins/facelift-image-replacement-flir/)

[FLIR](https://www.23systems.net/plugins/facelift-image-replacement-flir/) for WordPress is still in development but is close to being completed. It works just like the FLIR method mentioned above. The main bug currently present is that automatic updates don’t always work. Almost all of the configuration for FLIR can be done from the admin panel, though you’ll still need to do some things manually (such as upload and configure fonts).

### WP sIFR 

![WP sIFR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/29f51e37-9908-41e4-adf2-0393378febb7/wpsifrpic.jpg)

WP sIFR works like sIFR 2.0. The only configuration you have to do is upload your SWF font file to the plug-in directory and activate the plug-in. All of the other configuration is done from within the WordPress admin panel.

### WP-Cufon

![WP-Cufon](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/48305ddf-26c5-45bd-ae73-47aaf09e3dd3/wpcufonpic.jpg)

WP-Cufon lets you easily use Cufón on your WordPress website and it includes good documentation and regular updates. It also works just like Cufón, so you’ll still need to convert your fonts beforehand. Configuration is done directly in the admin panel in WordPress.

### AnyFont [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#anyfont)

![AnyFont](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/879c0380-5e4d-49ff-9e0f-f1a3684323e0/anyfontpic.jpg)

AnyFont uses custom fonts (TrueType or OpenType) to replace text in post titles, menu items, and pretty much anything else in your WordPress theme. It has a font manager that you use to easily upload new fonts from within WordPress; it has built-in style management; you can add shadows to your text; it includes cache management; and it uses SEO-compatible image replacements.

### Font Burner Control Panel 

![Font Burner Control Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/960621a7-97f3-4f70-a716-aa8825622fae/fontburnerpic.jpg)

The Font Burner Control Panel is a different technique for adding fonts to your website. Basically, it allows you to use any of the more than 1000 fonts available on Font Burner on your WordPress blog. All you have to do is upload the plug-in to your plug-ins folder, activate it and then configure it through the admin panel.

## 13. Font Embedding Options 

Embedding fonts is another option if you don’t want to use an image replacement technique. While you can upload fonts to your own server and use @font-face that way, it uses a lot more bandwidth and there can be intellectual property issues to deal with. The services below offer a great alternative by hosting fonts for you and serving them remotely. The advantage is, obviously, that you can have a rich embedding of commercial fonts in your designs; the drawback is that these services usually require membership and a monthly fee.

### Typotheque 

[![typotheque](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/183b0df5-2683-4429-b583-944400bf6e24/typotheque.jpg)](https://www.typotheque.com/webfonts)

[Typotheque](https://www.typotheque.com/webfonts) is a service that lets you use the @font-face rule in CSS. It works with fonts within the Typotheque collection, which currently consists of more than 25 typefaces. They have a free trial license available, as well as a variety of paid options.

### Kernest 

[![Kernest](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e611f33d-95a0-4c59-bf1a-d0ff0a7f302f/kernest.jpg)](https://www.kernest.com/)

[Kernest.com](https://www.kernest.com/) is another web service that takes advantage of the @font-face attribute in your CSS and serves fonts for you, saving bandwidth. They serve both free and commercial fonts. Pricing is based on the font(s) you choose.

### Typekit 

[![Typekit](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f11d321c-c34d-4600-9df0-da32e444cd18/typekit.jpg)](https://www.typekit.com/)

Together with various typographic foundries, [Typekit.com](https://www.typekit.com/) has developed a web-only font linking license that allows for rich font embedding in web design and also protects interests of type designers. Typekit uses jQuery and a subscription service to allow designers to embed non-standard, non-system-specific fonts into HTML-pages.

As other services, it uses the @font-face CSS property. The configuration takes place via the Typekit’s plattform; to use the fonts, designers just need to insert two JavaScript-snippets into their pages. The service offers a platform that hosts both free and commercial fonts and has various plans ranging from $24.99 per month to $49.99 per month. The service is in closed beta (October ). Developed by Jeffrey Veen.

## Dynamic Text Replacement Methods Compared 

Here’s a handy table that shows the features of each technique mentioned above:

MethodTechnology UsedFont Types SupportedImages?

sIFR 2.0Flash, JavaScriptNot specifiedNo, Flash

P+C DTRPHP, CSSNot specifiedYes

CufonJavaScriptMust be converted: TTF, OTF, PFB, PostScriptYes

Typeface.jsJavaScriptMust be converted: TrueType, OpenTypeYes

FLIRJavaScript, PHPNot specifiedYes

sIFR 3Flash, JavaScriptNot specifiedNo, Flash

SIIRJavaScript, PHPTrueTypeYes

sIFR LiteFlash, JavaScriptNot specifiedNo, Flash

DTRJavaScript, PHPOpenType, TrueTypeYes

PHP Image ReplacementJavaScript, PHP, jQueryAnyYes

FontJazzJavaScriptAnyYes (background)

AnyFontWordPress-OnlyTrueType, OpenTypeYes

Font Burner Control PanelWordPress-OnlyFont Burner Fonts OnlyYes

Typotheque@font-faceTypotheque Fonts OnlyNo

Kernest.com@font-faceKernest.com Fonts OnlyNo

Typekit@font-faceTypekit Fonts OnlyNo

### Further Resources: 

- Simplified Dynamic Text Replacement This article from CSS Tinderbox discusses Cufon and how to use it effectively.

- [Dynamic Image Replacement: Practical Techniques and Tools](https://www.hongkiat.com/blog/dynamic-image-replacement-practical-techniques-and-tools/) This article from HongKiat offers an overview of multiple methods of dynamically replacing text on your website.

- [Dynamic Text Replacement](https://www.netmag.co.uk/zine/javascript/dynamic-text-replacement) This article from .net magazine covers usage of sIFR.

- [Roundup of Font Embedding and Replacement Techniques](https://zomigi.com/blog/roundup-of-font-embedding-and-replacement-techniques/) An excellent roundup with information on a variety of techniques and scripts.

###

[P+C DTR (with word-wrapping and inner tags)](https://www.joaomak.net/util/dtr/) (the “P” and “C” standing for PHP and CSS) is a text replacement method that works with PHP and CSS rather than Flash or JavaScript. Considering that PHP is a server-side language, and every modern browser automatically supports CSS, this method has some advantages over those that use Flash or JavaScript. This version of P+C DTR is based on the [original P+C DTR method](https://artypapers.com/csshelppile/pcdtr/), but with the addition of word-wrapping and inner tags.

[![P+C DTR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b1c79162-5e28-40e5-ad0a-6e56dff7e55a/pcdtrpic.jpg)](https://www.joaomak.net/util/dtr/)

### How P+C DTR Works 

P+C DTR uses PHP’s output buffering functions to extract the heading text and give it an inline style that points to the script that replaces the text with an image. Therefore, the only requirement on the back end is that the host server supports [PHP image generation](https://br.php.net/manual/en/ref.image.php).

The CSS comes into play in designating the heading’s font color, size and background color. The styling for the heading is kept in a separate CSS file, but the file is called only once per browser session, so it doesn’t have a noticeable impact on page load time.

### Benefits of P+C DTR 

- Doesn’t require Flash or JavaScript

- Not affected by ad blockers

- Output is valid XHTML and CSS

### Drawbacks/Disadvantages of P+C DTR 

- Will not work if images are disabled in the browser

- headings have to be uniform throughout the website; you can’t have one style of heading on one page and another on a different page (unless you use a different style sheet for each page)

- Although it does seem possible to select the text in the headings, it is difficult to do so

## 3. Cufón 

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

Cufón was created as an sIFR alternative. It uses JavaScript to replace text, without Flash, making it more widely compatible than sIFR.

![Cufon](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/85cda506-5309-49e7-a6ed-abeb4ab41c11/cufonpic.jpg)

### How Cufón Works 

Using Cufón is a bit more involved than a lot of other DTR methods. You have to go through an extra step: converting whatever fonts you want to use to a format that Cufón can work with. An [automated tool](https://cufon.shoqolate.com/generate/) can do this, though, so technically it is not more complicated than the other methods.

Once you’ve converted the fonts, Cufón simply replaces the text in your browser with the font you’ve designated via the JavaScript. Activating Cufón is as simple as uploading the script and putting a couple of lines of code in the head of your document.

### Benefits of Cufón

- Doesn’t require Flash

- Technically, it’s quite easy to use — even with the extra step of converting fonts

- In general, the embedded text can be copied and pasted in any application, but it doesn’t always work – e.g. there are problems in Chrome 3 and Firefox 3.5.2

- Because text is rendered using only JavaScript, it’s **quicker than many other methods**

- Degrades gracefully if JavaScript isn’t supported

### Drawbacks/Disadvantages of Cufón 

- Converts your text to image files, which means it’s not as accessible as plain (X)HTML

- Does not seem to work in IE8 unless the page is viewed in compatibility mode It *does* work in IE 8.

- Requires JavaScript

- Accessibility issues: Cufón wraps the text inside canvases and spans and so Because. Each. Word. Is. In. Its. Own. Span. Some. Screen. Readers. Will. Read. The. Text. Like. This.

- In Firefox, if CSS is disabled, a bizarre text duplication occurs

- Sometimes has problems with text selection

## 4. Typeface.js 

Typeface.js is a JavaScript-based dynamic text replacement method that embeds fonts on your page rather than converting them to images. This means that visitors are presented with a page that acts (and really is) like a regular HTML and CSS page.

![Typeface.js](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/055899cd-b9ff-4c8a-b832-fba4bf8eaceb/typefacejspic.jpg)

### How Typeface.js Works 

Whereas most of the methods mentioned so far either replace the text with Flash or turn the text into an image, Typeface.js styles text with an embedded font using JavaScript. So, your text stays as accessible as it was before, without the need for Flash.

Typeface.js uses the browser’s **vector drawing capabilities** to draw the text in your HTML documents. All modern browsers support this (Firefox, Opera and Safari use the <canvas> element and SVG, and Internet Explorer supports VML).

### Benefits of Typeface.js 

- Leaves the text on your page as text, making it more accessible

- Flash is not required

- Not affected by ad blockers

### Drawbacks/Disadvantages of Typeface.js

- Copyright issues prevent many fonts from being embedded in this manner, so only free and open source fonts can be used

- Requires JavaScript

- A tool is available to convert OpenType and TrueType fonts to Typeface.js’s required format

- Font embedding causes larger page size and more HTTP requests

- Doesn’t work in Internet Explorer when images are disabled

## 5. Facelift v1.2 (FLIR) 

Facelift Image Replacement (FLIR) is another DTR alternative that uses PHP and JavaScript. Flir lets you replace any element (h1, h2, spans, etc.) with dynamically generated text and has extensive documentation available as well as a forum for getting help.

![FLIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/5a0d5fb0-573f-401f-8c85-f560acc54e76/flirpic.jpg)

### How FLIR Works 

FLIR is relatively straightforward. JavaScript finds the parts of your page that need to be replaced. It then sends the text for each of those parts to a PHP script that generates an image with the desired fonts, and then it plugs them back in where they belong on the page.

### Benefits of FLIR 

- Doesn’t require Flash

- Supports word wrapping, so long headers aren’t a problem

- Works with almost any font you choose

- Degrades gracefully if JavaScript is not available

### Drawbacks/Disadvantages of FLIR 

- Requires JavaScript

- Text selection in Internet Explorer is virtually impossible

- Will not work if images are disabled

## 6. sIFR 3 

[sIFR 3](https://novemberborn.net/sifr3) is the newest version of sIFR. It’s currently in development, so bugs still need to be worked out. A number of new features have been added, and using sIFR is now easier.

[![sIFR 3](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/af98c856-a1b5-4db5-bed0-757ebc777888/sifr3pic.jpg)](https://novemberborn.net/sifr3)

### How sIFR 3 Works 

sIFR 3 works much like sIFR 2.0. It uses Flash and JavaScript to replace text on the page with a Flash movie, while retaining accessibility features.

### Benefits of sIFR 3 

- Same benefits as sIFR 2, mentioned above

- Allows control of kerning, leading and line-height properties

- Has the ability to ignore specific elements during replacement

- Supports pixel fonts

- Allows the use of background images within the Flash file

### Drawbacks/Disadvantages of sIFR 3 

- Same drawbacks as sIFR 2, mentioned above

## 7. SIIR (Scalable Inline Image Replacement) 

[SIIR](https://www.whaleofadive.com/misc/siir/about.php) is another technique that replaces your original text with an image file in whatever font you choose. It includes a caching program to reduce the load on your server from all of the dynamically generated content, and it also includes some accessibility features. SIIR works with virtually any TrueType font.

[![SIIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/682e9575-b674-4e16-a19f-9f59dc59e7bb/siirpic.jpg)](https://www.whaleofadive.com/misc/siir/about.php)

### How SIIR Works

SIIR works like most other dynamic text replacement techniques that use images to replace the original text. A mixture of JavaScript and PHP code finds the individual elements that need to be replaced; it pulls text from the website to generate dynamic images in the desired font, and then inserts those images in place of the text.

### Benefits of SIIR

- Can be used to generate text with any TrueType font

- Documentation is very thorough and easy to understand and includes explanations of modifications you can make

- Uses the `alt` attribute in images to display the original text if the browser has images turned off

- Does not require Flash

- Doesn’t detract from SEO, because the original text is still displayed in your code

### Drawbacks/Disadvantages of SIIR 

- Replaced text does not change when a user increases text size in their browser (but most browsers now use “zoom”, so this is less of a concern)

- Can be processor-intensive, though the caching does help

- Copying and pasting the text in Internet Explorer is not possible

## 8. sIFR Lite 

Based on the original sIFR technique, [sIFR Lite](https://www.allcrunchy.com/Web_Stuff/sIFR_lite/) is a simpler, more user-friendly technique. The result is much more light-weight than the original and entirely object-oriented. It has been tested on Safari, Firefox, Camino, IE and Opera.

[![sIFR Lite](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1328bc00-f9e8-47da-aa25-48213bf293db/sifrlitepic.jpg)](https://www.allcrunchy.com/Web_Stuff/sIFR_lite/)

### How sIFR Lite Works 

Like sIFR, sIFR Lite uses a combination of Flash and JavaScript to replace the original text with a Flash file. JavaScript searches the page for elements that need to be replaced, then Flash scripts create the dynamic images, and JavaScript replaces the original text with the new Flash files.

### Benefits of sIFR Lite 

- Same as sIFR 2, mentioned above

- Much smaller file size than original sIFR (3.7 KB vs. 22 KB)

- Will automatically detect text color in your original file, which is an improvement over the original method that requires the developer to enter the color manually

### Drawbacks/Disadvantages of sIFR Lite 

- Same drawbacks as sIFR 2, mentioned above

- Uses tag names and classes instead of CSS selectors, which does affect usability (although it does make it faster and more maintainable)

## 9. Dynamic Text Replacement (DTR) 

This is the original [Dynamic Text Replacement](https://www.alistapart.com/articles/dynatext/) technique that appeared on A List Apart in June of 2004. It uses a combination of JavaScript and PHP to replace plain text on your page with a dynamically generated image. It is the precursor to all of the techniques discussed above. If it weren’t for this technique, many of the other ones may not have been developed. It should also be noted that the demo page for this method now redirects to the P+C DTR method mentioned above, so it seems that the original method is viewed as obsolete.

[![Dynamic Text Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e2b9e5d5-f766-4ff5-88d9-7cdf0996ff06/dtrpic.jpg)](https://www.alistapart.com/articles/dynatext/)

### How DTR Works 

A small PHP script generates and renders a PNG image whenever it’s requested by a JavaScript file. The JavaScript file is largely based on Peter-Paul Koch’s [JavaScript Image Replacement](https://www.quirksmode.org/dom/fir.html) method. Basically, once the HTML on a page has finished loading, a JavaScript file tests for image support, and if images are supported, it finds the elements that need to be replaced and sends them to the PHP script. Using it is fairly straightforward, and only a couple of lines of code need to be configured.

### Benefits of DTR 

- Doesn’t require Flash

- If the font you’re replacing supports foreign characters, this method will work, even if the page is translated (e.g. through Google or another service)

### Drawbacks/Disadvantages of DTR 

- Requires images and JavaScript

- Text selection is difficult

- Method is obsolete, and so is not supported

## 10. PHP Image Replacement 

[PHP Image Replacement](https://www.xanthir.com/pir/) (also known as PIR) is based at least in part on the method originally outlined by A List Apart but modified to be used with jQuery for better control over the end images produced.

[![PHP Image Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0a3e138d-24b0-4537-aef1-c0f1a8015c28/pir.jpg)](https://www.xanthir.com/pir/)

### How PIR Works 

PHP Image Replacement uses a modified version of the PHP script from A List Apart to dynamically create the replacement images and then uses jQuery to dynamically replace pieces of the page text with images generated by the PHP script.

### Benefits of PIR 

- Claims to be the simplest script of this type currently available.

- Takes relevant information about background, size, color, etc. from the document itself.

- Very lightweight.

- Maintains accessibility and degrades gracefully.

### Drawbacks/Disadvantages of PIR 

- Requires JavaScript.

- Setup requires some basic PHP and JavaScript knowledge.

## 11. FontJazz 

[FontJazz](https://fontjazz.com/) is a JavaScript typography engine that works entirely on the client-side and requires no server-side processes. It works with any typeface.

[![FontJazz](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8755f13c-6a09-4e10-81c1-ef62cbbf2598/fontjazz.jpg)](https://fontjazz.com)

### How FontJazz Works 

FontJazz uses JavaScript to render headlines in the user’s browser, rather than as images on your site’s server.

### Benefits of FontJazz 

- Compatible with a wide variety of browsers, including IE5+, Firefox 2+ and Google Chrome.

- Uses only client-side scripting.

- Degrades gracefully, showing the original type if FontJazz isn’t supported.

- Works with any typeface.

- SEO friendly.

### Drawbacks/Disadvantages of FontJazz 

- Requires JavaScript.

- Doesn’t support kerning.

## 12. WordPress Plug-Ins For Dynamic Text Replacement 

A few WordPress plug-ins are available for some of the dynamic text replacement methods mentioned above, as well as two that are unique to WordPress. The biggest advantage of plug-ins is that less coding is usually required, and you’re less likely to run into bugs from conflicting scripts.

### Facelift Image Replacement (FLIR) for WordPress 

[![WP FLIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/64fa6a8b-b431-444b-a2b7-96caf4888f35/wpflirpic.jpg)](https://www.23systems.net/plugins/facelift-image-replacement-flir/)

[FLIR](https://www.23systems.net/plugins/facelift-image-replacement-flir/) for WordPress is still in development but is close to being completed. It works just like the FLIR method mentioned above. The main bug currently present is that automatic updates don’t always work. Almost all of the configuration for FLIR can be done from the admin panel, though you’ll still need to do some things manually (such as upload and configure fonts).

### WP sIFR 

![WP sIFR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/29f51e37-9908-41e4-adf2-0393378febb7/wpsifrpic.jpg)

WP sIFR works like sIFR 2.0. The only configuration you have to do is upload your SWF font file to the plug-in directory and activate the plug-in. All of the other configuration is done from within the WordPress admin panel.

### Benefits of sIFR Lite

- Same as sIFR 2, mentioned above

- Much smaller file size than original sIFR (3.7 KB vs. 22 KB)

- Will automatically detect text color in your original file, which is an improvement over the original method that requires the developer to enter the color manually

### Drawbacks/Disadvantages of sIFR Lite 

- Same drawbacks as sIFR 2, mentioned above

- Uses tag names and classes instead of CSS selectors, which does affect usability (although it does make it faster and more maintainable)

## 9. Dynamic Text Replacement (DTR)

This is the original [Dynamic Text Replacement](https://www.alistapart.com/articles/dynatext/) technique that appeared on A List Apart in June of 2004. It uses a combination of JavaScript and PHP to replace plain text on your page with a dynamically generated image. It is the precursor to all of the techniques discussed above. If it weren’t for this technique, many of the other ones may not have been developed. It should also be noted that the demo page for this method now redirects to the P+C DTR method mentioned above, so it seems that the original method is viewed as obsolete.

[![Dynamic Text Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e2b9e5d5-f766-4ff5-88d9-7cdf0996ff06/dtrpic.jpg)](https://www.alistapart.com/articles/dynatext/)

### How DTR Works 

A small PHP script generates and renders a PNG image whenever it’s requested by a JavaScript file. The JavaScript file is largely based on Peter-Paul Koch’s [JavaScript Image Replacement](https://www.quirksmode.org/dom/fir.html) method. Basically, once the HTML on a page has finished loading, a JavaScript file tests for image support, and if images are supported, it finds the elements that need to be replaced and sends them to the PHP script. Using it is fairly straightforward, and only a couple of lines of code need to be configured.

### Benefits of DTR 

- Doesn’t require Flash

- If the font you’re replacing supports foreign characters, this method will work, even if the page is translated (e.g. through Google or another service)

### Drawbacks/Disadvantages of DTR 

- Requires images and JavaScript

- Text selection is difficult

- Method is obsolete, and so is not supported

## 10. PHP Image Replacement 

[PHP Image Replacement](https://www.xanthir.com/pir/) (also known as PIR) is based at least in part on the method originally outlined by A List Apart but modified to be used with jQuery for better control over the end images produced.

[![PHP Image Replacement](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0a3e138d-24b0-4537-aef1-c0f1a8015c28/pir.jpg)](https://www.xanthir.com/pir/)

### How PIR Works 

PHP Image Replacement uses a modified version of the PHP script from A List Apart to dynamically create the replacement images and then uses jQuery to dynamically replace pieces of the page text with images generated by the PHP script.

### Benefits of PIR 

- Claims to be the simplest script of this type currently available.

- Takes relevant information about background, size, color, etc. from the document itself.

- Very lightweight.

- Maintains accessibility and degrades gracefully.

### Drawbacks/Disadvantages of PIR 

- Requires JavaScript.

- Setup requires some basic PHP and JavaScript knowledge.

## 11. FontJazz 

[FontJazz](https://fontjazz.com/) is a JavaScript typography engine that works entirely on the client-side and requires no server-side processes. It works with any typeface.

[![FontJazz](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8755f13c-6a09-4e10-81c1-ef62cbbf2598/fontjazz.jpg)](https://fontjazz.com)

### How FontJazz Works [#](https://www.smashingmagazine.com/2009/10/rich-typography-on-the-web-techniques-and-tools/#how-fontjazz-works-1)

FontJazz uses JavaScript to render headlines in the user’s browser, rather than as images on your site’s server.

### Benefits of FontJazz 

- Compatible with a wide variety of browsers, including IE5+, Firefox 2+ and Google Chrome.

- Uses only client-side scripting.

- Degrades gracefully, showing the original type if FontJazz isn’t supported.

- Works with any typeface.

- SEO friendly.

### Drawbacks/Disadvantages of FontJazz 

- Requires JavaScript.

- Doesn’t support kerning.

## 12. WordPress Plug-Ins For Dynamic Text Replacement

A few WordPress plug-ins are available for some of the dynamic text replacement methods mentioned above, as well as two that are unique to WordPress. The biggest advantage of plug-ins is that less coding is usually required, and you’re less likely to run into bugs from conflicting scripts.

### Facelift Image Replacement (FLIR) for WordPress 

[![WP FLIR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/64fa6a8b-b431-444b-a2b7-96caf4888f35/wpflirpic.jpg)](https://www.23systems.net/plugins/facelift-image-replacement-flir/)

[FLIR](https://www.23systems.net/plugins/facelift-image-replacement-flir/) for WordPress is still in development but is close to being completed. It works just like the FLIR method mentioned above. The main bug currently present is that automatic updates don’t always work. Almost all of the configuration for FLIR can be done from the admin panel, though you’ll still need to do some things manually (such as upload and configure fonts).

### WP sIFR 

![WP sIFR](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/29f51e37-9908-41e4-adf2-0393378febb7/wpsifrpic.jpg)

WP sIFR works like sIFR 2.0. The only configuration you have to do is upload your SWF font file to the plug-in directory and activate the plug-in. All of the other configuration is done from within the WordPress admin panel.

### WP-Cufon 

![WP-Cufon](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/48305ddf-26c5-45bd-ae73-47aaf09e3dd3/wpcufonpic.jpg)

WP-Cufon lets you easily use Cufón on your WordPress website and it includes good documentation and regular updates. It also works just like Cufón, so you’ll still need to convert your fonts beforehand. Configuration is done directly in the admin panel in WordPress.

### AnyFont 

![AnyFont](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/879c0380-5e4d-49ff-9e0f-f1a3684323e0/anyfontpic.jpg)

AnyFont uses custom fonts (TrueType or OpenType) to replace text in post titles, menu items, and pretty much anything else in your WordPress theme. It has a font manager that you use to easily upload new fonts from within WordPress; it has built-in style management; you can add shadows to your text; it includes cache management; and it uses SEO-compatible image replacements.

### Font Burner Control Panel 

![Font Burner Control Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/960621a7-97f3-4f70-a716-aa8825622fae/fontburnerpic.jpg)

The Font Burner Control Panel is a different technique for adding fonts to your website. Basically, it allows you to use any of the more than 1000 fonts available on Font Burner on your WordPress blog. All you have to do is upload the plug-in to your plug-ins folder, activate it and then configure it through the admin panel.

## 13. Font Embedding Options 

Embedding fonts is another option if you don’t want to use an image replacement technique. While you can upload fonts to your own server and use @font-face that way, it uses a lot more bandwidth and there can be intellectual property issues to deal with. The services below offer a great alternative by hosting fonts for you and serving them remotely. The advantage is, obviously, that you can have a rich embedding of commercial fonts in your designs; the drawback is that these services usually require membership and a monthly fee.

### Typotheque 

[![typotheque](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/183b0df5-2683-4429-b583-944400bf6e24/typotheque.jpg)](https://www.typotheque.com/webfonts)

[Typotheque](https://www.typotheque.com/webfonts) is a service that lets you use the @font-face rule in CSS. It works with fonts within the Typotheque collection, which currently consists of more than 25 typefaces. They have a free trial license available, as well as a variety of paid options.

### Kernest 

[![Kernest](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e611f33d-95a0-4c59-bf1a-d0ff0a7f302f/kernest.jpg)](https://www.kernest.com/)

[Kernest.com](https://www.kernest.com/) is another web service that takes advantage of the @font-face attribute in your CSS and serves fonts for you, saving bandwidth. They serve both free and commercial fonts. Pricing is based on the font(s) you choose.

### Typekit 

[![Typekit](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f11d321c-c34d-4600-9df0-da32e444cd18/typekit.jpg)](https://www.typekit.com/)

Together with various typographic foundries, [Typekit.com](https://www.typekit.com/) has developed a web-only font linking license that allows for rich font embedding in web design and also protects interests of type designers. Typekit uses jQuery and a subscription service to allow designers to embed non-standard, non-system-specific fonts into HTML-pages.

As other services, it uses the @font-face CSS property. The configuration takes place via the Typekit’s plattform; to use the fonts, designers just need to insert two JavaScript-snippets into their pages. The service offers a platform that hosts both free and commercial fonts and has various plans ranging from $24.99 per month to $49.99 per month. The service is in closed beta (October ). Developed by Jeffrey Veen.

## Dynamic Text Replacement Methods Compared 

Here’s a handy table that shows the features of each technique mentioned above:

MethodTechnology UsedFont Types SupportedImages?

sIFR 2.0Flash, JavaScriptNot specifiedNo, Flash

P+C DTRPHP, CSSNot specifiedYes

CufonJavaScriptMust be converted: TTF, OTF, PFB, PostScriptYes

Typeface.jsJavaScriptMust be converted: TrueType, OpenTypeYes

FLIRJavaScript, PHPNot specifiedYes

sIFR 3Flash, JavaScriptNot specifiedNo, Flash

SIIRJavaScript, PHPTrueTypeYes

sIFR LiteFlash, JavaScriptNot specifiedNo, Flash

DTRJavaScript, PHPOpenType, TrueTypeYes

PHP Image ReplacementJavaScript, PHP, jQueryAnyYes

FontJazzJavaScriptAnyYes (background)

AnyFontWordPress-OnlyTrueType, OpenTypeYes

Font Burner Control PanelWordPress-OnlyFont Burner Fonts OnlyYes

Typotheque@font-faceTypotheque Fonts OnlyNo

Kernest.com@font-faceKernest.com Fonts OnlyNo

Typekit@font-faceTypekit Fonts OnlyNo

### Further Resources: 

- Simplified Dynamic Text Replacement This article from CSS Tinderbox discusses Cufon and how to use it effectively.

- [Dynamic Image Replacement: Practical Techniques and Tools](https://www.hongkiat.com/blog/dynamic-image-replacement-practical-techniques-and-tools/) This article from HongKiat offers an overview of multiple methods of dynamically replacing text on your website.

- [Dynamic Text Replacement](https://www.netmag.co.uk/zine/javascript/dynamic-text-replacement) This article from .net magazine covers usage of sIFR.

- [Roundup of Font Embedding and Replacement Techniques](https://zomigi.com/blog/roundup-of-font-embedding-and-replacement-techniques/) An excellent roundup with information on a variety of techniques and scripts.

###

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
