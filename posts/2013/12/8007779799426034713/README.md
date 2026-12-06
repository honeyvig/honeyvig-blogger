# Upgrade magento 1.7 to 1.8 the accordion of the checkout page step 5 payment information doesn’t work anymore

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-12-01T18:31:00.001-08:00
- **Last updated:** 2013-12-01T18:31:21.639-08:00
- **Labels:** magento 1.8
- **Original article:** [https://honeyvig.blogspot.com/2013/12/upgrade-magento-17-to-18-accordion-of.html](https://honeyvig.blogspot.com/2013/12/upgrade-magento-17-to-18-accordion-of.html)
- **Blogger post ID:** `8007779799426034713`

---

Since I have upgrade magento 1.7 to 1.8 the accordion of the checkout
page doesn’t work anymore whatever the theme I choose. I tried to fix
the problem, no success. What can I do to fix it ?

I finaly found the problem. Go to
“/app/design/frontend/base/default/template/checkout/onepage/payment.phtm”
 open it, line 36, and change :

`
<fieldset>
        <?php echo $this->getChildHtml('methods') ?></fieldset>
`

To :

`
<fieldset id="checkout-payment-method-load">
        <?php echo $this->getChildHtml('methods') ?></fieldset>

`Works great for me its been bugging me for a few days trying to sort it out.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
