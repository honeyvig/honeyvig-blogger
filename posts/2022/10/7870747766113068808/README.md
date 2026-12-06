# Create WhatsApp Share Button on WebSites

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-13T01:21:00.002-07:00
- **Last updated:** 2022-10-13T01:21:27.111-07:00
- **Labels:** whatsapp
- **Original article:** [https://honeyvig.blogspot.com/2022/10/create-whatsapp-share-button-on-websites.html](https://honeyvig.blogspot.com/2022/10/create-whatsapp-share-button-on-websites.html)
- **Blogger post ID:** `7870747766113068808`

---

This tutorial shows how to create WhatsApp share button on WebPages,
This example is with HTML and will work of JAVA, JSP, PHP and any HTML
Support Platforms.

Just add the below source code in your Webpage to create a share
link. You can put image also inside the href Link with a Whatsapp image.

```text
<a href="whatsapp://send?text=https://honeyvig.com/run-command-prompt-cmd-commands-from-java/" data-action="share/whatsapp/share">Share in Whatsapp</a>

```

This code will create a whatsapp sharer for the link
https://chillyfacts.com/run-command-prompt-cmd-commands-from-java/, you
can edit it to any link of your need.

Please note that this link will work only in Mobile Environment and wont work on your PC.

2.  Now if you want to hide the sharer link on PC and show in Mobile devices, You can add @media screen in css.

```text
<style type="text/css">
@media screen and (min-width: 600px) {
 #mobile-share {
 visibility: hidden;
 clear: both;
 float: left;
 margin: 10px auto 5px 20px;
 width: 28%;
 display: none;
 }
}
</style>
<div id="mobile-share">
<a href="whatsapp://send?text=https://honeyvig.com/create-whatsapp-share-button-on-websites" data-action="share/whatsapp/share">Share in Whatsapp</a>
</div>
```

This css will hide the sharer in bigger screens and only show with min width of 600px.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
