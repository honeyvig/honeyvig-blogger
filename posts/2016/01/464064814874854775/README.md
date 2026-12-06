# Shopify – Auto fill discount code on checkout page

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2016-01-01T01:01:00.000-08:00
- **Last updated:** 2016-02-17T01:02:11.884-08:00
- **Labels:** auto discounts, shopify
- **Original article:** [https://honeyvig.blogspot.com/2016/01/shopify-auto-fill-discount-code-on.html](https://honeyvig.blogspot.com/2016/01/shopify-auto-fill-discount-code-on.html)
- **Blogger post ID:** `464064814874854775`

---

Locate this line of code in your cart.liquid template

   <form action="/cart" method="post" id="cart">

Directly below that line of code you need to place something like this

   <input type="hidden" name="discount" value="RESELLERDISCOUNTCODE" >

Where “RESELLERDISCOUNTCODE” is your discount code.

If you want apply this to only a specific group of customers. you can
 use tags to create a customer group and then only apply the code to
customers who are in that group.

   {% if customer.tags contains 'RESELLER' %}   <input type="hidden" name="discount" value="RESELLERDISCOUNTCODE" >   {% endif %}

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
