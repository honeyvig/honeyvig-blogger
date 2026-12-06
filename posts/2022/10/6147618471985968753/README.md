# recaptcha to download a file HTML

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-16T23:43:00.001-07:00
- **Last updated:** 2022-10-16T23:43:06.528-07:00
- **Labels:** recaptcha
- **Original article:** [https://honeyvig.blogspot.com/2022/10/recaptcha-to-download-file-html.html](https://honeyvig.blogspot.com/2022/10/recaptcha-to-download-file-html.html)
- **Blogger post ID:** `6147618471985968753`

---

test.html

```text
<!DOCTYPE html>
<html>
<head>
<script src="https://ajax.googleapis.com/ajax/libs/jquery/3.1.1/jquery.min.js"></script>
<script>
$(document).ready(function(){
 $("form").submit(function(){
   var response = grecaptcha.getResponse();
      if(response.length == 0){
          alert('Please check the Captcha');
    return false;
 }
 });
});
</script>
 <script type="text/javascript">
 var onloadCallback = function() {
 grecaptcha.render('html_element', {
 'sitekey' : '**UPDATE YOUR SITE KEY HERE**'
 });
 };
 </script>
</head>
<body>
<h3>Click to download the file</h3>
   <form action="Nepredskazuuye%20Maa.mp3" method="post">
   <div id="html_element"></div>
       <br>
       <input type="submit" value="Download">
   </form>
 <script src="https://www.google.com/recaptcha/api.js?onload=onloadCallback&render=explicit"
 async defer>
 </script>
</body>
</html>
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
