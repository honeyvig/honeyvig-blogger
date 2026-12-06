# How to Get Magento 2 Attribute & Attribute Options Programmatically

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-13T03:12:00.000-07:00
- **Last updated:** 2025-10-23T03:13:02.050-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2022/10/how-to-get-magento-2-attribute.html](https://honeyvig.blogspot.com/2022/10/how-to-get-magento-2-attribute.html)
- **Blogger post ID:** `2754915925706418694`

---

For [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=2754915925706418694), [attributes](https://www.google.com/search?ved=1t:260882&q=Magento+2+attributes&bbid=9165069509664255576&bpid=2754915925706418694) are [options](https://www.google.com/search?ved=1t:260882&q=Magento+2+attribute+options&bbid=9165069509664255576&bpid=2754915925706418694) to describe the products and
its [features](https://www.google.com/search?ved=1t:260882&q=Magento+2+product+features&bbid=9165069509664255576&bpid=2754915925706418694). It is a property of the product. It helps potential
customers to choose the best-fit product for their needs. By default,
Magento 2 products have predefined attributes like name, price,
description etc. To show the characteristics of a product, custom
options are created in the store. The value of attributes is called
attribute options.

Default Magento does not allow to get Magento 2 attribute &
attribute options. If sometimes you need to get the attribute &
attribute options to set somewhere, you can get the values by custom
coding it. Today, I have come up with a custom code to get Magento 2
attribute & attribute options programmatically!

## Method to get Magento 2 attribute & attribute options programmatically:

use [Magento\Catalog\Model\ResourceModel\Eav\Attribute](https://www.google.com/search?ved=1t:260882&q=Magento%5CCatalog%5CModel%5CResourceModel%5CEav%5CAttribute&bbid=9165069509664255576&bpid=2754915925706418694);

use [Magento\Catalog\Model\Product\Attribute\Repository](https://www.google.com/search?ved=1t:260882&q=Magento%5CCatalog%5CModel%5CProduct%5CAttribute%5CRepository&bbid=9165069509664255576&bpid=2754915925706418694);

protected $attribute;

protected $attributeRepository;

public function __construct(

        Attribute $attribute,

    Repository $attributeRepository)

{

    $this->attribute = $attribute;

    $this->attributeRepository = $attributeRepository;

}

public function [getAttributeOption](https://www.google.com/search?ved=1t:260882&q=Magento+getAttributeOption&bbid=9165069509664255576&bpid=2754915925706418694)($attributeId)

{

    $attributeModel = $this->attribute->load($attributeId);

    $attributeCode = $attributeModel->[getAttributeCode](https://www.google.com/search?ved=1t:260882&q=Magento+getAttributeCode&bbid=9165069509664255576&bpid=2754915925706418694)();

    $options = $this->attributeRepository->get($attributeCode)->getOptions();

    return $options;

}

Execute the above code and get attribute & attribute options programmatically in Magento 2.

Hope we have been helpful to get it done.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
