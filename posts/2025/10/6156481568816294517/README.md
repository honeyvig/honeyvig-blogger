# How to Add EAV Attribute for the Product in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T04:42:00.000-07:00
- **Last updated:** 2025-10-23T04:42:44.759-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-add-eav-attribute-for-product-in.html](https://honeyvig.blogspot.com/2025/10/how-to-add-eav-attribute-for-product-in.html)
- **Blogger post ID:** `6156481568816294517`

---

[Magento](https://www.google.com/search?ved=1t:260882&q=Magento&bbid=9165069509664255576&bpid=6156481568816294517)
 has two types of attributes that can be used to provide extra
functionalities, i.e., [Eav attributes](https://www.google.com/search?ved=1t:260882&q=define+EAV+attributes&bbid=9165069509664255576&bpid=6156481568816294517) and [extension attributes](https://www.google.com/search?ved=1t:260882&q=define+extension+attributes&bbid=9165069509664255576&bpid=6156481568816294517). Here I
am going to discuss the eav attributes and show how to ***add eav attribute for the ******product****** in Magento 2***.

Entry
 attribute value (eav) attributes are the attributes added by the
merchant from the admin panel to describe the products. Properties such
as shape, size, etc. are described using custom or eav attributes.

To ***add Eav attribute for the Product in Magento 2***, one needs to follow certain steps. I have tried to simplify the process below:

**Step 1: **Declare EAV setup factory

```text
/**  * @var EavSetupFactory  */ protected $eavSetupFactory;  /**  * UpgradeData constructor  *  * @param EavSetupFactory $eavSetupFactory  */ public function __construct(EavSetupFactory $eavSetupFactory) {    $this->eavSetupFactory = $eavSetupFactory; }
```

**Step 2:** Add attribute

```text
/** @var EavSetup $eavSetup */ $eavSetup = $this->eavSetupFactory->create(['setup' => $setup]); /**  * Add attributes to the eav/attribute  */  $eavSetup->addAttribute(     \[Magento\Catalog\Model\Product::ENTITY](https://www.google.com/search?ved=1t:260882&q=Magento%5CCatalog%5CModel%5CProduct::ENTITY+class&bbid=9165069509664255576&bpid=6156481568816294517),    'is_featured',     [        'group' => 'General',        'type' => 'int',        'backend' => '',        'frontend' => '',        'label' => 'Is Featured',        'input' => 'boolean',        'class' => '',        'source' => '[Magento\Eav\Model\Entity\Attribute\Source\Boolean](https://www.google.com/search?ved=1t:260882&q=Magento%5CEav%5CModel%5CEntity%5CAttribute%5CSource%5CBoolean&bbid=9165069509664255576&bpid=6156481568816294517)',        'global' => \Magento\Eav\Model\Entity\Attribute\ScopedAttributeInterface::SCOPE_GLOBAL,        'visible' => true,        'required' => false,        'user_defined' => false,        'default' => '1',        'searchable' => false,         'filterable' => false,        'comparable' => false,        'visible_on_front' => false,        'used_in_product_listing' => false,        'unique' => false,        'apply_to' => ''    ] );
```

Here,

- is_featured: attribute code

- group: group name for attribute that will display in backend

- type: data type save in database

- global: the scope of attribute (store, website or global)

- visible_on_frontend: true or false that allow the attribute is displayed on frontend or no

- apply_to: product type that you want to add attribute

**Step 3:** Remove an EAV attribute for the product

```text
$entityTypeId = 4; // Find these in the [eav_entity_type table](https://www.google.com/search?ved=1t:260882&q=Magento+eav_entity_type+table&bbid=9165069509664255576&bpid=6156481568816294517)  $eavSetup->removeAttribute($entityTypeId, 'is_featured');
```

Follow the above steps and easily add EAV attribute to the product in Magento 2!
I
 tried to present an easy way for the task and hope it helps. Please
comment below if any problem is faced while implementing the above
steps.

Review my blog and flash 5 stars if found useful!
Happy coding

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
