# ERROR: SWKeyExFatalError

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-02-05T04:33:00.000-08:00
- **Last updated:** 2013-11-27T04:33:57.036-08:00
- **Labels:** Plesk
- **Original article:** [https://honeyvig.blogspot.com/2013/02/error-swkeyexfatalerror.html](https://honeyvig.blogspot.com/2013/02/error-swkeyexfatalerror.html)
- **Blogger post ID:** `8438604968461881338`

---

##
Errors when trying to open Parallels Plesk Panel

**APPLIES TO:**

- Parallels Plesk Panel 9.x for Windows

##
 Symptoms

It is not possible to access Parallels Plesk Panel. Browser displays one of the following errors:

ERROR: SWKeyExFatalError

xmlrpc error: XML parsing failed

0: common_func.php3:4523

 of_get_key_by_product(string 'plesk-win')

 1: common_func.php3:4523

 getPleskKey()

 2: common_func.php3:4602

 getKeyProp(string 'demo')

 3: auth.php3:54

Fatal error: Call to undefined function of_get_key_by_product() in C:\plesk\admin\plib\common_func.php3 on line 4501

It is also not possible to retrieve the key number with the utility *keymng.exe*, due to an unexpected error:

>"%plesk_bin%\keymng.exe" --get-key-number

 Unexpected error

##
 Cause

The above error indicates that *registry.xm**l* file may have gone corrupted.

##
 Resolution

Check the size of the file *%plesk_dir%\admin\repository\registry.xm**l*. If the file is empty and equals 0KB, delete this file.

Once it is deleted, try to access Parallels Plesk Panel again. A new file should have been generated automatically.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
