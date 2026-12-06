# How to block emails from a specific address using Exim

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-09-09T04:48:00.000-07:00
- **Last updated:** 2013-11-27T04:49:25.233-08:00
- **Labels:** Centos, cPanel, Exim, WHM
- **Original article:** [https://honeyvig.blogspot.com/2013/09/how-to-block-emails-from-specific.html](https://honeyvig.blogspot.com/2013/09/how-to-block-emails-from-specific.html)
- **Blogger post ID:** `1323367825146774977`

---

**Issue : **

How to block emails from a specific address on a cPanel/WHM server using Exim ?

**Solution : **

This is fairly easy to achieve with Exim.

First you’ll need to find the system filter file for Exim. This can be
found out through WHM >> Main >> Service Configuration
>> Exim Configuration Editor.

Towards the middle of the page, under the section ‘Filters’ , you ‘ll find the path to the file.

Open that file via SSH using your favorite editor and add the following to it :

if first_delivery

and ( (“$h_from:” contains “emailtoblock@domainname.com”)

)

then fail

endif

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
