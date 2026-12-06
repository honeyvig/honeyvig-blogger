# Login failed for user 'IIS APPPOOL\Classic .NET AppPool'

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-03-01T05:50:00.000-08:00
- **Last updated:** 2011-03-01T05:50:04.705-08:00
- **Labels:** asp.net, development, website, windows, windows 7, Windows server 2008
- **Original article:** [https://honeyvig.blogspot.com/2011/03/login-failed-for-user-iis.html](https://honeyvig.blogspot.com/2011/03/login-failed-for-user-iis.html)
- **Blogger post ID:** `2478378890676536601`

---

Have you just installed Windows 7 or Windows Server 2008 R2 and when you tried to setup your asp.net/mssql website you got following error: "Login failed for user 'IIS APPPOOL\Classic .NET AppPool'"?

It seems that new IIS version 7.5 runs its Classic .NET AppPool process with a different identity, and from there we get error "Login failed for user 'IIS APPPOOL\Classic .NET AppPool'".

**

Solution**

    * go into Internet Information Services (IIS) Manager

    * expand node with your computer name on left side and select "Application Pools"

    * now in the window on the right side, right click "Classic .NET AppPool" and select "Advanced Settings..."

    * find "Identity" property and change its value to "LocalSystem"

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
