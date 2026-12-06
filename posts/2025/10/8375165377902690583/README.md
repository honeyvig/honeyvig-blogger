# How to Use Registry in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T04:39:00.000-07:00
- **Last updated:** 2025-10-23T04:39:42.645-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-use-registry-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-use-registry-in-magento-2.html)
- **Blogger post ID:** `8375165377902690583`

---

Magento
 registry stores data to memory which is specific to a particular
request and for a duration of that request only. The [Mage class](https://www.google.com/search?ved=1t:260882&q=Magento+Mage+class&bbid=9165069509664255576&bpid=8375165377902690583) is
instantiated as a [singleton object](https://www.google.com/search?ved=1t:260882&q=define+singleton+object&bbid=9165069509664255576&bpid=8375165377902690583) for every request and the
instantiated Mage object remains in memory and is accessible in all
classes until the request completes and the response is sent.

[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=8375165377902690583) allows registering global variable that supports the static registry method. But, instead of using  **Mage :: register()** and **Mage::registry()** in [Magento 1](https://www.google.com/search?ved=1t:260882&q=Magento+1&bbid=9165069509664255576&bpid=8375165377902690583), apply **/Magento/Framework/Registry**.
 It accepts the settings and the registry of the restored data. In this
tutorial, we will learn to create and use your own [custom registry](https://www.google.com/search?ved=1t:260882&q=Magento+custom+registry&bbid=9165069509664255576&bpid=8375165377902690583) in
Magento 2.

## Follow the below code to use Registry in Magento 2:

```text
<?php protected $_registry;  public function __construct(\Magento\Framework\Registry $registry) {     $this->_registry = $registry; }  public function setRegistryVariable() {     $this->registry->register('customvar', 'Value'); }  public function getRegistryVariable() {     return $this->registry->registry('customvar'); }  public function unsetRegistryVariable() {     return $this->registry->unregister('customvar'); }
```

I hope you readers got a proper guide on how to ***use registry in Magento 2. ***

Happy Coding!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
