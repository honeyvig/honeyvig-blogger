# How to Create Shipment Programmatically in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-06-07T02:29:00.000-07:00
- **Last updated:** 2025-10-23T02:30:34.078-07:00
- **Labels:** E-Commerce, Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/06/how-to-create-shipment-programmatically.html](https://honeyvig.blogspot.com/2023/06/how-to-create-shipment-programmatically.html)
- **Blogger post ID:** `3278670475594881901`

---

The method to ***[create shipment programmatically in Magento 2](https://www.google.com/search?ved=1t:260882&q=create+shipment+programmatically+Magento+2&bbid=9165069509664255576&bpid=3278670475594881901)*** is a convenient way to add more shipping methods to the Magento 2 store.

[Online shopping is gaining popularity](https://www.statista.com/statistics/251666/number-of-digital-buyers-worldwide/) and merchants require to fulfill the order with the best facility in order to stand the competition. Shipping is one of them.

Shipping is an important factor in conversion, and these findings from [Statista](https://www.statista.com/study/45727/shipping-in-online-retail/) prove the same:

- Shipping terms are an important factor when ordering online – low acceptance rate for high shipping costs

- Even with free shipping, 80% of shoppers expect delivery within seven days at the latest

- Shipment tracking and [delivery notifications](https://www.google.com/search?ved=1t:260882&q=delivery+notification+services&bbid=9165069509664255576&bpid=3278670475594881901) are the most-used services offered by shipping providers and for that you need to [add tracking number to current order shipment in Magento 2.](https://meetanshi.com/blog/add-tracking-number-to-the-current-order-shipment-in-magento-2/)

- Low use of fast shipping and scheduled delivery options; young shoppers use them the most

- Younger online shoppers are more likely to use [express shipping](https://www.google.com/search?ved=1t:260882&q=express+shipping+options&bbid=9165069509664255576&bpid=3278670475594881901) options to avoid long delivery times

- Online shoppers are open to new delivery methods (e.g. [via robots and drones](https://www.google.com/search?ved=1t:260882&q=delivery+via+robots+and+drones&bbid=9165069509664255576&bpid=3278670475594881901))

[Creating shipment in Magento 2](https://meetanshi.com/blog/auto-generate-invoices-and-shipments-for-backend-orders-in-magento-2/) can be complex, but not with the programmatic method, which will save your time!

Use the following code to create shipment programmatically for order in Magento 2:

```text
<?php // Loading the Order $order = $this->_objectManager->create('[MagentoSalesModelOrder](https://www.google.com/search?ved=1t:260882&q=MagentoSalesModelOrder+Magento+2&bbid=9165069509664255576&bpid=3278670475594881901)')     ->loadByAttribute('[increment_id](https://www.google.com/search?ved=1t:260882&q=increment_id+Magento+2&bbid=9165069509664255576&bpid=3278670475594881901)', '000000001'); //OR $order = $this->_objectManager->create('MagentoSalesModelOrder')     ->load('1');  // Check if order has already shipping or can be shipped if (!$order->canShip()) {     throw new [MagentoFrameworkExceptionLocalizedException](https://www.google.com/search?ved=1t:260882&q=MagentoFrameworkExceptionLocalizedException+Magento+2&bbid=9165069509664255576&bpid=3278670475594881901)(         __('You cant create the Shipment.')); }  // Initializzing Object for the order shipment $convertOrder = $this->_objectManager->create('MagentoSalesModelConvertOrder'); $shipment = $convertOrder->toShipment($order);  // Looping the Order Items foreach ($order->getAllItems() as $orderItem) {  // Check if the order item has Quantity to ship or is virtual     if (!$orderItem->getQtyToShip() || $orderItem->getIsVirtual()) {         continue;     }     $qtyShipped = $orderItem->getQtyToShip();  // Create Shipment Item with Quantity     $shipmentItem = $convertOrder->itemToShipmentItem($orderItem)->setQty($qtyShipped);  // Add Shipment Item to Shipment     $shipment->addItem($shipmentItem); }  // Register Shipment $shipment->register(); $shipment->getOrder()->setIsInProcess(true); try {  // Save created Shipment and Order     $shipment->save();     $shipment->getOrder()->save();  // Send Email     $this->_objectManager->create('[MagentoShippingModelShipmentNotifier](https://www.google.com/search?ved=1t:260882&q=MagentoShippingModelShipmentNotifier+Magento+2&bbid=9165069509664255576&bpid=3278670475594881901)')         ->notify($shipment); } catch (Exception $e) {     throw new MagentoFrameworkExceptionLocalizedException(         __($e->getMessage())     ); }
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
