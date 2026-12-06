# How To Fix Largest Contentful Paint Issues With Subpart Analysis

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-03-17T02:48:00.000-07:00
- **Last updated:** 2025-03-17T02:48:13.227-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2025/03/how-to-fix-largest-contentful-paint.html](https://honeyvig.blogspot.com/2025/03/how-to-fix-largest-contentful-paint.html)
- **Blogger post ID:** `4589775371652214259`

---

Struggling with slow Largest Contentful Paint (LCP)? Newly introduced by
 Google, LCP subparts help you pinpoint where page load delays come
from. Now, in the Chrome UX Report, this data provides real visitor
insights to speed up your site and boost rankings. It unpacks
what LCP subparts are, what they mean for your website speed, and how
you can measure them.

The [Largest Contentful Paint](https://www.debugbear.com/docs/metrics/largest-contentful-paint?utm_campaign=sm-9)
 (LCP) in Core Web Vitals measures how quickly a website loads from a
visitor’s perspective. It looks at how long after opening a page the
largest content element becomes visible. If your website is loading
slowly, that’s bad for user experience and can also cause your site to [rank lower in Google](https://developers.google.com/search/docs/appearance/page-experience#ranking).

When
 trying to fix LCP issues, it’s not always clear what to focus on. Is
the server too slow? Are images too big? Is the content not being
displayed? Google has been working to address that recently by
introducing [LCP subparts](https://www.debugbear.com/blog/lcp-subparts?utm_campaign=sm-9), which tell you where page load delays are coming from. They’ve also added this data to the [Chrome UX Report](https://www.debugbear.com/blog/chrome-user-experience-report?utm_campaign=sm-9), allowing you to see what causes delays for real visitors on your website!

Let’s take a look at what the LCP subparts are, what they mean for your website speed, and how you can measure them.

## The Four LCP Subparts [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#the-four-lcp-subparts)

LCP subparts split the Largest Contentful Paint metric into four different components:

- **Time to First Byte (TTFB)**: How quickly the server responds to the document request.

- **Resource Load Delay**: Time spent before the LCP image starts to download.

- **Resource Load Time**: Time spent downloading the LCP image.

- **Element Render Delay**: Time before the LCP element is displayed.

The
 resource timings only apply if the largest page element is an image or
background image. For text elements, the Load Delay and Load Time
components are always zero.

## How To Measure LCP Subparts [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#how-to-measure-lcp-subparts)

One way to measure how much each component contributes to the LCP score on your website is to use DebugBear’s [website speed test](https://www.debugbear.com/test/website-speed?utm_campaign=sm-9). Expand the Largest Contentful Paint metric to see subparts and other details related to your LCP score.

Here,
 we can see that TTFB and image Load Duration together account for 78%
of the overall LCP score. That tells us that these two components are
the most impactful places to start optimizing.

[![LCP Subparts](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/1-lcp-subparts.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/1-lcp-subparts.png)([Large preview](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/1-lcp-subparts.png))

What’s happening during each of these stages? A network [request waterfall](https://www.debugbear.com/docs/waterfall?utm_campaign=sm-9) can help us understand what resources are loading through each stage.

The
 LCP Image Discovery view filters the waterfall visualization to just
the resources that are relevant to displaying the Largest Contentful
Paint image. In this case, each of the first three stages contains one
request, and the final stage finishes quickly with no new resources
loaded. But that depends on your specific website and won’t always be
the case.

[![LCP image discovery](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/2-lcp-image-discovery.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/2-lcp-image-discovery.png)([Large preview](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/2-lcp-image-discovery.png))
## Time To First Byte [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#time-to-first-byte)

The first step to display the largest page element is fetching the document HTML. We recently published an [article about how to improve the TTFB metric](https://www.smashingmagazine.com/2025/02/time-to-first-byte-beyond-server-response-time/).

In
 this example, we can see that creating the server connection doesn’t
take all that long. Most of the time is spent waiting for the server to
generate the page HTML. So, to improve the TTFB, we need to speed up
that process or cache the HTML so we can skip the HTML generation
entirely.

## Resource Load Delay [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#resource-load-delay)

The “resource” we want to load is the LCP image. Ideally, we just have an `<img>` tag near the top of the HTML, and the browser finds it right away and starts loading it.

But sometimes, we get a [Load Delay](https://www.debugbear.com/blog/lcp-resource-load-delay?utm_campaign=sm-9), as is the case here. Instead of loading the image directly, the page uses `lazysize.js`, **an image lazy loading library** that only loads the LCP image once it has detected that it will appear in the viewport.

Part
 of the Load Delay is caused by having to download that JavaScript
library. But the browser also needs to complete the page layout and
start rendering content before the library will know that the image is
in the viewport. After finishing the request, there’s a CPU task (in
orange) that leads up to the [First Contentful Paint](https://www.debugbear.com/docs/metrics/first-contentful-paint?utm_campaign=sm-9) milestone, when the page starts rendering. Only then does the library trigger the LCP image request.

[![Load Delay](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/3-load-delay.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/3-load-delay.png)([Large preview](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/3-load-delay.png))

How do we optimize this? First of all, instead of using a lazy loading library, you can use the native [`loading="lazy"` image attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/img#loading). That way, loading images **no longer depends on first loading JavaScript code**.

But more specifically, [the LCP image should not be lazily loaded](https://www.debugbear.com/docs/lcp-lazily-loaded?utm_campaign=sm-9). That way, the browser can start loading it as soon as the HTML code is ready. According to Google, you should aim to [eliminate resource load delay entirely](https://web.dev/articles/optimize-lcp#1_eliminate_resource_load_delay).

## Resources Load Duration [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#resources-load-duration)

The [Load Duration subpart](https://www.debugbear.com/blog/lcp-resource-load-duration?utm_campaign=sm-9) is probably the most straightforward: you need to download the LCP image before you can display it!

In
 this example, the image is loaded from the same domain as the HTML.
That’s good because the browser doesn’t have to connect to a new server.

Other techniques you can use to reduce load delay:

- Use a [modern image format](https://www.debugbear.com/blog/image-formats?utm_campaign=sm-9) that provides better compression.

- Load images at a size that [matches the size they are displayed at](https://developer.chrome.com/docs/lighthouse/performance/uses-responsive-images).

- Deprioritize other resources that might [compete with the LCP image](https://www.debugbear.com/blog/bandwidth-competition-page-speed?utm_campaign=sm-9).

## Element Render Delay [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#element-render-delay)

The fourth and final LCP component, [Render Delay](https://www.debugbear.com/blog/lcp-render-delay?utm_campaign=sm-9), is often the most confusing. The resource has loaded, but for some reason, the browser isn’t ready to show it to the user yet!

Luckily,
 in the example we’ve been looking at so far, the LCP image appears
quickly after it’s been loaded. One common reason for render delay is
that **the LCP element is not an image**. In that case, the render delay is caused by **render-blocking scripts** and **stylesheets**. The text can only appear after these have loaded and the browser has completed the rendering process.

[![Render Delay](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/4-render-delay.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/4-render-delay.png)([Large preview](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/4-render-delay.png))

Another reason you might see render delay is when the website [preloads the LCP image](https://www.debugbear.com/blog/preload-largest-contentful-paint-image?utm_campaign=sm-9). Preloading is a good idea, as it practically eliminates any load delay and ensures the image is loaded early.

However,
 if the image finishes downloading before the page is ready to render,
you’ll see an increase in render delay on the page. And that’s fine!
You’ve improved your website speed overall, but after optimizing your
image, you’ve uncovered a new bottleneck to focus on.

[![Render Delay with preloaded LCP image](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/5-render-delay-preloaded-lcp-image.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/5-render-delay-preloaded-lcp-image.png)([Large preview](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/5-render-delay-preloaded-lcp-image.png))
## LCP Subparts In Real User CrUX Data [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#lcp-subparts-in-real-user-crux-data)

Looking
 at the Largest Contentful Paint subparts in lab-based tests can provide
 a lot of insight into where you can optimize. But all too often, the
LCP in [the lab doesn’t match what’s happening for real users](https://www.debugbear.com/blog/lcp-lab-field-differences?utm_campaign=sm-9)!

That’s why, in February 2025, Google started [including subpart data in the CrUX data report](https://developer.chrome.com/blog/crux-2025-02). It’s not (yet?) included in PageSpeed Insights, but you can see those metrics in DebugBear’s “Web Vitals” tab.

[![Subpart data in the CrUX data report](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/6-crux-lcp-subparts.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/6-crux-lcp-subparts.png)([Large preview](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/6-crux-lcp-subparts.png))

One super useful bit of info here is **the LCP resource type**: it tells you how many visitors saw the LCP element as a text element or an image.

Even
 for the same page, different visitors will see slightly different
content. For example, different elements are visible based on the device
 size, or some visitors will see a cookie banner while others see the
actual page content.

To make the data easier to interpret, Google only reports subpart data for images.

If
 the LCP element is usually text on the page, then the subparts info
won’t be very helpful, as it won’t apply to most of your visitors.

But breaking down text LCP is relatively easy: everything that’s not part of the TTFB score is render-delayed.

## Track Subparts On Your Website With Real User Monitoring [#](https://www.smashingmagazine.com/2025/03/how-to-fix-largest-contentful-issues-with-subpart-analysis/#track-subparts-on-your-website-with-real-user-monitoring)

[Lab data doesn’t always match what real users experience.](https://www.smashingmagazine.com/2023/08/running-page-speed-test-monitoring-versus-measuring/) CrUX data is superficial, **only reported for high-traffic pages**, and takes at least **4 weeks** to fully update after a change has been rolled out.

That’s why a [real-user monitoring tool like DebugBear](https://www.debugbear.com/real-user-monitoring?utm_campaign=sm-9) comes in handy when fixing your LCP scores. You can **track scores across all pages** on your website over time and get dedicated dashboards for each LCP subpart.

[![Dashboards for each LCP subpart](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/7-dashboards-each-lcp-subpart.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/7-dashboards-each-lcp-subpart.png)

You can also **review specific visitor experiences**, see what the LCP image was for them, inspect a request waterfall, and check LCP subpart timings. [Sign up for a free trial](https://www.debugbear.com/signup?utm_campaign=sm-9).

[![DebugBear tool where you can review visitor experiences and check LCP subpart timings](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/8-lcp-scores-visitor-experiences.png)](https://files.smashing.media/articles/how-fix-largest-contentful-issues-subpart-analysis/8-lcp-scores-visitor-experiences.png)

## Conclusion

Having
 more granular metric data available for the Largest Contentful Paint
gives web developers a big leg up when making their website faster.

Including
 subparts in CrUX provides new insight into how real visitors experience
 your website and can tell if the optimizations you’re considering would
 really be impactful.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
