# How to Create Custom Options Programmatically in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-01-07T01:30:00.000-08:00
- **Last updated:** 2025-10-23T02:32:29.669-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/01/how-to-create-custom-options.html](https://honeyvig.blogspot.com/2025/01/how-to-create-custom-options.html)
- **Blogger post ID:** `5113266528696488524`

---

Magento
 2 is a popular [CMS](https://www.google.com/search?ved=1t:260882&q=define+CMS+content+management+system&bbid=9165069509664255576&bpid=5113266528696488524) used widely used in [E-commerce stores](https://www.google.com/search?ved=1t:260882&q=types+of+e-commerce+stores&bbid=9165069509664255576&bpid=5113266528696488524) selling varied
 products. For some of the products, customers require to specify custom
 options while placing the order.

For example, an online food delivery store must have options to allow customers to customize their [pizza toppings](https://www.google.com/search?ved=1t:260882&q=pizza+toppings+combinations+images&bbid=9165069509664255576&bpid=5113266528696488524)

The custom options allow customers to configure the product as per the need. To ***create custom options programmatically in [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=5113266528696488524)***, one needs to follow the below method.

## Method to Create Custom Options Programmatically in Magento 2:

$objectManager = \Magento\Framework\App\ObjectManager::getInstance(); //instance of Object manager $productId = 50; $product = $objectManager->create('\Magento\Catalog\Model\Product')->load($productId); $values = array(                     array(                         'title'=>'Red',                         'price'=>10,                         'price_type'=>"fixed",                         'sku'=>"Red1",                         'sort_order'=>1,                         'is_delete'=>0,                         'option_type_id'=>-1,                     ),                     array(                         'title'=>'White',                         'price'=>10,                         'price_type'=>"fixed",                         'sku'=>"White1",                         'sort_order'=>1,                         'is_delete'=>0,                         'option_type_id'=>-1,                     ),                     array(                         'title'=>'Black',                         'price'=>10,                         'price_type'=>"fixed",                         'sku'=>"black1",                         'sort_order'=>1,                         'is_delete'=>0,                         'option_type_id'=>-1,                     )                 );           $options = array(                     array(                         "sort_order"    => 1,                         "title"         => "Field Option",                         "price_type"    => "fixed",                         "price"         => "",                         "type"          => "field",                         "is_require"    => 0                     ),                     array(                         "sort_order"    => 2,                         "title"         => "Color",                         "price_type"    => "fixed",                         "price"         => "",                         "type"          => "drop_down",                         "is_require"    => 0,                         "values"        => $values                     ),                     array(                         "sort_order"    => 2,                         "title"         => "Multiple Option",                         "price_type"    => "fixed",                         "price"         => "",                         "type"          => "multiple",                         "values"        => $values,                         "is_require"    => 0                     )                 );                   foreach ($options as $arrayOption) {             $product->setHasOptions(1);             $product->getResource()->save($product);             $option = $objectManager->create('\Magento\Catalog\Model\Product\Option')                     ->setProductId($productId)                     ->setStoreId($product->getStoreId())                     ->addData($arrayOption);             $option->save();             $product->addOption($option);         }

In the code above,

$values is an array to hold the values for the select type custom option, and,

$options is an array to hold multiple custom options

When you execute the above code, the custom options of types: field, [drop down](https://www.google.com/search?ved=1t:260882&q=Magento+2+drop+down+options&bbid=9165069509664255576&bpid=5113266528696488524) and [multi-select](https://www.google.com/search?ved=1t:260882&q=Magento+2+multi-select+options&bbid=9165069509664255576&bpid=5113266528696488524) will be created in your product.

Comment us to help you out if you face any issue while creating custom options programmatically!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
