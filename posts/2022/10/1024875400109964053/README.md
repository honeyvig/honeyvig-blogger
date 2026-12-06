# Dynamic Facebook share button in PHP

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-14T02:42:00.001-07:00
- **Last updated:** 2022-10-14T02:42:22.874-07:00
- **Labels:** Facebook, PHP
- **Original article:** [https://honeyvig.blogspot.com/2022/10/dynamic-facebook-share-button-in-php.html](https://honeyvig.blogspot.com/2022/10/dynamic-facebook-share-button-in-php.html)
- **Blogger post ID:** `1024875400109964053`

---

Now just copy the below code to all your webpages. It will create share button automatically for all your webpages.

No need to create it manually for all pages.

```text
<?php
$actual_link = (isset($_SERVER['HTTPS']) ? "https" : "http") . "://$_SERVER[HTTP_HOST]$_SERVER[REQUEST_URI]";
echo $actual_link;
?>

<br>

<?php
echo '<iframe src="https://www.facebook.com/plugins/share_button.php?href='.$actual_link.'&layout=button_count&size=large&mobile_iframe=true&width=83&height=28&appId" width="83" height="28" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowTransparency="true"></iframe>';
?>

```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
