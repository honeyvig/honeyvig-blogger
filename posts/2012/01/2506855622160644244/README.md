# Windows Azure: How to create a SQL Azure Server

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-01-24T08:01:00.000-08:00
- **Last updated:** 2012-01-24T08:01:12.837-08:00
- **Labels:** azure, cloud, database, how-to, windows azure
- **Original article:** [https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-create-sql-azure_24.html](https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-create-sql-azure_24.html)
- **Blogger post ID:** `2506855622160644244`

---

In this article, I will show you how to create a new SQL Azure Server in [Windows Azure](http://www.microsoft.com/windowsazure/) platform from the management portal.

- Login to the Windows Azure Management Portal using your Live ID at [http://windows.azure.com](http://windows.azure.com/)

- Once you’re logged in, click the Database button at the lower left of the page.

- If you have created a SQL Azure server, you can skip this step. Otherwise, click on **Create a New SQL Server** which is located at the center of the page.
[![azure_mgmtPortal_content_database_getStarted](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_getstarted_thumb.png?w=418&h=178)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_getstarted.png)

- A wizard will pop up. **Select your subscription**.
[![azure_mgmtPortal_content_database_createServer](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_thumb.png?w=304&h=239)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver.png)

- **Select the region** where your SQL Azure Server will be created.
[![azure_mgmtPortal_content_database_createServer_selectLocation](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_selectlocation_thumb.png?w=304&h=240)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_selectlocation.png)

- Enter the **Administrator username & password**.
[![azure_mgmtPortal_content_database_createServer_setAdminAccess](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_setadminaccess_thumb.png?w=304&h=241)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_setadminaccess.png)

- Add any **Firewall rules**. Check “Allow other Windows
Azure services to access this server” to allow your Windows Azure app to
 access this database. Then click **Finish**.
[![azure_mgmtPortal_content_database_createServer_setFirewall](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_setfirewall_thumb.png?w=304&h=240)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_createserver_setfirewall.png)

Once you’re done, you can now see your SQL Azure Server at the panel
at the left of your page. A default master database will also be created
 like any other Microsoft SQL Server.

[![azure_mgmtPortal_nav_database_serverList](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_nav_database_serverlist_thumb.png?w=231&h=172)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_nav_database_serverlist.png)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
