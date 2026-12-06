# How to Create Attribute Set Programmatically in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T00:23:00.000-07:00
- **Last updated:** 2025-10-27T00:23:59.361-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-create-attribute-set.html](https://honeyvig.blogspot.com/2025/10/how-to-create-attribute-set.html)
- **Blogger post ID:** `1980780843944620266`

---

An
 attribute set is a group of multiple individual [product attributes](https://www.google.com/search?ved=1t:260882&q=Magento+2+product+attributes+definition&bbid=9165069509664255576&bpid=1980780843944620266) that
 define the characteristics of the products. It is used every time while
 creating a new product in Magento 2 to bring all the attribute options
to set during data entry which would be available to the customers.

While
 upgrading to the latest [Magento version](https://www.google.com/search?ved=1t:260882&q=latest+Magento+2+version&bbid=9165069509664255576&bpid=1980780843944620266), [migrating to Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2+migration+guide&bbid=9165069509664255576&bpid=1980780843944620266) or for
custom purpose, you may require to create a bunch of attribute sets.
Doing it manually through the Magento 2 backend requires tons of efforts
 and time. To ease and quick up the task, today I’ve come up with the
custom code to ***create attribute set programmatically in Magento 2. ***

## Script to create attribute set programmatically in Magento 2:

```text
<?php namespace Vendor\Extension\Setup;   use Magento\Framework\Setup\InstallDataInterface; use Magento\Framework\Setup\ModuleContextInterface; use Magento\Framework\Setup\ModuleDataSetupInterface; use Magento\Catalog\Setup\[CategorySetupFactory](https://www.google.com/search?ved=1t:260882&q=Magento+2+CategorySetupFactory&bbid=9165069509664255576&bpid=1980780843944620266); use Magento\Eav\Model\Entity\Attribute\SetFactory as AttributeSetFactory;   class InstallData implements InstallDataInterface {    private $[attributeSetFactory](https://www.google.com/search?ved=1t:260882&q=Magento+2+attributeSetFactory&bbid=9165069509664255576&bpid=1980780843944620266);    private $attributeSet;    private $categorySetupFactory;      public function __construct(AttributeSetFactory $attributeSetFactory, CategorySetupFactory $categorySetupFactory )        {            $this->attributeSetFactory = $attributeSetFactory;            $this->categorySetupFactory = $categorySetupFactory;        }      public function install(ModuleDataSetupInterface $setup, ModuleContextInterface $context)    {        $setup->startSetup();        $categorySetup = $this->categorySetupFactory->create(['setup' => $setup]);          $attributeSet = $this->attributeSetFactory->create();        $entityTypeId = $categorySetup->getEntityTypeId(\[Magento\Catalog\Model\Product::ENTITY](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CCatalog%5CModel%5CProduct::ENTITY&bbid=9165069509664255576&bpid=1980780843944620266));        $attributeSetId = $categorySetup->getDefaultAttributeSetId($entityTypeId);        $data = [            'attribute_set_name' => '[MyCustomAttribute](https://www.google.com/search?ved=1t:260882&q=Magento+2+MyCustomAttribute+example&bbid=9165069509664255576&bpid=1980780843944620266)',            'entity_type_id' => $entityTypeId,            'sort_order' => 200,        ];        $attributeSet->setData($data);        $attributeSet->validate();        $attributeSet->save();        $attributeSet->initFromSkeleton($attributeSetId);        $attributeSet->save();          $setup->endSetup();    } }
```

That’s it!

You can also create attribute set in Magento 2 from the admin panel with the method given in [guide to Magento 2 attribute set](https://meetanshi.com/blog/magento-2-attribute-set/).

Thank You!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
