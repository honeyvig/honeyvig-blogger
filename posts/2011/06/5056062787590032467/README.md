# Magento 1.3 How to get configured values

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-06-08T20:31:00.000-07:00
- **Last updated:** 2013-06-22T20:32:07.845-07:00
- **Labels:** configuration, magento 1.3
- **Original article:** [https://honeyvig.blogspot.com/2011/06/magento-13-how-to-get-configured-values.html](https://honeyvig.blogspot.com/2011/06/magento-13-how-to-get-configured-values.html)
- **Blogger post ID:** `5056062787590032467`

---

User can modify the configured values at Backend > System >
Configuration and Magento stores the configured values in the table
core_config_data

[![Article image](http://www.magentotricks.com/wp-content/uploads/2012/03/core_config_data-300x54.jpg)](http://www.magentotricks.com/wp-content/uploads/2012/03/core_config_data.jpg)

Table core_config_data

You can retrieve that value by the path of
configured value. Here is the code if you want to get custom email 1 at
System > Configuration > General > Store Email Address >
Custom Email 1 > Sender Email

1

`$custom1_email` `= Mage::getStoreConfig(``'trans_email/ident_custom1/email'``);`

Have fun ![:)](http://www.magentotricks.com/wp-includes/images/smilies/icon_smile.gif)

**Checked at:**

- Magento 1.3.1+

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
