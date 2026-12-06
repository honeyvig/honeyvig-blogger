# SharePoint 2010 pages throw JavaScript error "SP.Ribbon.PageState is null" when we try to connect 2 web parts on a publishing page

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-07-22T08:25:00.004-07:00
- **Last updated:** 2012-07-22T08:25:59.610-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2012/07/sharepoint-2010-pages-throw-javascript.html](https://honeyvig.blogspot.com/2012/07/sharepoint-2010-pages-throw-javascript.html)
- **Blogger post ID:** `7790803899361423278`

---

**What?**

SharePoint 2010 pages throw JavaScript error "SP.Ribbon.PageState is
null" when we try to connect 2 web parts on a publishing page

**Why?**

Don't know :) but I know a fix

**How?**

Adding the "Page Content" field to the page layout (add it to the
content type that the page layout is tagged to) has fixed the issue.

[http://www.chaitumadala.com/2012/05/sharepoint-2010-pages-throw-javascript.html#](http://www.chaitumadala.com/2012/05/sharepoint-2010-pages-throw-javascript.html#)

- <PublishingWebControls:RichHtmlField id="PageContent" FieldName="PublishingPageContent" runat="server">  

- </PublishingWebControls:RichHtmlField>

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
