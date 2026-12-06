# How to get store URL by store code or store Id

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-29T21:10:00.000-07:00
- **Last updated:** 2013-06-29T21:10:00.843-07:00
- **Labels:** Magento Tips & Tricks
- **Original article:** [https://honeyvig.blogspot.com/2013/06/how-to-get-store-url-by-store-code-or.html](https://honeyvig.blogspot.com/2013/06/how-to-get-store-url-by-store-code-or.html)
- **Blogger post ID:** `4167145931037136782`

---

Here are 2 ways to get home URL of Magento stores

**1. By store CODE**

01

02

03

04

05

06

07

08

09

10

11

12

13

`function` `getStoreByCode(``$storeCode``)`

`{`

`        ``$stores` `= ``array_keys``(Mage::app()->getStores());`

`        ``foreach``(``$stores` `as` `$id``){`

`          ``$store` `= Mage::app()->getStore(``$id``);`

`          ``if``(``$store``->getCode()==``$storeCode``) {`

`            ``return` `$store``;`

`          ``}`

`         ``}`

`         ``return` `null; ``// if not found`

`}`

`$store` `= getStoreByCode(``'default'``);`

`$store``->getUrl(``''``);`

**2. By store ID**

1

2

`$storeId` `= 1;`

`Mage::getModel(``'core/store'``)->load(``$storeId``)->getUrl(``''``);`

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
