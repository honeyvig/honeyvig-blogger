# Coding A HTML 5 Layout From Scratch

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-12T03:54:00.000-08:00
- **Last updated:** 2014-10-12T23:53:14.947-07:00
- **Labels:** html5, Layouts
- **Original article:** [https://honeyvig.blogspot.com/2011/11/coding-html-5-layout-from-scratch.html](https://honeyvig.blogspot.com/2011/11/coding-html-5-layout-from-scratch.html)
- **Blogger post ID:** `8414533496479718743`

---

**HTML5** and **CSS3** have just arrived  (kinda), and with them a whole new battle for the ‘best markup’ trophy  has begun. Truth to be told, all these technologies are mere tools  waiting for a skilled developer to work on the right project. As  developers we shouldn’t get into pointless discussions of which markup  is the best. They all lead to nowhere. Rather, we must get a brand new  ideology and modify our coding habits to keep the web accessible.

While it is true HTML5 and CSS3 are both a work in progress and is  going to stay that way for some time, there’s no reason not to start  using it **right now**. After all, time’s proven that implementation of [unfinished specifications](http://www.w3.org/TR/CSS2/) does work and can be easily mistaken by a complete W3C recommendation. That’s were **Progressive Enhancement** and **Graceful Degradation** come into play.

So today we’re going to experiment a little with these new technologies. At the end of this article you’ll learn how to:

- Use Graceful Degradation techniques and technologies to keep things in place for legacy browsers.

- Use Progressive Enhancement techniques and technologies to be up to date with the latest trends.

- Use HTML5 alongside a rising technology: **Microformats**.

- Have a clear vision of some of the most exciting new features HTML5 and CSS3 will bring.

I’ll also assume you know the basics of HTML and CSS. Including all  the “old school” tags and the basic selectors and properties.

![Article image](http://auslieferung.commindo-media-ressourcen.de/www/delivery/lg.php?bannerid=2862&campaignid=1018&zoneid=68&loc=1&referer=http%3A%2F%2Fcoding.smashingmagazine.com%2F2009%2F08%2F04%2Fdesigning-a-html-5-layout-from-scratch%2F&cb=b1f4b93c8d)

### Before we begin…

There’s a couple of things you have to bear in mind before  adventuring on the new markup boat. HTML5 is not for everyone.  Therefore, you must be wise and select how and where to use it. Think of  all the markup flavours you’ve got available as tools: use the right  one for the right job. Therefore, if your website is coded in standards  compliant **XHTML strict** there’s no real need to change to HTML5.

There’s also the fact that by using HTML5 code right now your website  gets stuck in some kind of “limbo” since even though your browser will  render HTML5, it **does not understand it** as of yet. This may also apply to other software such as **screenreaders** and **search engines.**

Lastly you must consider that HTML5 is still under heavy development,  and it’s probably the “most open” project the W3C has ever done. With  the immense amount of feedback and all the hype around it, [the current draft](http://dev.w3.org/html5/spec/Overview.html) is bound to change and it’s impossible to predict how much.

So if you’re ready to do the switch, are not afraid of using  technology that in the near future will be way more meaningful and can  easily change whatever piece of code that might get broken, then keep  reading.

### A word on Progressive Enhancement and Graceful Degradation

So what are these two terms all about? **Graceful Degradation**  is a widely used term which ideology is basically using the latest  technologies first, and then fix anything that needs fixing for older  browsers. We do this on a daily basis: most of us code for Firefox  first, then fix Internet Explorer. That is Graceful Degradation in the  practice.

**Progressive Enhancement** refers to the habit of  building first for the less capable, outdated browser and then enhance  for the latest technologies. We, too, use this on a daily basis. For  example, most of the times we code a website we start with the markup  and then apply an external CSS file where we add all the styling. That  is Progressive Enhancement in the practice.

Both technologies usually go hand in hand and have been part of the  ways we do things for years. It’s just the terms that are not that  well-known. And now, both of these practices need to evolve due to the  new languages that are approaching. If you want to go deeper into both  of these terms, [check a related article on accessites.org](http://accessites.org/site/2007/02/graceful-degradation-progressive-enhancement/).

### 1. The Design

This will be the sample layout we’ll be coding:

![Smashing HTML5! template](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/design-thumb.png)

A very basic layout brilliantly named *Smashing HTML5!* which  covers most of the elements we can start coding using HTML5. Basically:  the page’s name and it’s slogan, a menu, a highlighted (featured) area, a  post listing, an extras section with some external links, an about box  and finally a copyright statement.

### 2. The markup

As a very basic start to our markup, this is our html file skeleton:

`01```

`02``<``html` `lang``=``"en"``>`

`03``<``head``>`

`04``<``meta` `charset``=``"utf-8"` `/>`

`05``<``title``>Smashing HTML5!`title``>``

`06`

`07``<``link` `rel``=``"stylesheet"` `href``=``"css/main.css"` `type``=``"text/css"` `/>`

`08`

`09```

`11```

`13```

`16```head``>``

`17`

`18``<``body` `id``=``"index"` `class``=``"home"``>`

`19```body``>``

`20```html``>``

A few highlights:

- 3 different [Conditional comments](http://www.quirksmode.org/css/condcom.html) for IE. First one includes [html5 shiv](http://remysharp.com/2009/01/07/html5-enabling-script/) code directly from Google Code for all versions of IE. The second one includes [IE8.js](http://code.google.com/p/ie7-js/)  for better backwards compatibility for IE7 and below as well as an  ie.css file which will sove IE7 and below CSS bugs. Third one is just a  CSS file to fix IE6 bugs.

- The use of an “index” id and a “home” class on the ``  tag. This is just a habit I’ve developed over the past year that has  simplified the coding of inner-sections of overly complicated websites.

- A simplified version of the charset property for better backwards compatibility with legacy browsers.

- I’m using XHTML 1.0 syntax on a HTML5 document. That’s the way I roll. It’s a habit that I really like and since [I can still use it](http://www.w3.org/TR/html-design-principles/#pave-the-cowpaths),  I will. You can, however, use normal HTML syntax here. That is,  uppercase attribute and tag names, unclosed tags and no quotes for  wrapping attributes’ values. It’s up to you.

This is a very basic and solid startup for all and any HTML5 projects  you might do in the future. With this, we can start assigning tags to  the different sections of our layout.

If we had an x-ray machine designed for websites, this would be our page’s skeleton:

![Smashing HTML5! template x-rayed](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/design-x-ray.png)

#### The header

![Smashing HTML5! Header block](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/header-block.png)

The layout header is as simple as it gets. The new [``](http://dev.w3.org/html5/spec/Overview.html#the-header-element)

 tag spec reads as follows:

The header element represents a group of introductory or navigational aids.

Thus it is more than logic that we use this to markup our header. We’ll also use the [``](http://dev.w3.org/html5/spec/Overview.html#the-nav-element)

 tag. The spec reads:

The `nav` element represents a section of a page that links  to other pages or to parts within the page: a section with navigation  links. Not all groups of links on a page need to be in a nav element —  only sections that consist of major navigation blocks are appropriate  for the nav element.

There’s a lot of buzz regarding the spec of the nav element since  “major navigation blocks” is not a very helpful description. But this  time we’re talking about our main website navigation; it can’t get any  major than that. So after a couple of id’s and classes our header ends  up like this:

`01``<``header` `id``=``"banner"` `class``=``"body"``>`

`02``    ``<``h1``><``a` `href``=``"#"``>Smashing HTML5! <``strong``>HTML5 in the year <``del``>2022`del``> <``ins``>2009`ins``>`strong``>`a``>`h1``>``````

`03`

`04``    ``<``nav``><``ul``>`

`05``        ``<``li` `class``=``"active"``><``a` `href``=``"#"``>home`a``>`li``>```

`06``        ``<``li``><``a` `href``=``"#"``>portfolio`a``>`li``>```

`07`

`08``        ``<``li``><``a` `href``=``"#"``>blog`a``>`li``>```

`09``        ``<``li``><``a` `href``=``"#"``>contact`a``>`li``>```

`10``    ```ul``>`nav``>```

`11`

`12```header``>````

#### Featured block

![Smashing HTML5! Featured block](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/featured-block.png)

Next is the featured block. This is best marked up as an [``](http://dev.w3.org/html5/spec/Overview.html#the-aside-element)

 since it’s spec says:

The aside element represents a section of a page that consists of  content that is tangentially related to the content around the aside  element, and which could be considered separate from that content. Such  sections are often represented as sidebars in printed typography.

That pretty much sums up our featured block, so let’s go for it. Now,  inside of this block there’s a lot going on. Firstly, this is an  article, so alongside the ``

 tag, we should be using [``](http://dev.w3.org/html5/spec/Overview.html#the-article-element)

[``](http://dev.w3.org/html5/spec/Overview.html#the-article-element) right away.

We also have two consecutive headings (‘Featured Article’ and ‘HTML5  in Smashing Magazine!’) so we’ll be using yet another new element: [``](http://dev.w3.org/html5/spec/Overview.html#the-hgroup-element)

. This is a wonderful tag used for grouping series of `` tags which is exactly what we have here. It exist to mask an h2 element (that acts as a secondary title) from the outline algorithm, which will save developers some headaches in the future.

The last element on this block is the Smashing Magazine logo to the right. We have yet another new tag for this element: [``](http://dev.w3.org/html5/spec/Overview.html#the-figure-element)

. This tag is used to enclose some  flow content, optionally with a caption, that is self-contained and is  typically referenced as a single unit from the main flow of the document. This tag allows us to use a `` tag to add a caption to the elements inside. Sadly, this last feature is broken on some browsers as they try to add a ```` around and it is impossible to override it with simple CSS rules. Therefore, I’d suggest leaving it aside and just use ``

`` for the time being.

Featured block code will look like this in the end:

`01``<``aside` `id``=``"featured"` `class``=``"body"``><``article``>`

`02``    ``<``figure``>`

`03``        ``<``img` `src``=``"images/temp/sm-logo.gif"` `alt``=``"Smashing Magazine"` `/>`

`04``    ```figure``>``

`05``    ``<``hgroup``>`

`06`

`07``        ``<``h2``>Featured Article`h2``>``

`08``        ``<``h3``><``a` `href``=``"#"``>HTML5 in Smashing Magazine!`a``>`h3``>```

`09``    ```hgroup``>``

`10``    ``<``p``>Discover  how to use Graceful Degradation and Progressive Enhancement techniques  to achieve an outstanding, cross-browser <``a` `href``=``"[http://dev.w3.org/html5/spec/Overview.html](http://dev.w3.org/html5/spec/Overview.html)"` `rel``=``"external"``>HTML5`a``> and <``a` `href``=``"[http://www.w3.org/TR/css3-roadmap/](http://www.w3.org/TR/css3-roadmap/)"` `rel``=``"external"``>CSS3`a``> website today!`p``>````

`11`

`12```article``>`aside``>`````

#### The layout’s body

![Smashing HTML5! Body block](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/body-block.png)

Next is our document’s body, where all the content will be. Since this block represents a generic document section and a section is a thematic grouping of content, this one is without a doubt a [``](http://dev.w3.org/html5/spec/Overview.html#the-section-element)

 tag.

For the posts, we’ll use the old ``

tag since, well, it’s an ordered list of articles. Each ``

- `` should have an ``

`` tag and within this, we’ll have  a ```` for the **post title**, a ```` for the **post information** and a ``

`` for the **post content**. Yes, a ``

``.

The reason for using a div is simple: we’ll be using the [hAtom 0.1 Microformat](http://microformats.org/wiki/hatom)  and it requires the content entry to be wrapped by an element. Since no  other tag applies to this (it is not a section, it is not a full  article, it is not a footer, etc.) we’ll use a ``

since it provides no semantic value by itself and keeps the markup as clean as possible.

With all these tags, and the hAtom microformat in place, the code shall look like this:

`01``<``section` `id``=``"content"` `class``=``"body"``>`

`02`

`03``    ``<``ol` `id``=``"posts-list"` `class``=``"hfeed"``>`

`04`

`05``        ``<``li``><``article` `class``=``"hentry"``>`

`06``            ``<``header``>`

`07``                ``<``h2` `class``=``"entry-title"``><``a` `href``=``"#"` `rel``=``"bookmark"` `title``=``"Permalink to this POST TITLE"``>This be the title`a``>`h2``>```

`08``            ```header``>``

`09`

`10``            ``<``footer` `class``=``"post-info"``>`

`11``                ``<``abbr` `class``=``"published"` `title``=``"2005-10-10T14:07:00-07:00"``>```

`12``                    ``10th October 2005`

`13``                ```abbr``>``

`14`

`15``                ``<``address` `class``=``"vcard author"``>`

`16``                    ``By <``a` `class``=``"url fn"` `href``=``"#"``>Enrique Ramírez`a``>``

`17`

`18``                ```address``>``

`19``            ```footer``>````

`20`

`21``            ``<``div` `class``=``"entry-content"``>`

`22``                ``<``p``>Lorem  ipsum dolor sit amet, consectetur adipiscing elit. Quisque venenatis  nunc vitae libero iaculis elementum. Nullam et justo <``a` `href``=``"#"``>non sapien`a``> dapibus blandit nec et leo. Ut ut malesuada tellus.`p``>```

`23`

`24``            ```div``>````

`25``        ```article``>`li``>```

`26`

`27``        ``<``li``><``article` `class``=``"hentry"``>`

`28``            ``...`

`29``        ```article``>`li``>```

`30`

`31``        ``<``li``><``article` `class``=``"hentry"``>`

`32``            ``...`

`33``        ```article``>`li``>```

`34``    ```ol``>````

`35`

`36```section``>````

For the mighty ones: yes, I did not use the [``](http://dev.w3.org/html5/spec/Overview.html#the-time-element) element. This tag is rather new, and it is not compatible with the current **microformat**  implementations out there. Since I’m indeed using hAtom it made little  point to have both an invalid microformat and a yet-incomprehensible  tag. If you’re not using a microformat, I’d suggest using `` instead.

#### The extras block

![Smashing HTML5! Extras block](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/extras-block.png)

The extras block is yet another section of our document. You might struggle for a while deciding whether an ``

 or a ``

`` tag would be best for this section. In the end, this section could not be considered separate from the main content since it contains the blogroll links and some social information of the website. Thus, a ``

`` element is more appropriate.

Here we’ll also find another use for the ``

tag. For styling needs and grouping’s sake, we may add two divs here: one for the **blogroll** section and one for the **social** section.

For the rest of the block there’s nothing much to decide. It’s the everyday ``

accommodated set of links on both sections, which in the end may look like this:

`01``<``section` `id``=``"extras"` `class``=``"body"``>`

`02``    ``<``div` `class``=``"blogroll"``>`

`03``        ``<``h2``>blogroll`h2``>``

`04``        ``<``ul``>`

`05`

`06``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Doctor`a``>`li``>```

`07``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Spec (working draft)`a``>`li``>```

`08``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Smashing Magazine`a``>`li``>```

`09`

`10``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>W3C`a``>`li``>```

`11``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wordpress`a``>`li``>```

`12``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wikipedia`a``>`li``>```

`13`

`14``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Doctor`a``>`li``>```

`15``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Spec (working draft)`a``>`li``>```

`16``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Smashing Magazine`a``>`li``>```

`17`

`18``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>W3C`a``>`li``>```

`19``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wordpress`a``>`li``>```

`20``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wikipedia`a``>`li``>```

`21`

`22``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Doctor`a``>`li``>```

`23``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Spec (working draft)`a``>`li``>```

`24``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Smashing Magazine`a``>`li``>```

`25`

`26``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>W3C`a``>`li``>```

`27``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wordpress`a``>`li``>```

`28``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wikipedia`a``>`li``>```

`29`

`30``        ```ul``>``

`31``    ```div``>````

`32`

`33``    ``<``div` `class``=``"social"``>`

`34``        ``<``h2``>social`h2``>``

`35``        ``<``ul``>`

`36`

`37``            ``<``li``><``a` `href``=``"[http://delicious.com/enrique_ramirez](http://delicious.com/enrique_ramirez)"` `rel``=``"me"``>delicious`a``>`li``>```

`38``            ``<``li``><``a` `href``=``"http://digg.com/users/enriqueramirez"` `rel``=``"me"``>digg`a``>`li``>```

`39``            ``<``li``><``a` `href``=``"[http://facebook.com/enrique.ramirez.velez](http://facebook.com/enrique.ramirez.velez)"` `rel``=``"me"``>facebook`a``>`li``>```

`40`

`41``            ``<``li``><``a` `href``=``"[http://www.lastfm.es/user/enrique-ramirez](http://www.lastfm.es/user/enrique-ramirez)"` `rel``=``"me"``>last.fm`a``>`li``>```

`42``            ``<``li``><``a` `href``=``"[http://website.com/feed/](http://website.com/feed/)"` `rel``=``"alternate"``>rss`a``>`li``>```

`43``            ``<``li``><``a` `href``=``"[http://twitter.com/enrique_ramirez](http://twitter.com/enrique_ramirez)"` `rel``=``"me"``>twitter`a``>`li``>```

`44`

`45``        ```ul``>``

`46``    ```div``>````

`47```section``>````

#### The About and footer blocks

![Smashing HTML5! About and Footer blocks](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/about-footer-block.png)

The footer has no real difficulty. We’ll use the brand new [``](http://dev.w3.org/html5/spec/Overview.html#the-footer-element)  tag to wrap both the about and the copyright information since the spec reads:

The footer element represents a footer for its nearest ancestor  sectioning content. A footer typically contains information about its  section such as who wrote it, links to related documents, copyright  data, and the like.

Since the nearer ancestor of our ``  tag is the `` tag, is more than right to wrap both elements here since we’re adding information about the website’s owner (and thus, author). For the about block we’ll use an `` tag, which contains contact information for it’s nearest ``

`` or `` element ancestor. We’ll also use the [hCard Microformat](http://microformats.org/wiki/hcard) to enhance the semantic value. For the copyright information we’ll go with a simple ```` tag so the code ends like this:

`01``<``footer` `id``=``"contentinfo"` `class``=``"body"``>`

`02``    ``<``address` `id``=``"about"` `class``=``"vcard body"``>`

`03``        ``<``span` `class``=``"primary"``>`

`04``            ``<``strong``><``a` `href``=``"#"` `class``=``"fn url"``>Smashing Magazine`a``>`strong``>```

`05`

`06``            ``<``span` `class``=``"role"``>Amazing Magazine`span``>``

`07``        ```span``>````

`08`

`09``        ``<``img` `src``=``"images/avatar.gif"` `alt``=``"Smashing Magazine Logo"` `class``=``"photo"` `/>`

`10``        ``<``span` `class``=``"bio"``>Smashing  Magazine is a website and blog that offers resources and advice to web  developers and web designers. It was founded by Sven Lennartz and Vitaly  Friedman.`span``>``

`11`

`12``    ```address``>````

`13``    ``<``p``>2005-2009 <``a` `href``=``"[http://smashingmagazine.com](http://smashingmagazine.com/)"``>Smashing Magazine`a``>.`p``>```

`14```footer``>````

#### Summing it all up

So, after all this mess, the complete code looks like this:

`001```

`002``<``html` `lang``=``"en"``>`

`003``<``head``>`

`004``<``meta` `charset``=``"utf-8"` `/>`

`005``<``title``>Smashing HTML5!`title``>``

`006`

`007``<``link` `rel``=``"stylesheet"` `href``=``"css/main.css"` `type``=``"text/css"` `/>`

`008`

`009```

`011```

`013`

`014```

`016```head``>``

`017`

`018``<``body` `id``=``"index"` `class``=``"home"``>`

`019`

`020``<``header` `id``=``"banner"` `class``=``"body"``>`

`021``    ``<``h1``><``a` `href``=``"#"``>Smashing HTML5! <``strong``>HTML5 in the year <``del``>2022`del``> <``ins``>2009`ins``>`strong``>`a``>`h1``>``````

`022`

`023``    ``<``nav``><``ul``>`

`024``        ``<``li` `class``=``"active"``><``a` `href``=``"#"``>home`a``>`li``>```

`025``        ``<``li``><``a` `href``=``"#"``>portfolio`a``>`li``>```

`026`

`027``        ``<``li``><``a` `href``=``"#"``>blog`a``>`li``>```

`028``        ``<``li``><``a` `href``=``"#"``>contact`a``>`li``>```

`029``    ```ul``>`nav``>```

`030`

`031```header``>``` `

`032`

`033``<``aside` `id``=``"featured"` `class``=``"body"``><``article``>`

`034``    ``<``figure``>`

`035``        ``<``img` `src``=``"images/temp/sm-logo.gif"` `alt``=``"Smashing Magazine"` `/>`

`036``    ```figure``>``

`037``    ``<``hgroup``>`

`038`

`039``        ``<``h2``>Featured Article`h2``>``

`040``        ``<``h3``><``a` `href``=``"#"``>HTML5 in Smashing Magazine!`a``>`h3``>```

`041``    ```hgroup``>``

`042``    ``<``p``>Discover  how to use Graceful Degradation and Progressive Enhancement techniques  to achieve an outstanding, cross-browser <``a` `href``=``"[http://dev.w3.org/html5/spec/Overview.html](http://dev.w3.org/html5/spec/Overview.html)"` `rel``=``"external"``>HTML5`a``> and <``a` `href``=``"[http://www.w3.org/TR/css3-roadmap/](http://www.w3.org/TR/css3-roadmap/)"` `rel``=``"external"``>CSS3`a``> website today!`p``>````

`043`

`044```article``>`aside``>`````

`045`

`046``<``section` `id``=``"content"` `class``=``"body"``>`

`047``    ``<``ol` `id``=``"posts-list"` `class``=``"hfeed"``>`

`048``        ``<``li``><``article` `class``=``"hentry"``>`

`049``            ``<``header``>`

`050``                ``<``h2` `class``=``"entry-title"``><``a` `href``=``"#"` `rel``=``"bookmark"` `title``=``"Permalink to this POST TITLE"``>This be the title`a``>`h2``>```

`051`

`052``            ```header``>``

`053`

`054``            ``<``footer` `class``=``"post-info"``>`

`055``                ``<``abbr` `class``=``"published"` `title``=``"2005-10-10T14:07:00-07:00"``>```

`056``                    ``10th October 2005`

`057``                ```abbr``>``

`058`

`059``                ``<``address` `class``=``"vcard author"``>`

`060`

`061``                    ``By <``a` `class``=``"url fn"` `href``=``"#"``>Enrique Ramírez`a``>``

`062``                ```address``>``

`063``            ```footer``>````

`064`

`065``            ``<``div` `class``=``"entry-content"``>`

`066`

`067``                ``<``p``>Lorem  ipsum dolor sit amet, consectetur adipiscing elit. Quisque venenatis  nunc vitae libero iaculis elementum. Nullam et justo <``a` `href``=``"#"``>non sapien`a``> dapibus blandit nec et leo. Ut ut malesuada tellus.`p``>```

`068``            ```div``>````

`069``        ```article``>`li``>```

`070`

`071``        ``<``li``><``article` `class``=``"hentry"``>`

`072``            ``...`

`073``        ```article``>`li``>```

`074`

`075``        ``<``li``><``article` `class``=``"hentry"``>`

`076``            ``...`

`077``        ```article``>`li``>```

`078`

`079``    ```ol``>````

`080```section``>````

`081`

`082``<``section` `id``=``"extras"` `class``=``"body"``>`

`083``    ``<``div` `class``=``"blogroll"``>`

`084``        ``<``h2``>blogroll`h2``>``

`085`

`086``        ``<``ul``>`

`087``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Doctor`a``>`li``>```

`088``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Spec (working draft)`a``>`li``>```

`089`

`090``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Smashing Magazine`a``>`li``>```

`091``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>W3C`a``>`li``>```

`092``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wordpress`a``>`li``>```

`093`

`094``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wikipedia`a``>`li``>```

`095``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Doctor`a``>`li``>```

`096``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Spec (working draft)`a``>`li``>```

`097`

`098``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Smashing Magazine`a``>`li``>```

`099``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>W3C`a``>`li``>```

`100``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wordpress`a``>`li``>```

`101`

`102``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wikipedia`a``>`li``>```

`103``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Doctor`a``>`li``>```

`104``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>HTML5 Spec (working draft)`a``>`li``>```

`105`

`106``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Smashing Magazine`a``>`li``>```

`107``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>W3C`a``>`li``>```

`108``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wordpress`a``>`li``>```

`109`

`110``            ``<``li``><``a` `href``=``"#"` `rel``=``"external"``>Wikipedia`a``>`li``>```

`111``        ```ul``>``

`112``    ```div``>````

`113`

`114``    ``<``div` `class``=``"social"``>`

`115`

`116``        ``<``h2``>social`h2``>``

`117``        ``<``ul``>`

`118``            ``<``li``><``a` `href``=``"[http://delicious.com/enrique_ramirez](http://delicious.com/enrique_ramirez)"` `rel``=``"me"``>delicious`a``>`li``>```

`119``            ``<``li``><``a` `href``=``"[http://digg.com/users/enriqueramirez](http://digg.com/users/enriqueramirez)"` `rel``=``"me"``>digg`a``>`li``>```

`120`

`121``            ``<``li``><``a` `href``=``"[http://facebook.com/enrique.ramirez.velez](http://facebook.com/enrique.ramirez.velez)"` `rel``=``"me"``>facebook`a``>`li``>```

`122``            ``<``li``><``a` `href``=``"[http://www.lastfm.es/user/enrique-ramirez](http://www.lastfm.es/user/enrique-ramirez)"` `rel``=``"me"``>last.fm`a``>`li``>```

`123``            ``<``li``><``a` `href``=``"[http://website.com/feed/](http://website.com/feed/)"` `rel``=``"alternate"``>rss`a``>`li``>```

`124`

`125``            ``<``li``><``a` `href``=``"[http://twitter.com/enrique_ramirez](http://twitter.com/enrique_ramirez)"` `rel``=``"me"``>twitter`a``>`li``>```

`126``        ```ul``>``

`127``    ```div``>````

`128```section``>````

`129`

`130``<``footer` `id``=``"contentinfo"` `class``=``"body"``>`

`131``    ``<``address` `id``=``"about"` `class``=``"vcard body"``>`

`132``        ``<``span` `class``=``"primary"``>`

`133``            ``<``strong``><``a` `href``=``"#"` `class``=``"fn url"``>Smashing Magazine`a``>`strong``>```

`134`

`135``            ``<``span` `class``=``"role"``>Amazing Magazine`span``>``

`136``        ```span``>````

`137`

`138``        ``<``img` `src``=``"images/avatar.gif"` `alt``=``"Smashing Magazine Logo"` `class``=``"photo"` `/>`

`139``        ``<``span` `class``=``"bio"``>Smashing  Magazine is a website and blog that offers resources and advice to web  developers and web designers. It was founded by Sven Lennartz and Vitaly  Friedman.`span``>``

`140`

`141``    ```address``>````

`142``    ``<``p``>2005-2009 <``a` `href``=``"[http://smashingmagazine.com](http://smashingmagazine.com/)"``>Smashing Magazine`a``>.`p``>```

`143```footer``>````

`144`

`145```body``>``

`146```html``>``

Say, isn’t that readable? It’s also way more semantic than a bunch of ``

s all over the place.
### 3. The CSS

Just like our markup, the CSS will also have a very basic start. Call  this a frameworks of sorts which I’ve been using for a long time and  works fairly well. Here’s the code for our main.css file:

`001``/*`

`002``    ``Name: Smashing HTML5`

`003``    ``Date: July 2009`

`004``    ``Description: Sample layout for HTML5 and CSS3 goodness.`

`005``    ``Version: 1.0`

`006``    ``Author: Enrique Ramírez`

`007``    ``Autor URI: [http://enrique-ramirez.com](http://enrique-ramirez.com/)`

`008``*/`

`009`

`010``/* Imports */`

`011``@import ``url``(``"reset.css"``);`

`012``@import ``url``(``"global-forms.css"``);`

`013`

`014``/***** Global *****/`

`015``/* Body */`

`016``    ``body {`

`017``        ``background``: ``#F5F4EF` `url``(``'../images/bg.png'``);`

`018``        ``color``: ``#000305``;`

`019``        ``font-size``: ``87.5%``; ``/* Base font size: 14px */`

`020``        ``font-family``: ``'Trebuchet MS'``, Trebuchet, ``'Lucida Sans Unicode'``, ``'Lucida Grande'``, ``'Lucida Sans'``, ``Arial``, ``sans-serif``;`

`021``        ``line-height``: ``1.429``;`

`022``        ``margin``: ``0``;`

`023``        ``padding``: ``0``;`

`024``        ``text-align``: ``left``;`

`025``    ``}`

`026`

`027``/* Headings */`

`028``h``2` `{``font-size``: ``1.571em``} ``/* 22px */`

`029``h``3` `{``font-size``: ``1.429em``} ``/* 20px */`

`030``h``4` `{``font-size``: ``1.286em``} ``/* 18px */`

`031``h``5` `{``font-size``: ``1.143em``} ``/* 16px */`

`032``h``6` `{``font-size``: ``1em``} ``/* 14px */`

`033`

`034``h``2``, h``3``, h``4``, h``5``, h``6` `{`

`035``    ``font-weight``: ``400``;`

`036``    ``line-height``: ``1.1``;`

`037``    ``margin-bottom``: .``8em``;`

`038``}`

`039`

`040``/* Anchors */`

`041``a {``outline``: ``0``;}`

`042``a img {``border``: ``0px``; ``text-decoration``: ``none``;}`

`043``a:link, a:visited {`

`044``    ``color``: ``#C74350``;`

`045``    ``padding``: ``0` `1px``;`

`046``    ``text-decoration``: ``underline``;`

`047``}`

`048``a:hover, a:active {`

`049``    ``background-color``: ``#C74350``;`

`050``    ``color``: ``#fff``;`

`051``    ``text-decoration``: ``none``;`

`052``    ``text-shadow``: ``1px` `1px` `1px` `#333``;`

`053``}`

`054`

`055``/* Paragraphs */`

`056``p {``margin-bottom``: ``1.143em``;}`

`057``* p:last-child {``margin-bottom``: ``0``;}`

`058`

`059``strong, b {``font-weight``: ``bold``;}`

`060``em, i {``font-style``: ``italic``;}`

`061`

`062``::-moz-selection {``background``: ``#F6CF74``; ``color``: ``#fff``;}`

`063``::selection {``background``: ``#F6CF74``; ``color``: ``#fff``;}`

`064`

`065``/* Lists */`

`066``ul {`

`067``    ``list-style``: ``outside` `disc``;`

`068``    ``margin``: ``1em` `0` `1.5em` `1.5em``;`

`069``}`

`070`

`071``ol {`

`072``    ``list-style``: ``outside` `decimal``;`

`073``    ``margin``: ``1em` `0` `1.5em` `1.5em``;`

`074``}`

`075`

`076``dl {``margin``: ``0` `0` `1.5em` `0``;}`

`077``dt {``font-weight``: ``bold``;}`

`078``dd {``margin-left``: ``1.5em``;}`

`079`

`080``/* Quotes */`

`081``blockquote {``font-style``: ``italic``;}`

`082``cite {}`

`083`

`084``q {}`

`085`

`086``/* Tables */`

`087``table {``margin``: .``5em` `auto` `1.5em` `auto``; ``width``: ``98%``;}`

`088`

`089``    ``/* Thead */`

`090``    ``thead th {``padding``: .``5em` `.``4em``; ``text-align``: ``left``;}`

`091``    ``thead td {}`

`092`

`093``    ``/* Tbody */`

`094``    ``tbody td {``padding``: .``5em` `.``4em``;}`

`095``    ``tbody th {}`

`096`

`097``    ``tbody .alt td {}`

`098``    ``tbody .alt th {}`

`099`

`100``    ``/* Tfoot */`

`101``    ``tfoot th {}`

`102``    ``tfoot td {}`

This is our first step into getting the layout together. We can style  most of the basic elements from here, so feel free to do so. Here’s a  few highlights:

- For optimum coding, a few basic information on the .css file is at the top in comments form.

- 2 imports at the beginning of the file. The first one is [Eric Meyer’s CSS reset](http://meyerweb.com/eric/tools/css/reset/) file. Second one is a personalized global forms file which I’ll discuss more deeply later on.

- Very basic styling for the default tags.

#### Explaining some properties

For this very part, there’s little to be mentioned. Firstly there’s the [`text-shadow`](http://www.w3.org/Style/Examples/007/text-shadow) CSS3 property. To explain it, here’s a sample:

`1``text-shadow``: ``1px` `5px` `2px` `#333``;`

This will give us a #333 shadow on our text that’s 1px to the right,  5px down and with a 2px blur. Simple, right? You can use hex and rgba  values plus any [CSS unit](http://htmlhelp.com/reference/css/units.html) (except %) here. We also have this little baby:

`1``* p:last-child {``margin-bottom``: ``0``;}`

This line will remove the margin bottom of any `` tag that’s the last child of it’s parent. Useful when using boxes (like we’re doing) to avoid large vertical gaps. Lastly, we have a couple of selectors:

`1``::-moz-selection {``background``: ``#F6CF74``; ``color``: ``#fff``;}`

`2``::selection {``background``: ``#F6CF74``; ``color``: ``#fff``;}`

`::selection` is a [CSS3 selector](http://www.w3.org/TR/2001/CR-css3-selectors-20011113/#selectors) that lets us style how the text selection looks. It only allows `color` and `background` CSS properties, so keep it simple. `::-moz-selection` needs to go here since Mozilla haven’t implemented the `::selection` selector.
#### Enabling HTML5 elements

Now, as I’ve stated before, browsers do not understand HTML5 as of  yet. And since HTML5 is still in development, little has been discussed  about the default styling the new elements will have. Thus, being tags  that do not exist for the browser, it does not display any styling in  them. Perhaps it’s fair to assume that most browsers apply something like `display: inline` for all unknown tags that they might encounter. This is not what we want for some of them, such as ``

, so we need to tell explicitly to the browser how to display these elements:

`1``/* HTML5 tags */`

`2``header, section, footer,`

`3``aside, nav, article, figure {`

`4``    ``display``: ``block``;`

`5``}`

There! Now we can magically style our tags as if they were ``

s!
#### Limiting our blocks

Some of you might have noticed how I added the `class="body"`  attribute to the major sections of the layout in the markup. This is  because we want the body of my website to be for a certain width  (800px), and I’ve never been a fan of the big wrapping ``

to do that. So we’ll use the basic block centering technique using  margins for this. I’m also adding a couple of generic classes to this  section that might be used for a post side content.

`1``/***** Layout *****/`

`2``.body {``clear``: ``both``; ``margin``: ``0` `auto``; ``width``: ``800px``;}`

`3``img.``right` `figure.``right` `{``float``: ``right``; ``margin``: ``0` `0` `2em` `2em``;}`

`4``img.``left``, figure.``left` `{``float``: ``right``; ``margin``: ``0` `0` `2em` `2em``;}`

#### Header styling

We’ll begin with our header. This one is fairly easy. We just want a  couple of spacing and a few text styling here and there. Nothing we  haven’t done before.

`01``/*`

`02``    ``Header`

`03``*****************/`

`04``#banner {`

`05``    ``margin``: ``0` `auto``;`

`06``    ``padding``: ``2.5em` `0` `0` `0``;`

`07``}`

`08`

`09``    ``/* Banner */`

`10``    ``#banner h``1` `{``font-size``: ``3.571em``; ``line-height``: .``6``;}`

`11``    ``#banner h``1` `a:link, #banner h``1` `a:visited {`

`12``        ``color``: ``#000305``;`

`13``        ``display``: ``block``;`

`14``        ``font-weight``: ``bold``;`

`15``        ``margin``: ``0` `0` `.``6em` `.``2em``;`

`16``        ``text-decoration``: ``none``;`

`17``        ``width``: ``427px``;`

`18``    ``}`

`19``    ``#banner h``1` `a:hover, #banner h``1` `a:active {`

`20``        ``background``: ``none``;`

`21``        ``color``: ``#C74350``;`

`22``        ``text-shadow``: ``none``;`

`23``    ``}`

`24`

`25``    ``#banner h``1` `strong {``font-size``: ``0.36em``; ``font-weight``: ``normal``;}`

We now pass on to the navigation. Pretty much the same as before,  nothing really new here. The regular horizontal list, a couple of colour  edits. Nothing fancy.

`01``/* Main Nav */`

`02``#banner nav {`

`03``    ``background``: ``#000305``;`

`04``    ``font-size``: ``1.143em``;`

`05``    ``height``: ``40px``;`

`06``    ``line-height``: ``30px``;`

`07``    ``margin``: ``0` `auto` `2em` `auto``;`

`08``    ``padding``: ``0``;`

`09``    ``text-align``: ``center``;`

`10``    ``width``: ``800px``;`

`11`

`12``    ``border-radius: ``5px``;`

`13``    ``-moz-border-radius: ``5px``;`

`14``    ``-webkit-border-radius: ``5px``;`

`15``}`

`16`

`17``#banner nav ul {``list-style``: ``none``; ``margin``: ``0` `auto``; ``width``: ``800px``;}`

`18``#banner nav li {``float``: ``left``; ``display``: ``inline``; ``margin``: ``0``;}`

`19`

`20``#banner nav a:link, #banner nav a:visited {`

`21``    ``color``: ``#fff``;`

`22``    ``display``: inline-``block``;`

`23``    ``height``: ``30px``;`

`24``    ``padding``: ``5px` `1.5em``;`

`25``    ``text-decoration``: ``none``;`

`26``}`

`27``#banner nav a:hover, #banner nav a:active,`

`28``#banner nav .active a:link, #banner nav .active a:visited {`

`29``    ``background``: ``#C74451``;`

`30``    ``color``: ``#fff``;`

`31``    ``text-shadow``: ``none` `!important``;`

`32``}`

`33`

`34``#banner nav li:first-child a {`

`35``    ``border-top-left-radius: ``5px``;`

`36``    ``-moz-border-radius-topleft: ``5px``;`

`37``    ``-webkit-border-top-left-radius: ``5px``;`

`38`

`39``    ``border-bottom-left-radius: ``5px``;`

`40``    ``-moz-border-radius-bottomleft: ``5px``;`

`41``    ``-webkit-border-bottom-left-radius: ``5px``;`

`42``}`

We’re using another CSS3 property here: `border-radius`.  This new CSS3 property lets us add rounded borders to our blocks without  the need of unnecessary, non-semantic tags that will clutter our code  or a million of images and clever background-positioning. No, that’s all  a thing of the past. With this we just need to set the radius of our  border and that’s it. Of course, border-radius is not widely adopted yet, and thus, we need  to use the equivalent properties for Mozilla- and Webkit-browsers.  There are a lot of [variations to this property](http://www.css3.info/preview/rounded-border/),  and can make your code a little big, but if you want rounded corners on  most of the current browsers, you might as well add them. You might as well notice the use of [`!important`](http://www.w3.org/TR/CSS2/cascade.html#important-rules). This is basically to override the default styles (`text-shadow`) without complex specificity selectors. In this example it’s here mostly for educational purposes.
#### Featured block and Body styling

Here’s the CSS code for both blocks. Note that this is not the  styling for the posts’ list. Just the major content block. As both of  these blocks have no real special CSS properties, I’ll let you guys  figure it out.

`01``/*`

`02``    ``Featured`

`03``*****************/`

`04``#fea``tured {`

`05``    ``background``: ``#fff``;`

`06``    ``margin-bottom``: ``2em``;`

`07``    ``overflow``: ``hidden``;`

`08``    ``padding``: ``20px``;`

`09``    ``width``: ``760px``;`

`10`

`11``    ``border-radius: ``10px``;`

`12``    ``-moz-border-radius: ``10px``;`

`13``    ``-webkit-border-radius: ``10px``;`

`14``}`

`15`

`16``#fea``tured figure {`

`17``    ``border``: ``2px` `solid` `#eee``;`

`18``    ``float``: ``right``;`

`19``    ``margin``: ``0.786em` `2em` `0` `5em``;`

`20``    ``width``: ``248px``;`

`21``}`

`22``#fea``tured figure img {``display``: ``block``; ``float``: ``right``;}`

`23`

`24``#fea``tured h``2` `{``color``: ``#C74451``; ``font-size``: ``1.714em``; ``margin-bottom``: ``0.333em``;}`

`25``#fea``tured h``3` `{``font-size``: ``1.429em``; ``margin-bottom``: .``5em``;}`

`26`

`27``#fea``tured h``3` `a:link, ``#fea``tured h``3` `a:visited {``color``: ``#000305``; ``text-decoration``: ``none``;}`

`28``#fea``tured h``3` `a:hover, ``#fea``tured h``3` `a:active {``color``: ``#fff``;}`

`29`

`30``/*`

`31``    ``Body`

`32``*****************/`

`33``#content {`

`34``    ``background``: ``#fff``;`

`35``    ``margin-bottom``: ``2em``;`

`36``    ``overflow``: ``hidden``;`

`37``    ``padding``: ``20px` `20px``;`

`38``    ``width``: ``760px``;`

`39`

`40``    ``border-radius: ``10px``;`

`41``    ``-moz-border-radius: ``10px``;`

`42``    ``-webkit-border-radius: ``10px``;`

`43``}`

Again, this is our everyday coding style. Backgrounds, margins,  colours and text styles we’ve been using for years. Perfect example of  how styling HTML5 is not that different from current markup languages.  It’s just as easy to style as it’s always been.
#### Extras block styling

Here things begin to get interesting. We’ll begin with basic styling for the block itself:

`01``/*`

`02``    ``Extras`

`03``*****************/`

`04``#extras {``margin``: ``0` `auto` `3em` `auto``; ``overflow``: ``hidden``;}`

`05`

`06``#extras ul {``list-style``: ``none``; ``margin``: ``0``;}`

`07``#extras li {``border-bottom``: ``1px` `solid` `#fff``;}`

`08``#extras h``2` `{`

`09``    ``color``: ``#C74350``;`

`10``    ``font-size``: ``1.429em``;`

`11``    ``margin-bottom``: .``25em``;`

`12``    ``padding``: ``0` `3px``;`

`13``}`

`14`

`15``#extras a:link, #extras a:visited {`

`16``    ``color``: ``#444``;`

`17``    ``display``: ``block``;`

`18``    ``border-bottom``: ``1px` `solid` `#F4E3E3``;`

`19``    ``text-decoration``: ``none``;`

`20``    ``padding``: .``3em` `.``25em``;`

`21``}`

`22`

`23``    ``/* Blogroll */`

`24``    ``#extras .blogroll {`

`25``        ``float``: ``left``;`

`26``        ``width``: ``615px``;`

`27``    ``}`

`28`

`29``    ``#extras .blogroll li {``float``: ``left``; ``margin``: ``0` `20px` `0` `0``; ``width``: ``185px``;}`

`30`

`31``    ``/* Social */`

`32``    ``#extras .social {`

`33``        ``float``: ``right``;`

`34``        ``width``: ``175px``;`

`35``    ``}`

As you can see, I’m doing a 3 column layout for the blogroll block by floating the ``

- s  and a 1 column layout for the social block by merely changing its  width. This already works very well by itself, but there’s one thing  that bothers me. The borders I’ve added for separating each of the  links:

![Smashing HTML5! Extras block border issue](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/extras-border.png)

The highlighted row is the one troubling me. The borders I’ve added are actually on two elements. Each ``

-  and `[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[tag have a border-bottom of 1px, which I don’t want on the last row. So  we’ll remove the borders for the last 3 elements on blogroll, and the  last element on social.

First we’ll remove the borders on the last ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [of each block. By using the CSS3](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)[`:last-child`](http://www.w3.org/TR/css3-selectors/#last-child-pseudo) selector, we can target the last ``

-  of it’s parent ``

``.

`1``#extras li:last-child, ``/* last `

- `*/`

`2``#extras li:last-child a ``/* [of last](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [` */`](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

`3``{``border``: ``0``}`

That will remove the border from the last link on both of our blocks.  Now we have a new problem. How are we going to remove the border on the  other two elements on the blogroll block?

![Smashing HTML5! Extras block border second issue](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/extras-border2.png)

Well, meet [`:nth-last-child()`](http://www.w3.org/TR/css3-selectors/#nth-last-child-pseudo).

`1``#extras .blogroll li:nth-last-child(``2``),`

`2``#extras .blogroll li:nth-last-child(``3``),`

`3``#extras .blogroll li:nth-last-child(``2``) a,`

`4``#extras .blogroll li:nth-last-child(``3``) a {``border``: ``0``;}`

Phew! Looks pretty hard, uh? Not really. This basically targets the  second (2) and third (3) elements starting from the end. Exactly the  ones I want to remove the border from. As expected, this will not work on IE, though [IE8.js](http://code.google.com/p/ie7-js/) does support `:last-child`, it does not support `:nth-last-child`,  thus, borders will appear on IE. This is NOT a major design problem,  information is still accessible, thus it is pointless to try to achieve  the same effect on IE.
#### Adding icons to social

Now we’ll spice things up a little. We all love how little icons look  besides each link. We’ve seen that design technique everywhere. There’s  a million ways of applying them, but we’ll use some advanced **CSS3 selectors** to do this. Let’s begin with a little introduction. `a[n='b']` will target all `[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[that has an `n` attribute value of `b`. So, for example, if we use this: `a[href='picture.jpg']` we’ll be targeting an element like ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/picture.jpg](http://www.blogger.com/picture.jpg)`[.  This is great, but not exactly what we want, since the follow-ups of  the URL might have a different value. Here’s a couple of other selectors  that might come in handy:](http://www.blogger.com/picture.jpg) [http://www.blogger.com/picture.jpg](http://www.blogger.com/picture.jpg)

[http://www.blogger.com/picture.jpg](http://www.blogger.com/picture.jpg)

- [`a[n]` will target all ``](http://www.blogger.com/picture.jpg)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[that has an `n` attribute, regardless of its value.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [`a[n='b']` will target all ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[that has an `n` attribute value of `b`.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [`a[n~='b']` will target all ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[that has an `n` attribute which one of its space-separated values is `b`.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [`a[n^='b']` will target all ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[that has an `n` attribute that starts with `b`.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [`a[n*='b']` will target all ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[that has an `n` attribute that has `b` somewhere within its value.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)[Note that neither of these is restricted to the ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[tag. This last one fits us perfectly. So we’ll search for an ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[tag that has a piece of text somewhere within its URL. So this is our code:](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil) [`01``#extras div[class=``'social'``] a {`

`02``    ``background-repeat``: ``no-repeat``;`

`03``    ``background-position``: ``3px` `6px``;`

`04``    ``padding-left``: ``25px``;`

`05``}`

`06`

`07``/* Icons */`

`08``.social a[href*=``'delicious.com'``] {``background-image``: ``url``(``'../images/icons/delicious.png'``);}`

`09``.social a[href*=``'digg.com'``] {``background-image``: ``url``(``'../images/icons/digg.png'``);}`

`10``.social a[href*=``'facebook.com'``] {``background-image``: ``url``(``'../images/icons/facebook.png'``);}`

`11``.social a[href*=``'last.fm'``], .social a[href*=``'lastfm'``] {``background-image``: ``url``(``'../images/icons/lastfm.png'``);}`

`12``.social a[href*=``'/feed/'``] {``background-image``: ``url``(``'../images/icons/rss.png'``);}`

`13``.social a[href*=``'twitter.com'``] {``background-image``: ``url``(``'../images/icons/twitter.png'``);}`

The first bit lets us add a padding to the social links, where the  icon will be. It’ll also set the default background settings so we don’t  have to repeat ourselves. You might be wondering why I’m using `div[class='social']` rather than the normal `div.social`.  Simply because, for the browsers that don’t support this kind of  selectors (*cough* IE *Cough*), we don’t want a white gap on the left of  our links. Thus, using the same selector used for the background icons  will keep me safe. IE won’t have a padding nor a background image, while  the rest will do. The second section uses the selector explained above to target each social network and add the proper icon.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)[This CSS technique](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)[is nothing new](http://www.askthecssguy.com/2006/12/showing_hyperlink_cues_with_cs_1.html),  and as powerful as it might be, it is not widely used (I’ve even seen  JavaScript used to achieve this same thing). Yet another CSS feature  that goes unnoticed and shouldn’t be.
#### Footer Styling

Lastly, we have our footer. As other examples above, this has just basic styling here and there. Besides the `border-radius` property, there’s nothing new in here.

`01``/*`

`02``    ``About`

`03``*****************/`

`04``#about {`

`05``    ``background``: ``#fff``;`

`06``    ``font-style``: ``normal``;`

`07``    ``margin-bottom``: ``2em``;`

`08``    ``overflow``: ``hidden``;`

`09``    ``padding``: ``20px``;`

`10``    ``text-align``: ``left``;`

`11``    ``width``: ``760px``;`

`12`

`13``    ``border-radius: ``10px``;`

`14``    ``-moz-border-radius: ``10px``;`

`15``    ``-webkit-border-radius: ``10px``;`

`16``}`

`17`

`18``#about .primary {``float``: ``left``; ``width``: ``165px``;}`

`19``#about .primary strong {``color``: ``#C64350``; ``display``: ``block``; ``font-size``: ``1.286em``;}`

`20``#about .photo {``float``: ``left``; ``margin``: ``5px` `20px``;}`

`21`

`22``#about .url:link, #about .url:visited {``text-decoration``: ``none``;}`

`23`

`24``#about .bio {``float``: ``right``; ``width``: ``500px``;}`

`25`

`26``/*`

`27``    ``Footer`

`28``*****************/`

`29``#contentinfo {``padding-bottom``: ``2em``; ``text-align``: ``right``;}`

#### The Posts List

There’s only one last element to style. Once again, basic styling  here, but this time, we’ll add a quick effect for when the user hovers  over the post.

`01``/* Blog */`

`02``.hentry {`

`03``    ``border-bottom``: ``1px` `solid` `#eee``;`

`04``    ``padding``: ``1.5em` `0``;`

`05``}`

`06``li:last-child .hentry, #content > .hentry {``border``: ``0``; ``margin``: ``0``;}`

`07``#content > .hentry {``padding``: ``1em` `0``;}`

`08`

`09``.entry-title {``font-size``: ``1.429em``; ``margin-bottom``: ``0``;}`

`10``.entry-title a:link, .entry-title a:visited {``text-decoration``: ``none``;}`

`11`

`12``.hentry .post-info * {``font-style``: ``normal``;}`

`13`

`14``    ``/* Content */`

`15``    ``.hentry footer {``margin-bottom``: ``2em``;}`

`16``    ``.hentry footer address {``display``: ``inline``;}`

`17``    ``#posts-list footer address {``display``: ``block``;}`

`18`

`19``    ``/* Blog Index */`

`20``    ``#posts-list {``list-style``: ``none``; ``margin``: ``0``;}`

`21``    ``#posts-list .hentry {``padding-left``: ``200px``; ``position``: ``relative``;}`

`22``    ``#posts-list footer {`

`23``        ``left``: ``10px``;`

`24``        ``position``: ``absolute``;`

`25``        ``top``: ``1.5em``;`

`26``        ``width``: ``190px``;`

`27``    ``}`

Some basics. I’m removing all margin and padding for the last post  entry (so I don’t end up with a big gap at the bottom of my box). I’m  also using the `>` selector which basically targets a direct child. For example, `#content > .hentry` will target a `.hentry` element that’s directly inside the `#content`. If the `.hentry` is inside, let’s say, an ordered list, this rule will not apply since it’s a grandchild and not a direct child of `#content`. This is to target the single post view once we get onto that. Continuing with our code, we’ll get this:

`1``#posts-list .hentry:hover {`

`2``    ``background``: ``#C64350``;`

`3``    ``color``: ``#fff``;`

`4``}`

`5``#posts-list .hentry:hover a:link, #posts-list .hentry:hover a:visited {`

`6``    ``color``: ``#F6CF74``;`

`7``    ``text-shadow``: ``1px` `1px` `1px` `#333``;`

`8``}`

This code will change the ``

-  background color, text color and its `[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[color when the mouse is directly above the ``](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)

- [. This is nothing new and has been possible since forever, but we’re adding it for a simple reason.](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)[HTML5 lets users](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)[wrap block-level elements with ``](http://html5doctor.com/block-level-links-in-html-5/)`[http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil)`[tags to create block linking areas](http://www.blogger.com/post-edit.g?blogID=9165069509664255576&postID=8414533496479718743&from=pencil). Basically, we’ll be able to wrap the entire `` contents with an anchor and have it behave as a proper link. However, after some testing, I’ve figured that **Firefox 3.5.1** is not ready for this. Perhaps because of the non-understandable new elements inside of each `.hentry`,  everytime I added an anchor to wrap the contents, everything inside  started to behave in weird manners. Safari, Opera and even IE6 work  properly.  Below are a couple of screenshots for all of you single-browser users.

Opera 9.64:

[![Opera block level anchors render](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/opera-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/opera-big.png)

Safari 4.0.2:

[![Safari block level anchors render](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/safari-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/safari-big.png)

Internet Explorer 6:

[![IE6 block level anchors render](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/ie-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/ie-big.png)

Firefox 3.5.1:

[![Firefox block level anchors render](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/firefox-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/firefox-big.png)

So block level anchors are really broken on Firefox, yet we can add a nice :hover effect to the ``

- . So we can enhance our user experience visually, though not from the accessibility point of view.

#### Fixing IE6

Finally, we need to do some fixing for IE6. Below is the complete  ie.css and ie6.css file. Each line has a comment on its right side or on  the top explaining what it’s fixing. Pretty straightforward. This is  ie.css:

`1``#banner h``1` `{``line-height``: ``1``;} ``/* Fixes Logo overlapping */`

And this is ie6.css file:

`1``#fea``tured figure {``display``: ``inline``;} ``/* Double margin fix */`

`2``#posts-list footer {``left``: ``-190px``;} ``/* Positioning fix */`

`3`

`4``/* Smaller width for Social block`

`5``so it won't jump to next line */`

`6``#extras .social {``width``: ``165px``;}`

### 4. The after math

So, how does everything look now? Take a look at the [final product here](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/index.html).  It has been tested on IE6, Firefox 3, Firefox 3.5, Opera 9.64 and  Safari 4.0.2. They all behave properly. Below are a series of  screenshots of every browser.

[![Final Version Safari Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-safari-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-safari.png)

[![Final Version Firefox Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-firefox-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-firefox.png)

[![Final Version Opera Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-opera-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-opera.png)

[![Final Version Internet Explorer 6 Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-ie6-thumb.png)](http://coding.smashingmagazine.com/wp-content/uploads/images/smashing-html5/files/final-ie6.png)

It is now safe to say that you can achieve an HTML5/CSS3 layout today  that will work on past, current and future browsers without a problem.  We are still far away from the time we can fully implement much of [HTML5′s coolest features](http://dev.w3.org/html5/spec/Overview.html#video), but we can begin using it today.

### Further Resources

There’s a lot of hype and websites dedicated right now to the HTML5 wonder. Here’s a couple:

-    [HTML5 Doctor](http://html5doctor.com/)

Tips and tutorials that will help you implement HTML 5 today

-    [HTML5 Editor’s Draft](http://dev.w3.org/html5/spec/Overview.html)

Current Draft with everything you’ll ever need to know about HTML5

-    [HTML5 Gallery](http://html5gallery.com/)

In the wild examples of HTML5 implementations

-    [The power of HTML 5 and CSS 3](http://perishablepress.com/press/2009/07/19/power-of-html5-css3/)

Great article about some of the major HTML 5 and CSS 3 features

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
