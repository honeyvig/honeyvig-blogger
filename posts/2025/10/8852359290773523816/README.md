# How to Call CMS Static Block in Phtml File in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T00:22:00.000-07:00
- **Last updated:** 2025-10-27T00:22:37.971-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-call-cms-static-block-in-phtml.html](https://honeyvig.blogspot.com/2025/10/how-to-call-cms-static-block-in-phtml.html)
- **Blogger post ID:** `8852359290773523816`

---

[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=8852359290773523816) [static blocks](https://www.google.com/search?ved=1t:260882&q=define+static+blocks&bbid=9165069509664255576&bpid=8852359290773523816) are helpful to admin to add and control HTML code to be displayed in the [frontend](https://www.google.com/search?ved=1t:260882&q=define+frontend+web+development&bbid=9165069509664255576&bpid=8852359290773523816). Generally, admin uses the static block for [size charts](https://www.google.com/search?ved=1t:260882&q=size+charts+examples&bbid=9165069509664255576&bpid=8852359290773523816), [offer banners](https://www.google.com/search?ved=1t:260882&q=offer+banners+examples&bbid=9165069509664255576&bpid=8852359290773523816), [sale promotions](https://www.google.com/search?ved=1t:260882&q=sale+promotions+examples&bbid=9165069509664255576&bpid=8852359290773523816), [return policies](https://www.google.com/search?ved=1t:260882&q=return+policies+examples&bbid=9165069509664255576&bpid=8852359290773523816), etc. The entire objective of creating these static blocks is to streamline the amount of time it takes to update your site. You don’t need to dive into the hundreds of lines of code to update the changes every time!

Using [Phtml file](https://www.google.com/search?ved=1t:260882&q=define+Phtml+file&bbid=9165069509664255576&bpid=8852359290773523816) is one of the ways to call [CMS static block](https://www.google.com/search?ved=1t:260882&q=define+CMS+static+block&bbid=9165069509664255576&bpid=8852359290773523816) in Magento 2. I’ll show here how to call CMS block in phtml file in Magento 2. Using the below method, you can simplify your tasks such as managing that offer bar in the store or the sale banner that you’ve put up for the festive season!

Before calling CMS block in phtml file in Magento 2, first of all, you need to create a static block:

1.Login to Magento 2, move to Content –> Blocks. Click “Add New Block“, add below information and save configuration.

    Enable Block: Enable the block.
    Block Title: Name of the block to easily identify the purpose of creating the block.
    Identifier: Enter a unique block identifier.
    Store View: Select the store views to show the static block in.
    Block Content: Add content of the block.

2.Once the static block is saved, it can be seen enlisted in the grid.
static-block

Now we can call the created static block in phtml file as below.
Method to call CMS static block in phtml file in Magento 2

Call your static block in phtml file:

<?php echo $this->getLayout() ->createBlock('Magento\Cms\Block\Block') ->setBlockId('your_block_identifier') ->toHtml(); ?>

Display CMS Static Block In CMS Content:

{{block class="Magento\\Cms\\Block\\Block" block_id="block_identifier"}}

Code to show the CMS Static Block in the “Content”

<referenceContainer name="content">      <block class="Magento\Cms\Block\Block" name="block_identifier">          <arguments>              <argument name="block_id" xsi:type="string">block_identifier</argument>          </arguments>      </block>  </referenceContainer>

Implement the above code which will save a lot of your time that can be focussed for the betterment of the business! You can also simply use the [Page Builder](https://www.google.com/search?ved=1t:260882&q=define+Page+Builder+software&bbid=9165069509664255576&bpid=8852359290773523816) to call block in Magento 2.

You may have a look at the programmatic method to call helper function in pHTML in Magento 2.

Happy Coding ?

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
