# How to load a html content of static block in Magento template

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-27T21:08:00.000-07:00
- **Last updated:** 2013-06-27T21:08:00.365-07:00
- **Labels:** Magento Tips & Tricks
- **Original article:** [https://honeyvig.blogspot.com/2013/06/how-to-load-html-content-of-static.html](https://honeyvig.blogspot.com/2013/06/how-to-load-html-content-of-static.html)
- **Blogger post ID:** `7197207079851846567`

---

This is snippet for loading HTML content of block named as “company_information”

1

`$this``->getLayout()->createBlock(``'cms/block'``)->setBlockId(``'company_information'``)->toHtml()`

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
