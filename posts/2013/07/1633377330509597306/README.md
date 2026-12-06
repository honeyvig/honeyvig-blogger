# Magento: Set, Get and Unset Session Variable

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-07-03T23:22:00.000-07:00
- **Last updated:** 2013-07-03T23:22:00.064-07:00
- **Labels:** Magento, PHP
- **Original article:** [https://honeyvig.blogspot.com/2013/07/magento-set-get-and-unset-session.html](https://honeyvig.blogspot.com/2013/07/magento-set-get-and-unset-session.html)
- **Blogger post ID:** `1633377330509597306`

---

In this quick article we will see how we can **deal with Session variable in Magento**. Here dealing include set new variable, get value of existing variable and deleting existing variable.

Here I will take as example of saving email id in Magento session.

##
Magento: Set Session Variable

$email = 'dummy@email.com';

// Set value in session

Mage::getSingleton('core/session')->setEmailID($email);

##
Magento: Get Session Variable

$email = '';

$email = Mage::getSingleton('core/session')->getEmailID();

##
Magento: Unset Session Variable

Mage::getSingleton('core/session')->unsEmailID();

In above three example you must be thinking that from where function name like setEmailID, getEmailID and unsEmailID are initialized? But that is the magic of PHP Magic Methods.

In Above example you will find that EmailID, you can use anything you want for that. It will be treated as key of your session variable, important part is set, get and uns. Those are responsible to set, get and unset the session variables in Magento.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
