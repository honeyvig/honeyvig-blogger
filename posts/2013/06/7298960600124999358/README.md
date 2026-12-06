# Magento: How to get all attribute codes by product object or attribute set ID

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-30T21:12:00.000-07:00
- **Last updated:** 2013-06-30T21:12:00.018-07:00
- **Labels:** Magento 1.7.0.2
- **Original article:** [https://honeyvig.blogspot.com/2013/06/magento-how-to-get-all-attribute-codes.html](https://honeyvig.blogspot.com/2013/06/magento-how-to-get-all-attribute-codes.html)
- **Blogger post ID:** `7298960600124999358`

---

Today, I’m writing an script for exporting Magento products to an XML
file. In my PHP script, I have decided to create an class for holding
the data of Magento product. In that class which defines all attributes
from a product like the editing product screen from back-end

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKyZtK9gtVoQK5ahAIv2MNekLk1QjR1mwPf9O46_0G8mz4Jd5YLOUyimzJ7GQOQDRZ3sWOqmaCNbQXgUb3pdGuRMf9UggWxdK94oOgwfel4NX2n2kluZWPXnGP8km4kCrbAPAF0Tnfgg/s640/12-10-2012-11-07-40-AM.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKyZtK9gtVoQK5ahAIv2MNekLk1QjR1mwPf9O46_0G8mz4Jd5YLOUyimzJ7GQOQDRZ3sWOqmaCNbQXgUb3pdGuRMf9UggWxdK94oOgwfel4NX2n2kluZWPXnGP8km4kCrbAPAF0Tnfgg/s1600/12-10-2012-11-07-40-AM.png)

But I see there are many attributes from this screen so it will be
hard for us to define all attribute manually. I have found the way to
get all attribute code from an attribute set ID of product.

Here is the code snippet you can also use:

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

17

18

19

20

21

22

23

24

25

26

27

28

29

30

31

`function` `getAttributeCodes(``$product``)`

`{`

`        ``// get attribute set ID from product`

`        ``$setId` `= ``$product``->getAttributeSetId();`

`        ``$groups` `= Mage::getModel(``'eav/entity_attribute_group'``)`

`            ``->getResourceCollection()`

`            ``->setAttributeSetFilter(``$setId``)`

`            ``->setSortOrder()`

`            ``->load();`

`            ` 

`        ``/* @var $node Mage_Eav_Model_Entity_Attribute_Group */`

`        ``$attributeCodes` `= ``array``();`

`        ``foreach` `(``$groups` `as` `$group``) {`

`            ``$groupName`          `= ``$group``->getAttributeGroupName();`

`            ``$groupId`            `= ``$group``->getAttributeGroupId();`

 

`            ``$attributes` `= Mage::getResourceModel(``'catalog/product_attribute_collection'``)`

`                ``->setAttributeGroupFilter(``$group``->getId())`

`                ``->addVisibleFilter()`

`                ``->checkConfigurableProducts()`

`                ``->load();`

`            ``if` `(``$attributes``->getSize() > 0) {`

`                ``foreach` `(``$attributes``->getItems() ``as` `$attribute``) {`

`                    ``/* @var $child Mage_Eav_Model_Entity_Attribute */`

`                    ``$attributeCodes``[] = ``$attribute``->getAttributeCode();`

`                ``}`

`            ``}`

`        ``}`

 

`        ``return` `$attributeCodes``;`

`}`

[https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKyZtK9gtVoQK5ahAIv2MNekLk1QjR1mwPf9O46_0G8mz4Jd5YLOUyimzJ7GQOQDRZ3sWOqmaCNbQXgUb3pdGuRMf9UggWxdK94oOgwfel4NX2n2kluZWPXnGP8km4kCrbAPAF0Tnfgg/s1600/12-10-2012-11-07-40-AM.png](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKyZtK9gtVoQK5ahAIv2MNekLk1QjR1mwPf9O46_0G8mz4Jd5YLOUyimzJ7GQOQDRZ3sWOqmaCNbQXgUb3pdGuRMf9UggWxdK94oOgwfel4NX2n2kluZWPXnGP8km4kCrbAPAF0Tnfgg/s1600/12-10-2012-11-07-40-AM.png)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
