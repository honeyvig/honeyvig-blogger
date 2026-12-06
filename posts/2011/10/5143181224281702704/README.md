# Cross-Browser Testing: A Detailed Review Of Tools And Services

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-10-05T07:12:00.000-07:00
- **Last updated:** 2026-11-16T06:12:59.460-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2011/10/cross-browser-testing-detailed-review.html](https://honeyvig.blogspot.com/2011/10/cross-browser-testing-detailed-review.html)
- **Blogger post ID:** `5143181224281702704`

---

As you probably know, cross-browser testing is an important part of any developer’s routine. As the number of browsers increase, and they certainly have in recent years, the need for automatic tools that can assist us in the process becomes ever greater. In this article, we present an overview of different cross-browser testing applications and services. Surely, you are already familiar with some of them, and you may have even stumbled across another overview article, but this one takes a different approach.

This is not just a list of available tools, but rather a **comprehensive analysis** based on my experience with each of them. For the impatient among you, a summary table is at the end summarizing key metrics and unique features for each service. But if you’re interested in my personal experience with these tools, then read on.

 Probably the most important metric of these services is the capture delay, which I measured for the URL [stackoverflow](https://www.stackoverflow.com), with the following browsers enabled: Firefox, IE, Chrome and Safari.

## BrowserShots [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#browsershots)

[BrowserShots](https://www.browsershots.org) is the oldest and best known free online multi-browser screenshot service. It supports the largest number of browsers: a total of 61 different browser versions and operating systems, which is great, but I can hardly imagine anyone wanting to test their website under Kazahakase 0.5 running on BSD Unix. Feature-wise, it allows you to enable and disable Javascript, Java and Flash and change the screen size. I find the latter very useful, especially nowadays when one has to take into account smartphone browsers with non-standard resolutions.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b90362dd-6cb5-4d3c-819c-89d56ac484a2/testing-01.jpg)](https://www.browsershots.org)

The interface is **not very user-friendly**. Selecting the browsers and options you want takes time, and because it is a Web service you have to do it over every time you want to take a screenshot. When (and if) you finally get your screenshots, there is no easy way to compare different captures in order to find rendering inconsistencies. HTTP redirect is not fully automated: BrowserShots displays the URL you are being redirected to, but you have to start the screenshot again manually.

The biggest disadvantage of BrowserShots—which, in my opinion, makes it practically unusable for a professional developer — is the response time. In our test scenario, it was more than 45 minutes. Note that a screenshot expires in 30 minutes, unless you manually extend it. As you can see from the shot below, BrowserShots has serious bugs with scrolling (see MSIE 8.0 screenshot) and at least one browser screenshot failed, even though it said the operation was successful.

[![Article image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0bb0655c-fe39-4a60-9485-66bae325c594/browsershots1.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0bb0655c-fe39-4a60-9485-66bae325c594/browsershots1.jpg)

### Conclusion [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#conclusion)

Unless you need only a single test on a particular browser, this service is not for you. Even then, by the way, it would probably take less time to install that browser, test the page and then uninstall it.

**Unique features:** None.

**Disadvantages:** Painfully slow.

## BrowserCam [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#browsercam)

BrowserCam is another well-known screenshot service. Unlike BrowserShots, this is a commercial service. The cheapest plan cost $159.80 a year and provides access for five users. The **interface is nice**. It allows you to create a project and specify the URL and browsers you want to capture, so that you do not have to do it all over again to re-test the page. But because it is a non-AJAX Web-based interface, its response time is not comparable to that of a native application, which is a bit annoying.

![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9e46d2fa-d905-431e-b53a-97b66fad3119/testing-09.jpg)

Browser support is slightly more limited than that of BrowserShots, but it is good enough for practical purposes; it supports multiple versions of IE, Firefox, Safari, Opera and Chrome, as well as some older browsers on OS X, Linux and multiple versions of Windows. Capture speed is decent: it took about two minutes to take a screenshot of our test scenario.

## BrowserShots [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#browsershots)

[BrowserShots](https://www.browsershots.org) is the oldest and best known free online multi-browser screenshot service. It supports the largest number of browsers: a total of 61 different browser versions and operating systems, which is great, but I can hardly imagine anyone wanting to test their website under Kazahakase 0.5 running on BSD Unix. Feature-wise, it allows you to enable and disable Javascript, Java and Flash and change the screen size. I find the latter very useful, especially nowadays when one has to take into account smartphone browsers with non-standard resolutions.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b90362dd-6cb5-4d3c-819c-89d56ac484a2/testing-01.jpg)](https://www.browsershots.org)

The interface is **not very user-friendly**. Selecting the browsers and options you want takes time, and because it is a Web service you have to do it over every time you want to take a screenshot. When (and if) you finally get your screenshots, there is no easy way to compare different captures in order to find rendering inconsistencies. HTTP redirect is not fully automated: BrowserShots displays the URL you are being redirected to, but you have to start the screenshot again manually.

The biggest disadvantage of BrowserShots—which, in my opinion, makes it practically unusable for a professional developer — is the response time. In our test scenario, it was more than 45 minutes. Note that a screenshot expires in 30 minutes, unless you manually extend it. As you can see from the shot below, BrowserShots has serious bugs with scrolling (see MSIE 8.0 screenshot) and at least one browser screenshot failed, even though it said the operation was successful.

[![Article image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0bb0655c-fe39-4a60-9485-66bae325c594/browsershots1.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0bb0655c-fe39-4a60-9485-66bae325c594/browsershots1.jpg)

### Conclusion [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#conclusion)

Unless you need only a single test on a particular browser, this service is not for you. Even then, by the way, it would probably take less time to install that browser, test the page and then uninstall it.

**Unique features:** None.

**Disadvantages:** Painfully slow.

## BrowserCam [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#browsercam)

BrowserCam is another well-known screenshot service. Unlike BrowserShots, this is a commercial service. The cheapest plan cost $159.80 a year and provides access for five users. The **interface is nice**. It allows you to create a project and specify the URL and browsers you want to capture, so that you do not have to do it all over again to re-test the page. But because it is a non-AJAX Web-based interface, its response time is not comparable to that of a native application, which is a bit annoying.

![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9e46d2fa-d905-431e-b53a-97b66fad3119/testing-09.jpg)

Browser support is slightly more limited than that of BrowserShots, but it is good enough for practical purposes; it supports multiple versions of IE, Firefox, Safari, Opera and Chrome, as well as some older browsers on OS X, Linux and multiple versions of Windows. Capture speed is decent: it took about two minutes to take a screenshot of our test scenario.

 

## BrowserShots [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#browsershots)

[BrowserShots](https://www.browsershots.org) is the oldest and best known free online multi-browser screenshot service. It supports the largest number of browsers: a total of 61 different browser versions and operating systems, which is great, but I can hardly imagine anyone wanting to test their website under Kazahakase 0.5 running on BSD Unix. Feature-wise, it allows you to enable and disable Javascript, Java and Flash and change the screen size. I find the latter very useful, especially nowadays when one has to take into account smartphone browsers with non-standard resolutions.

[![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b90362dd-6cb5-4d3c-819c-89d56ac484a2/testing-01.jpg)](https://www.browsershots.org)

The interface is **not very user-friendly**. Selecting the browsers and options you want takes time, and because it is a Web service you have to do it over every time you want to take a screenshot. When (and if) you finally get your screenshots, there is no easy way to compare different captures in order to find rendering inconsistencies. HTTP redirect is not fully automated: BrowserShots displays the URL you are being redirected to, but you have to start the screenshot again manually.

The biggest disadvantage of BrowserShots—which, in my opinion, makes it practically unusable for a professional developer — is the response time. In our test scenario, it was more than 45 minutes. Note that a screenshot expires in 30 minutes, unless you manually extend it. As you can see from the shot below, BrowserShots has serious bugs with scrolling (see MSIE 8.0 screenshot) and at least one browser screenshot failed, even though it said the operation was successful.

[![Article image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0bb0655c-fe39-4a60-9485-66bae325c594/browsershots1.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0bb0655c-fe39-4a60-9485-66bae325c594/browsershots1.jpg)

### Conclusion [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#conclusion)

Unless you need only a single test on a particular browser, this service is not for you. Even then, by the way, it would probably take less time to install that browser, test the page and then uninstall it.

**Unique features:** None.

**Disadvantages:** Painfully slow.

## BrowserCam [#](https://www.smashingmagazine.com/2010/06/cross-browser-testing-a-detailed-review-of-tools-and-services/#browsercam)

BrowserCam is another well-known screenshot service. Unlike BrowserShots, this is a commercial service. The cheapest plan cost $159.80 a year and provides access for five users. The **interface is nice**. It allows you to create a project and specify the URL and browsers you want to capture, so that you do not have to do it all over again to re-test the page. But because it is a non-AJAX Web-based interface, its response time is not comparable to that of a native application, which is a bit annoying.

![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9e46d2fa-d905-431e-b53a-97b66fad3119/testing-09.jpg)

Browser support is slightly more limited than that of BrowserShots, but it is good enough for practical purposes; it supports multiple versions of IE, Firefox, Safari, Opera and Chrome, as well as some older browsers on OS X, Linux and multiple versions of Windows. Capture speed is decent: it took about two minutes to take a screenshot of our test scenario.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
