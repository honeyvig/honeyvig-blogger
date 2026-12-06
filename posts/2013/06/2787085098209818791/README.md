# Magento: how to get custom variables

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-22T20:55:00.003-07:00
- **Last updated:** 2013-06-22T20:56:03.668-07:00
- **Labels:** Magento Tips & Tricks
- **Original article:** [https://honeyvig.blogspot.com/2013/06/magento-how-to-get-custom-variables.html](https://honeyvig.blogspot.com/2013/06/magento-how-to-get-custom-variables.html)
- **Blogger post ID:** `2787085098209818791`

---

To get custom variable of Magento you have defined at System > Custom Variables, use the following code to get the values

`$plainValue` `= Mage::getModel(``'core/variable'``)->loadByCode(``'custom_variable_code'``)->getValue(``'plain'``);`

`$htmlValue` `= Mage::getModel(``'core/variable'``)->loadByCode(``'custom_variable_code'``)->getValue(``'html'``);`

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
