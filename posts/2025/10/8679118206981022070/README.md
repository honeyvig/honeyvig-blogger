# How to Apply Indian GST in Magento

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-23T05:19:00.000-07:00
- **Last updated:** 2025-10-23T05:19:10.380-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-apply-indian-gst-in-magento.html](https://honeyvig.blogspot.com/2025/10/how-to-apply-indian-gst-in-magento.html)
- **Blogger post ID:** `8679118206981022070`

---

[Goods and Service T](https://www.gst.gov.in/)[ax](https://www.gst.gov.in/) is
 the largest tax reform in India. Introduced on July 01, 2017, it is
compulsory for every business to follow the [GST rules](https://www.google.com/search?ved=1t:260882&q=GST+rules+India&bbid=9165069509664255576&bpid=8679118206981022070) and Magento is no
exception. Magento dominates [E-commerce](https://www.google.com/search?ved=1t:260882&q=define+E-commerce&bbid=9165069509664255576&bpid=8679118206981022070), and with the advent of GST in
India, Magento store owners are looking for the ways to configure it in
their stores. If you own a Magento store and are yet fumbling for GST
implementation, you are at the right place. Read the tutorial to learn
how to ***[apply Indian GST in Magento](https://www.google.com/search?ved=1t:260882&q=apply+Indian+GST+in+Magento+tutorial&bbid=9165069509664255576&bpid=8679118206981022070)*** with tax rules.

First of all, the store owners need to find the [GST rates](https://www.google.com/search?ved=1t:260882&q=GST+rates+India&bbid=9165069509664255576&bpid=8679118206981022070) under which their products fall. Refer [GST Rate Finder](https://www.taxmann.com/research/gst) to decide the GST rates of your products. Once this task is done, proceed with the given method below.

Here,
 in the blog, consider the GST rate as 12% and business origin as
[Gujarat state](https://www.google.com/search?ved=1t:260882&q=Gujarat+GST+rules&bbid=9165069509664255576&bpid=8679118206981022070) to better understand the steps. Business origin play vital
 role in calculating [CGST-SGST](https://www.google.com/search?ved=1t:260882&q=define+CGST+SGST&bbid=9165069509664255576&bpid=8679118206981022070), or [IGST](https://www.google.com/search?ved=1t:260882&q=define+IGST&bbid=9165069509664255576&bpid=8679118206981022070).  If the selling is performed
[Intra-state](https://www.google.com/search?ved=1t:260882&q=define+Intra-state+GST&bbid=9165069509664255576&bpid=8679118206981022070) i.e Gujarat to Gujarat, CGST (69%) and SGST (6%) will be
applied and equally divided to make GST. However, if the selling is
performed [Inter-State](https://www.google.com/search?ved=1t:260882&q=define+Inter-State+GST&bbid=9165069509664255576&bpid=8679118206981022070) i.e states other than Gujarat, IGST (12%) will be
applied.

Now, let’s dig into the steps to apply GST in Magento.

## Steps to apply Indian GST in Magento

1. First of all, navigate to **Sales > Tax > [Product Tax Classes](https://www.google.com/search?ved=1t:260882&q=Magento+Product+Tax+Classes&bbid=9165069509664255576&bpid=8679118206981022070)** and click **Add New**.

    ![1_Create-Product-Tax-Class](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/1_Create-Product-Tax-Class-1024x144-png.webp?bwp)

2.
 Name the product tax class as GST to easily identify the tax class
while creating tax rules and rates for all 3 SGST, CGST, and IGST.

    ![2_Set-Class-Name](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/2_Set-Class-Name-1024x101-png.webp?bwp)

3. Before creating tax rates, follow this [guide to install states script](https://magento.stackexchange.com/questions/34259/how-add-indian-state) to get auto state selection for Indian states. Now navigate to **Sales > Tax > Manage Tax Zones & Rates **to
 create tax rates for CGST, SGST, and IGST. While creating tax rates,
set 6% of rate and Gujarat as the business origin for both CGST and
SGST. And for IGST, you have to create 28 rates of 12% IGST for all the
states other than Gujarat to make GST work for all the states of India.
Click save once all the rates have been created.

    ![3_Create-Tax-Rate](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/3_Create-Tax-Rate-1024x238-png.webp?bwp)

4. Once all the 3 tax rates are created, they can be seen enlisted under **Sales > Tax > Manage Tax Zones & Rates.**

    ![4_Saved-Tax-Rates](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/4_Saved-Tax-Rates-1024x218-png.webp?bwp)

5.
 Whenever the selling is performed intra-state, SGST and CGST are
equally divided into two halves of the whole rate of the GST, i.e., 6%
to make the complete 12%.
As per the government rule, sellers have to
 bifurcate CGST, SGST and IGST separately in order details and invoices
for every single order. To split CGST-SGST equally into two, you have to
 custom code as below.
Go to **app/design/frontend/base/default/template/tax/checkout/tax.phtml** and find the blow code at line number 54.

```text
<?php if ($isFirst): ?>                 <td <?php echo $this->getValueProperties()?> rowspan=" 1 <?php echo count($rates); ?>">                     <?php echo $_order->formatPrice($amount); ?>                 </td> <?php endif; ?>
```

Replace the above code with this to bifurcate CGST-SGST on cart and checkout page.

```text
<?php //if ($isFirst): ?>                <td style="<?php echo $_style ?>" class="a-right" rowspan="1 <?php //echo count($rates); ?>">                    <?php echo $this->helper('checkout')->formatPrice($amount / ($percent/(float)$rate['percent'])); ?>                </td> <?php //endif; ?>
```

6. Now create tax rules from **Sales > Tax > Manage Tax Rules **for all the 3 CGST, SGST and IGST. Select product tax class as GST and tax rate for each of them respectively as created.

    ![5_Create-Tax-Rule](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/5_Create-Tax-Rule-1024x722-png.webp?bwp)

7. Once tax rules are created and saved, they can be seen enlisted under Sales > Tax > Manage Tax Rules.

    ![6_Saved-Tax-Rules](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/6_Saved-Tax-Rules-1024x188-png.webp?bwp)

8. Enable the “**[Display Full Tax Summary](https://www.google.com/search?ved=1t:260882&q=Magento+Display+Full+Tax+Summary&bbid=9165069509664255576&bpid=8679118206981022070)**” in **System > Configuration > Sales > Tax > [Shopping Cart Display Settings](https://www.google.com/search?ved=1t:260882&q=Magento+Shopping+Cart+Display+Settings&bbid=9165069509664255576&bpid=8679118206981022070) **to show detailed tax summary with the bifurcation of CGST-SGST and IGST.

    ![7_Tax-Summary](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/7_Tax-Summary-1024x336-png.webp?bwp)

9. To assign tax class as GST to all the products, simply go to **Catalog > Manage Products**, select all the products, select **Update Attributes** from the **Action** drop-down, go to **[Tax Class](https://www.google.com/search?ved=1t:260882&q=Magento+Tax+Class&bbid=9165069509664255576&bpid=8679118206981022070)**, tick **Change** and set **GST** from the drop-down and save.

    ![8_Update-Attributes](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/8_Update-Attributes-1024x181-png.webp?bwp)

10.
 To test the above steps and proper implementation of GST in Magento,
add a product to cart and select the country as India and state as
Gujarat. You will see the SGST and CGST tax rate applied on order.

    ![9_SGST-CGST-Applied-on-Order](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/9_SGST-CGST-Applied-on-Order-1024x544-png.webp?bwp)

11.
 To test the IGST, select a different state in the above step. The below
 image shows the calculation of IGST when Goa state is chosen.

    ![10_IGST-applied-on-order](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/05/10_IGST-applied-on-order-1024x521-png.webp?bwp)

Follow all these steps to ***apply Indian GST in Magento***!
 But to make it work for all the Indian states, you have to create 28
IGST tax rates which are really a tiresome task. Moreover, the process
is more complicated if you have products which belong to multiple tax
rate slabs.

If you are not really ready to try your hands on
creating these many tax rates and put yourself in trouble, No Worries
:), you can have a look at our [Magento GST India](https://meetanshi.com/magento-gst-india.html) extension which is the ultimate module for auto calculation of Indian GST in your Magento store! Try our Free [GST Calculator](https://meetanshi.com/gst-calculator) to
 calculate the GST rates more accurately in a precise way. Adding GST in
 Magento using this extension is as easy as ABC, just take a look at the
 features the extension serve and try the live demo to test before you
buy!

Let me know which of the choices you will prefer to Apply
 Indian GST in Magento. In either case, if you stuck somewhere, I’ll be
happy to help as always!

Award 5 stars to my GST guide if found helpful!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
