# How to Force Only One Product Per Order in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T03:58:00.000-07:00
- **Last updated:** 2025-10-25T03:58:20.485-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-force-only-one-product-per-order.html](https://honeyvig.blogspot.com/2025/10/how-to-force-only-one-product-per-order.html)
- **Blogger post ID:** `6334619091846292754`

---

A
 [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=6334619091846292754) store owner may want to limit the number of items to be
purchased per order due to limited stock or some selling strategy. This
may even be the case when production conditions come to picture. It
might not be feasible for the store owner to deliver a number of items
at a time for a single order due to higher production cost.

Moreover,
 according to a marketing strategy, it is good to reach to more people
rather than selling products in large quantity to a smaller crowd. When
there is a limited stock, admin decides to sell one product per order to
 market it among more potential customers.

The condition to ***[Force Only One Product Per Order in Magento 2](https://www.google.com/search?ved=1t:260882&q=Force+Only+One+Product+Per+Order+in+Magento+2&bbid=9165069509664255576&bpid=6334619091846292754)*** has to be configured programmatically as the default Magento 2 does not provide this option.

I’ll give the steps to implement the condition to *Force Only One Product Per Order in Magento 2*.

## Steps to Force Only One Product Per Order in Magento 2:

Step 1: Create [event.xml file](https://www.google.com/search?ved=1t:260882&q=Magento+2+event.xml+file&bbid=9165069509664255576&bpid=6334619091846292754) at [etc directory](https://www.google.com/search?ved=1t:260882&q=Magento+2+etc+directory&bbid=9165069509664255576&bpid=6334619091846292754)

<?xml version="1.0"?>  <config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="urn:magento:framework:Event/etc/events.xsd">      <event name="controller_action_predispatch_checkout_cart_add">          <observer name="meetanshi_restrinc_addtocart" instance="[Vendor\Extension\Observer\Cartadd](https://www.google.com/search?ved=1t:260882&q=Magento+2+Vendor%5CExtension%5CObserver%5CCartadd&bbid=9165069509664255576&bpid=6334619091846292754)" />      </event>  </config>

Step 2: Create [Cartadd.php file](https://www.google.com/search?ved=1t:260882&q=Magento+2+Cartadd.php+file&bbid=9165069509664255576&bpid=6334619091846292754) at [Observer directory](https://www.google.com/search?ved=1t:260882&q=Magento+2+Observer+directory&bbid=9165069509664255576&bpid=6334619091846292754)

<?php  namespace Vendor\Extension\Observer;  use Magento\Framework\Event\ObserverInterface;  use Magento\Framework\App\Request\DataPersistorInterface;  use Magento\Framework\App\ObjectManager;  class Cartadd implements ObserverInterface {      protected $_urlManager;      protected $_checkoutSession;      protected $_cart;      protected $_messageManager;      protected $_redirect;      protected $_request;      protected $_response;      protected $_responseFactory;      protected $_resultFactory;      protected $_scopeConfig;      protected $_product;      public function __construct(\Magento\Framework\UrlInterface $urlManager, \Magento\Checkout\Model\Session $checkoutSession, \Magento\Framework\App\Response\RedirectInterface $redirect, \Magento\Checkout\Model\Cart $cart, \Magento\Framework\Message\ManagerInterface $messageManager, \Magento\Framework\App\RequestInterface $request, \Magento\Framework\App\ResponseInterface $response, \Magento\Framework\App\Config\ScopeConfigInterface $scopeConfig, \Magento\Catalog\Model\Product $product, \Magento\Framework\App\ResponseFactory $responseFactory, \Magento\Framework\Controller\ResultFactory $resultFactory      ) {          $this->_urlManager = $urlManager;          $this->_checkoutSession = $checkoutSession;          $this->_redirect = $redirect;          $this->_cart = $cart;          $this->_messageManager = $messageManager;          $this->_request = $request;          $this->_response = $response;          $this->_responseFactory = $responseFactory;          $this->_resultFactory = $resultFactory;          $this->_scopeConfig = $scopeConfig;          $this->_product = $product;      }      public function execute(\Magento\Framework\Event\Observer $observer) {          $controller = $observer->getControllerAction();          $postValues = $this->_request->getPostValue();          $cartQuote = $this->_cart->getQuote()->getData();          $cartItemsCount = $this->_cart->getQuote()->getItemsCount();          $cartItemsAll = $this->_cart->getQuote()->getAllItems();          if($cartItemsCount > 0)          {              $observer->getRequest()->setParam('product', false);              $observer->getRequest()->setParam('return_url', $this->_redirect->getRefererUrl());              $observer->getRequest()->setParam('backUrl', $this->_redirect->getRefererUrl());              $this->_messageManager->addError(__('Only 1 product Allowed to Purchase at a time.'));          }      }  }

That’s all you need to do to ***Force Only One Product Per Order in Magento 2***!

Happy Coding

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
