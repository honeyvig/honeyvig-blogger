# Windows Azure: How-To Create Remote Desktop to Windows Azure

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-01-24T07:38:00.001-08:00
- **Last updated:** 2012-01-24T07:38:58.134-08:00
- **Labels:** azure, cloud, how-to, windows azure
- **Original article:** [https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-create-remote.html](https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-create-remote.html)
- **Blogger post ID:** `1099632028763634183`

---

In this article, I will show you how to create a remote desktop connection to your [Windows Azure](http://www.microsoft.com/windowsazure/)
 application web role. I will assume that you have already created a
Windows Azure project and a Web Application project in Visual Studio. If
 you have not do, please see my post here on How To Create Classic ASP
Solution.

- **Load** your **Windows Azure Project** in Visual Studio

- On the Windows Azure project, **Right-Click** and select **Publish

**[![azure_project_publish](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_thumb.png?w=339&h=304)](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish.png)

- On the pop-up wizard, click on **Configure Remote Desktop Connections**

[![azure_project_publish_configureRemoteDesktop](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_thumb.png?w=320&h=207)](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop.png)

- **Select a certificate**. Enter **username**, **password**, **confirm password**, and **expiration date** and click **OK**. Then click **OK** again on the **Deploy Windows Azure Project** wizard.

[![azure_project_publish_configureRemoteDesktop_selectCertificate](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_selectcertificate_thumb.png?w=319&h=315)](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_selectcertificate.png)

Note: You should be able to see some **changes **made to the **ServiceConfiguration.cscfg **and **ServiceDefinition.csdef **files.

**ServiceConfiguration.cscfg**

[![azure_project_publish_configureRemoteDesktop_cscfg](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_cscfg_thumb.png?w=449&h=238)](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_cscfg.png)

**ServiceDefinition.csdef**

[![azure_project_publish_configureRemoteDesktop_csdef](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_csdef_thumb.png?w=457&h=159)](http://khailiangtech.files.wordpress.com/2011/06/azure_project_publish_configureremotedesktop_csdef.png)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
