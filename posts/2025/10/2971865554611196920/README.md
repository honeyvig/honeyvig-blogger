# How to Display Magento 2 Subcategories With Image on Category page

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T05:32:07.113-07:00
- **Last updated:** 2025-10-27T05:32:57.019-07:00
- **Labels:** magentoui, PHP
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-display-magento-2-subcategories.html](https://honeyvig.blogspot.com/2025/10/how-to-display-magento-2-subcategories.html)
- **Blogger post ID:** `2971865554611196920`

---

Do you own a [Magento 2 store](https://www.google.com/search?ved=1t:260882&q=Magento+2+store&bbid=9165069509664255576&bpid=2971865554611196920) with the [wide variety of products](https://www.google.com/search?ved=1t:260882&q=Magento+2+store+wide+variety+of+products&bbid=9165069509664255576&bpid=2971865554611196920) and services? Do you have [multiple subcategories](https://www.google.com/search?ved=1t:260882&q=Magento+2+multiple+subcategories&bbid=9165069509664255576&bpid=2971865554611196920) under a category and do you want to provide easy navigation from the category in the store to improve the user experience?

It is not at all accepted that you [lose a conversion](https://www.google.com/search?ved=1t:260882&q=lose+a+conversion+ecommerce&bbid=9165069509664255576&bpid=2971865554611196920) just because a potential customer was unable to find what he wanted at your store Here’s the solution to display [Magento 2 subcategories with image on category page](https://www.google.com/search?ved=1t:260882&q=Magento+2+display+subcategories+with+image+on+category+page&bbid=9165069509664255576&bpid=2971865554611196920) that helps visitors to navigate easily through your store!

Provide a [rich navigation system](https://www.google.com/search?ved=1t:260882&q=Magento+2+rich+navigation+system&bbid=9165069509664255576&bpid=2971865554611196920) in Magento 2 store. Display Magento 2 subcategories with image on category page. It allows visitors to quickly navigate through the store and the images add to the visual display for easy navigation.

Follow the solution and you’ll have a Magento 2 store with enhanced user experience
Method to Display Magento 2 Subcategories With Image on Category page:

Add the below code at app/design/[[Theme Folder](https://www.google.com/search?ved=1t:260882&q=Magento+2+Theme+Folder+location&bbid=9165069509664255576&bpid=2971865554611196920)]/Magento_Catalog/templates/product/list.phtml

<?php $objectManager = \Magento\Framework\App\[ObjectManager](https://www.google.com/search?ved=1t:260882&q=Magento+2+ObjectManager&bbid=9165069509664255576&bpid=2971865554611196920)::getInstance(); $category = $objectManager->get('[Magento\Framework\Registry](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CFramework%5CRegistry&bbid=9165069509664255576&bpid=2971865554611196920)')->registry('current_category');//get [current category](https://www.google.com/search?ved=1t:260882&q=coding+current+category+explanation&bbid=9165069509664255576&bpid=2971865554611196920) if ($category) {     $subcats = $category->[getChildrenCategories](https://www.google.com/search?ved=1t:260882&q=coding+getChildrenCategories+explanation&bbid=9165069509664255576&bpid=2971865554611196920)();     $_helper = $this->helper('[Magento\Catalog\Helper\Output](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CCatalog%5CHelper%5COutput&bbid=9165069509664255576&bpid=2971865554611196920)');     ?>     <ul style="padding: 0px;float: left;width: 100%">         <?php         foreach ($subcats as $subcat) {             if ($subcat->[getIsActive](https://www.google.com/search?ved=1t:260882&q=coding+getIsActive+explanation&bbid=9165069509664255576&bpid=2971865554611196920)()) {                 $_category = $objectManager->create('Magento\Catalog\Model\Category')->load($subcat->getId());                 $_outputhelper = $this->helper('Magento\Catalog\Helper\Output');                 $[subcaturl](https://www.google.com/search?ved=1t:260882&q=Magento+2+subcaturl&bbid=9165069509664255576&bpid=2971865554611196920) = $subcat->getUrl();                   $_imgHtml = '';                 if ($_imgUrl = $_category->getImageUrl()) {                       $_imgHtml = '<img style="width: 100%;" src="' . $_imgUrl . '" />';                     $_imgHtml = $_outputhelper->categoryAttribute($_category, $_imgHtml, 'image');                       /* @escapeNotVerified */                     echo '<li style="list-style-type: none;width:24%;margin-right:1%;float:left"><a href="' . $subcaturl . '                 " class="block-promo" title="' . $subcat->getName() . '">' . $_imgHtml . '                 </a></li>';                 }             }         } ?>     </ul> <?php } ?>

There you go! A Magento 2 store with a wide variety of products, all easily sorted and accessible for your valuable customers!

Please feel free to seek help in the implementation of the above solution ?
Don’t forget to rate the post with 5 stars.

Thank You.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
