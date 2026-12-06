# How to Send Magento 2 Order Confirmation Email After Payment Success

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T05:29:00.000-07:00
- **Last updated:** 2025-10-23T05:29:46.979-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-send-magento-2-order.html](https://honeyvig.blogspot.com/2025/10/how-to-send-magento-2-order.html)
- **Blogger post ID:** `1168946930568516481`

---

In the normal scenario, after you [set up order confirmation Email in the Magento 2](https://meetanshi.com/blog/set-up-order-confirmation-email-in-magento-2/) customers
 receive order confirmation Email immediately after the order is placed.
 As online purchases don’t allow them to get their products instantly,
the confirmation gives them the patience to wait for the delivery after
they have spent their money! Such a service is helpful for customer
satisfaction and hence improving the customer experience of your store!

Default Magento automatically [sends a confirmation Email](https://meetanshi.com/blog/set-up-order-confirmation-email-in-magento-2/) once
 the order is placed. But the question is what if the payment is done
via a third party [payment gateway](https://www.google.com/search?ved=1t:260882&q=payment+gateway+Magento+2&bbid=9165069509664255576&bpid=1168946930568516481) or what if the card is declined and
payment fails? Default Magento 2 falls short in such a situation. So I
have come up with custom code to allow to send order confirmation Email
after payment success in Magento 2.

To send email confirmation on successful order payment, we need to tie Magento 2 observer with an event of **[checkout_onepage_controller_success_action](https://www.google.com/search?ved=1t:260882&q=Magento+2+checkout_onepage_controller_success_action&bbid=9165069509664255576&bpid=1168946930568516481)**.
Create a simple method **isEnable()** using **[OrderIdentity.php](https://www.google.com/search?ved=1t:260882&q=Magento+2+OrderIdentity.php&bbid=9165069509664255576&bpid=1168946930568516481) **to ensure that order confirmation email is not sent twice.** **

Register event under [events.xml](https://www.google.com/search?ved=1t:260882&q=Magento+2+events.xml&bbid=9165069509664255576&bpid=1168946930568516481) using below code
****[Package_Name]\[Module_Name]\etc\frontend\events.xml****

```text
<?xml version="1.0">   <config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="urn:magento:framework:Event/etc/events.xsd">     <event name="checkout_onepage_controller_success_action">         <observer name="checkout_onepage_controller_success_action_sendmail" instance="[Package_Name]\[Module_Name]\Observer\SendMailOnOrderSuccess" />     </event> </config>
```

Once the event is registered, create Observer class in the following file:
****[Package_Name]\[Module_Name]\Observer\[SendMailOnOrderSuccess.php](https://www.google.com/search?ved=1t:260882&q=Magento+2+SendMailOnOrderSuccess.php&bbid=9165069509664255576&bpid=1168946930568516481)****

```text
<?php   namespace [Package_Name]\[Module_Name]\Observer;   use Magento\Framework\Event\ObserverInterface;   class SendMailOnOrderSuccess implements ObserverInterface {     /**      * @var \[Magento\Sales\Model\OrderFactory](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CSales%5CModel%5COrderFactory&bbid=9165069509664255576&bpid=1168946930568516481)      */     protected $orderModel;       /**      * @var \[Magento\Sales\Model\Order\Email\Sender\OrderSender](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CSales%5CModel%5COrder%5CEmail%5CSender%5COrderSender&bbid=9165069509664255576&bpid=1168946930568516481)      */     protected $orderSender;       /**      * @var \[Magento\Checkout\Model\Session](https://www.google.com/search?ved=1t:260882&q=Magento+2+Magento%5CCheckout%5CModel%5CSession&bbid=9165069509664255576&bpid=1168946930568516481) $checkoutSession      */     protected $checkoutSession;       /**      * @param \Magento\Sales\Model\OrderFactory $orderModel      * @param \Magento\Sales\Model\Order\Email\Sender\OrderSender $orderSender      * @param \Magento\Checkout\Model\Session $checkoutSession      *      * @codeCoverageIgnore      */     public function __construct(         \Magento\Sales\Model\OrderFactory $orderModel,         \Magento\Sales\Model\Order\Email\Sender\OrderSender $orderSender,         \Magento\Checkout\Model\Session $checkoutSession     )     {         $this->orderModel = $orderModel;         $this->orderSender = $orderSender;         $this->checkoutSession = $checkoutSession;     }       /**      * @param \Magento\Framework\Event\Observer $observer      * @return void      */     public function execute(\Magento\Framework\Event\Observer $observer)     {         $orderIds = $observer->getEvent()->getOrderIds();         if(count($orderIds))         {             $this->checkoutSession->setForceOrderMailSentOnSuccess(true);             $order = $this->orderModel->create()->load($orderIds[0]);             $this->orderSender->send($order, true);         }     } }
```

After
 adding observer code, an email will be sent to customers on successful
order payment. To avoid order duplication Email, we need to create a
plugin using the [di.xml](https://www.google.com/search?ved=1t:260882&q=Magento+2+di.xml&bbid=9165069509664255576&bpid=1168946930568516481) file.
****[Package_Name]\[Module_Name]\etc\di.xml****

```text
<?xml version="1.0"?>   <config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="urn:magento:framework:ObjectManager/etc/config.xsd">     <type name="Magento\Sales\Model\Order\Email\Container\OrderIdentity">         <plugin name="change_is_enable_method" type="\[Package_Name]\[Module_Name]\Plugin\Sales\Order\Email\Container\OrderIdentityPlugin"/>     </type> </config>
```

Create another file along with ‘di.xml’ that is **[OrderIdentityPlugin.php](https://www.google.com/search?ved=1t:260882&q=Magento+2+OrderIdentityPlugin.php&bbid=9165069509664255576&bpid=1168946930568516481)** to remove duplication of email.
****[Package_Name]\[Module_Name]\Plugin\Sales\Order\Email\Container\ OrderIdentityPlugin.php****

```text
<?php   namespace [Package_Name]\[Module_Name]\Plugin\Sales\Order\Email\Container;   class OrderIdentityPlugin {     /**      * @var \Magento\Checkout\Model\Session $checkoutSession      */     protected $checkoutSession;       /**      * @param \Magento\Checkout\Model\Session $checkoutSession      *      * @codeCoverageIgnore      */     public function __construct(         \Magento\Checkout\Model\Session $checkoutSession     )     {         $this->checkoutSession = $checkoutSession;     }       /**      * @param \Magento\Sales\Model\Order\Email\Container\OrderIdentity $subject      * @param callable $proceed      * @return bool      */     public function aroundIsEnabled(\Magento\Sales\Model\Order\Email\Container\OrderIdentity $subject, callable $proceed)     {         $returnValue = $proceed();           $forceOrderMailSentOnSuccess = $this->checkoutSession->getForceOrderMailSentOnSuccess();         if(isset($forceOrderMailSentOnSuccess) && $forceOrderMailSentOnSuccess)         {             if($returnValue)                 $returnValue = false;             else                 $returnValue = true;               $this->checkoutSession->unsForceOrderMailSentOnSuccess();         }           return $returnValue;     } }
```

There you go!
Now you may start sending the order confirmation Emails to your customers only after the payment is successful. ?

Start Emailing today itself. We’d love to hear how your order Emails are now organized in a better way.

Thank you!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
