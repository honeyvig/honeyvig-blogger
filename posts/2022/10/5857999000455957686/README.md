# How to create a CSV file using PHP easily

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-07T03:38:00.003-07:00
- **Last updated:** 2022-10-07T03:38:36.117-07:00
- **Labels:** PHP
- **Original article:** [https://honeyvig.blogspot.com/2022/10/how-to-create-csv-file-using-php-easily.html](https://honeyvig.blogspot.com/2022/10/how-to-create-csv-file-using-php-easily.html)
- **Blogger post ID:** `5857999000455957686`

---

The example is shown with the help of XAMPP server installed in windows 10 PC.

The below code can be used to create a CSV file.

```text
`
<?php
header("Content-type: text/plain");
header("Content-Disposition: attachment; filename=jinu.csv");
echo '"jinu","jawad","one","two"'."\n";
echo '"jinu","jawad","one","two"'."\n";;
echo '"jinu","jawad","one","two"'."\n";;
for ($x = 0; $x <= 100; $x++) {
echo '"'.$x.'","jinu","jawad"'."\n";
}
?>
`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
