# How to Configure Magento 2 Full Page Cache

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T06:08:00.000-07:00
- **Last updated:** 2025-10-27T06:08:30.939-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-configure-magento-2-full-page.html](https://honeyvig.blogspot.com/2025/10/how-to-configure-magento-2-full-page.html)
- **Blogger post ID:** `4168881447643012235`

---

It’s
 very important to improve the response time and decrease the customer’s
 waiting time to reload the server. It will improve the performance of
your site better.

[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=4168881447643012235) provides the full page cache on
the server to optimize the display of various pages such as product
pages, [category pages](https://www.google.com/search?ved=1t:260882&q=Magento+2+category+pages+examples&bbid=9165069509664255576&bpid=4168881447643012235), and [CMS pages](https://www.google.com/search?ved=1t:260882&q=Magento+2+CMS+pages+examples&bbid=9165069509664255576&bpid=4168881447643012235).

Follow the guide below to configure ***[Magento 2 Full Page Cache](https://www.google.com/search?ved=1t:260882&q=Magento+2+Full+Page+Cache&bbid=9165069509664255576&bpid=4168881447643012235)*** and speed up your site and hence, improve your [Google ranking](https://www.google.com/search?ved=1t:260882&q=Magento+2+Full+Page+Cache+Google+ranking&bbid=9165069509664255576&bpid=4168881447643012235) and sales!

## Steps to configure Magento 2 Full Page Cache:

- Log in to the [Admin Panel](https://www.google.com/search?ved=1t:260882&q=Magento+2+Admin+Panel+location&bbid=9165069509664255576&bpid=4168881447643012235).

- Navigate to ****[Stores](https://www.google.com/search?ved=1t:260882&q=Magento+2+Stores+menu&bbid=9165069509664255576&bpid=4168881447643012235) > [Configuration](https://www.google.com/search?ved=1t:260882&q=Magento+2+Configuration+menu&bbid=9165069509664255576&bpid=4168881447643012235) > [Advanced](https://www.google.com/search?ved=1t:260882&q=Magento+2+Advanced+settings&bbid=9165069509664255576&bpid=4168881447643012235) > [System](https://www.google.com/search?ved=1t:260882&q=Magento+2+System+settings&bbid=9165069509664255576&bpid=4168881447643012235) *****option*

- Open the *‘Full Page Cache’* section.

    ![1_caching applicatin_Enable varnish cache_1](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/10/1_caching-applicatin_Enable-varnish-cache_1-png.webp?bwp)

- Under the ***[Caching Application](https://www.google.com/search?ved=1t:260882&q=Magento+2+Caching+Application&bbid=9165069509664255576&bpid=4168881447643012235)*** field, select either [Built-In Application](https://www.google.com/search?ved=1t:260882&q=Magento+2+Built-In+Application&bbid=9165069509664255576&bpid=4168881447643012235) or [Varnish Application](https://www.google.com/search?ved=1t:260882&q=Magento+2+Varnish+Application&bbid=9165069509664255576&bpid=4168881447643012235).

- Set the time-out for page cache in the ***TTL for ******public****** content*** field. Default Value: 86400

- In case you chose the [Varnish](https://www.google.com/search?ved=1t:260882&q=Varnish+cache&bbid=9165069509664255576&bpid=4168881447643012235) option in Caching Application, configure the ***[Varnish Configuration](https://www.google.com/search?ved=1t:260882&q=Magento+2+Varnish+Configuration&bbid=9165069509664255576&bpid=4168881447643012235) ***option as below:

    ![2_Varnish-Configuration](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/10/2_Varnish-Configuration-png.webp?bwp)

- **[Access List](https://www.google.com/search?ved=1t:260882&q=Varnish+Access+List&bbid=9165069509664255576&bpid=4168881447643012235):** Input
 the IP address, IPs access list separated by “,” that can purge Varnish
 configuration for config file generation. If the field is empty, the
default value ***[localhost](https://www.google.com/search?ved=1t:260882&q=define+localhost&bbid=9165069509664255576&bpid=4168881447643012235)*** will be saved.

- **[Backend Host](https://www.google.com/search?ved=1t:260882&q=Varnish+Backend+Host&bbid=9165069509664255576&bpid=4168881447643012235):** Enter the IP address of the backend host that generates config files. Default Value: Localhost

- **[Backend Port](https://www.google.com/search?ved=1t:260882&q=Varnish+Backend+Port&bbid=9165069509664255576&bpid=4168881447643012235):** Identify the backend port that is used to generate config files. Default Value is 8080, however, it depends on the server.

- **Export ****Configuration****: **Select the button for the version of Varnish that you use from either *[Export VCL for Varnish 3](https://www.google.com/search?ved=1t:260882&q=Export+VCL+for+Varnish+3&bbid=9165069509664255576&bpid=4168881447643012235)* or *Export VCL for Varnish 3.*

- **Save **your configuration.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
