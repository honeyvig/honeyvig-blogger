# Magento GST Extension: Make Your Magento Store comply with Indian GST

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T06:10:00.000-07:00
- **Last updated:** 2025-10-25T06:10:20.928-07:00
- **Labels:** hp, Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/magento-gst-extension-make-your-magento.html](https://honeyvig.blogspot.com/2025/10/magento-gst-extension-make-your-magento.html)
- **Blogger post ID:** `8790137365270281041`

---

- [https://meetanshi.com/blog/category/magento/](https://meetanshi.com/blog/category/magento/)

[Goods and Service Tax (GST)](https://www.gst.gov.in/) marks
 a revolutionary point in the [Indian Tax System](https://www.google.com/search?ved=1t:260882&q=Indian+Tax+System&bbid=9165069509664255576&bpid=8790137365270281041) history as it
significantly reformed the entire taxation system in India. GST is the
ONE tax that replaced many indirect taxes in India and thus popularly
known as “**One Nation One Tax**“. The rule came into effect from July 01, 2017.

Formerly,
 the tax was levied on every stage from product creation to selling, GST
 replaced them all with a single tax that has many benefits. The GST has
 mainly avoided the overlapping of taxes by state and the central
government and removed the cascading effect on selling of goods and
services that directly impact the product price. As the tax is
eliminated during every stage, product price gets decreased.

Under
 GST, mainly 3 types of taxes are applicable: [CGST](https://www.google.com/search?ved=1t:260882&q=define+CGST&bbid=9165069509664255576&bpid=8790137365270281041), [SGST](https://www.google.com/search?ved=1t:260882&q=define+SGST&bbid=9165069509664255576&bpid=8790137365270281041), [IGST](https://www.google.com/search?ved=1t:260882&q=define+IGST&bbid=9165069509664255576&bpid=8790137365270281041), [UTGST](https://www.google.com/search?ved=1t:260882&q=define+UTGST&bbid=9165069509664255576&bpid=8790137365270281041)
depend upon the business origin and destination states or union
territories. If the selling is performed under the same state, CGST +
SGST gets applied, if the selling is performed under different states,
IGST is levied and if the selling is performed within same union
territories, CGST + UTGST is applied. Take a look at below table to get a
 clear idea on how GST is calculated:

**Business Origin****Destination****Calculated GST**

StateSame StateCGST + SGST

StateDifferent State/Union TerritoryIGST

Union TerritorySame Union TerritoryCGST + UTGST

Union TerritoryDifferent State/ Different Union TerritoryIGST

You can also try our [Free GST Calculator](https://meetanshi.com/gst-calculator) to calculate the GST rates more accurately in a precise way.

Implementing
 the whole GST regime in Magento is the really tricky, time-consuming
and tedious task. To ease it for Magento store owners, we have developed
 a [***Magento GST India***](https://meetanshi.com/magento-gst-india.html) extension which can be installed to automate the whole GST system in Magento stores.

## How to Configure Magento GST by Meetanshi to charge Indian GST on your store products

Simply install the ***Magento GST ***extension in your Magento store and enable it from the backend.

### Buyer GSTIN for Input Tax Credit

There
 are cases when you are working with wholesalers and retailers who want
to add their [GSTIN](https://www.google.com/search?ved=1t:260882&q=define+GSTIN&bbid=9165069509664255576&bpid=8790137365270281041) to claim input tax credit (ITC) for GST after paying
to you. In this case, the extension allows enabling buyer GST from the
frontend to be entered by such customers.

    ![1 Buyer GSTIN](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/1_Buyer-GSTIN-png.webp?bwp)

### Magento GST Invoice Format

After
 the GST regime, an order invoice must be sent in a predefined format
containing all the details related to the seller such as GSTIN, [CIN](https://www.google.com/search?ved=1t:260882&q=define+CIN&bbid=9165069509664255576&bpid=8790137365270281041), and
 [PAN number](https://www.google.com/search?ved=1t:260882&q=define+PAN+number&bbid=9165069509664255576&bpid=8790137365270281041). Simply set all these details in the backend to be included
in the order invoice PDF.

 ![2 GSTIN CIN PAN-Numbers](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/2_GSTIN_CIN_PAN-Numbers-png.webp?bwp)

### GST Rate Slabs

Many
 of the products fall under the same category but the GST rate is
defined based on the product prices. For example, as per [GST Rates](https://www.google.com/search?ved=1t:260882&q=GST+Rates+India&bbid=9165069509664255576&bpid=8790137365270281041),
apparels under 1000 INR has to be charged 5% of GST whereas apparels
above 1000 INR has to be charged 12%. In this case, you need to set up
two tax rates and define a minimum amount to charge appropriately. To
serve the purpose, our extension facilitates to set GST rate for all the
 products of the store, define minimum amount to charge the set rate and
 set another rate for the product prices below minimum set amount.

    ![3 Set GST Rates](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/3_Set-GST-Rates-png.webp?bwp)

## Calculation of GST based on Business Origin-Shipping Destination

The
 whole GST calculation works on business origin state and destination of
 the order. Admin can define business origin from the backend and when
the customers choose their shipping address, they add the destination
state; and GST is calculated based on the table above.

    ![4 business origin](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/4_business-origin-png.webp?bwp)

## Product Prices Inclusive-Exclusive of GST

Extension
 facilitates the option to show products inclusive of GST or exclusive
of GST. In the first case, the GST is already included in the product
price but will show separately but not added to the subtotal. Where in
the second case, GST is added with the product price and shows the
subtotal. Let’s understand this with an example

**Product Price Inclusive of GST (5%)****Calculation Bifurcation****Subtotal**

10095.238 (base Price) + 5 (GST)
100

**Product Price Exclusive of GST (5%)****Calculation Bifurcation****Subtotal**

100100 (base price) + 5 (GST)105

    ![Choose how product price to show in catalog](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/5_Inclusive-Exclusive-Product-Prices-png.webp?bwp)

## Seller Name & Signature in PDF

The
 GST invoice is required to have signature and name of the seller. To
have both, we have added the facility to add name and upload the
signature image in the backend to show in invoice PDF

## Shipping GST

Apart
 from GST on Goods and Services, shipping is charged with GST as well.
The shipping GST rate will be applied the same as GST on products. But
in the case of multiple products, the rate with the highest GST will be
considered for charging shipping GST. Just like products, shipping can
be set inclusive or exclusive of GST.

    ![7 Shipping GST Settings](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/7_Shipping-GST-Settings-png.webp?bwp)

## Category & Product Specific GST

    ![8 Product Specific GST Settings](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/08/8_Product-Specific-GST-Settings-png.webp?bwp)

After
 configuring the extension properly, you can see GST getting applied on
[Magento store products](https://www.google.com/search?ved=1t:260882&q=GST+on+Magento+store+products&bbid=9165069509664255576&bpid=8790137365270281041). The whole GST system eases the task of Magento
store owners by automating GST calculations in India.

Hope
this blog will help you easily understand the concept of Indian GST
calculations and its configuration in our Magento extension. If you want
 to automatically apply GST in your store, try our *Magento GST India Extension*

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
