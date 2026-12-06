# How to Manage Magento 2 URL Rewrite

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T05:22:00.000-07:00
- **Last updated:** 2025-10-23T05:22:46.278-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-manage-magento-2-url-rewrite.html](https://honeyvig.blogspot.com/2025/10/how-to-manage-magento-2-url-rewrite.html)
- **Blogger post ID:** `2369445121806268245`

---

A Magento 2 store may undergo changes from time to time. There may be
 changes in product or catalogue pages or changed the location entirely!
 In such cases, if the [URL rewriting](https://www.google.com/search?ved=1t:260882&q=Magento+2+URL+rewriting&bbid=9165069509664255576&bpid=2369445121806268245) is not taken care of, then the
store might lose potential customers due to landing on a page that does
not exist anymore. Also, the admin would want to rewrite the URL with
higher-value keywords to make it more search friendly and improve the
SEO of the store. If you’re going to do the same for your store, learn
how to manage the ***[Magento 2 URL rewrite](https://www.google.com/search?ved=1t:260882&q=Magento+2+URL+rewrite&bbid=9165069509664255576&bpid=2369445121806268245)***! Remember, a misconfigured URL rewrite can cause [Magento 2 404 error](https://meetanshi.com/blog/magento-2-homepage-404-error/).

Enable ***Magento 2 URL rewrite*** for your store when you want to redirect the old links to a new address. There are two ways to enable URL rewrites in Magento 2

## 1. URL Rewrites via the Admin Panel

1. Follow the below steps

- Log in to the **[Admin Panel](https://www.google.com/search?ved=1t:260882&q=Magento+2+Admin+Panel&bbid=9165069509664255576&bpid=2369445121806268245)**

- Go to **Stores > Configuration > General > Web**

- Select the drop-down menu of the **[Search Engine Optimization](https://www.google.com/search?ved=1t:260882&q=define+Search+Engine+Optimization&bbid=9165069509664255576&bpid=2369445121806268245)** section

- Set the **[Use Web Server Rewrites](https://www.google.com/search?ved=1t:260882&q=Magento+2+Use+Web+Server+Rewrites&bbid=9165069509664255576&bpid=2369445121806268245)** to ‘Yes’.

- Save your settings from the** “Save Config”** button.

![1_enable-web-server-rewrites](https://meetanshi.com/blog/wp-content/uploads/2018/05/1_enable-web-server-rewrites-1024x313.png)

2. Configure automatic URL Redirect

- Go to **Stores > Configuration > Catalog > Catalog**

- Select the drop-down menu of the **Search Engine Optimization** section

- Set **[Create Permanent Redirect for URLs if URL Key Changed](https://www.google.com/search?ved=1t:260882&q=Magento+2+Create+Permanent+Redirect+for+URLs+if+URL+Key+Changed&bbid=9165069509664255576&bpid=2369445121806268245)** to **‘Yes’**

- Save your settings from the** “Save Config”** button.

![2_Enable-permanent-redirects](https://meetanshi.com/blog/wp-content/uploads/2018/05/2_Enable-permanent-redirects-1024x411.png)

3. Change product or category page URLs

- Go to **Products > Catalog**, select the products of which the URLs has to be rewritten

- Select the drop-down menu of the **Search Engine Optimization** section

- Update the **[URL Key](https://www.google.com/search?ved=1t:260882&q=Magento+2+URL+Key&bbid=9165069509664255576&bpid=2369445121806268245)** here, and use only lowercase characters

- Save the changes and refresh the cache.

![3_Add-URL-key-for-product](https://meetanshi.com/blog/wp-content/uploads/2018/05/3_Add-URL-key-for-product-1024x186.png)

Configuring these settings will give you the desired results. The visitors will be redirected to the new page from the old URL.

4. See Magento 2 URL Rewrite tableNavigate to **Marketing > SEO&Search > URL Rewrites **in **Admin Panel **to
 see the redirect records. As shown in the image below, the most recent
redirects will appear at the top of the Magento 2 URL Rewrites table.

![4_URL-rewrites-table](https://meetanshi.com/blog/wp-content/uploads/2018/05/4_URL-rewrites-table-1024x468.png)

5. [Add URL Rewrite](https://www.google.com/search?ved=1t:260882&q=Magento+2+Add+URL+Rewrite&bbid=9165069509664255576&bpid=2369445121806268245) using the Add URL Rewrite buttonGo to **Marketing > SEO&Search > URL Rewrites. **If you have followed the instructions above, then you are in the required tab. Click the “**Add URL Rewrite**” button. Configure the following settings:

- [Create URL Rewrite](https://www.google.com/search?ved=1t:260882&q=Magento+2+Create+URL+Rewrite&bbid=9165069509664255576&bpid=2369445121806268245): Choose the custom option for category, product or CMS page.

- Store: Select the store view

- Request Path: Input a new URL key and suffix for the category or the product

- Target Path: Enter the targetted path

- Redirect Type: Choose either Temporary (302) or Permanent (301) redirect type

- Description: Describe the rewrite

- Save your settings

![5_Adding-URLl-Rewrite-for-Category](https://meetanshi.com/blog/wp-content/uploads/2018/05/5_Adding-URLl-Rewrite-for-Category-1024x471.png)

## 2. Magento 2 URL Rewrite Programmatically

[Enable 301 URL redirect](https://www.google.com/search?ved=1t:260882&q=301+URL+redirect&bbid=9165069509664255576&bpid=2369445121806268245) to create search redirection to go on working with the customers after building new URLs.

Follow the below steps:

1. Generate a [constructor file](https://www.google.com/search?ved=1t:260882&q=constructor+file+php&bbid=9165069509664255576&bpid=2369445121806268245)

<?php

/**

 * @var \[Magento\UrlRewrite\Model\ResourceModel\UrlRewriteFactory](https://www.google.com/search?ved=1t:260882&q=Magento%5CUrlRewrite%5CModel%5CResourceModel%5CUrlRewriteFactory&bbid=9165069509664255576&bpid=2369445121806268245)

 */

protected $_urlRewriteFactory;

/**

 * @param Context $context

 * @param \Magento\UrlRewrite\Model\ResourceModel\UrlRewriteFactory $urlRewriteFactory

 */

public function __construct(

    Context $context,

    \Magento\UrlRewrite\Model\ResourceModel\UrlRewriteFactory $urlRewriteFactory

)

{

    $this->_eavAttributeFactory = $eavAttributeFactory;

    parent::__construct($context);

}

2. Fill in custom URL rewrite in [execute method](https://www.google.com/search?ved=1t:260882&q=Magento+2+execute+method&bbid=9165069509664255576&bpid=2369445121806268245)

$urlRewriteModel = $this->_urlRewriteFactory->create();

/* set current store id */

$urlRewriteModel->setStoreId(1);

/* this url is not created by system so set as 0 */

$urlRewriteModel->setIsSystem(0);

/* unique identifier - set random unique value to id path */

$urlRewriteModel->setIdPath(rand(1, 100000));

/* set actual url path to target path field */

$urlRewriteModel->setTargetPath("www.example.com/[customModule/customController/customAction](https://www.google.com/search?ved=1t:260882&q=Magento+2+customModule+customController+customAction+example&bbid=9165069509664255576&bpid=2369445121806268245)");

/* set requested path which you want to create */

$urlRewriteModel->setRequestPath("[www.example.com/xyz](https://www.google.com/search?ved=1t:260882&q=Magento+2+URL+rewrite+example&bbid=9165069509664255576&bpid=2369445121806268245)");

/* save URL rewrite rule */

$urlRewriteModel->save();

That’s it.
Now besides the importance of URL rewrite you know how to create and manage it.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
