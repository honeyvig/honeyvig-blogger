# Writing 10 Million rows to a text file using PHP

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-07T03:51:00.003-07:00
- **Last updated:** 2022-10-07T03:51:52.180-07:00
- **Labels:** PHP
- **Original article:** [https://honeyvig.blogspot.com/2022/10/writing-10-million-rows-to-text-file.html](https://honeyvig.blogspot.com/2022/10/writing-10-million-rows-to-text-file.html)
- **Blogger post ID:** `7754129110680241242`

---

how you can create a text file with 10 million rows in that using PHP.

This example is shown in a XAMPP server.

Below given code will create the file.

```text
`
<?php
header("Content-Type: text/plain");
header('Content-Disposition: attachement; filename="jinujawad.txt"');

for ($x = 0; $x <= 1000000; $x++) {
echo "The number is: $x \n";
}
?>Hello honeyvig.com
this is text file
created from
browser`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
