# How to Clear Magento 2 Cache

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T05:28:00.000-07:00
- **Last updated:** 2025-10-23T05:28:24.315-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-clear-magento-2-cache.html](https://honeyvig.blogspot.com/2025/10/how-to-clear-magento-2-cache.html)
- **Blogger post ID:** `8033549803404076879`

---

[Cache](https://www.google.com/search?ved=1t:260882&q=define+cache&bbid=9165069509664255576&bpid=8033549803404076879) is a particular area of your hosting server. It helps to
increase the page load speed by storing the web pages through browsers.
Also, it reduces resource requirements in the situation of heavy
traffic.

The basic advantage of using cache is faster performance. If you are
unsure of why the changes made on the website don’t reflect, the very
first step you should try is to refresh the cache to reflect those
changes in the frontend.

Everyone wants the fastest way to delete cache in [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=8033549803404076879)! Here are the three methods for ***Magento 2 Clear Cache ***which might prove useful to you

## Method 1: Clear Magento 2 Cache via Admin Panel

- Navigate to **Admin Panel > System > [Cache Management](https://www.google.com/search?ved=1t:260882&q=Magento+2+Cache+Management&bbid=9165069509664255576&bpid=8033549803404076879)**

- Define the cache types that is to be refreshed

- Select the Cache Type blocks that are assigned Invalidated status. You may select “**All**” if you don’t know what to refresh.

- Set the “**Refresh**” action and click on the “**Submit**” button.

- Additionally, you may use “**Flush Magento Cache**” or “**Flush Cache Storage**” buttons.

- **Flush Magento Cache:** Refresh the cache in the backend and inner cache with Magento tag.

- **Flush Cache Storage:** Refresh cache of all Magento stores sharing one cache storage, though based on different servers.

![clear cache from admin panel](https://meetanshi.com/blog/wp-content/uploads/2018/06/clear-cache-from-admin-panel.png)

## Method 2: Magento 2 Clear Cache via Command Line

You can delete cache manually using the below commands from Command Line:

- Enable the cache:

php bin/magento cache:enable

- Disable the cache:

php bin/magento cache:disable

- Flush the cache:

[php bin/magento cache:flush](https://www.google.com/search?ved=1t:260882&q=php+bin/magento+cache:flush&bbid=9165069509664255576&bpid=8033549803404076879)

- Clean the cache in the website:

php bin/magento cache:clean

To clean specific cache types, you need to specify the types, e.g.: *[config](https://www.google.com/search?ved=1t:260882&q=Magento+2+config+cache&bbid=9165069509664255576&bpid=8033549803404076879), [layout](https://www.google.com/search?ved=1t:260882&q=Magento+2+layout+cache&bbid=9165069509664255576&bpid=8033549803404076879), [block_html](https://www.google.com/search?ved=1t:260882&q=Magento+2+block_html+cache&bbid=9165069509664255576&bpid=8033549803404076879), collections, reflection, db_ddl, eav,* etc.

## Method 3: Magento 2 Clear Cache Programmatically

Store admin may have the requirements to ***clean and flush cache programmatically in Magento 2***. It is advisable to implement it in order to offer a speedy store to store users.

<?php

use Magento\Framework\App\PageCache\Version;

use Magento\Framework\App\Cache\TypeListInterface;

use Magento\Framework\App\Cache\Frontend\Pool;

protected $cacheTypeList;

protected $cacheFrontendPool;

public function __construct(TypeListInterface $cacheTypeList,

Pool $cacheFrontendPool){

    $this->cacheTypeList = $cacheTypeList;

    $this->cacheFrontendPool = $cacheFrontendPool;

}

public function cacheFunction(Version $subject)

{

  $types = array('config','layout','block_html','collections','reflection','db_ddl','eav','config_integration','config_integration_api','full_page','translate','config_webservice');

    foreach ($types as $type) {

        $this->cacheTypeList->cleanType($type);

    }

    foreach ($this->cacheFrontendPool as $cacheFrontend) {

        $cacheFrontend->getBackend()->clean();

    }

}

### Full Page Cache

Enable [Full Page Cache](https://www.google.com/search?ved=1t:260882&q=Full+Page+Cache&bbid=9165069509664255576&bpid=8033549803404076879) to enhance the performance of your website and increase the page load speed:

- Navigate to **Stores **> **Configuration **> **Advanced **> **System **> **Full Page Cache**

- Choose either **Built-In Cache** or **[Varnish Cache](https://www.google.com/search?ved=1t:260882&q=Varnish+Cache&bbid=9165069509664255576&bpid=8033549803404076879)**

**Note: **Varnish cache is 4 to 9 times faster than Built-In Cache

![Full page caching in Magento 2 store](https://meetanshi.com/blog/wp-content/uploads/2023/06/Full-page-cache.png)

You can implement the Full Page Cache Warmer for Magento 2. The
module allows for speeding up your online store due to timely cache
warming whenever needed. Also, you can exclude separate pages from
warming and enable the auto-update cache after changes.

### Know the difference between Magento 2 cache clean and cache flush:

**Magento 2 Clean Cache:** Deletes all enabled Cache type from Magento 2 due to which the disabled cache types are not cleaned.
**Magento 2 Flush Cache:** Cleans all the cache types collected in storage. It may affect other processing applications that run the same cache storage.

### How to enable Cache Types?

For clearing specific cache types which have not been assigned Invalidated status, go to **Cache Management** and configure the following settings:

- Select the cache types you want to enable.

- Set Enable from the upper left drop-down menu.

- Click “**Submit**” button.

![enabling cache types](https://meetanshi.com/blog/wp-content/uploads/2018/06/enabling-cache.png)

That’s all about ***Clearing ******Magento 2 Cache***!
 I have tried to elaborate basic Magento 2 cache concepts, apply methods
 to cache your Magento 2 store and improve store performance.

Happy Caching

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
