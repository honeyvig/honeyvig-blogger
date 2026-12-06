# How to Import Australian States in Magento

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T06:05:00.000-07:00
- **Last updated:** 2025-10-27T06:05:18.921-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-import-australian-states-in.html](https://honeyvig.blogspot.com/2025/10/how-to-import-australian-states-in.html)
- **Blogger post ID:** `3560666917033073709`

---

From
 the design standpoint, [drop-down](https://www.google.com/search?ved=1t:260882&q=define+drop-down+menu&bbid=9165069509664255576&bpid=3560666917033073709) is an excellent feature which helps
creating cleaner layout and automatically validates the input. While
working with [Magento 1](https://www.google.com/search?ved=1t:260882&q=Magento+1&bbid=9165069509664255576&bpid=3560666917033073709) or [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=3560666917033073709), the best example is country and
state drop down lists.

Talking about [Australia](https://www.google.com/search?ved=1t:260882&q=Australia&bbid=9165069509664255576&bpid=3560666917033073709), majority of
the older Magento 1 and Magento 2 versions don’t include states drop
down list for it. Magento developers need to deal with creating a list
of states while adding forms or in the backend configuration. So here,
I’ve come up with the [SQL script](https://www.google.com/search?ved=1t:260882&q=define+SQL+script&bbid=9165069509664255576&bpid=3560666917033073709) to*** import [Australian states](https://www.google.com/search?ved=1t:260882&q=Australian+states&bbid=9165069509664255576&bpid=3560666917033073709) in Magento*** here!

You
 may use the SQL script while creating [shipping rules](https://www.google.com/search?ved=1t:260882&q=shipping+rules&bbid=9165069509664255576&bpid=3560666917033073709), setting a default
 state for a country, allowing customers to select shipping state in
Australia while placing orders, etc. Anything related to Australian
states in Magento development and the script is ready for you ?

## SQL Script to*** ***I**mport Australian States in Magento:

INSERT INTO `directory_country_region` (`region_id`, `country_id`, `code`, `default_name`) VALUES    (NULL, 'AU', 'NSW', '[New South Wales](https://www.google.com/search?ved=1t:260882&q=New+South+Wales&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'QLD', '[Queensland](https://www.google.com/search?ved=1t:260882&q=Queensland&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'VIC', '[Victoria](https://www.google.com/search?ved=1t:260882&q=Victoria+Australia&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'WA', '[Western Australia](https://www.google.com/search?ved=1t:260882&q=Western+Australia&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'TAS', '[Tasmania](https://www.google.com/search?ved=1t:260882&q=Tasmania&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'SA', '[South Australia](https://www.google.com/search?ved=1t:260882&q=South+Australia&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'NT', '[Northern Territory](https://www.google.com/search?ved=1t:260882&q=Northern+Territory+Australia&bbid=9165069509664255576&bpid=3560666917033073709)'),    (NULL, 'AU', 'ACT', '[Australian Capital Territory](https://www.google.com/search?ved=1t:260882&q=Australian+Capital+Territory&bbid=9165069509664255576&bpid=3560666917033073709)')     ;     INSERT INTO directory_country_region_name( locale, region_id, name ) SELECT 'en_US' AS "language", region_id, default_name FROM `directory_country_region` WHERE country_id = 'AU'

You may use the above SQL script anywhere to import [Australian states in Magento](https://www.google.com/search?ved=1t:260882&q=Australian+states+in+Magento&bbid=9165069509664255576&bpid=3560666917033073709) 1 or Magento 2 store development ?

Thank you

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
