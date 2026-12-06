# Magento: Form key in backend

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-28T21:09:00.000-07:00
- **Last updated:** 2013-06-28T21:09:00.539-07:00
- **Labels:** Magento Bug Fixes, Magento Extensions, Magento Tips & Tricks
- **Original article:** [https://honeyvig.blogspot.com/2013/06/magento-form-key-in-backend.html](https://honeyvig.blogspot.com/2013/06/magento-form-key-in-backend.html)
- **Blogger post ID:** `3290965688803837464`

---

```text
Sometime you try to catch the submit url to handle your request in backend.
E.g. http://localhost/Magento/admin/assign_theme/approve/id/10
```

You look at the controller and find you have already declare the delete action as

1

2

3

4

5

6

7

`class` `Pamysoft_AssignTheme_IndexController`

`{`

`    ``public` `function` `approve()`

`    ``{`

`         ``echo` `'The approving processing should go here!'``; ``exit``;`

`    ``}`

`}`

**Solution:**

Add the hidden input form_key to make your form submit correctly

1

2

3

`$formKey` `= Mage::getSingleton(``'core/session'``)->getFormKey();`

 

`<input type=``"hidden"` `name=``"form_key"` `value=``"<?php echo $formKey; ?>"` `/>;`

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
