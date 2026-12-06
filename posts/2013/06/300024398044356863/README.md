# How to get child categories in Magento

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-26T21:06:00.000-07:00
- **Last updated:** 2013-06-26T21:06:00.422-07:00
- **Labels:** Magento
- **Original article:** [https://honeyvig.blogspot.com/2013/06/how-to-get-child-categories-in-magento.html](https://honeyvig.blogspot.com/2013/06/how-to-get-child-categories-in-magento.html)
- **Blogger post ID:** `300024398044356863`

---

Sometime you may want to get the child categories from a specified category Id. There is a way to do that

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

14

15

16

`public` `function` `getItems() `

`{`

`    ``$categoryId` `= 3;`

`    ``$category` `= Mage::getModel(``'catalog/category'``)->load(``$categoryId``);`

`    ``$children` `= ``$category``->getChildrenCategories();`

`    ``$items` `= ``array``();`

`    ``foreach` `(``$children` `as` `$child``)`

`    ``{`

`        ``$item` `= ``new` `stdClass();`

`        ``$item``->name = ``$child``->getName();`

`        ``$item``->link = ``$child``->getUrl();`

`        ``$items``[] = ``$item``;`

`    ``}`

`    ` 

`    ``return` `$items``;`

`}`

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
