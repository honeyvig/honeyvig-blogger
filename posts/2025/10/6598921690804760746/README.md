# How to Get Product Stock Information in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T06:11:00.000-07:00
- **Last updated:** 2025-10-25T06:11:31.243-07:00
- **Labels:** mangeot, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-get-product-stock-information-in.html](https://honeyvig.blogspot.com/2025/10/how-to-get-product-stock-information-in.html)
- **Blogger post ID:** `6598921690804760746`

---

Keeping
 up with the stock is the most time consuming and cumbersome task for
store owners. Unless you have limited products, you have to spend a
significant amount of time to track inventory. As [stock management](https://www.google.com/search?ved=1t:260882&q=stock+management+definition&bbid=9165069509664255576&bpid=6598921690804760746) plays
 an effective role in efficient store functioning, store owners need to
have a better track of stock and inventory.

[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=6598921690804760746) store
owners need to plan the store selling strategy based on the stock
details. For that, they require to get stock information on the timely
basis. To get product stock information in Magento 2 such as in stock
products, [out of stock products](https://www.google.com/search?ved=1t:260882&q=magento+2+out+of+stock+products&bbid=9165069509664255576&bpid=6598921690804760746), [minimum stock quantity](https://www.google.com/search?ved=1t:260882&q=magento+2+minimum+stock+quantity&bbid=9165069509664255576&bpid=6598921690804760746), minimum sale
quantity, [minimum quantity](https://www.google.com/search?ved=1t:260882&q=magento+2+minimum+quantity&bbid=9165069509664255576&bpid=6598921690804760746), etc., implement any of the below methods.

- Use of the class

- Use of [the object manager](https://www.google.com/search?ved=1t:260882&q=object+manager+pattern&bbid=9165069509664255576&bpid=6598921690804760746)

Admin can use this information and modify the rules of the store that involve the quantity of products

## Methods to Get Product Stock Information in Magento 2:

Now add the below code to the **phtml** file

**Method 1:** Use of the Class

```text
<?php namespace Vendor\Extension\Block;   use Magento\Framework\View\Element\Template; use Magento\Backend\Block\Template\Context; use Magento\CatalogInventory\Model\Stock\StockItemRepository;   class HelloWorld extends Template {         protected $stockItemRepository;              public function __construct(         Context $context,                 StockItemRepository $stockItemRepository     )     {         $this->stockItemRepository = $stockItemRepository;         parent::__construct($context);     }          public function getStockItem($productId)     {         return $this->stockItemRepository->get($productId);     } }
```

Now add the below code to the **phtml** file

```text
$id = YOUR_PRODUCT_ID; $productStock = $block->getStockItem($id); echo $productStock->getQty().'<br />'; echo $productStock->getMinQty().'<br />'; echo $productStock->getMinSaleQty().'<br />'; echo $productStock->getMaxSaleQty().'<br />'; echo $productStock->getIsInStock().'<br />';
```

  **Method 2:** Use of Object Manager

Implement the below code to get product stock information in Magento 2 using the object manager.

```text
$objectManager =  \Magento\Framework\App\ObjectManager::getInstance();  $stockItem = $objectManager->get('\Magento\CatalogInventory\Model\Stock\StockItemRepository'); $productId = 1; // YOUR PRODUCT ID $productStock = $stockItem->get($productId); var_dump($productStock->getData());
```

Never
 allow the excess or shortage of the inventory to downfall your
business, use the above methods to get stock information in Magento
2 and plan the selling strategy and manage inventory in a better way.
Also you can [programmatically check whether stock is managed for particular product](https://meetanshi.com/blog/programmatically-check-whether-stock-is-managed-for-particular-product-in-magento-2/) or
 not so you will get to know about your product stock. Let me know how
this blog has helped you and what changes you made to customize the
code. Do comment if you have any questions regarding the topic.

Rate the blog with 5 stars and stay tuned for more such blogs.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
