# Dynamic Facebook Share button for Website Webpages

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-14T02:40:00.003-07:00
- **Last updated:** 2022-10-14T02:40:19.982-07:00
- **Labels:** dynamic dacebook
- **Original article:** [https://honeyvig.blogspot.com/2022/10/dynamic-facebook-share-button-for.html](https://honeyvig.blogspot.com/2022/10/dynamic-facebook-share-button-for.html)
- **Blogger post ID:** `739381364609899737`

---

This is basic HTML version. You can use the same method in all type of programming languages.

Share.html

```text
<html>
 <head>
  <script>
   function myFunction() {
   var x = document.URL;
   document.getElementById("honey").src = 'https://www.facebook.com/plugins/share_button.php?href='+x+'&layout=button_count&size=large&mobile_iframe=true&width=83&height=28&appId';
  }
  </script>
</head>
 <body onload="myFunction()">
 <iframe id="honey" src="" width="83" height="28" style="border:none;overflow:hidden" scrolling="no"  frameborder="0" allowTransparency="true"></iframe>
 </body>
</html>

```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
