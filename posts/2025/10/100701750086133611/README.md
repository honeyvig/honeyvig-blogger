# How to Add Date and Time Picker in Magento Configuration

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T04:01:00.000-07:00
- **Last updated:** 2025-10-25T04:01:02.868-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-add-date-and-time-picker-in.html](https://honeyvig.blogspot.com/2025/10/how-to-add-date-and-time-picker-in.html)
- **Blogger post ID:** `100701750086133611`

---

The
 store owner may want to add [date and time picker](https://www.google.com/search?ved=1t:260882&q=date+and+time+picker&bbid=9165069509664255576&bpid=100701750086133611) in [Magento store](https://www.google.com/search?ved=1t:260882&q=Magento+store&bbid=9165069509664255576&bpid=100701750086133611) to
provide admin with some settings related to date and time selection.
There is no direct method to call and make use of. But not to worry as I
 have come up with a custom code that needs to be implemented directly
to ***[Add Date and Time Picker in Magento Configuration](https://www.google.com/search?ved=1t:260882&q=Add+Date+and+Time+Picker+in+Magento+Configuration&bbid=9165069509664255576&bpid=100701750086133611)***.

## Steps to Add Date and Time Picker in Magento Configuration:

Step 1: Open **[system.xml](https://www.google.com/search?ved=1t:260882&q=system.xml+Magento&bbid=9165069509664255576&bpid=100701750086133611)** and implement the below code.

```text
<fromdate translate="label">     <label>Display From</label>     <frontend_type>text</frontend_type>     <sort_order>10</sort_order>     <show_in_default>1</show_in_default>     <show_in_website>1</show_in_website>     <show_in_store>1</show_in_store>     <frontend_model>extension/adminhtml_date</frontend_model>  </fromdate>
```

Step 2: Create **[Date.php](https://www.google.com/search?ved=1t:260882&q=Date.php+Magento&bbid=9165069509664255576&bpid=100701750086133611)** file at **[Block/Adminhtml/ Directory](https://www.google.com/search?ved=1t:260882&q=Block/Adminhtml/+Directory+Magento&bbid=9165069509664255576&bpid=100701750086133611)**

```text
<?php  class Vendor_Extension_Block_Adminhtml_Date extends Mage_Adminhtml_Block_System_Config_Form_Field  {      protected function _getElementHtml(Varien_Data_Form_Element_Abstract $element)      {          $date = new Varien_Data_Form_Element_Date();          $format = Mage::app()->getLocale()->getDateFormat(Mage_Core_Model_Locale::FORMAT_TYPE_SHORT);          $data = array(              'name'      => $element->getName(),              'html_id'   => $element->getId(),              'image'     => $this->getSkinUrl('images/grid-cal.gif'),          );          $date->setData($data);          $date->setValue($element->getValue(), $format);          $date->setFormat(Mage::app()->getLocale()->getDateFormat(Mage_Core_Model_Locale::FORMAT_TYPE_SHORT));          $date->setForm($element->getForm());          return $date->getElementHtml();      }  }
```

Once
 the code is implemented correctly, refresh the admin configuration page
 and check for the output. You’ll find the date picker at the desired
position. You can also add [Color Picker in Magento 2](https://meetanshi.com/blog/add-color-picker-in-magento-2-admin-configuration/).
 Adding a color picker enhances the user experience by allowing
intuitive and precise color selection for product attributes or admin
configurations

Thanks for reading the post. Also you can [import csv in Magento Configuration](https://www.google.com/search?ved=1t:260882&q=import+csv+in+Magento+Configuration&bbid=9165069509664255576&bpid=100701750086133611) to provide admin with some settings related to it.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
