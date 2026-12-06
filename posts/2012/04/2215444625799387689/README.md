# Tools for concatenating and minifying CSS and JavaScript files in different development environments

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-04-21T01:48:00.002-07:00
- **Last updated:** 2014-10-03T05:37:17.902-07:00
- **Labels:** .NET, Accessibility, asp, asp.net
- **Original article:** [https://honeyvig.blogspot.com/2012/04/tools-for-concatenating-and-minifying.html](https://honeyvig.blogspot.com/2012/04/tools-for-concatenating-and-minifying.html)
- **Blogger post ID:** `2215444625799387689`

---

I wanted to put together a good list of tools and approaches to  concatenate and minify CSS and JavaScript files in different developing  environments.

Based on my own experience and research, and the replies when I asked  around what others use, I have listed suggested solutions below:

## PHP

[Minify](http://code.google.com/p/minify/)
Minify combines multiple CSS or JavaScript files, removes  unnecessary whitespace and comments, and serves them with gzip encoding  and optimal client-side cache headers.
[Combine](http://rakaz.nl/code/combine)
PHP script combined with URL rewriting to concatenate and compress CSS and JavaScript files.
[SmartOptimizer](http://farhadi.ir/works/smartoptimizer)
A PHP library that enhances your website performance by optimizing  the front end using techniques such as minifying, compression, caching,  concatenation and embedding. All the work is done on the fly on demand.
[CSSTidy](http://csstidy.sourceforge.net/)
Compression of CSS files. *Note: no support for JavaScript files.*
[JSMin+](http://crisp.tweakblogs.net/blog/1665/a-new-javascript-minifier-jsmin+.html)
PHP-based and it parses the JavaScript. *Note: no support for CSS files.*
[CSScaffold](http://github.com/anthonyshort/csscaffold)

Compresses, caches and gzips CSS on-the-fly. *Note: no support for JavaScript files.*
[CSS-JS-Booster](http://github.com/Schepp/CSS-JS-Booster)
Concats, minifies and gzips CSS and JavaScript files.
[CSS Crush](http://the-echoplex.net/csscrush/)
Concats and minifies CSS files.
## Django

[Django Static Management](http://github.com/bradleywright/django-static-management)
Intended as an easy way to manage multiple static text assets (CSS and Javascript) in a Django projects.
[Django compressor](http://github.com/mintchaos/django_compressor)
Compresses linked and inline javascript or CSS into a single cached file.
[django-compress](http://github.com/pelme/django-compress)
django-compress provides an automated system for compressing CSS and JavaScript files. *Note: Doesn’t support concatenation of files.*.
[Deploying compacted javascript with django](http://pedro.valelima.com/blog/2008/jan/17/deploying-compacted-javascript-django/)
Management command to compatct JavaScript. *Note: No support for CSS files.*.
[Templatetag for JavaScript merging and compression](http://www.djangosnippets.org/snippets/405/)
A templatetag that merges several JavaScript files (compressing its code) into only one JavaScript file. *Note: No support for CSS files.*.
## Ruby

[Sprockets](http://getsprockets.com/)
Sprockets is a Ruby library that preprocesses and concatenates JavaScript source files.
[Juicer](http://github.com/cjohansen/juicer)
Compresses CSS and JavaScript code, JSLints it and also supports Data URI-embedding of images in CSS files.
[Jammit](http://documentcloud.github.com/jammit/)
Jammit is providing both CSS and JavaScript concatenation and  compression, as well as YUI Compressor and Closure Compiler  compatibility, ahead-of-time gzipping, built-in JavaScript template  support, and optional Data-URI / MHTML image embedding.
[AssetPackager](http://synthesis.sbecker.net/pages/asset_packager)
Merges and compresses JavaScript and CSS when running in production.
## Java

[YUI Compressor](http://developer.yahoo.com/yui/compressor/)
The leading tool in the for compressing CSS and JavaScript files,  and could easily be ported/encapsulated into other environments. *Note: Doesn’t support concatenation of files.*. Could be used in conjunction with an Ant task, as described in [Building Web Applications With Apache Ant](http://www.julienlecomte.net/blog/2007/09/16/)
[Google Closure Compiler](http://code.google.com/closure/compiler/)
Google Compiler for JavaScript that supports various compressing options for JavaScript. *Note: no support for CSS files.*
Jawr
Supports concatenation and minification of CSS and JavaScript files.
[Granule](http://code.google.com/p/granule/)
Combines and compresses CSS and JavaScript files.
## .Net

[YUI Compressor for .Net](http://yuicompressor.codeplex.com/)
A .NET port of the Yahoo! UI Library’s YUI Compressor Java project.
Packer for .NET
A tool to pack/minify CSS and JavaScript files.
[Microsoft Ajax Minifier](http://aspnet.codeplex.com/Release/ProjectReleases.aspx?ReleaseId=34488)
A tool to concatenate and minify JavaScript files. *Note: no support for CSS files.*
[CombineAndMinify](http://www.codeproject.com/KB/aspnet/CombineAndMinify.aspx)
A tool to concatenate and minify CSS and JavaScript files.
StyleManager
A tool to concatenate and compress CSS files.
## Other tools or approaches?

Please let me know, by writing a comment, if you want to suggest  other tools, so I can update this list and keep it as accurate and  useful as possible!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
