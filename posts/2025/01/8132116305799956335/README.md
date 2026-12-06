# Tight Mode: Why Browsers Produce Different Performance Results

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-01-30T01:11:00.000-08:00
- **Last updated:** 2025-03-17T02:16:15.488-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2025/01/tight-mode-why-browsers-produce.html](https://honeyvig.blogspot.com/2025/01/tight-mode-why-browsers-produce.html)
- **Blogger post ID:** `8132116305799956335`

---

We know that browsers do all sorts of different things under the hood. One of those things is the way they not only *fetch* resources like images and scripts from the server but how they [prioritize those resources](https://www.debugbear.com/blog/request-priorities?utm_campaign=sm-7).
 Chrome and Safari have implemented a “Tight Mode” that constrains which
 resources are loaded and in what order, but they each take drastically
different approaches to it. With so little information about Tight Mode
available, this article attempts a high-level explanation of what it is,
 what triggers it, and how it is treated differently in major browsers.

I was chatting with [Debug](https://www.debugbear.com?utm_campaign=sm-7)[B](https://www.debugbear.com)[ear](https://www.debugbear.com)’s Matt Zeunert and, in the process, he casually mentioned this thing called **Tight Mode**
 when describing how browsers fetch and prioritize resources. I wanted
to nod along like I knew what he was talking about but ultimately had to
 ask: *What the heck is “Tight” mode?*

What I got back were
 two artifacts, one of them being the following video of Akamai web
performance expert Robin Marx speaking at We Love Speed in France a few
weeks ago:

 

The other artifact is a Google document originally published by [Patrick Meenan](https://blog.patrickmeenan.com) in 2015 but updated somewhat recently in November 2023. Patrick’s blog has been inactive since 2014, so I’ll simply [drop a link to the Google document for you to review](https://docs.google.com/document/d/1bCDuq9H1ih9iNjgzyAL0gpwNFiEP4TZS-YLRp_RuMlc/edit?tab=t.0#).

That’s
 all I have and what I can find on the web about this thing called Tight
 Mode that appears to have so much influence on the way the web works.
Robin acknowledged the lack of information about it in his presentation,
 and the amount of first-person research in his talk is noteworthy and
worth calling out because it attempts to describe and illustrate how
different browsers fetch different resources with different
prioritization. Given the dearth of material on the topic, I decided to
share what I was able to take away from Robin’s research and Patrick’s
updated article.

## It’s The First of Two Phases [#](https://www.smashingmagazine.com/2025/01/tight-mode-why-browsers-produce-different-performance-results/#it-s-the-first-of-two-phases)

The
 fact that Patrick’s original publication date falls in 2015 makes it no
 surprise that we’re talking about something roughly 10 years old at
this point. The 2023 update to the publication is already fairly old in
“web years,” yet Tight Mode is still nowhere when I try looking it up.

So, how do we define Tight Mode? This is how Patrick explains it:

“Chrome
 loads resources in 2 phases. “Tight mode” is the initial phase and
constraints [sic] loading lower-priority resources until the body is
attached to the document (essentially, after all blocking scripts in the
 head have been executed).”

— Patrick Meenan

OK,
so we have this two-part process that Chrome uses to fetch resources
from the network and the first part is focused on anything that isn’t a
“lower-priority resource.” We have ways of telling browsers which
resources *we* think are low priority in the form of the [Fetch Priority API](https://web.dev/articles/fetch-priority)
 and lazy-loading techniques that asynchronously load resources when
they enter the viewport on scroll — all of which Robin covers in his
presentation. But Tight Mode has its own way of determining what
resources to load first.

[![Chrome Tight Mode screenshot](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/1-chrome-tight-mode.png)](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/1-chrome-tight-mode.png)Figure 1: Chrome loads resources in two phases, the first of which is called “Tight Mode.” ([Large preview](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/1-chrome-tight-mode.png))

Tight
 Mode discriminates resources, taking anything and everything marked as
High and Medium priority. Everything else is constrained and left on the
 outside, looking in until the body is firmly attached to the document,
signaling that blocking scripts have been executed. It’s at that point
that resources marked with Low priority are allowed in the door during
the second phase of loading.

There’s a big caveat to that, but we’ll get there. The important thing to note is that…

## Chrome And Safari Enforce Tight Mode [#](https://www.smashingmagazine.com/2025/01/tight-mode-why-browsers-produce-different-performance-results/#chrome-and-safari-enforce-tight-mode)

Yes,
 both Chrome and Safari have some working form of Tight Mode running in
the background. That last image illustrates Chrome’s Tight Mode. Let’s
look at Safari’s next and compare the two.

[![A screenshot comparing Tight Mode in Chrome with Tight Mode in Safari.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/2-tight-mode-chrome-vs-safari.png)](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/2-tight-mode-chrome-vs-safari.png)Figure
 2: Comparing Tight Mode in Chrome with Tight Mode in Safari. Notice
that Chrome allows five images marked with High priority to slip out of
Tight Mode. ([Large preview](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/2-tight-mode-chrome-vs-safari.png))

Look
 at that! Safari discriminates High-priority resources in its initial
fetch, just like Chrome, but we get wildly different loading behavior
between the two browsers. Notice how Safari appears to exclude the first
 five PNG images marked with Medium priority where Chrome allows them.
In other words, Safari makes all Medium- and Low-priority resources wait
 in line until all High-priority items are done loading, even though
we’re working with the exact same HTML. You might say that Safari’s
behavior makes the most sense, as you can see in that last image that
Chrome seemingly excludes some High-priority resources out of Tight
Mode. There’s clearly some tomfoolery happening there that we’ll get to.

Where’s
 Firefox in all this? It doesn’t take any extra tightening measures when
 evaluating the priority of the resources on a page. We might consider
this the “classic” waterfall approach to fetching and loading resources.

[![Comparison of Chrome, Safari, and Firefox Tight Mode](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/3-tight-mode-chtome-safari-firefox.png)](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/3-tight-mode-chtome-safari-firefox.png)Figure 3: Chrome and Safari have implemented Tight Mode while Firefox maintains a simple waterfall.([Large preview](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/3-tight-mode-chtome-safari-firefox.png))
## Chrome And Safari Trigger Tight Mode Differently [#](https://www.smashingmagazine.com/2025/01/tight-mode-why-browsers-produce-different-performance-results/#chrome-and-safari-trigger-tight-mode-differently)

Robin
 makes this clear as day in his talk. Chrome and Safari are both Tight
Mode proponents, yet trigger it under differing circumstances that we
can outline like this:

ChromeSafari

Tight Mode triggeredWhile blocking JS in the `<head>` is busy.While blocking JS or CSS anywhere is busy.

Notice that Chrome only looks at the document `<head>` when prioritizing resources, and **only when it involves JavaScript**.
 Safari, meanwhile, also looks at JavaScript, but CSS as well, and
anywhere those things might be located in the document — regardless of
whether it’s in the `<head>` or `<body>`.
 That helps explain why Chrome excludes images marked as High priority
in Figure 2 from its Tight Mode implementation — it only cares about
JavaScript in this context.

So, even if Chrome encounters a script file with `fetchpriority="high"`
 in the document body, the file is not considered a “High” priority and
it will be loaded after the rest of the items. Safari, meanwhile, honors
 `fetchpriority` anywhere in the document. This helps explain
 why Chrome leaves two scripts on the table, so to speak, in Figure 2,
while Safari appears to load them during Tight Mode.

That’s not to say Safari isn’t doing anything weird in its process. Given the following markup:

```text
`<head>
  <!-- two high-priority scripts -->
  <script src="script-1.js"></script>
  <script src="script-1.js"></script>

  <!-- two low-priority scripts -->
  <script src="script-3.js" defer></script>
  <script src="script-4.js" defer></script>
</head>
<body>
  <!-- five low-priority scripts -->
  <img src="image-1.jpg">
  <img src="image-2.jpg">
  <img src="image-3.jpg">
  <img src="image-4.jpg">
  <img src="image-5.jpg">
</body>
`
```

…you might expect that Safari would delay the two Low-priority scripts in the `<head>` until the five images in the `<body>` are downloaded. But that’s not the case. Instead, Safari loads those two scripts during its version of Tight Mode.

[![Safari deferred scripts](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/4-safari-deferred-scripts-head.png)](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/4-safari-deferred-scripts-head.png)Figure 4: Safari treats deferred scripts in the `<head>` with High priority. ([Large preview](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/4-safari-deferred-scripts-head.png))
## Chrome And Safari Exceptions [#](https://www.smashingmagazine.com/2025/01/tight-mode-why-browsers-produce-different-performance-results/#chrome-and-safari-exceptions)

I
 mentioned earlier that Low-priority resources are loaded in during the
second phase of loading after Tight Mode has been completed. But I also
mentioned that there’s a big caveat to that behavior. Let’s touch on
that now.

According to Patrick’s article, we know that Tight Mode
is “the initial phase and constraints loading lower-priority resources
until the body is attached to the document (essentially, after all
blocking scripts in the head have been executed).” But there’s a second
part to that definition that I left out:

“In tight mode,
low-priority resources are only loaded if there are less than two
in-flight requests at the time that they are discovered.”

A-ha! So, there *is*
 a way for low-priority resources to load in Tight Mode. It’s when there
 are less than two “in-flight” requests happening when they’re detected.

Wait, what does “in-flight” even mean?

That’s
 what’s meant by less than two High- or Medium-priority items being
requested. Robin demonstrates this by comparing Chrome to Safari under
the same conditions, where there are only two High-priority scripts and
ten regular images in the mix:

```text
`<head>
  <!-- two high-priority scripts -->
  <script src="script-1.js"></script>
  <script src="script-1.js"></script>
</head>
<body>
  <!-- ten low-priority images -->
  <img src="image-1.jpg">
  <img src="image-2.jpg">
  <img src="image-3.jpg">
  <img src="image-4.jpg">
  <img src="image-5.jpg">
  <!-- rest of images -->
  <img src="image-10.jpg">
</body>
`
```

Let’s look at what Safari does first because it’s the most straightforward approach:

[![Safari Tight Mode](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/5-safari-tight-mode.jpg)](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/5-safari-tight-mode.jpg)([Large preview](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/5-safari-tight-mode.jpg))

Nothing
 tricky about that, right? The two High-priority scripts are downloaded
first and the 10 images flow in right after. Now let’s look at Chrome:

[![Chrome Tight Mode](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/6-chrome-tight-mode.jpg)](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/6-chrome-tight-mode.jpg)([Large preview](https://files.smashing.media/articles/tight-mode-why-browsers-produce-different-performance-results/6-chrome-tight-mode.jpg))

We
 have the two High-priority scripts loaded first, as expected. But then
Chrome decides to let in the first five images with Medium priority,
then excludes the last five images with Low priority. What. The. Heck.

The reason is a noble one: Chrome wants to load the first five images because, presumably, the [Largest Contentful Paint](https://www.debugbear.com/docs/metrics/largest-contentful-paint?utm_campaign=sm-7)
 (LCP) is often going to be one of those images and Chrome is hedging
bets that the web will be faster overall if it automatically handles
some of that logic. Again, it’s a noble line of reasoning, even if it
isn’t going to be 100% accurate. It does muddy the waters, though, and
makes understanding Tight Mode a lot harder when we see Medium- and
Low-priority items treated as High-priority citizens.

Even muddier
 is that Chrome appears to only accept up to two Medium-priority
resources in this discriminatory process. The rest are marked with Low
priority.

That’s what we mean by “less than two in-flight
requests.” If Chrome sees that only one or two items are entering Tight
Mode, then **it automatically prioritizes up to the first five non-critical images** as an LCP optimization effort.

Truth
 be told, Safari does something similar, but in a different context.
Instead of accepting Low-priority items when there are less than two
in-flight requests, Safari accepts both Medium and Low priority in Tight
 Mode and from anywhere in the document regardless of whether they are
located in the `<head>` or not. The exception is any asynchronous or deferred script because, as we saw earlier, those get loaded right away anyway.

## How To Manipulate Tight Mode [#](https://www.smashingmagazine.com/2025/01/tight-mode-why-browsers-produce-different-performance-results/#how-to-manipulate-tight-mode)

This
 might make for a great follow-up article, but this is where I’ll refer
you directly to Robin’s video because his first-person research is worth
 consuming directly. But here’s the gist:

- We have these high-level features that can help influence priority, including **resource hints** (i.e., `preload` and `preconnect`), the [**Fetch Priority API**](https://www.debugbear.com/blog/fetchpriority-attribute?utm_campaign=sm-7), and **lazy-loading techniques**.

- We can indicate `fetchpriority="high"` and `fetchpriority="low"` on items.

```text
`<img src="lcp-image.jpg" fetchpriority="high">
<link rel="preload" href="defer.js" as="script" fetchpriority="low">
`
```

- Using `fetchpriority="high"` is one way we can get items lower in the source included in Tight Mode. Using `fetchpriority="low` is one way we can get items higher in the source excluded from Tight Mode.

- For Chrome, this works on images, asynchronous/deferred scripts, and scripts located at the bottom of the `<body>`.

- For Safari, this only works on images.

Again, watch Robin’s talk for the full story [starting around the 28:32 marker](https://youtu.be/p0lFyPuH8Zs?feature=shared&t=1712).

## That’s Tight… Mode [#](https://www.smashingmagazine.com/2025/01/tight-mode-why-browsers-produce-different-performance-results/#that-s-tight-mode)

It’s
 bonkers to me that there is so little information about Tight Mode
floating around the web. I would expect something like this to be
well-documented somewhere, certainly over at Chrome Developers or
somewhere similar, but all we have is a lightweight Google Doc and a
thorough presentation to paint a picture of how two of the three major
browsers fetch and prioritize resources. Let me know if you have
additional information that you’ve either published or found — I’d love
to include them in the discussion.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
