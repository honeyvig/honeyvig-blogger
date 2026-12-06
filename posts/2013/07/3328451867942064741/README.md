# Disable state/province option in the Magento

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-07-08T05:57:00.000-07:00
- **Last updated:** 2013-07-08T05:57:00.081-07:00
- **Labels:** Magento Core Hacks, Magento Templates, Magento Tips & Tricks
- **Original article:** [https://honeyvig.blogspot.com/2013/07/disable-stateprovince-option-in-magento.html](https://honeyvig.blogspot.com/2013/07/disable-stateprovince-option-in-magento.html)
- **Blogger post ID:** `3328451867942064741`

---

Sometime your Magento site doesn’t need the region/state for customer
 address and you don’t know how to turn it off without touching in many
places in the complex Magento source code. Please try to run following
SQL statements to try

1

2

`update` `core_config_data ``set` ``value`=0 ``where` `path = ``'general/region/display_all'``;`

`update` `core_config_data ``set` ``value`=``''` `where` `path = ``'general/region/state_required'``;`

Checked on: Magento 1.7.0.2

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
