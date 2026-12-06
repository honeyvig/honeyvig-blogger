# magento 1.3 Fatal error: Method Varien_Object::__tostring() cannot take arguments in \lib\Varien\Object.php on line 488

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-06-22T20:48:00.000-07:00
- **Last updated:** 2013-06-22T20:48:45.339-07:00
- **Labels:** Magento Bug Fixes
- **Original article:** [https://honeyvig.blogspot.com/2012/06/magento-13-fatal-error-method.html](https://honeyvig.blogspot.com/2012/06/magento-13-fatal-error-method.html)
- **Blogger post ID:** `4636325376905156834`

---

When installing the Magento 1.3.2.4, you have got this error

*Fatal error: Method Varien_Object::__tostring() cannot take
arguments in D:\PamySoft\Study\Magento\Magento132\lib\Varien\Object.php
on line 488*

**Solution to fix: 2 steps**

*Step 1)  At the file: <magento>/lib/Varien/Object.php (Line 484)*

Change from:

`public` `function` `__toString(``array` `$arrAttributes` `= ``array``(), ``$valueSeparator``=``','``)`

to:

`public` `function` `__invoke(``array` `$arrAttributes` `= ``array``(), ``$valueSeparator``=``','``)`

*Step 2) At the File <magento>/app/code/core/Mage/Core/Controller/Request/Http.php (Line 274)*

Change from:

`$host` `= split(``':'``, ``$_SERVER``[``'HTTP_HOST'``]);`

to:

`$host` `= ``explode``(``':'``, ``$_SERVER``[``'HTTP_HOST'``]);`

**Checked at:**  Magento 1.3.2.4

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
