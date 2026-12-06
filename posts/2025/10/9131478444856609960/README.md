# How to Set Cron in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T05:25:00.000-07:00
- **Last updated:** 2025-10-27T05:25:22.117-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-set-cron-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-set-cron-in-magento-2.html)
- **Blogger post ID:** `9131478444856609960`

---

Magento
 2 facilitates the feature of cron job that allows to schedule
activities ahead of time and thus automates them, saving our time! Some
of the examples where an admin needs to ***set Cron*** ***in Magento 2*** are [reindexing](https://www.google.com/search?ved=1t:260882&q=Magento+2+reindexing&bbid=9165069509664255576&bpid=9131478444856609960), generating [Google sitemaps](https://www.google.com/search?ved=1t:260882&q=Google+sitemaps+Magento+2&bbid=9165069509664255576&bpid=9131478444856609960), [customer notifications](https://www.google.com/search?ved=1t:260882&q=Magento+2+customer+notifications+cron&bbid=9165069509664255576&bpid=9131478444856609960), [updating currency rates](https://www.google.com/search?ved=1t:260882&q=Magento+2+updating+currency+rates+cron&bbid=9165069509664255576&bpid=9131478444856609960), etc.

Get rid of doing important periodic tasks manually. Automate such tasks in your stores by configuring cron job in Magento 2.

## There are two methods to set cron in Magento 2:

- **From [SSH](https://www.google.com/search?ved=1t:260882&q=SSH+server&bbid=9165069509664255576&bpid=9131478444856609960)** – Open SSH as root user and type **crontab -e** and add the below commands.

- **From [cPanel](https://www.google.com/search?ved=1t:260882&q=cPanel+hosting&bbid=9165069509664255576&bpid=9131478444856609960)** – Cron can be set directly from cPanel by adding the below commands.

## Add the Following Commands to Set Cron in Magento 2

```text
`* * * * * /usr/bin/php /var/www/magento2/bin/magento cron:run | grep -v "Ran jobs by schedule" >> /var/www/magento2/var/log/magento.cron.log * * * * * /usr/bin/php /var/www/magento2/update/cron.php >> /var/www/magento2/var/log/update.cron.log * * * * * /usr/bin/php /var/www/magento2/bin/magento setup:cron:run >> /var/www/magento2/var/log/setup.cron.log`
```

That’s it! Now you may relax while your job gets done automatically. You can also [dynamically schedule cron job in Magento 2 system configuration](https://meetanshi.com/blog/dynamically-schedule-cron-job-in-magento-2-system-configuration/).

Thank You!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
