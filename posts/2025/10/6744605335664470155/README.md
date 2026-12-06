# How to Override Product View Page Social Meta Tags in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T05:26:00.000-07:00
- **Last updated:** 2025-10-27T05:26:20.187-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-override-product-view-page.html](https://honeyvig.blogspot.com/2025/10/how-to-override-product-view-page.html)
- **Blogger post ID:** `6744605335664470155`

---

[Social Meta Tags](https://www.google.com/search?ved=1t:260882&q=Social+Meta+Tags&bbid=9165069509664255576&bpid=6744605335664470155) allows store admin to control how the pages appear on social media. [SEO best practice](https://www.google.com/search?ved=1t:260882&q=SEO+best+practice&bbid=9165069509664255576&bpid=6744605335664470155) says to have [unique social meta tags](https://www.google.com/search?ved=1t:260882&q=unique+social+meta+tags+Magento+2&bbid=9165069509664255576&bpid=6744605335664470155) for each product page or category pages in [Magento 2 store](https://www.google.com/search?ved=1t:260882&q=Magento+2+store&bbid=9165069509664255576&bpid=6744605335664470155). Default Magento 2 provides social meta tags for the product pages, but sometimes a store owner may want to hide social meta tags or change the title, image or any other social meta tag content dynamically. In cases, you need to [override product view page social meta tags](https://www.google.com/search?ved=1t:260882&q=override+product+view+page+social+meta+tags+Magento+2&bbid=9165069509664255576&bpid=6744605335664470155) in Magento 2.
Implementation to override product view page social meta tags in Magento 2:

Create [catalog_product_opengraph.xml](https://www.google.com/search?ved=1t:260882&q=catalog_product_opengraph.xml+Magento+2&bbid=9165069509664255576&bpid=6744605335664470155) file at [Vendor\Extension\view\frontend\layout](https://www.google.com/search?ved=1t:260882&q=Vendor%5CExtension%5Cview%5Cfrontend%5Clayout&bbid=9165069509664255576&bpid=6744605335664470155)
<?xml version="1.0"?> <page xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="urn:magento:framework:View/Layout/etc/page_configuration.xsd">     <body>         <referenceBlock name="opengraph.general">             <action method="setTemplate">                 <argument name="template" xsi:type="string">Vendor_Extension::[general.phtml](https://www.google.com/search?ved=1t:260882&q=general.phtml+Magento+2&bbid=9165069509664255576&bpid=6744605335664470155)</argument>             </action>         </referenceBlock>     </body> </page>

Create general.phtml file at Vendor\Extension\view\frontend\templates
<meta property="og:type" content="product" /> <meta property="og:title" content="<?= $block->escapeHtmlAttr($block->stripTags($block->getProduct()->getName())) ?>" /> <meta property="og:image" content="<?= $block->escapeUrl($block->getImage($block->getProduct(), 'product_base_image')->getImageUrl()) ?>" /> <meta property="og:description" content="<?= $block->escapeHtmlAttr($block->stripTags($block->getProduct()->getShortDescription())) ?>" /> <meta property="og:url" content="<?= $block->escapeUrl($block->getProduct()->getProductUrl()) ?>" /> <?php if ($priceAmount = $block->getProduct()->getFinalPrice()):?>     <meta property="product:price:amount" content="<?= /* @escapeNotVerified */ $priceAmount ?>"/>     <?= $block->getChildHtml('meta.currency') ?> <?php endif;?>

A quick solution to dynamically override social meta tags for Magento 2 product pages!

Thank You!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
