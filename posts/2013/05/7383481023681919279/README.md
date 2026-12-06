# Importing Images From External URL into Magento 1.7.02

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-05-29T22:59:00.001-07:00
- **Last updated:** 2013-05-29T22:59:49.282-07:00
- **Labels:** Magento Products, Magento Tutorials, Website Design
- **Original article:** [https://honeyvig.blogspot.com/2013/05/importing-images-from-external-url-into.html](https://honeyvig.blogspot.com/2013/05/importing-images-from-external-url-into.html)
- **Blogger post ID:** `7383481023681919279`

---

There are occasions where you might not have access to downloading
the images from your current setup into the Magento or it is simply
easier to reference the current file path on an external URL. The
following snipet will add the ability for you to grab images from an
external URL when importing products through a data feed. Rather then
setting up the image column within the data feed with /image-name.jpg
you can now use the full URL path http://www.domain.com/image-name.jpg
as an example.

Download the following file – /app/code/core/Mage/Catalog/Model/Convert/Adapter/Product.php and and code for it is instead of this one:

foreach ($product->getMediaAttributes() as $mediaAttributeCode => $mediaAttribute) {

if (isset($importData[$mediaAttributeCode])) {

$file = trim($importData[$mediaAttributeCode]);

if (!empty($file) && !$mediaGalleryBackendModel->getImage($product, $file)) {

$arrayToMassAdd[] = array(‘file’ => trim($file), ‘mediaAttribute’ => $mediaAttributeCode);

}

}

}

put this one:

foreach ($product->getMediaAttributes() as $mediaAttributeCode => $mediaAttribute) {

if (isset($importData[$mediaAttributeCode])) {

$file = trim($importData[$mediaAttributeCode]);

if (!empty($file) && !$mediaGalleryBackendModel->getImage($product, $file)) {

// Start Of Code To Import Images From Urls

if (preg_match(‘%https?://[a-z0-9\-./]+\.(?:jpe?g|png|gif)%i’, $file)) {

$path_parts = pathinfo($file);

$html_filename = DS . $path_parts['basename'];

$fullpath = Mage::getBaseDir(‘media’) . DS . ‘import’ . $html_filename;

if(!file_exists($fullpath)) {

$ch = curl_init ($file);

curl_setopt($ch, CURLOPT_HEADER, 0);

curl_setopt($ch, CURLOPT_RETURNTRANSFER, 1);

curl_setopt($ch, CURLOPT_BINARYTRANSFER,1);

$rawdata=curl_exec($ch);

curl_close ($ch);

if(file_exists($fullpath)) {

unlink($fullpath);

}

$fp = fopen($fullpath,’x’);

fwrite($fp, $rawdata);

fclose($fp);

}

$arrayToMassAdd[] = array(‘file’ => trim($html_filename), ‘mediaAttribute’ => $mediaAttributeCode);

}

else

{

$arrayToMassAdd[] = array(‘file’ => trim($file), ‘mediaAttribute’ => $mediaAttributeCode);

}

}

}

}

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
