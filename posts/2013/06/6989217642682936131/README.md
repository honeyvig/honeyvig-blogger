# Magento: Remove unused product images in media/catalog/product by product ID

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-24T21:05:00.000-07:00
- **Last updated:** 2013-06-24T21:05:00.654-07:00
- **Labels:** Magento 1.7.0
- **Original article:** [https://honeyvig.blogspot.com/2013/06/magento-remove-unused-product-images-in.html](https://honeyvig.blogspot.com/2013/06/magento-remove-unused-product-images-in.html)
- **Blogger post ID:** `6989217642682936131`

---

When you delete the Magento products, the gallery images of product
are still in the folder /media/catalog/product/. It causes your server
getting more disk space because there will have many unused images. To
remove all gallery images of a product. Please follow the below code

01

02

03

04

05

06

07

08

09

10

11

12

13

`$product` `= Mage::getModel(``'catalog/product'``)->load(``$productId``);`

 

`$mediaGalleryAttribute` `= Mage::getModel(``'catalog/resource_eav_attribute'``)->loadByCode(``$product``->getEntityTypeId(), ``'media_gallery'``);`

 

`$gallery` `= ``$product``->getMediaGalleryImages();`

`echo` `count``(``$gallery``);`

`foreach` `(``$gallery` `as` `$image``) {`

`    ``$removeFile` `= Mage::getBaseDir(``'media'``).DS.``'catalog'``.DS.``'product'``.DS.``$image``->getFile();`

`    ``@unlink(``$removeFile``);`

`}`

 

`//$product->save();`

`$product``->``delete``();`

**Checked at**

- Magento 1.7.0

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
