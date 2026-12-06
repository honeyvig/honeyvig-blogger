# Windows Azure: How to create Hosted Service

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-01-24T07:55:00.001-08:00
- **Last updated:** 2012-01-24T07:55:44.729-08:00
- **Labels:** azure, cloud, how-to, windows azure
- **Original article:** [https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-create-hosted.html](https://honeyvig.blogspot.com/2012/01/windows-azure-how-to-create-hosted.html)
- **Blogger post ID:** `6968063519684322123`

---

In this article, I will show you how to create a Hosted Service in [Windows Azure](http://www.microsoft.com/windowsazure/).
 A hosted service is used to host your Windows Azure application. It’s
like setting up your hosting server, web server, networking, and domain
name all in one place here.

- **Login** to the Windows Azure **Management Portal** using your Live ID at [http://windows.azure.com/](http://windows.azure.com/)

- Once you’re logged in, click on the **New Hosted Service** at the top left of the page.

- From the pop-up wizard, **choose** your **subscription account** from the dropdown.

- In the **Service Name**, type a name for this service. It will help you identify the service when you have deployed multiple services.

- In  **Choose a URL for your service**, type a subdomain name to create the URL at which your service will be available.

- If you have created Affinity groups and you want to assign this
service to a particular group, click the radio button next to the
Affinity Group dropdown. Otherwise leave the default setting of **No Affinity**.

- Choose a region for your service to be hosted at.

- If you’re not deploying a package to the service at this time, choose **Do not deploy**. Then click **OK**.
[![azure_mgmtPortal_content_services_createHostedService](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_services_createhostedservice_thumb.png?w=334&h=390)](http://khailiangtech.files.wordpress.com/2011/06/azure_mgmtportal_content_services_createhostedservice.png)

###
Deploying a service

- From Step 8 above, choose either **Deploy to stage environment** or **Deploy to production environment** instead of choosing Do no deploy

- Clear the **Start after successful deployment** if you doesn’t want to run it after a successful deployment.

- Give a name for this deployment.

- For **package location**, **Browse** locally or Browse storage for the **service package** (cspkg) file.

- For **configuration file**, **Browse** locally or Browse storage for the **Service configuration** (cscfg) file.

- Optionally, **add a certificate** if you already have one. Then click **OK**.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
