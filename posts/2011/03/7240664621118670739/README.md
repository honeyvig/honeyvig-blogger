# Error: Only machine administrators are allowed to create administration service job definitions of type

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-03-01T20:26:00.000-08:00
- **Last updated:** 2011-03-01T20:26:18.155-08:00
- **Labels:** access denied, Only machine administrators are allowed, sharepoint 2010 error
- **Original article:** [https://honeyvig.blogspot.com/2011/03/error-only-machine-administrators-are.html](https://honeyvig.blogspot.com/2011/03/error-only-machine-administrators-are.html)
- **Blogger post ID:** `7240664621118670739`

---

Issue:

Tried to deploy a custom solution on a SharePoint 2010 farm from Central Administration > System Settings > Manage Farm solutions. I received the following error in the ULS logs.

Access denied.  Only machine administrators are allowed to create administration service job definitions of type: Microsoft.SharePoint.Administration.SPSolutionDeploymentJobDefinition, Microsoft.SharePoint, Version=14.0.0.0, Culture=neutral, PublicKeyToken=71e9bce111e9429c

Fix:

This fix only needs to be run on the machine that you are trying to deploy the solution on. However I would recommend disabling this “feature” on all SharePoint and SQL Servers in your farm.

Follow “to turn off UAC”  http://technet.microsoft.com/en-us/library/cc709691%28WS.10%29.aspx

1.      Click Start, and then click Control Panel.

2.      In Control Panel, click User Accounts.

3.      In the User Accounts window, click User Accounts.

4.      In the User Accounts tasks window, click Turn User Account Control on or off.

5.      If UAC is currently configured in Admin Approval Mode, the User Account Control message appears. Click Continue.

6.      Clear the Use User Account Control (UAC) to help protect your computer check box, and then click OK.

7.      Click Restart Now to apply the change right away, or click Restart Later and close the User Accounts tasks window.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
