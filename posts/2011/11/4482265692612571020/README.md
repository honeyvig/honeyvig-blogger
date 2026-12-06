# Cross-Browser Testing: A Detailed Review Of Tools And Services

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-10T22:58:00.000-08:00
- **Last updated:** 2011-11-10T22:58:34.991-08:00
- **Labels:** Browsers, Testing
- **Original article:** [https://honeyvig.blogspot.com/2011/11/cross-browser-testing-detailed-review.html](https://honeyvig.blogspot.com/2011/11/cross-browser-testing-detailed-review.html)
- **Blogger post ID:** `4482265692612571020`

---

As you probably know, cross-browser testing is an important part of  any developer’s routine. As the number of browsers increase, and they  certainly have in recent years, the need for automatic tools that can  assist us in the process becomes ever greater. In this article, we  present an overview of different cross-browser testing applications and  services. Surely, you are already familiar with some of them, and you  may have even stumbled across another overview article, but this one  takes a different approach.

This is not just a list of available tools, but rather a **comprehensive analysis**  based on my experience with each of them. For the impatient among you, a  summary table is at the end summarizing key metrics and unique features  for each service. But if you’re interested in my personal experience  with these tools, then read on.

Probably the most important metric of these services is the capture delay, which I measured for the URL [stackoverflow](http://www.stackoverflow.com/), with the following browsers enabled: Firefox, IE, Chrome and Safari.

[**Editor's note**: Have you already got your copy of the *Smashing Book #2*? The book shares valuable practical insight into design, usability and coding. [Have a look at the contents](http://auslieferung.commindo-media-ressourcen.de/www/delivery/ck.php?oaparams=2__bannerid=2862__zoneid=68__OXLCA=1__cb=a04857a01b__oadest=https%3A%2F%2Fshop.smashingmagazine.com%2Fsmashing-book-2.html%3Fpk_campaign%3Dsmashing-book-2%26pk_kwd%3Dsm-ta-01).]

![Article image](http://auslieferung.commindo-media-ressourcen.de/www/delivery/lg.php?bannerid=2862&campaignid=1018&zoneid=68&loc=1&referer=http%3A%2F%2Fcoding.smashingmagazine.com%2F2010%2F06%2F04%2Fcross-browser-testing-a-detailed-review-of-tools-and-services%2F&cb=a04857a01b)

### BrowserShots

[BrowserShots](http://www.browsershots.org/) is the oldest  and best known free online multi-browser screenshot service. It supports  the largest number of browsers: a total of 61 different browser  versions and operating systems, which is great, but I can hardly imagine  anyone wanting to test their website under Kazahakase 0.5 running on  BSD Unix. Feature-wise, it allows you to enable and disable Javascript,  Java and Flash and change the screen size. I find the latter very  useful, especially nowadays when one has to take into account smartphone  browsers with non-standard resolutions.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-01.jpg)](http://www.browsershots.org/)

The interface is **not very user-friendly**. Selecting  the browsers and options you want takes time, and because it is a Web  service you have to do it over every time you want to take a screenshot.  When (and if) you finally get your screenshots, there is no easy way to  compare different captures in order to find rendering inconsistencies.  HTTP redirect is not fully automated: BrowserShots displays the URL you  are being redirected to, but you have to start the screenshot again  manually.

The biggest disadvantage of BrowserShots—which, in my opinion, makes  it practically unusable for a professional developer — is the response  time. In our test scenario, it was more than 45 minutes. Note that a  screenshot expires in 30 minutes, unless you manually extend it. As you  can see from the shot below, BrowserShots has serious bugs with  scrolling (see MSIE 8.0 screenshot) and at least one browser screenshot  failed, even though it said the operation was successful.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browsershots1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browsershots1.jpg)

#### Conclusion

Unless you need only a single test on a particular browser, this  service is not for you. Even then, by the way, it would probably take  less time to install that browser, test the page and then uninstall it.

**Unique features:** None.

**Disadvantages:** Painfully slow.

### BrowserCam

[BrowserCam](http://www.browsercam.com/) is another  well-known screenshot service. Unlike BrowserShots, this is a commercial  service. The cheapest plan cost $159.80 a year and provides access for  five users. The **interface is nice**. It allows you to  create a project and specify the URL and browsers you want to capture,  so that you do not have to do it all over again to re-test the page. But  because it is a non-AJAX Web-based interface, its response time is not  comparable to that of a native application, which is a bit annoying.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-09.jpg)](http://www.browsercam.com/)

Browser support is slightly more limited than that of BrowserShots,  but it is good enough for practical purposes; it supports multiple  versions of IE, Firefox, Safari, Opera and Chrome, as well as some older  browsers on OS X, Linux and multiple versions of Windows. Capture speed  is decent: it took about two minutes to take a screenshot of our test  scenario.

BrowserCam supports multiple resolutions and has window and full-page  capture, which means scroll bar support. Another nice feature is mobile  device capture: it supports Blackberry, iPhone, Android and Windows  Mobile devices. Note that mobile capture support is not part of the  browser capture plan and costs $999.95 extra annually. It also has an **email capture service**,  which in my opinion is of limited use, and remote access, which can be  useful for troubleshooting rendering inconsistencies that are detected  from a screen capture. Both services cost extra. The screenshot below is  of a BrowserCam results window.

Remote access packages allow you to connect using VNC to your choice  of Linux, Windows and Mac machines with different browser versions. This  can be a good option for debugging on hardware that you do not have,  such as Mac. But the price of $499.95 a year is not far from the price  of Mac mini, and because the VNC protocol is not terribly efficient,  extensive remote debugging via VNC can be daunting.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browsercam.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browsercam.jpg)

#### Conclusion

A very good professional service with advanced features and thoughtful interface.

**Unique features:** Mobile device support, remote access.

**Disadvantages:** Expensive.

### Adobe BrowserLab

[BrowserLab](http://browserlab.adobe.com/) is a new offering from Adobe and was previously known as *Meer-Meer*.  It is written in Flash and as such has the advantage of being  cross-platform compatible and of having the look, feel and (most  importantly) response time of an application. It is currently offered **free of charge in preview mode**  while Adobe “is monitoring the performance.” Because it will monitor it  for more than one year, one wonders whether it has other reasons for  this. According to Adobe, it will charge $10 to $20 per month for this  service starting in 2011.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-03.jpg)](http://browserlab.adobe.com/)

The interface is attractive, polished and easy to use, as you can see  from the screenshot below. You can inspect captures one by one or view  two captures side by side, which is more useful. The much lauded “onion  skin” option is not very practical: most of the time, browsers will not  render a page identically pixel by pixel, but the page might still look  the same.

Browser support is modest compared to the competition. At the time of  writing, BrowserLab supports only Chrome, Firefox, IE and Safari: a  total of 12 browsers and OS version combinations. But it looks like the  quality of the product is still at beta level; in two captures, it  actually cut the image horizontally. Scroll bar support is buggy, too.

Screenshot speed is very good. Our test scenario did it in less than one minute.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browserlab1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browserlab1.jpg)

#### Conclusion

A very nice interface, and free till the end of 2010.

**Unique features:** None.

**Disadvantages:** Modest browser support, minor bugs.

### Microsoft Expression Web SuperPreview

[SuperPreview](http://expression.microsoft.com/en-us/cc136529.aspx)  is a new addition to Microsoft’s Expression Web WYSIWYG development  environment. This is the standalone version, limited to Internet  Explorer and available for download free of charge. Browser support is  limited. The standalone version supports only IE 6, 7 and 8, while the  full version has support for Firefox and Safari. The user experience, on  the other hand, is very impressive.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-04.jpg)](http://expression.microsoft.com/en-us/cc136529.aspx)

Because it is an application that runs on your PC, the response time  and screenshot delay are among the best in class. In our test scenario,  it loaded the website in a matter of seconds. Please note, though, that  because SuperPreview works with only two browsers at a time and does not  support Chrome, this test was not identical to that of other services.

SuperPreview cannot be purchased without the Expression Web, whose retail price is $149.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/superpreview1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/superpreview1.jpg)

#### Conclusion

The interface is extremely easy to use, and the speed is incredible.  But browser support is very limited, and being part of the Expression  Web package, it’s almost unusable.

**Unique features:** None.

**Disadvantages:** Limited browser support, expensive.

### BrowserSeal

[BrowserSeal](http://www.browserseal.com/) is a new tool.  Similar to SuperPreview, it is an application rather than a Web service,  and as such its capture speed is very good. BrowserSeal finished our  test case in less than one minute. Browser support is quite broad. With  multiple versions of IE, Firefox, Safari, Opera and Chrome, it pretty  much covers every browser anyone would want to test. It has two good  features that set it apart from the competition: standalone browser  support and a command-line interface for automation scripting.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-05.jpg)](http://www.browserseal.com/)

All browsers supported by BrowserSeal can be launched manually, which  means that once you’ve found a rendering inconsistency in a browser,  you can actually run the problem browser and troubleshoot the issue.  This is something most other services do not offer.

The price is very competitive, too: the standard version sells for  $49. There is also an automation version with a command-line interface  that lets you capture multiple URLs from a script or batch file. The  interface is attractive and easy to use. The optional tabbed interface  makes it easy to spot even the slightest rendering difference when  switching from one capture to another.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browserseal1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browserseal1.jpg)

#### Conclusion

A very nice tool, with comprehensive browser support. The interface  is easy to use, the capture speed is great, and the price is  competitive.

**Unique features:**: Comes with standalone versions for all major browsers; has command-line mode for automation scripts.

**Disadvantages:**: Runs on Windows only.

### Litmus

[Litmus](http://litmusapp.com/) is another Web-based  screenshot service. Its browser support is impressive, with 23 browser  versions and operating system combinations, including IE, Firefox,  Chrome, Safari, Opera, Flock, Camino, SeaMonkey and Netscape. Capture  speed is okay but not comparable to that of native applications: our  test took five minutes.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-06.jpg)](http://litmusapp.com/)

The interface is clear and simple but lacks some features. For  instance, there is no easy way to compare capture results. All you can  do is view them one by one or download them to your PC. The app, though,  does support projects, so you don’t have to enter URLs and change  browser settings every time you want to take a screenshot, but this is  pretty much all it does.

Litmus does not support scrolling; that is, it captures only the top  of long pages, which is a major drawback. The price is a bit high for a  service that has such basic features: a single-user license costs $588  annually.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/litmusapp1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/litmusapp1.jpg)

#### Conclusion

Good browser support, and average capture speed, which is probably good enough for most users. But very few features.

**Unique features:**: None.

**Disadvantages:** Does not support scrolling, and lacks other standard features found in competing products.

### Multi-Browser Viewer

[Multi-Browser Viewer](http://www.multibrowserviewer.com/)  is an application but relies on a server farm for browser rendering; in  other words, the application is just a graphical interface, so it is as  easy to use as an application but suffers the delays of a typical  Web-based service.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-07.jpg)](http://www.multibrowserviewer.com/)

One interesting feature is that it comes with standalone browsers  that can be used for debugging. But note that these are not the same  browsers used for screen capture. Multi-Browser Viewer has standalone  browsers that can be used for debugging, and it has a rendering farm  with many more browsers that can be used for screen capture.

Browser support is impressive, with 54 browser and OS version  combinations (out of which 17 are available in standalone versions),  including IE, Firefox, Chrome, Opera, Safari, Camino, Konqueror. The  price is reasonable: a single-user license costs $129.95 annually.

Feature-wise, it does lag significantly behind the competition: there  is no support for authentication or capture delay. Scroll bar support  is buggy; in our test case, it worked for IE, Firefox and Safari, but  not for Opera.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/multibrowserviewer1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/multibrowserviewer1.jpg)

#### Conclusion

A good interface and impressive browser support.

**Unique features:** Standalone versions of some (but not all) browsers.

**Disadvantages:** Lacks many features of competing products, buggy scroll bar support, runs on Windows only.

### Browsera

[Browsera](http://www.browsera.com/) is a Web-based  screenshot service. Browser support is limited compared to that of most  competitors: only IE, Firefox and Safari are supported. The standard  plan costs $588 annually. The interface is attractive, fast and clean.  You can conveniently organize your screenshot sessions into projects.

[![Screenshot](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/testing-08.jpg)](http://www.browsera.com/)

Browsera supports authentication, scroll bars and page crawling (i.e.  you can ask Browsera to crawl your website recursively and take a  screenshot of every page). The screenshot response time is very fast for  a Web-based service; it completed our test in three minutes.

[![Article image](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browsera1.jpg)](http://coding.smashingmagazine.com/wp-content/uploads/2010/05/browsera1.jpg)

#### Conclusion

A professional service with a good interface and interesting features, but limited browser support.

**Unique features:** Recursive website crawling.

**Disadvantages:** Limited browser support, expensive.

### Browser Packs

If all you need is to test your website in specific browsers with and  you are willing to perform the tests manually, there are a few free  services and applications that could help:

- [Spoon](http://spoon.net/browsers/)

- [BrowserSeal.BrowserPack](http://www.browserseal.com/?option=com_content&view=article&id=35)

- [Internet Explorer Collection](http://utilu.com/IECollection/)

- [IE Tester](http://www.my-debugbar.com/wiki/IETester/HomePage)

At first glance, Spoon looks convenient because it is a Web service,  which relieves you from having to install many browsers locally. But I  had some stability problems with this service.

Meanwhile, both the IE Collection and BrowserSeal.BrowserPack  (offered free of charge, separate from the BrowserSeal commercial  screenshot service) work very reliably. I did not have any issues with  browsers installed by these packs. The IE Collection has every IE  version you could think of. BrowserSeal.BrowserPack, which relies on the  IE Collection for IE support, also supports two Firefox, three Opera  and two Safari versions.

### Conclusion

The following table summarizes services that were tested and analyzed in the article. You can use the [separate page for the full table](http://coding.smashingmagazine.com/wp-content/uploads/2010/06/cross-browser-testing-table.html)  for a better overview. I have included some metrics for each service to  make it easier for you to choose the best one based on price, features  and performance trade-offs.

 Supported Browsers Capture speed Price (1 year) Interface Authentication Capture delay Scroll bars Special features

 [BrowserShots](http://www.browsershots.org/) IE, Firefox, Chrome, Opera, Safari, Dilo, SeaMonkey, Minefield,  Epiphany, Flock, Galeon, Konqueror, K-Meleon, Avant, Netscape,  Shireteko, Kazehakase, Iceweasel 45 mins Free Bad No No No None

 [BrowserCam](http://www.browsercam.com/) IE, Firefox, Chrome, Opera, Safari, Konqueror, Camino, Netscape, AOL 2 mins $999.95 Good Yes Yes Yes Mobile browsers support, remote access service

 [BrowserLab](http://browserlab.adobe.com/) IE, Firefox, Chrome and Safari 1 min Free (till end of 2010) Good No Yes Buggy None

 [SuperPreview](http://expression.microsoft.com/en-us/cc136529.aspx) IE, Firefox and Safari 1 min $149 Good No No Yes None

 [BrowserSeal](http://www.browserseal.com/) IE, Firefox, Chrome, Opera and Safari 1 min $49 Good Yes Yes Yes Standalone browser versions, support for automation scripts

 [Litmus](http://litmusapp.com/) IE, Firefox, Chrome, Opera, Safari, Flock, Camino, SeaMonkey, Netscape 5 mins $588 Basic Yes No No None

 [Multi Browser Viewer](http://www.multibrowserviewer.com/) IE, Firefox, Chrome, Opera, Safari, Flock, SeaMonkey, Netscape, K-Meleon, Camino, Konqueror, Epiphany, Kazehakase 2 mins $129.95 Good No No Buggy Standalone browser versions

 [Browsera](http://www.browsera.com/) IE, Firefox, Safari 3 mins $588 Good Yes No Yes Recursive crawling

Obviously, we have no clear winner. Each service has its advantages  and disadvantages, and you are left to decide what is the best trade-off  for your case. Professional developers would likely not use  BrowserShots because of the unreasonably long response time.  SuperPreview and Browsera are probably also impractical because of their  very limited browser support.

BrowserLab will probably remain popular as long as it is free. Once  Adobe starts charging about $20 per month for it, one would hardly have  reason to use it, unless you worked in Dreamweaver, which has a  BrowserLab extension, because there are much better alternatives.

When choosing a tool, one of the most important factors in your  decision will be whether to use a Web service or application. Some  people prefer Web-based tools because they do not require installation.  Personally, I prefer applications, at least for the development tools  that I use frequently. They generally have a better interface and faster  response time; they never have outages, and they can be used to debug  locally (i.e. on my hard drive or company intranet — although some  Web-based services offer a workaround for this issue).

BrowserCam, BrowserSeal, Litmus and Multi-Browser Viewer are all very  good choices. But they do vary significantly in price. If you need to  test mobile browsers, BrowserCam is probably your only option. For  everyone else, I would recommend either BrowserSeal or Multi-Browser  Viewer; both come with standalone browser versions that are extremely  important for testing. Unfortunately, both of them are Windows only, so  Mac users will probably have to go with BrowserLab or BrowserCam. If  automatic testing is important to you, then the BrowserSeal automation  edition is your best bet.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
