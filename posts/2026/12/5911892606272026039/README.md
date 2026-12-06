# Core Web Vitals Tools To Boost Your Web Performance Scores

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-12-02T01:24:00.113-08:00
- **Last updated:** 2026-12-02T01:24:00.113-08:00
- **Labels:** UI
- **Original article:** [https://honeyvig.blogspot.com/2026/12/core-web-vitals-tools-to-boost-your-web.html](https://honeyvig.blogspot.com/2026/12/core-web-vitals-tools-to-boost-your-web.html)
- **Blogger post ID:** `5911892606272026039`

---

The success of your website depends on the impression it leaves on its users. By optimizing your

In fact, several **user-centric metrics** are used to quantify web vitals. They keep evoling, too: as there were conversations around slowly adding accessibility and responsiveness as web vitals as well. In fact, **Core Web Vitals** are just a part of this large set of vitals.

It’s worth mentioning that good Core Web Vitals scores [don’t necessarily mean](https://philipwalton.com/articles/my-challenge-to-the-web-performance-community/) that your website scores in high 90s on Lighthouse. You might have a pretty suboptimal Lighthouse score while having green Core Web Vitals scores. Ultimately, for now it seems that it’s only the latter that [contribute to SEO ranking](https://developers.google.com/search/blog/2021/11/bringing-page-experience-to-desktop) — both on mobile and on desktop.

While most of the tools covered below only rely on field metrics, others use a mix of both field and lab metrics.
 1

## PageSpeed Compare

[PageSpeed Compare](https://pagespeed.compare) is a page speed evaluation and benchmarking tool. It measures the web performance of a single page using [Google PageSpeed Insights](https://pagespeed.web.dev/). It can also compare the performance of multiple pages of your site or those of your competitors’ websites. It evaluates lab metrics, field metrics, page resources, DOM size, CPU time, and potential savings for a website. PageSpeed Compare measures vitals like FCP, LCP, FID, CLS, and others using land and field data.

[![Filmstripes: render timelines](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/2921a25d-a7ea-4afb-ab9a-9b358287d1f5/pagespeed-compare-01.png)](https://pagespeed.compare)You can compare your website against your competitors in a film stripes on Pagespeed Compare.

The report it generates lists the resources loaded by a page, the overall size for each resource type category, and the number of requests made for each type. Additionally, it examines the number of **third-party requests** and resources a page makes. It also lists cached resources and identifies unused Javascript. PageSpeed Compare checks the DOM of the page and breaks down its size, complexity, and children. It also identifies unused images and layout shifts in a graph.

When it comes to **CPU time**, the tool breaks down CPU time spent for various tasks, Javascript execution time, and CPU blocking. Lastly, it recommends optimizations you can make to improve your page. It graphs server, network, CSS, Javascript, critical content, and image optimizations to show the potential savings you could gain by incorporating fixes into your site. It gives resource-specific suggestions you could make to optimize the performance of your page. For example, it could recommend that you remove unused CSS and show you the savings this would give in a graph.

[![PageSpeed Compare pulls data from Google’s CrUX report and shows the distribution of experiences for multiple websites.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1fc149cd-fbc5-4c99-9896-308caf7e38f6/pagespeed-compare-02.png)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1fc149cd-fbc5-4c99-9896-308caf7e38f6/pagespeed-compare-02.png)PageSpeed Compare web performance report for Toshiba, Dell and Acer. ([Large preview](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1fc149cd-fbc5-4c99-9896-308caf7e38f6/pagespeed-compare-02.png))

PageSpeed Compare provides **web performance reports** in a dashboard-alike overview with a set of graphs. You can compare **up to 12 pages at once** and presents the report in a simple and readable way since it uses PageSpeed Insights to generate reports. Network and CPU are throttled for lab data tests for more realistic conditions.

## Bulk Core Web Vitals Check

[Experte’s Bulk Core Web Vitals Check](https://www.experte.com/web-vitals) is a free tool that crawls up to 500 pages of the entire domain and provides an overview of the Core Web Vitals scores for them. Once the tool has crawled all the pages, it starts performing a **Core Web Vitals check** for each page and returns the results in a table. Running the test takes a while, as each web page test is done one at a time. So it’s a good idea to let it run for **15-30 mins** to get your results.

[![Bulk Core Web Vitals check](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ad48d47f-74c8-4fc8-9c03-c3287a07f274/core-web-vitals-bulk-checker.png)](https://www.experte.com/web-vitals)[Bulk Core Web Vitals Check](https://www.experte.com/web-vitals) crawls your domain and reports Core Web Vitals scores for up to 500 pages. 

What’s the benefit then? As a result, you get a full overview of the pages that perform best, and **pages that perform worst** — and can compare the values over time. Under the hood, the tool uses Pagespeed Insights to measure Core Web Vitals.

You can **export the results as a CSV file** for Excel, Google Sheets or Apple Pages. The table format in which the results are returned makes it easy to compare web vitals across different pages. The tests can be run for both mobile and desktop.

Alternatively, you can also check David Gossage’s article on [How to review Core Web Vitals scores in bulk](https://seogreetings.com/blogs/news/review-core-web-vitals-scores-in-bulk), in which he shares the scripts and how to get an API key to run the script manually without any external tools or services.

## Treo

If you’re looking for a slightly more advanced option for bulk Core Web Vitals check, this tool will cover your needs well. [Treo Site Speed](https://treo.sh/sitespeed) also performs site speed audits using data from the Chrome UX Report, [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) and [PageSpeed Insights](https://pagespeed.web.dev/).

[![Treo Site Speed](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1d686916-e6f9-4fd9-92da-5d6d7ca00770/treo.png)](https://treo.sh/sitespeed)[Treo](https://treo.sh/sitespeed) provides a very detailed overview of your performance metrics, including geography and experimental metrics, such as Interaction to Next Paint. ([Large preview](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1d686916-e6f9-4fd9-92da-5d6d7ca00770/treo.png))

The audits can be performed across **various devices and network conditions**. Additionally though, with [Treo](https://treo.sh/), you can track the performance of all your pages across your sitemap, and even set up **alerts for performance regressions**. Additionally, you can receive monthly updates on your website’s performance.

[![Treo Site Speed](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c5af1ab7-14b3-4fb9-874d-fc9ffc31d8d5/treo-core-web-vitals-sitemap-scan.jpeg)](https://treo.sh)[Treo](https://treo.sh) crawls the entire site and highlights outliers for your Core Web Vitals scores.

With Treo Site Speed, you can also **benchmark a website against competitors**. [The reports Treo generates](https://treo.sh/sites) are comprehensive, broken down by devices and geography. They are granular and available at domain and page levels. You can export the reports or access their data using an API. They are also **shareable**.

[![Treo Site Speed](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/aac6dfb7-0fe7-4ab1-a719-9c1f1011c76f/treo-sitemap-scan.png)](https://treo.sh)[Treo](https://treo.sh) crawls the entire site and highlights outliers for your Core Web Vitals scores.

## WebPageTest Core Web Vitals Test

[WebPageTest](https://www.webpagetest.org/) is, of course, a performance testing suite on its own. Yet one of the useful features it provides is a detailed breakdown of [Core Web Vitals metrics](https://www.webpagetest.org/webvitals) and pointers to problematic areas and how to fix them.

[![WebPageTest: observed web vitals metrics](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4ab12dbc-2453-487c-8e3b-fb10bc7f18c9/webpagetest.png)](https://www.webpagetest.org/webvitals)[WebPageTest](https://www.webpagetest.org/) reports the Core Web Vitals scores — along with suggestions for improvements.

There are also plenty of Core Web Vitals-related details in the [actual performance audit](https://www.webpagetest.org/result/220808_BiDcMJ_6EY/3/experiments/), along with suggestions for improvements which you can turn on without changing a line of code. For some, you will need a pro account though.

## Cumulative Layout Shift Debuggers

Basically, the [CLS Debugger](https://webvitals.dev/cls) **helps you visualize CLS**. It uses the [Layout Instability API](https://developer.mozilla.org/en-US/docs/Web/API/Layout_Instability_API) in Chromium to load pages and calculate their CLS. The CLS is calculated for both mobile and desktop devices and takes a few minutes to complete. The network and CPU are throttled during the test, and the pages are requested from the US.

The **CLS debugger generates a GIF image** with animations showing how the viewport elements shift. The generated GIF is important in practically visualizing layout shifts. The elements that contribute most to CLS are marked with squares to see their size and layout shift visually. They are also listed in a table together with their CLS scores.

[![Article image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c87c902f-e267-4ded-90ee-af9407a33c4d/webvitals-dev.gif)](https://webvitals.dev/cls)
[CLS debugger](https://webvitals.dev/cls) in action: highlighting the shifts frame by frame.

Although the CLS is calculated as a lab metric initially, the CLS debugger receives CLS measurements from the Chrome UX Report as well. The CLS, then, is a rolling average of the past 28 days. The CLS debugger allows you to ignore cookie interstitials — plus, you can generate reports for specific countries, too.

Alternatively, you can also use the [Layout Shift GIF Generator](https://defaced.dev/tools/layout-shift-gif-generator/). The tool is available on [its webpage](https://defaced.dev/tools/layout-shift-gif-generator/) or as a [command line tool](https://www.npmjs.com/package/layout-shift-gif). With the CLI tool, you can specify additional options, such as the **viewport width and height**, cookies to supply to the page, the GIF output options, and the CLS calculation method.

## Polypane Web Vitals

If you want to keep your Core Web Vitals scores nearby during development, [Polypane Web Vitals](https://polypane.app/docs/web-vitals/) is a fantastic feature worth looking into. [Polypane](https://polypane.app/) is a standalone browser for web development, that includes tools for accessibility, responsive design and, most recently, performance and Core Web Vitals, too.

[![Article image](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ba2d4fc2-6c40-4cd5-a87b-7161376d5755/core-web-vitals-largest-contentful-paint.png)](https://polypane.app/docs/web-vitals/)[Polypane](https://polypane.app/docs/web-vitals/) strikes again, now with the Core Web Vitals feature. 

You can automatically gather Web Vitals scores for each page, and these are then shown at the bottom of your page. The tool also provides LCP visualization, and shows layout shifts as well.

## Noteable Mentions

- [Calibre’s Core Web Vitals Checker](https://calibreapp.com/tools/core-web-vitals-checker) allows you to check Core Web Vitals for your page with one click. It uses data from the Chrome UX Report and measures LCP, CLS, FID, TTFB, INP and FCP.

[![Article image](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6ef5d053-91ca-431b-88b3-c7d4fd9b6cec/calibre.png)](https://calibreapp.com/tools/core-web-vitals-checker)[Calibre](https://calibreapp.com/tools/core-web-vitals-checker) displays Core Web Vitals as well: just enter the URL, and get the results. Easy. 

- [CrUX Compare](https://crux-compare.netlify.app/) is a little free tool that allows you to add a few sites and compare their Core Web Vitals scores side-by-side.

- [Web Vitals JavaScript library](https://github.com/GoogleChrome/web-vitals) is a tiny library for measuring all the Web Vitals metrics on real users on your site.

- An In-Depth Guide To Measuring Core Web Vitals is a guide by Barry Pollard on how to measure Core Web Vitals, detect issues and solve them, on Smashing Magazine.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
