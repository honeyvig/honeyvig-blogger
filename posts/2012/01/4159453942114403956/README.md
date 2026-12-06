# Windows Azure: SQL Azure Database connection string

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-01-24T07:57:00.000-08:00
- **Last updated:** 2012-01-24T07:57:04.846-08:00
- **Labels:** azure, cloud, connection strings, windows azure
- **Original article:** [https://honeyvig.blogspot.com/2012/01/windows-azure-sql-azure-database.html](https://honeyvig.blogspot.com/2012/01/windows-azure-sql-azure-database.html)
- **Blogger post ID:** `4159453942114403956`

---

In this article I will show you how to get connection string for your application to connect to your SQL Azure database.

If you have had experience developing ASP.NET application, the connection string below might be familiar to you.

Data Source=<DATABASE SERVER>;Initial Catalog=<DATABASE>;User ID=<USERNAME>;Password=<PASSWORD>

However in [Windows Azure](http://www.microsoft.com/windowsazure/)
 Platform, the connection string is a little bit different from the
above. Rather of wasting time figuring out what the connection string to
 your database is, you can actually get the connection string to your
specific Windows Azure SQL Database right from the Windows Azure
Platform Management Portal.

Assuming that you have already create your SQL Azure Database, follow
 the steps below to get your connection string from the Windows Azure
Management Portal.

- Login to Windows Azure Management Portal using your Live ID at [http://windows.azure.com/](http://windows.azure.com/)

- Once you’re logged in, click on the **Database** button at the lower left of the page.

- Click on the **database** you wish to view it’s connection string. Then on the **Properties** panel at the right side of the page, click on the button next to **View**.
[![azure_mgmtPortal_content_database_connectionString](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_connectionstring_thumb.png?w=407&h=276)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_database_connectionstring.png)

Now, you will be able to see 3 different connection string for your
database. Copy & Paste the relevant connection string.

**IMPORTANT**: Review that you want to use the UserName to connect to the database. Also, you will need to **change the Password** for the selected user.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
