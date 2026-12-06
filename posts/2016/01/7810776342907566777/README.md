# Shopify – Add Customer Tag on user registration

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2016-01-02T01:04:00.000-08:00
- **Last updated:** 2016-02-17T01:04:30.885-08:00
- **Labels:** shopify
- **Original article:** [https://honeyvig.blogspot.com/2016/01/shopify-add-customer-tag-on-user.html](https://honeyvig.blogspot.com/2016/01/shopify-add-customer-tag-on-user.html)
- **Blogger post ID:** `7810776342907566777`

---

Within your user registration form located in customer/register.liquid find this line

   {% form 'create_customer' %}       {{ form.errors | default_errors }}

and below it add

  <input type="hidden" id="customer_tags" name="customer[tags]" value="Wholesale"/>

where “Wholesale” is the tag you would like to add to the user.

If you want to build a custom registration page for Wholesale customers : Create a new page template – copy and paste the form

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
