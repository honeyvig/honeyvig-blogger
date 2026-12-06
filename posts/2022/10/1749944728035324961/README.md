# Create excel file in PHP without using any libraries

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-08T04:47:00.001-07:00
- **Last updated:** 2022-10-08T04:47:00.197-07:00
- **Labels:** PHP
- **Original article:** [https://honeyvig.blogspot.com/2022/10/create-excel-file-in-php-without-using.html](https://honeyvig.blogspot.com/2022/10/create-excel-file-in-php-without-using.html)
- **Blogger post ID:** `1749944728035324961`

---

I have shown you how you can create excel file in PHP without using any libraries.

Just add 2 lines of code mentioned below in your php page. The page will create an excel file and download it.

```text
header("Content-type: application/vnd.ms-excel");
header("Content-Disposition: attachment; filename=chillyfacts.com.xls");

```

The example page I shown in the video is,

index.php

```text
`<?php
header("Content-type: application/vnd.ms-excel");
header("Content-Disposition: attachment; filename=chillyfacts.com.xls");
echo 'jinu';
 ?>
 <br>
 <table style="width:100%" border='1'>
  <tr>
    <th>Firstname</th>
    <th>Lastname</th>
    <th>Age</th>
  </tr>
  <tr>
    <td>Jill</td>
    <td>Smith</td>
    <td>50</td>
  </tr>
  <tr>
    <td>Eve</td>
    <td>Jackson</td>
    <td>94</td>
  </tr>
</table>`

Copy

```

On running the above code on server. It will create the excel file

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
