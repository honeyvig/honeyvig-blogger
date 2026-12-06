# How To Open External Links In A New Tab - Easy Shopify Tutorial

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-08-14T04:42:00.001-07:00
- **Last updated:** 2022-08-14T04:42:08.634-07:00
- **Labels:** liquid, shopify
- **Original article:** [https://honeyvig.blogspot.com/2022/08/how-to-open-external-links-in-new-tab.html](https://honeyvig.blogspot.com/2022/08/how-to-open-external-links-in-new-tab.html)
- **Blogger post ID:** `3190828927558673284`

---

You can add some code to your theme that causes external links on
your online store to open in a new browser tab. This can be beneficial
because it helps to prevent customers from navigating away from your
online store. External links are URLs that direct customers to different
 websites, such as the links included in social media icons.

## Add some code to your theme's JavaScript file

To have external links open in a new browser tab, you need to edit your theme's JavaScript file.

-

In the **Assets** directory, click one of the following:

- `theme.js`

- `theme.js.liquid`

- `custom.js`

-

Paste the following code at the bottom of the file:

```text
`var links = document.links;
for (let i = 0, linksLength = links.length ; i < linksLength ; i++) {
  if (links[i].hostname !== window.location.hostname) {
    links[i].target = '_blank';
    links[i].rel = 'noreferrer noopener';
  }
}`
```

-

Click **Save**.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
