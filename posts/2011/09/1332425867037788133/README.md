# Performance tuning tricks for ASP.NET and IIS 7

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-09-29T08:29:00.000-07:00
- **Last updated:** 2014-10-03T00:34:32.912-07:00
- **Labels:** asp.net, IIS 7.0, tweaks, Web.config, Website performance
- **Original article:** [https://honeyvig.blogspot.com/2011/09/performance-tuning-tricks-for-aspnet.html](https://honeyvig.blogspot.com/2011/09/performance-tuning-tricks-for-aspnet.html)
- **Blogger post ID:** `1332425867037788133`

---

By taking advantage of these few tricks we can increase the  performance of any new or existing website without changing anything but  the web.config file.

The following XML snippets **must** be placed in the  section of the web.config.

## HTTP compression

You’ve always been able to perform HTTP compression in ASP.NET by using [third-party libraries](http://blowery.org/httpcompress/)  or own custom built ones. With IIS 7 you can now throw that away and  utilize the build-in compression available from the web.config. Add the  following line to enable HTTP compression:

By default, only text based content types are compressed.

### doDynamicCompression

Setting this attribute to true enables compression of dynamically  generated content such as pages, views, handlers. There really aren’t  any reasons not to enable this.

### doStaticCompression

This attribute allows you to decide whether or not you want static  files such as stylesheets and script files to be compressed. Images and  other non-text content types will not be compressed by default. This is  also something you want to enable.

### dynamicCompressionBeforeCache

If you do output caching from within your ASP.NET website, you can  tell IIS 7 to compress the output before putting it into cache. Only if  you do some custom output caching you might run into issues with setting  this to true. Try it and test it. If your website works with this  enabled, then you definitely want to keep it enabled.

### Tip

By default, only text based content types are compressed. That means  if you send application/x-javascript as content type, you should change  it to text/javascript. If you use some custom modules in your website,  then you might experience conflicts with the IIS 7 compression feature.

### Resources

- [Add new mime-types for compression](http://www.west-wind.com/weblog/posts/98538.aspx)

- [Configure HTTP compression in IIS 7 (Technet)](http://technet.microsoft.com/en-us/library/cc771003%28WS.10%29.aspx)

## Cache static files

To speed up the load time for the visitors, it is crucial that  everything that can be cached by the browser IS cached by the browser.  That includes static files such as images, stylesheets and script files.  By letting the browser cache all these files means it doesn’t need to  request them again for the duration of the cache period. That saves you  and your visitors a lot of bandwidth and makes the page load faster. A  well primed browser cache also triggers the *load* and *DOMContentLoaded* event sooner.

By adding this snippet to your web.config, all static files are cached in the browser for 1 year:

    

This setting sets the expiration date of the file one year in the  future. It does that by setting an HTTP header that instruct the browser  to add the file to its internal cache. If you hit F5 or ctrl-F5, the  browser will request the files no matter what the expiration is set to.

A major problem with client-side caching is if your static files  change before the cache expires. Then the visitor with the old version  in the cache won’t see the new file until she clears the browser cache  or hit F5. Therefore, this setting must be used with caution and  probably with a shorter expiration time. In part 2 of this series I’ll address this problem and provide a simple solution to it.

### Tip

Make sure that user sensitive information isn't cached on the  browser. It will then be available by anyone else using the same  browser.

### Resources

- [Client Cache  (iis.net)](http://www.iis.net/ConfigReference/system.webServer/staticContent/clientCache)

==============================================================

In this part we will focus on handling browser caching issues and  optimize the number of JavaScript and CSS files loaded from an ASP.NET  website. **NB!** All the code (a single .cs file of 125 lines) is included in the zip file at the bottom of this post.

## Browser caching

In part 1, we looked at how it was possible to set an expiration  header to any static file such as JavaScript and CSS files, so the  browser would cache them for a long time and thereby optimize both for  bandwidth and the number of requested files going from server to  browser.

The problem with setting a browser cache expiration date of i.e. a  JavaScript file to a year in the future becomes clear when you change  the file before it expires in your visitor’s browsers. They simply won’t  see the changes until they either clear their cache or hits F5  manually.

### Adding the version number

The only viable way to maintain a far-in-the-future expiration date  is to change the URL of the file when the file changes. So instead of  including script files like so:

…we really want to get a version number included in the *src* attribute, like so:

v_634174870689341736</strong>/global.js">

The problem with this is that ASP.NET doesn’t have any feature that  will inject a version number, so we have to create that our selves. It  is very simple to do so by looking at when the file was last changed and  then retrieve the ticks from that date. In the zip file below you’ll  find a method that does exactly that and it can be used like so:

">

The *BundleHelper.InsertFile* method is one you want to use for Stylesheets as well, like so:

" type="text/css" />

Ok, now all our JavaScript and stylesheet references have the version  number in the path. Next thing to look at is getting it working with  the updated non-existing path.

### The HTTP handler

To be able to serve the correct file even with the version number in  the path, we need to register an HTTP handler in the web.config’s   section like so:

The handler we just registered is called *FileBundleHandler*  and knows how to filter out the version number to find the right file.  It supports both .css and .js files. The handler also makes sure to both  output cache and browser cache correctly. Just add the *FileBundleHandler.cs* file from the zip file to your website and you are up and running.

Now the browser cache issue has been resolved by adding a version  number to the path of the included file and by adding an HTTP handler  that knows how to remove it again when serving the file.

## Bundle multiple files

Another common website performance issue is that there are many  JavaScript and CSS files included on a page. This scenario results in  the browser have to download a lot of extra files and that all slows  down the performance of a website. The solution to this is also very  simple when you’ve first completed the above steps to register the HTTP  handler in web.config and called the *BundleHelper.InsertFile* method when inserting JavaScript and CSS files.

### The folder structure convention

There are many ways of bundling files into a single request, like [Justin Etheredge](http://www.codethinked.com/)’s [Squisher](http://www.codethinked.com/post/2010/05/26/SquishIt-The-Friendly-ASPNET-JavaScript-and-CSS-Squisher.aspx). For this example I have chosen a convention based approach because that doesn’t require any code to implement.

Any given ASP.NET website might have a folder structure similar to this:

![Article image](http://madskristensen.net/image.axd?picture=2010%2f8%2ffolder-structure.png)

The folder convention supported in the *FileBundleHandler* lets you reference a folder instead of just a file. Both the HTTP handler and the *BundleHelper.InsertFile*  understand when a folder is referenced and automatically bundles all  the .js or .css files to a single response. So in order to bundle all  the files in a given folder, simply reference the folder name and add  the extension of the types of files you want bundled. Having the folder  structure above, you can add a bundle like so:

">

Notice that the file */scripts/common.js* doesn’t exist, but the folder */scripts/common*  does. By adding .js at the end, we tell the HTTP handler to look for  all files with the same file extension – in this case .js files. It  bundles all the files in alphabetical order and serve the as a single  response. For security reasons, the HTTP handler will only serve .css  and .js extensions.

## Minification

Since we are now running all JavaScript and stylesheet files in  bundles and through the HTTP handler, it makes sense to also look at the  content of the files to optimize even further.

For this example I’m using the [Microsoft Ajax Minifier](http://aspnet.codeplex.com/releases/view/40584)  (MAM), which is a single .dll file capable of minifying both JavaScript  and stylesheets. The MAM is my favorite JavaScript minifier since it  not only removes whitespace, it also rewrites variable and function  names and a lot of other things as well. For me it has proven a better  choice than the [YUI Compressor](http://developer.yahoo.com/yui/compressor/) and [Google Closure Compiler](http://code.google.com/closure/compiler/). The stylesheet minifier feature of MAM also looks very nice, but I have honestly never used it before except for this example.

Basically what MAM does is that it optimizes and removes unwanted  whitespace from both JavaScript and stylesheets. The HTTP handler makes  use of MAM for both single files and bundled ones, so you get full  benefit no matter your scenario.

## Summary

No matter if you use the website model, the web application model or  ASP.NET MVC you are now able to utilize the browser cache to the  fullest. Furthermore, by bundling your files using the folder convention  you can minimize the number of requests sent by the browser. Both  JavaScript and stylesheet files are also minified and optimized for even  smaller file sizes sent over the wire.

It's worth noticing that the output caching respects file changes and  therefore refreshes evertime changes are made to the JavaScript and CSS  files tunnelled through this code.

Following the techniques in part 1 combined with this example will  improve any website’s server-to-browser performance substantially.

## Implementation

- Download the zip file below and place the *AjaxMin.dll* in your bin folder.

- Then place the *FileBundleHandler.cs* in your *App_Code* folder if you use the website model – otherwise place it where ever it makes sense in your structure.

- Now register the HTTP handler in your web.config under the  section like so:

- The last thing you need is to start using the *BundleHelper.InsertFile* method on your pages for both JavaScript and stylesheets like so:

">

" type="text/css" />

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
