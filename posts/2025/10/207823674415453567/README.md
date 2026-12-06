# How to Add Indian States Dropdown in Magento 1 or Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T03:55:00.000-07:00
- **Last updated:** 2025-10-25T03:55:40.321-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-add-indian-states-dropdown-in.html](https://honeyvig.blogspot.com/2025/10/how-to-add-indian-states-dropdown-in.html)
- **Blogger post ID:** `207823674415453567`

---

Default [Magento 1](https://www.google.com/search?ved=1t:260882&q=Magento+1&bbid=9165069509664255576&bpid=207823674415453567) and [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=207823674415453567) (Until Magento 2.2.4) don’t provide the states dropdown for many countries like [Nepal](https://www.google.com/search?ved=1t:260882&q=Nepal&bbid=9165069509664255576&bpid=207823674415453567), [India](https://www.google.com/search?ved=1t:260882&q=India&bbid=9165069509664255576&bpid=207823674415453567), [Bangladesh](https://www.google.com/search?ved=1t:260882&q=Bangladesh&bbid=9165069509664255576&bpid=207823674415453567) etc. The state list is badly required when you are creating [shipping rules](https://www.google.com/search?ved=1t:260882&q=define+shipping+rules&bbid=9165069509664255576&bpid=207823674415453567), setting a default state for a country, allowing customers to select shipping state in India while placing orders and many other reasons. Also you can add Magento 2 week days list to choose days of the week to exclude or include in the module’s functionalities.

While working with Indian clients and projects, developing extensions such as Magento GST and Magento 2 GST, we often require to add [Indian states](https://www.google.com/search?ved=1t:260882&q=Indian+states+list&bbid=9165069509664255576&bpid=207823674415453567) drop-down in Magento 1 and Magento 2 backend and frontend. If you are also working with something related to Indian states, you may also require a drop-down list for Indian states. Today, I’m sharing an [SQL script](https://www.google.com/search?ved=1t:260882&q=define+SQL+script&bbid=9165069509664255576&bpid=207823674415453567) for you to run to add Indian states Dropdown in Magento.

The script works with adding Indian states in Magento 1 & 2 backend and frontend both.
Run Below SQL Query to Add Indian States Dropdown in Magento 1 or Magento 2:

INSERT INTO `directory_country_region` (`region_id`, `country_id`, `code`, `default_name`) VALUES    (NULL , 'IN', 'AN','[Andaman Nicobar](https://www.google.com/search?ved=1t:260882&q=Andaman+Nicobar&bbid=9165069509664255576&bpid=207823674415453567)'),    (NULL , 'IN', 'AP','[Andhra Pradesh](https://www.google.com/search?ved=1t:260882&q=Andhra+Pradesh&bbid=9165069509664255576&bpid=207823674415453567)'),    (NULL , 'IN', 'AR','[Arunachal Pradesh](https://www.google.com/search?ved=1t:260882&q=Arunachal+Pradesh&bbid=9165069509664255576&bpid=207823674415453567)'),    (NULL , 'IN', 'AS','Assam'),    (NULL , 'IN', 'BH','Bihar'),    (NULL , 'IN', 'CH','Chandigarh'),    (NULL , 'IN', 'CG','Chhattisgarh'),    (NULL , 'IN', 'DN','Dadra Nagar Haveli'),    (NULL , 'IN', 'DD','Daman Diu'),    (NULL , 'IN', 'DL','Delhi'),    (NULL , 'IN', 'GA','Goa'),    (NULL , 'IN', 'GJ','Gujarat'),    (NULL , 'IN', 'HR','Haryana'),    (NULL , 'IN', 'HP','Himachal Pradesh'),    (NULL , 'IN', 'JK','Jammu Kashmir'),    (NULL , 'IN', 'JH','Jharkhand'),    (NULL , 'IN', 'KA','Karnataka'),    (NULL , 'IN', 'KL','Kerala'),    (NULL , 'IN', 'LD','Lakshadweep'),    (NULL , 'IN', 'MP','Madhya Pradesh'),    (NULL , 'IN', 'MH','Maharashtra'),    (NULL , 'IN', 'MN','Manipur'),    (NULL , 'IN', 'ML','Meghalaya'),    (NULL , 'IN', 'MZ','Mizoram'),    (NULL , 'IN', 'NL','Nagaland'),    (NULL , 'IN', 'OR','Odisha'),    (NULL , 'IN', 'PY','Pondicherry'),    (NULL , 'IN', 'PB','Punjab'),    (NULL , 'IN', 'RJ','Rajasthan'),    (NULL , 'IN', 'SK','Sikkim'),    (NULL , 'IN', 'TN','Tamil Nadu'),    (NULL , 'IN', 'TG','Telangana'),    (NULL , 'IN', 'TR','Tripura'),    (NULL , 'IN', 'UP','Uttar Pradesh'),    (NULL , 'IN', 'UT','Uttaranchal'),    (NULL , 'IN', 'WB','West Bengal');   INSERT INTO directory_country_region_name( locale, region_id, name ) SELECT 'en_US' AS "language", region_id, default_name FROM `directory_country_region` WHERE country_id = 'IN';

Once the above SQL script is run correctly, Indian states dropdown is shown while the selection of India as the country. You can make use of this SQL script anywhere to add Indian states dropdown in Magento 1 or Magento 2.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
