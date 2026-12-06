# Magento 1.5 How to get attribute id by attribute code

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-02-08T20:29:00.000-08:00
- **Last updated:** 2013-06-22T20:30:35.649-07:00
- **Labels:** attributes, magento 1.5.1
- **Original article:** [https://honeyvig.blogspot.com/2012/02/magento-15-how-to-get-attribute-id-by.html](https://honeyvig.blogspot.com/2012/02/magento-15-how-to-get-attribute-id-by.html)
- **Blogger post ID:** `3575180585191392813`

---

Magento uses attribute_id  as a foreign key from many tables to make
relationship with the eav_attribute table. Because the attribute ID is
auto increment and it will be different from many Magento databases and
you only know the attribute code, so you want to retrieve the attribute
ID  from attribute code?

[![Article image](http://www.magentotricks.com/wp-content/uploads/2012/03/eav_attribute_table-300x142.jpg)](http://www.magentotricks.com/wp-content/uploads/2012/03/eav_attribute_table.jpg)

Table eav_attribute

There is a way to get attribute_id of an attribute from its code.
 E.g. you want to get attribute id by an attribute code “manufacturer”

`$eavAttribute` `= ``new` `Mage_Eav_Model_Mysql4_Entity_Attribute();`

`$code` `= ``$eavAttribute``->getIdByCode(``'catalog_product'``, ``'manufacturer'``);`

**Checked at**

- Magento 1.5.1

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
