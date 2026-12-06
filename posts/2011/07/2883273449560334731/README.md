# Magento install error - Exception printing is disabled

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-07-20T00:12:00.001-07:00
- **Last updated:** 2011-07-20T00:12:36.790-07:00
- **Labels:** Magento, PHP
- **Original article:** [https://honeyvig.blogspot.com/2011/07/magento-install-error-exception.html](https://honeyvig.blogspot.com/2011/07/magento-install-error-exception.html)
- **Blogger post ID:** `2883273449560334731`

---

Here is a known error which can occur when installing Magento:

 There has been an error processing your request

Exception printing is disabled by default for security reasons.

Error log record number: XXXXXXXXXXXXXXX

Here is the solution:

- Navigate to the "errors" folder.

- Change local.xml.sample to local.xml

- You should now see a new list of crazy errors all over the Magento page - this is okay.

- Open magento/lib/Zend/Cache/Backend/File.php and look for:

      protected $_options  = array(

'cache_dir' => 'null',

- Change it to:

      protected $_options  = array(

'cache_dir' => 'tmp/',

- Save it.

- Now the final step is to go create a tmp folder in the root Magento folder.

- That's it.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
