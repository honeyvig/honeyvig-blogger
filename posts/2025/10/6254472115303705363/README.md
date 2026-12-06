# How to Call Children in Magento 2 Template Knockout

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T04:45:00.000-07:00
- **Last updated:** 2025-10-23T04:45:28.879-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-call-children-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-call-children-in-magento-2.html)
- **Blogger post ID:** `6254472115303705363`

---

Magento
 2 Knockout is the [JavaSript Library for Model-View-View-Model](https://www.google.com/search?ved=1t:260882&q=define+Javascript+Library+Model-View-View-Model&bbid=9165069509664255576&bpid=6254472115303705363) on the
frontend of the store. [Magento 2 Knockout](https://www.google.com/search?ved=1t:260882&q=Magento+2+Knockout&bbid=9165069509664255576&bpid=6254472115303705363) can be seen on every [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=6254472115303705363)
 page but in majority seen on the [checkout page](https://www.google.com/search?ved=1t:260882&q=Magento+2+knockout+checkout+page&bbid=9165069509664255576&bpid=6254472115303705363). It is used to quickly
auto update the user interface. The purpose of this tutorial to ***[call children in Magento 2 Template Knockout](https://www.google.com/search?ved=1t:260882&q=call+children+in+Magento+2+Template+Knockout+tutorial&bbid=9165069509664255576&bpid=6254472115303705363).***

## Steps to Call Children in Magento 2 Template Knockout

1. Register two children: ***[child_a](https://www.google.com/search?ved=1t:260882&q=Magento+2+Knockout+child_a&bbid=9165069509664255576&bpid=6254472115303705363)*** and ***[child_b](https://www.google.com/search?ved=1t:260882&q=Magento+2+Knockout+child_b&bbid=9165069509664255576&bpid=6254472115303705363)*** in the layout of Magento 2 template

```text
<?xml version="1.0"?> <page layout='1column' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"    xsi:noNamespaceSchemaLocation="urn:magento:framework:View/Layout/etc/page_configuration.xsd">   <body>       <referenceContainer name="content">           <block class="[Magestore\Webpos\Block\Customer\Lists](https://www.google.com/search?ved=1t:260882&q=Magestore%5CWebpos%5CBlock%5CCustomer%5CLists&bbid=9165069509664255576&bpid=6254472115303705363)" before="-" cacheable="false" template="customer/list.phtml">               <arguments>                   <argument name="jsLayout" xsi:type="array">                       <item name="components" xsi:type="array">                           <item name="customer-list" xsi:type="array">                               <item name="component" xsi:type="string">[Meetanshi_HelloWorld/js/view/customer/list](https://www.google.com/search?ved=1t:260882&q=Meetanshi_HelloWorld/js/view/customer/list&bbid=9165069509664255576&bpid=6254472115303705363)</item>                               <item name="config" xsi:type="array">                                   <item name="template" xsi:type="string">Meetanshi_HelloWorld/customer/list</item>                               </item>                               <item name="children" xsi:type="array">                                   <item name="child_a" xsi:type="array">                                       <item name="sortOrder" xsi:type="string">2</item>                                       <item name="component" xsi:type="string">Meetanshi_HelloWorld/js/view/customer/list</item>                                       <item name="config" xsi:type="array">                                           <item name="template" xsi:type="string">Meetanshi_HelloWorld/customer/child_a</item>                                       </item>                                   </item>                                    <item name="child_b" xsi:type="array">                                       <item name="sortOrder" xsi:type="string">1</item>                                       <item name="component" xsi:type="string">Meetanshi_HelloWorld/js/view/customer/list</item>                                       <item name="config" xsi:type="array">                                           <item name="template" xsi:type="string">Meetanshi_HelloWorld/customer/child_b</item>                                       </item>                                       <item name="displayArea" xsi:type="string">child_b</item>                                   </item>                               </item>                           </item>                       </item>                   </argument>               </arguments>           </block>       </referenceContainer>   </body> </page>
```

2. Declare all children in the file [list.html](https://www.google.com/search?ved=1t:260882&q=Magento+2+Knockout+list.html&bbid=9165069509664255576&bpid=6254472115303705363)

- call all children in the file list.html by using the command:

```text
<!– ko foreach: elems() –> <!– ko template: getTemplate() –><!– /ko –> <!– /ko –>
```

- Or, call the “child a” in the file list.html by using the command:

```text
<div data-bind="scope: [requestChild](https://www.google.com/search?ved=1t:260882&q=Magento+2+Knockout+requestChild&bbid=9165069509664255576&bpid=6254472115303705363)('child_a')">    <!-- ko template: getTemplate() --><!-- /ko -->  </div>
```

- You can call “child b” via displayArea in the file list.html by using command:

```text
<!– ko foreach: [getRegion](https://www.google.com/search?ved=1t:260882&q=Magento+2+Knockout+getRegion&bbid=9165069509664255576&bpid=6254472115303705363)(‘child_b’) –> <!– ko template: getTemplate() –><!– /ko –> <!– /ko –>
```

Thank You for referring my tutorial. Hope you have now become familiar with calling children in Magento 2 template knockout.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
