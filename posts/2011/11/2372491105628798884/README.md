# PHP Startup: Unable to load dynamic library php_openssl.dll

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-28T07:40:00.001-08:00
- **Last updated:** 2011-11-28T07:40:21.996-08:00
- **Labels:** PHP, ssl, windows
- **Original article:** [https://honeyvig.blogspot.com/2011/11/php-startup-unable-to-load-dynamic.html](https://honeyvig.blogspot.com/2011/11/php-startup-unable-to-load-dynamic.html)
- **Blogger post ID:** `2372491105628798884`

---

You might get the error: “**PHP Startup: Unable to load dynamic library php_openssl.dll**. **The operating system cannot run %1**“, when you are trying to start the apache server in the error.log file.

Basically what this error is trying to mention that there is an issue  with your php_openssl.dll and a possible mismatch with other depending  libraries. To resolve this, follow the below steps:

1. Rename ‘ssleay32.dll’ and ‘libeay32.dll’ in c:\windows\system32 to ‘ssleay32.dll.old’ and ‘libeay32.dll.old’ respectively.

2. Copy ‘ssleay32.dll’ and ‘libeay32.dll’ from your PHP folder to the system32.

3. Restart the apache webserver.

This should get your problem sorted!!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
