# How to Apply Indian GST in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T05:17:00.000-07:00
- **Last updated:** 2025-10-23T05:17:34.562-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-apply-indian-gst-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-apply-indian-gst-in-magento-2.html)
- **Blogger post ID:** `8227208526993249249`

---

[Goods and Service Tax](https://www.gst.gov.in/) (GST)
 is a [value-added tax](https://www.google.com/search?ved=1t:260882&q=define+value-added+tax&bbid=9165069509664255576&bpid=8227208526993249249) levied at all points in the supply chain on
products and services. It was introduced in India on 1 July, 2017 which
put an end to multiple taxes charged by Central and State Government.

Being
 the most popular platform, Magento 2 store owners are in a race to
implement GST in their stores at the rate of knots. They need to develop
 and implement a system which integrates [Indian GST](https://www.google.com/search?ved=1t:260882&q=Indian+GST&bbid=9165069509664255576&bpid=8227208526993249249) to their Tax
Calculation in Magento 2. Here I’m sharing the detailed guide to ***apply Indian GST in Magento 2***.

Before
 starting to create GST rules and rates, store owners need to find GST
rate under which their products fall. The GST rates for all the products
 can be found under [GST Rate Finder](https://www.taxmann.com/research/gst) website
 objectively created by the Indian government. Once you find GST rates
for your store products, you can start creating GST tax rules and rates
in Magento 2.

In the below steps, we are considering the GST
rate as 5%, origin of the business i.e state as [Gujarat](https://www.google.com/search?ved=1t:260882&q=Gujarat+GST&bbid=9165069509664255576&bpid=8227208526993249249). Here, the
business location plays vital role in calculating [CGST-SGST](https://www.google.com/search?ved=1t:260882&q=define+CGST+SGST&bbid=9165069509664255576&bpid=8227208526993249249) or [IGST](https://www.google.com/search?ved=1t:260882&q=define+IGST&bbid=9165069509664255576&bpid=8227208526993249249). If
the selling is performed Intra-state, CGST (2.5%) and SGST (2.5%) will
be applied and equally divided to make GST. But if the selling is
performed Inter-State, IGST (5%) will be applied. Let’s have a look at
detailed steps to apply Indian GST in Magento 2.

## Steps to Apply Indian GST in Magento 2

1.  First of all, you need to create 3 new tax rules named SGST, CGST and IGST. Go to **Stores > Taxes > Tax Rules** and click on “**Add New Tax Rule**”. Name it and click add new tax rate to add tax rate for the rule you are creating.

    ![Create a new ta rule](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/02/1_Create-new-tax-rule-png.webp?bwp)

2.
 While creating SGST and CGST, you have to set the rate to 2.5% and
state as Gujarat as we are considering as the business origin. But for
IGST, you have to set the tax rate to 5% and you have to create as many
rules for it as many states are there in India i.e 29 rather than
Gujarat. Click save once done.

    ![2_Create-Tax-rate](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/02/2_Create-Tax-rate-png.webp?bwp)

3. Now from Additional Settings, create product tax class named GST and select the same for all 3 CGST, SGST and IGST Rules.

    ![3_Additional-Settings](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/3_Additional-Settings-png.webp?bwp)

4. Create tax rules and rates for SGST and IGST as explained. Once done, the saved rules can be seen enlisted under **Tax Rules**.

    ![4_Saved-tax-rules](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/4_Saved-tax-rules-png.webp?bwp)

5. Tax Rates for CGST, SGST and IGST can be seen under **Stores > Taxes > Manage Tax Zones & Rates**.

    ![5_Saved-tax-rates](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/5_Saved-tax-rates-png.webp?bwp)

6.
 Now, SGST and CGST are equally divided in two halves of the amount of
tax rates, i.e., 5%. According to the government rule, sellers have to
split and bifurcate CGST and SGST taxes separately in order details and
invoices for every single order.To bifurcate GST taxes to show
separately in all the order related documents, you have to custom code
as default Magento 2 doesn’t provide the facility.Copy file from** Magento_Root/vendor/magento/module-tax/view/frontend/web/js/view/checkout/summary/tax.js **and paste it in **Magento_Root/app/design/frontend/[Your_Theme]/Magento_Tax/view/frontend/web/js/view/checkout/summary/tax.js
**
Add following code in the copied file at line no. 99

```text
var taxSegment = totals.getSegment('tax');     amount = amount / taxSegment['extension_attributes']['tax_grandtotal_details']['0']['rates']['length'];
```

After adding, the whole code will look as

```text
formatPrice: function (amount) {             var taxSegment = totals.getSegment('tax');             amount = amount / taxSegment['extension_attributes']['tax_grandtotal_details']['0']['rates']['length'];             return this.getFormattedPrice(amount);         },
```

7. Now assign tax class as GST to all the products in **Products > Catalog **using update attributes action**. **Simply go to **Product > Catalog**, select products, select **Update Attributes** action from the dropdown, go to **Tax Class**, tick **Change** and set **GST** from the dropdown.

    ![6_update-attributes](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/6_update-attributes-png.webp?bwp)

8. To display the tax summary in detail, set Yes to “**Display Full Tax Summary**” in **Stores > Configuration > Sales > Tax > Shopping Cart Display Settings**.

    ![7_Shopping-cart-display-settings](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/7_Shopping-cart-display-settings-png.webp?bwp)

9.
 Now when you have followed all the steps above, you are ready to see
the GST applied on Magento 2 products. Simply add products to cart,
select country and state. Here, set Gujarat state to check CGST-SGST
applied on order.

    ![8_SGST-CGST-applied-on-order](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/8_SGST-CGST-applied-on-order-png.webp?bwp)

10.
 Now to check the application of IGST, select states other than Gujarat
for which you have created rules and rates. Here, we have selected
Karnataka to get you an idea on how IGST will be applied.

    ![9_IGST-applied-on-order](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/9_IGST-applied-on-order-png.webp?bwp)

The
 above steps are enough to apply GST in Magento 2. But it needs you to
create 29 tax rates for IGST, don’t you think it takes your much time
and efforts?! Also, what if you have products which belong to multiple
tax rate slabs? You have to create as many rules and rates for each.

If you want to be out of this hassle and have an automated system to apply GST in Magento 2 store products, take a look at our [**Magento 2 GST India**](https://meetanshi.com/magento-2-indian-gst.html) extension which has oh so wow! features to add GST with ease. Try our Free [GST Calculator](https://meetanshi.com/gst-calculator) to
 calculate the GST rates more accurately in a precise way. Adding GST in
 Magento 2 was never easy before, take a look at the detailed features
and give a try using the [**live demo**](https://meetanshi.in/m2d7/index.php/admin/). I’m sure you will love using automation rather the above manual steps!

Let
 me know how much time did it take to apply GST in Magento 2 manually?
Also, if you stuck somewhere, have queries or want to give feedback,
comment down below, I’m always ready to welcome your words! Don’t forget
 to hit the 5 stars to appreciate our tutorial

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
