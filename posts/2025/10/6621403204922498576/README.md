# How to Delete Orders in Magento

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T06:09:00.000-07:00
- **Last updated:** 2025-10-25T06:09:15.587-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-delete-orders-in-magento.html](https://honeyvig.blogspot.com/2025/10/how-to-delete-orders-in-magento.html)
- **Blogger post ID:** `6621403204922498576`

---

[Magento](https://www.google.com/search?ved=1t:260882&q=Magento&bbid=9165069509664255576&bpid=6621403204922498576),
 by default, does not let admin delete the orders entirely from the
backend. They can be marked as canceled but can’t be deleted. If your
store is loaded with test orders or any undesired orders, you may want
to delete it, for which certain modifications are to be done in the
database.

Refer the below methods and you’d be done with all the unwanted orders in your Magento store!

## Methods to Delete Orders in Magento

### Method 1: Delete one order at a time

Log in to** [PhpMyAdmin](https://www.google.com/search?ved=1t:260882&q=PhpMyAdmin&bbid=9165069509664255576&bpid=6621403204922498576)**. Run the below-given commands:

```text
set @increment_id='200000111'; select @order_id:=entity_id from [prefix_sales_order_entity](https://www.google.com/search?ved=1t:260882&q=Magento+prefix_sales_order_entity+table&bbid=9165069509664255576&bpid=6621403204922498576) where increment_id=@increment_id; delete from prefix_sales_order_entity where entity_id=@order_id or parent_id=@order_id; delete from prefix_sales_order where increment_id=@increment_id;
```

The order_id is to be replaced with the ID of the order to be deleted. Set the prefix that is selected in the Magento store.

### Method 2: Delete all orders at once

This step will delete all the orders irrespective of categories. So it is advisable to have a backup prior to implementing it.

Login to **PhpMyAdmin**.

Run the following SQL query:

```text
SET FOREIGN_KEY_CHECKS=0; TRUNCATE `[sales_order](https://www.google.com/search?ved=1t:260882&q=Magento+sales_order+table&bbid=9165069509664255576&bpid=6621403204922498576)`; TRUNCATE `sales_order_datetime`; TRUNCATE `sales_order_decimal`; TRUNCATE `sales_order_entity`; TRUNCATE `sales_order_entity_datetime`; TRUNCATE `sales_order_entity_decimal`; TRUNCATE `sales_order_entity_int`; TRUNCATE `sales_order_entity_text`; TRUNCATE `sales_order_entity_varchar`; TRUNCATE `sales_order_int`; TRUNCATE `sales_order_text`; TRUNCATE `sales_order_varchar`; TRUNCATE `sales_flat_quote`; TRUNCATE `sales_flat_quote_address`; TRUNCATE `sales_flat_quote_address_item`; TRUNCATE `sales_flat_quote_item`; TRUNCATE `sales_flat_quote_item_option`; TRUNCATE `sales_flat_order_item`; TRUNCATE `sendfriend_log`; TRUNCATE `tag`; TRUNCATE `tag_relation`; TRUNCATE `tag_summary`; TRUNCATE `wishlist`; TRUNCATE `log_quote`; TRUNCATE `report_event`; ALTER TABLE `sales_order` AUTO_INCREMENT=1; ALTER TABLE `sales_order_datetime` AUTO_INCREMENT=1; ALTER TABLE `sales_order_decimal` AUTO_INCREMENT=1; ALTER TABLE `sales_order_entity` AUTO_INCREMENT=1; ALTER TABLE `sales_order_entity_datetime` AUTO_INCREMENT=1; ALTER TABLE `sales_order_entity_decimal` AUTO_INCREMENT=1; ALTER TABLE `sales_order_entity_int` AUTO_INCREMENT=1; ALTER TABLE `sales_order_entity_text` AUTO_INCREMENT=1; ALTER TABLE `sales_order_entity_varchar` AUTO_INCREMENT=1; ALTER TABLE `sales_order_int` AUTO_INCREMENT=1; ALTER TABLE `sales_order_text` AUTO_INCREMENT=1; ALTER TABLE `sales_order_varchar` AUTO_INCREMENT=1; ALTER TABLE `sales_flat_quote` AUTO_INCREMENT=1; ALTER TABLE `sales_flat_quote_address` AUTO_INCREMENT=1; ALTER TABLE `sales_flat_quote_address_item` AUTO_INCREMENT=1; ALTER TABLE `sales_flat_quote_item` AUTO_INCREMENT=1; ALTER TABLE `sales_flat_quote_item_option` AUTO_INCREMENT=1; ALTER TABLE `sales_flat_order_item` AUTO_INCREMENT=1; ALTER TABLE `sendfriend_log` AUTO_INCREMENT=1; ALTER TABLE `tag` AUTO_INCREMENT=1; ALTER TABLE `tag_relation` AUTO_INCREMENT=1; ALTER TABLE `tag_summary` AUTO_INCREMENT=1; ALTER TABLE `wishlist` AUTO_INCREMENT=1; ALTER TABLE `log_quote` AUTO_INCREMENT=1; ALTER TABLE `report_event` AUTO_INCREMENT=1; -- lets reset customers TRUNCATE `[customer_address_entity](https://www.google.com/search?ved=1t:260882&q=Magento+customer_address_entity+table&bbid=9165069509664255576&bpid=6621403204922498576)`; TRUNCATE `customer_address_entity_datetime`; TRUNCATE `customer_address_entity_decimal`; TRUNCATE `customer_address_entity_int`; TRUNCATE `customer_address_entity_text`; TRUNCATE `customer_address_entity_varchar`; TRUNCATE `customer_entity`; TRUNCATE `customer_entity_datetime`; TRUNCATE `customer_entity_decimal`; TRUNCATE `customer_entity_int`; TRUNCATE `customer_entity_text`; TRUNCATE `customer_entity_varchar`; TRUNCATE `log_customer`; TRUNCATE `log_visitor`; TRUNCATE `log_visitor_info`; ALTER TABLE `customer_address_entity` AUTO_INCREMENT=1; ALTER TABLE `customer_address_entity_datetime` AUTO_INCREMENT=1; ALTER TABLE `customer_address_entity_decimal` AUTO_INCREMENT=1; ALTER TABLE `customer_address_entity_int` AUTO_INCREMENT=1; ALTER TABLE `customer_address_entity_text` AUTO_INCREMENT=1; ALTER TABLE `customer_address_entity_varchar` AUTO_INCREMENT=1; ALTER TABLE `customer_entity` AUTO_INCREMENT=1; ALTER TABLE `customer_entity_datetime` AUTO_INCREMENT=1; ALTER TABLE `customer_entity_decimal` AUTO_INCREMENT=1; ALTER TABLE `customer_entity_int` AUTO_INCREMENT=1; ALTER TABLE `customer_entity_text` AUTO_INCREMENT=1; ALTER TABLE `customer_entity_varchar` AUTO_INCREMENT=1; ALTER TABLE `log_customer` AUTO_INCREMENT=1; ALTER TABLE `log_visitor` AUTO_INCREMENT=1; ALTER TABLE `log_visitor_info` AUTO_INCREMENT=1; -- Now, lets Reset all ID counters TRUNCATE `[eav_entity_store](https://www.google.com/search?ved=1t:260882&q=Magento+eav_entity_store+table&bbid=9165069509664255576&bpid=6621403204922498576)`; ALTER TABLE `eav_entity_store` AUTO_INCREMENT=1; SET FOREIGN_KEY_CHECKS=1;
```

### Method 3: Delete orders using the script

You can delete the specified orders using a file with the same level as **[index.php](https://www.google.com/search?ved=1t:260882&q=index.php+file&bbid=9165069509664255576&bpid=6621403204922498576). **Replace the order_id of the orders you want to delete in the below script.

```text
<?php $order = Mage::getModel('sales/order')->load($orderId); $invoices = $order->getInvoiceCollection(); foreach ($invoices as $invoice) {     $invoice->delete(); }   $creditnotes = $order->getCreditmemosCollection(); foreach ($creditnotes as $creditnote) {     $creditnote->delete(); }   $shipments = $order->getShipmentsCollection(); foreach ($shipments as $shipment) {     $shipment->delete(); }   $order->delete(); ?>
```

That’s it!

Any of the above methods will help you delete orders in the Magento store.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
