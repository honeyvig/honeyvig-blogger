# Install ConfigServer Apps On A cPanel/WHM Server

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-02-15T04:43:00.000-08:00
- **Last updated:** 2013-11-27T04:47:38.933-08:00
- **Labels:** Centos, ConfigServer, cPanel, CSF, Firewalls, Mail Manage, Mail Queues, ModSecurity, WHM
- **Original article:** [https://honeyvig.blogspot.com/2013/02/how-to-block-emails-from-specific.html](https://honeyvig.blogspot.com/2013/02/how-to-block-emails-from-specific.html)
- **Blogger post ID:** `2245618976877577138`

---

[ConfigServer](http://www.configserver.com/)
provide a range of paid and free applications, including a significantly more
advanced firewall, that plug directly into WHM on your cPanel server. These
applications are highly recommended for anyone who is serious about the
security of their cPanel Server, as they not only provide enhanced
security functionality, but also allow you to easily manage a number of
other basic cPanel functions, such as mail settings, mail queues, and a more
advanced ModSecurity tool.

Below is a list of the free
applications that we will be providing the simple installation instructions
for:

- **CSF **-
     this is an advanced firewall system utilising Linux ip tables

- **Mail Manage**
     – allows you to adjust mail settings, such as hourly limits and email
     forwarders, on a per account basis

- **Mail Queues**
     – easily manage your email queues with the ability to force run the queue
     and delete stuck messages

- **ModSecurity Control**
     – if you have installed ModSecurity on your cPanel Server, this provide an
     advanced management interface

- **Explorer**
     – This is a file system explorer web interface which allows you to also
     run basic shell commands within folders – *WARNING: While
     this utility can be very useful it is also very dangerous indeed. You can
     easily render your server inoperable and unrecoverable by performing ill
     advised actions. No warranty or guarantee is provided with the product
     that protects against system damage.*

NOTE: All of the installations below
require you to be logged into SSH as root.

**Install
ConfigServer Security & Firewall**

*rm -fv csf.tgz*

*wget http://www.configserver.com/free/csf.tgz*

*tar -xzf csf.tgz*

*cd csf*

*sh install.sh*

Remove installation files:

*cd ..*

*rm -Rfv csf/ csf.tgz*

**Install
ConfigServer Mail Manage**

*rm -fv cmm.tgz*

*wget http://www.configserver.com/free/cmm.tgz*

*tar -xzf cmm.tgz*

*cd cmm*

*sh install.sh*

Remove installation files:

*cd ..*

*rm -Rfv cmm/ cmm.tgz*

To uninstall:

*rm -fv
/usr/local/cpanel/whostmgr/docroot/cgi/addon_cmm.cgi*

*rm -fv
/usr/local/cpanel/whostmgr/docroot/cgi/cmmversion.txt*

*rm -Rfv
/usr/local/cpanel/whostmgr/docroot/cgi/cmm/*

**Install
ConfigServer Mail Queues**

*rm -fv cmq.tgz*

*wget http://www.configserver.com/free/cmq.tgz*

*tar -xzf cmq.tgz*

*cd cmq*

*sh install.sh*

Remove installation files:

*cd ..*

*rm -Rfv cmq/ cmq.tgz*

To uninstall:

*rm -fv
/usr/local/cpanel/whostmgr/docroot/cgi/addon_cmq.cgi*

*rm -fv /usr/local/cpanel/whostmgr/docroot/cgi/cmqversion.txt*

*rm -Rfv
/usr/local/cpanel/whostmgr/docroot/cgi/cmq/*

**Install
ConfigServer ModSecurity Control**

*rm -fv cmc.tgz*

*wget http://www.configserver.com/free/cmc.tgz*

*tar -xzf cmc.tgz*

*cd cmc*

*sh install.sh*

Remove installation files:

*cd ..*

*rm -Rfv cmc/ cmc.tgz*

To uninstall:

*rm -fv
/usr/local/cpanel/whostmgr/docroot/cgi/addon_cmc.cgi*

*rm -fv
/usr/local/cpanel/whostmgr/docroot/cgi/cmcversion.txt*

*rm -Rfv
/usr/local/cpanel/whostmgr/docroot/cgi/cmc/*

**Install
ConfigServer Explorer**

*rm -fv cse.tgz*

*wget http://www.configserver.com/free/cse.tgz*

*tar -xzf cse.tgz*

*cd cse*

*sh install.sh*

Remove installation files:

*cd ..*

*rm -Rfv cse/ cse.tgz*

To uninstall:

*rm -fv
/usr/local/cpanel/whostmgr/docroot/cgi/addon_cse.cgi*

*rm -fv /usr/local/cpanel/whostmgr/docroot/cgi/cseversion.txt*

If you run into any issue with the
install, just head over to the [ConfigServer forums](http://forum.configserver.com/) and
you’ll find plenty of people who can assist you.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
