# Not enough storage is available to complete this operation Yahoo Messenger

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-28T07:41:00.001-08:00
- **Last updated:** 2011-11-28T07:41:46.028-08:00
- **Labels:** messenger, windows, yahoo
- **Original article:** [https://honeyvig.blogspot.com/2011/11/not-enough-storage-is-available-to.html](https://honeyvig.blogspot.com/2011/11/not-enough-storage-is-available-to.html)
- **Blogger post ID:** `884457973353513929`

---

Recently, I started to get this error message whenever I tried to use  IM in yahoo messenger. As soon as I click on the contact to open the  Instant Messenger, an error will popup with message that the “**Not enough storage is available to complete this operation**“. Here’s a screenshot of that error.

[![Yahoo Error Message](http://www.kpsolution.com/blog/wp-content/uploads/2009/01/yahoo_error-300x199.jpg)](http://www.kpsolution.com/blog/wp-content/uploads/2009/01/yahoo_error.jpg)

Yahoo Error Message

To fix this issue, you will need to reset your Internet Explorer  settings and register the libraries again. Following are the steps to do  so:

1. Exit Yahoo! Messenger. Right-click the tray icon and select “Exit.”

2. On your keyboard, press  +  to open the “Run” command.

3. Type in “inetcpl.cpl” and press Enter. This opens Internet Properties.

4. Select the “Advanced” tab, then click the “Reset…” button.

5. In the “Reset Internet Explorer Settings” dialog box, click the “Reset” button.

6. When the reset is complete, click “Close.”

7. Click the “Security” tab, then select “Trusted Sites.”

8. Click the “Sites” button.

9. Uncheck “Require server verification (https:) for all sites in this zone.”

10. In the “Add this website to the zone” field, copy and paste the following text:

*://*.[yahoo.com/*](http://yahoo.com/)

11. Click “Add,” then click “Close.”

12. Click “OK.”

Next, please download and install the latest version of Java Runtime Environment:

- [http://java.sun.com/getjava/](http://java.sun.com/getjava/)

Last, please register the Java and Windows Script installations:

1. On your keyboard, press  +  to open the “Run” command.

2. Type in “cmd” and click “OK.” This opens a Command Prompt.

3. Copy and paste each of the following commands into the Command  Prompt. Press  on your keyboard after pasting each command.

regsvr32 vbscript.dll /s

regsvr32 jscript.dll /s

regsvr32 nusrmgr.cpl /s

regsvr32 mshtml.dll /s

regsvr32 themeui.dll /s

Restart your computer and your problem will be resolved now!!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
