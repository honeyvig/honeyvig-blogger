# Cloudflare offers way to block AI Overviews – will Google comply?

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-12-31T02:47:00.000-08:00
- **Last updated:** 2025-12-31T02:47:49.943-08:00
- **Labels:** Business SEO
- **Original article:** [https://honeyvig.blogspot.com/2025/12/cloudflare-offers-way-to-block-ai_31.html](https://honeyvig.blogspot.com/2025/12/cloudflare-offers-way-to-block-ai_31.html)
- **Blogger post ID:** `8902466424036267689`

---

## Cloudflare’s new
Content Signals limit AI use of your content via robots.txt. However,
it’s unclear whether Google or others will comply.

Cloudflare today announced a new feature that allows you signal via [robots.txt](https://searchengineland.com/robots-txt-seo-453779) whether your content can be used in [Google’s AI Overviews](https://www.google.com/search?ved=1t:260882&q=Google+AI+Overviews&bbid=9165069509664255576&bpid=8902466424036267689) (as well as for [AI training](https://www.google.com/search?ved=1t:260882&q=AI+training&bbid=9165069509664255576&bpid=8902466424036267689)).

- Cloudflare’s new Content Signals Policy is meant to give publishers
more control over how [crawlers and bots](https://www.google.com/search?ved=1t:260882&q=crawlers+and+bots+definition&bbid=9165069509664255576&bpid=8902466424036267689) use their data, beyond
[traditional directives](https://www.google.com/search?ved=1t:260882&q=traditional+directives+robots.txt&bbid=9165069509664255576&bpid=8902466424036267689) that only regulate crawling and indexing.

**How it works**. The policy adds three new machine-readable directives to robots.txt:

- `[search](https://www.google.com/search?ved=1t:260882&q=search+directive+robots.txt&bbid=9165069509664255576&bpid=8902466424036267689)`: permission for building a search index and showing links/snippets (traditional search).

- `[ai-input](https://www.google.com/search?ved=1t:260882&q=ai-input+robots.txt&bbid=9165069509664255576&bpid=8902466424036267689)`: permission to use content as input for [AI-generated answers](https://www.google.com/search?ved=1t:260882&q=AI-generated+answers&bbid=9165069509664255576&bpid=8902466424036267689).

- `[ai-train](https://www.google.com/search?ved=1t:260882&q=ai-train+robots.txt&bbid=9165069509664255576&bpid=8902466424036267689)`: permission to use content for training AI models.

For example:

`[User-Agent](https://www.google.com/search?ved=1t:260882&q=User-Agent+robots.txt&bbid=9165069509664255576&bpid=8902466424036267689): * `
`[Content-Signal](https://www.google.com/search?ved=1t:260882&q=Content-Signal+robots.txt&bbid=9165069509664255576&bpid=8902466424036267689): search=yes, ai-train=no `
`Allow: /`

Cloudflare will automatically add these directives for millions of
customer sites that already use its managed robots.txt service.

**Yes, but. **Google has not committed to honoring these instructions.

- [Cloudflare CEO Matthew Prince](https://www.google.com/search?ved=1t:260882&q=Cloudflare+CEO+Matthew+Prince&bbid=9165069509664255576&bpid=8902466424036267689) told [The Information](https://www.theinformation.com/briefings/cloudflare-sets-fight-googles-ai-overviews-access)
 (subscription required) that Google was given a heads up about content
signals, but has not said whether it will respect the new signals.

- [Robots.txt directives](https://www.google.com/search?ved=1t:260882&q=Robots.txt+directives&bbid=9165069509664255576&bpid=8902466424036267689) are not legally binding, and Cloudflare acknowledged that some companies may ignore them.

**Why we care. **Will Google or other AI companies
voluntarily comply? I doubt it. Still, this new option at least gives
you a way to push back – a way to say “yes to search, no to AI
Overviews,” a control that simply didn’t exist before. That matters
because AI-generated answers have been widely criticized for eroding
traffic and providing little to no value in return.

**Bigger picture:**

- Cloudflare says bots could exceed human traffic on the internet by
2029, raising the stakes for giving publishers tools to manage how their
 content is reused.

- The company has released its Content Signals Policy under a **[CC0 license](https://www.google.com/search?ved=1t:260882&q=CC0+license&bbid=9165069509664255576&bpid=8902466424036267689)** to encourage adoption beyond its own customer base, hoping it becomes a broader industry standard.

- But Cloudflare also notes signals alone aren’t enough. Publishers
who want stricter control should combine them with [bot management](https://www.google.com/search?ved=1t:260882&q=bot+management&bbid=9165069509664255576&bpid=8902466424036267689) and
[firewall rules](https://www.google.com/search?ved=1t:260882&q=firewall+rules&bbid=9165069509664255576&bpid=8902466424036267689).

**Bottom line**. Unless Google and others formally
recognize and adhere to these instructions, publishers remain caught in a
 lose-lose situation: keep content open and risk misuse, or shut it down
 altogether.

**Cloudflare’s announcement.** [Giving users choice with Cloudflare’s new Content Signals Policy](https://blog.cloudflare.com/content-signals-policy/)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
