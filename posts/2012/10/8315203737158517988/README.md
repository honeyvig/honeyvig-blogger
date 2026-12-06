# Convert Image to Text Optical Character Recognition OCR Using PHP

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-10-07T21:10:00.001-07:00
- **Last updated:** 2022-10-07T21:46:58.869-07:00
- **Labels:** PHP
- **Original article:** [https://honeyvig.blogspot.com/2012/10/convert-image-to-text-optical-character.html](https://honeyvig.blogspot.com/2012/10/convert-image-to-text-optical-character.html)
- **Blogger post ID:** `8315203737158517988`

---

I have shown how you can convert image to text or do Optical
Character Recognition OCR using PHP as front end. You can upload the
file you want to do the OCR and the result will show on the page itself.

First you have to download the tesseract application and install. You can download it from below link.

```text
You can download that in the below link.
Download tesseract-ocr-setup files here

```

After installing the OCR Application in any location, In my PC its installed in “C:\Program Files (x86)\Tesseract-OCR”.

index.php

```text
`<html>
<body>

<center>
<h3>PHP OCR Test</h3>
<form action="upload.php" method="POST" enctype="multipart/form-data">
<input type="file" name="image" />
<input type="submit"/>
</form>
</center>

</body>`

Copy

```

the form in index.php will submit the image to upload.php and will upload the file into the images folder in root directory.

```text
`<?php
if(isset($_FILES['image'])){
$file_name = $_FILES['image']['name'];
$file_tmp =$_FILES['image']['tmp_name'];
move_uploaded_file($file_tmp,"images/".$file_name);
echo "<h3>Image Upload Success</h3>";
echo '<img src="images/'.$file_name.'" style="width:100%">';

shell_exec('"C:\\Program Files (x86)\\Tesseract-OCR\\tesseract" "C:\\xampp\\htdocs\\images\\'.$file_name.'" out');

echo "<br><h3>OCR after reading</h3><br><pre>";

$myfile = fopen("out.txt", "r") or die("Unable to open file!");
echo fread($myfile,filesize("out.txt"));
fclose($myfile);
echo "</pre>";
}
?>`

Copy

```

After the image is saved in images folder, The command prompt code in
 upload.php will process the CMD commands to do OCR on the page and
create the output txt file in the root folder.

Later the out.txt is read and displayed in the page itself.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
