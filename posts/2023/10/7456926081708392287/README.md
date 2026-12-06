# How to Get Product Options in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-04T02:51:00.000-07:00
- **Last updated:** 2025-10-23T02:52:35.669-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-get-product-options-in-magento-2.html](https://honeyvig.blogspot.com/2023/10/how-to-get-product-options-in-magento-2.html)
- **Blogger post ID:** `7456926081708392287`

---

[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=7456926081708392287) supports the functionality for creating and assigning the
[custom options](https://www.google.com/search?ved=1t:260882&q=Magento+2+custom+options&bbid=9165069509664255576&bpid=7456926081708392287) to the products. The process to add new custom product
options is simple for any store owner.

Follow the steps given below for getting Product Options in Magento 2:

1. Generate [Object Manager](https://www.google.com/search?ved=1t:260882&q=Magento+2+Object+Manager&bbid=9165069509664255576&bpid=7456926081708392287)

```text
$_objectManager = \Magento\Framework\App\ObjectManager::getInstance();
```

2. Generate the Product

```text
$product = $_objectManager->get('\[Magento\Catalog\Model\Product](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CCatalog%5CModel%5CProduct&bbid=9165069509664255576&bpid=7456926081708392287)')->load($id);
```

3. Custom Options

```text
$customOptions = $_objectManager->get('Magento\Catalog\Model\Product\Option')->getProductOptionCollection($product);
```

4. [Configurable Options](https://www.google.com/search?ved=1t:260882&q=Magento+2+Configurable+Options&bbid=9165069509664255576&bpid=7456926081708392287)

```text
$productTypeInstance = $_objectManager->get('Magento\ConfigurableProduct\Model\Product\Type\Configurable'); $productAttributeOptions = $productTypeInstance->getConfigurableAttributesAsArray ($product);
```

5. [Grouped Childs](https://www.google.com/search?ved=1t:260882&q=Magento+2+Grouped+Childs&bbid=9165069509664255576&bpid=7456926081708392287)

```text
$typeInstance = $_objectManager->get('Magento\GroupedProduct\Model\Product\Type\Grouped');$childs = $typeInstance->getAssociatedProducts($product);
```

6. [Bundle Selection](https://www.google.com/search?ved=1t:260882&q=Magento+2+Bundle+Selection&bbid=9165069509664255576&bpid=7456926081708392287)

```text
$store_id = $_storeManager->getStore()->getId();             $options = $_objectManager->get('Magento\Bundle\Model\Option')          ->getResourceCollection()                           ->setProductIdFilter($product->getId())                           ->setPositionOrder();          $options->joinValues($store_id); $typeInstance = $_objectManager->get('Magento\Bundle\Model\Product\Type'); $selections = $typeInstance->getSelectionsCollection($typeInstance->getOptionsIds($product), $product);
```

Following these steps will enable Product Options in your Magento 2 Store.
If you have faced any issue while using this guide, do let us know by commenting below and we will help you out

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
