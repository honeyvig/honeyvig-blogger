# SharePoint 2010 - How to configure multiple search core results web parts on a page?

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-07-22T08:24:00.001-07:00
- **Last updated:** 2012-07-22T08:24:23.320-07:00
- **Labels:** SharePoint 2010 Search, SharePoint search results
- **Original article:** [https://honeyvig.blogspot.com/2012/07/sharepoint-2010-how-to-configure.html](https://honeyvig.blogspot.com/2012/07/sharepoint-2010-how-to-configure.html)
- **Blogger post ID:** `2789626068533899602`

---

**What?**

How to configure multiple search core results web parts on a SharePoint 2010 page?

**Why?**

So what's a big deal in dropping multiple search core results web parts on one page?

When multiple search core results web parts exist on a page each with
own query specified in either "Append Text To Query" or "Fixed Keyword
Query", then one of the search core results web parts returns wrong
results.

**How?**

In order  to segregate the results for the two search core results web parts, we need to use a property called “*Cross Web Part Query ID*” on the basis of
which the search results are rendered. Whenever multiple search web
parts are configured and we want them to display different query
results, then we should make sure to change the “Cross Web Part Query
ID” for each web part.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiIS0ZN6yuunuHhOYD2oVOQrgVp0u1e6GRNoQvtx57ZKYwlCaJqenuOVjSJcRcvD-zc28xYXiDQE5IwEjq5JDD3IDhT2nnl3U4ozyki-5SONxw8WY3R1RVr2Nhl29tej2bv3BKThG_hyphenhyphenkY/s1600/Search+Properties.PNG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiIS0ZN6yuunuHhOYD2oVOQrgVp0u1e6GRNoQvtx57ZKYwlCaJqenuOVjSJcRcvD-zc28xYXiDQE5IwEjq5JDD3IDhT2nnl3U4ozyki-5SONxw8WY3R1RVr2Nhl29tej2bv3BKThG_hyphenhyphenkY/s1600/Search+Properties.PNG)

Reference: [http://technet.microsoft.com/en-us/library/gg549987.aspx](http://technet.microsoft.com/en-us/library/gg549987.aspx) [http://joeprakash.wordpress.com/2011/11/01/configuring-multiple-search-core-results-web-part-on-a-sharpoint-2010-page/](http://joeprakash.wordpress.com/2011/11/01/configuring-multiple-search-core-results-web-part-on-a-sharpoint-2010-page/)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
