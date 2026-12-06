# Windows Azure: How-To Add Instance in Management Portal

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-01-24T07:51:00.001-08:00
- **Last updated:** 2012-01-24T07:51:13.909-08:00
- **Labels:** azure, cloud, how-to, windows azure
- **Original article:** [https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-add-instance-in.html](https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-add-instance-in.html)
- **Blogger post ID:** `5008515916095967228`

---

In this article, I will show you how you can add/reduce instances for your [Windows Azure](http://www.microsoft.com/windowsazure/)
 application. You can also use the steps below to edit other
configurations in your application. This is equivalent to editing the
.csdef file in your source code solution from Visual Studio.

- **Login** to the Windows Azure **Management Portal** using your Live ID at [http://windows.azure.com/](http://windows.azure.com/)

- Once you’re logged in, click on **Hosted Services, Storage Accounts & CDN** at the lower left of the page.
[![azure_mgmtPortal_nav_hostedService](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_nav_hostedservice_thumb.png?w=207&h=244)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_nav_hostedservice.png)

- Next, click on your application where its **type** is **Deployment**.

- At the ribbon on the centre top of your page, click on **Configure**.
[![azure_mgmtPortal_ribbon_hostedService_Deployment](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_ribbon_hostedservice_deployment_thumb.png?w=487&h=109)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_ribbon_hostedservice_deployment.png)

- Click on **Edit Current Configuration** in the pop-up window.
[![azure_mgmtPortal_content_services_editConfigDeployment](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_services_editconfigdeployment_thumb.png?w=397&h=305)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_services_editconfigdeployment.png)

- Now, look for the** instance count tag** that shows how many instance your application has and **edit the number** of instance count.

- Finally, click OK and wait for the application to be updated.

Note: If you have at least one instance running, there will be no
downtime to your application. So  you don’t have to worry that there is
downtime while the updating be being executed.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
