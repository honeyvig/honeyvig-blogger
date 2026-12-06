# How To Host A WordPress Site On Amazon Lightsail

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-02-19T03:55:00.001-08:00
- **Last updated:** 2023-06-19T11:23:26.168-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/02/how-to-host-wordpress-site-on-amazon.html](https://honeyvig.blogspot.com/2023/02/how-to-host-wordpress-site-on-amazon.html)
- **Blogger post ID:** `1939986341798068808`

---

Lightsail
 provides all the power we need to host our websites, as we are used to
from AWS, but making it way easier than ever before. In this article,
Leonardo Losoviz explores how to launch a WordPress site in Lightsail in
 a quick and easy way.

This article has been kindly supported by our dear friends at [AWS](https://aws.amazon.com/) who offer reliable, scalable, and inexpensive cloud computing services. *Thank you!*

[![AWS Amazon](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/aws-logo.svg)](https://aws.amazon.com/)

A good chunk of all websites out there runs on Amazon Web Services (AWS). At the most basic, a website will usually use [Amazon EC2](https://aws.amazon.com/ec2/) and [Amazon S3](https://aws.amazon.com/s3/) solutions (for computing power and data storage, respectively), and most likely also [Amazon CloudFront](https://aws.amazon.com/cloudfront/) (as the content delivery network [CDN] to distribute the assets).

This
 stack works very well and is super powerful, but it is not dead easy to
 set up, as each of these services needs to be configured to interact
with one another. And once that’s done, we need to configure the
operating system and install the CMS, and anything else needed to run
our software.

If all we need is to launch a website quickly and
easily (for instance, to show the website under development to our
client or to test a WordPress plugin), spending time to set up all these
 separate AWS services could be a bit too much.

This is why AWS created [Amazon Lightsail](https://aws.amazon.com/lightsail/?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el),
 a service that aggregates the other services (EC2, S3, CloudFront, and a
 few others) via a simplified user interface to launch webservers with
everything installed and configured (for both hardware and core
software) and ready to be used.

With Lightsail, we can have our website up and running in a matter of minutes.

Unlike
 most AWS services, Lightsail has a flat pricing structure, with a fixed
 price per month. (In contrast, EC2 is charged per number of seconds of
use; EBS — which provides the volumes to store data in EC2 — by the size
 and type of disk along with any additional provisioned IOPS; S3, by the
 size of the stored objects and duration of storage; and CloudFront, by
the amount of data transferred.) This makes it way easier to estimate
our AWS bill at the end of the month.

**Note**: *You can [try out Lightsail for free](https://aws.amazon.com/lightsail/pricing/?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el) for the first three months.*

In this article, let’s explore how to launch a **WordPress site** in Lightsail in a quick and easy way.

## Creating A Lightsail Instance With WordPress Pre-Installed [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#creating-a-lightsail-instance-with-wordpress-pre-installed)

To access Lightsail, we head over to [lightsail.aws.amazon.com](https://lightsail.aws.amazon.com/?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el) (we need to be logged in to AWS).

Initially, our dashboard will be empty:

[![Lightsail dashboard](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/1-lightsail-dashboard.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/1-lightsail-dashboard.png)Lightsail dashboard. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/1-lightsail-dashboard.png))

Let’s click on “Create instance” to host a WordPress site.

We
 must select the location of the server, the platform to use (Linux/Unit
 or Windows), and what software to install (OS + Apps) via the provided
blueprints. Please notice that the WordPress blueprint installs the
latest version and that there are separate blueprints for WordPress as a
 single site and as a multisite.

[![Creating an instance](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/2-lightsail-dashboard-creating-instance.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/2-lightsail-dashboard-creating-instance.png)Creating an instance. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/2-lightsail-dashboard-creating-instance.png))

Choose a location that is as close as possible to your users to reduce the latency when accessing the site.

[![Choosing the instance location](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/3-lightsail-dashboard-choosing-instance-location.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/3-lightsail-dashboard-choosing-instance-location.png)Choosing the instance location. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/3-lightsail-dashboard-choosing-instance-location.png))

Lightsail has different prices based on how powerful the server is: **The more traffic the website has, the more resources the server must have**.

We
 can get a basic server that is good for testing for $3.50/month USD;
for production, we’d rather start with a server at $5 or 10/month,
monitor its traffic, and analyze (over time) if to upgrade it.

[![Instance price](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/4-lightsail-dashboard-Instance-price.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/4-lightsail-dashboard-Instance-price.png)Instance price. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/4-lightsail-dashboard-Instance-price.png))

We finally assign a name to the instance and click on “Create instance.”

[![Assigning a name to the instance](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/5-lightsail-dashboard-assigning-name-instance.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/5-lightsail-dashboard-assigning-name-instance.png)Assigning a name to the instance. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/5-lightsail-dashboard-assigning-name-instance.png))

The
 instance will be created in the background. After less than 1 minute,
it will be ready, and its status on the dashboard will change from
“Pending” to “Running.”

[![Instance created](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/6-lightsail-dashboard-instance-created.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/6-lightsail-dashboard-instance-created.png)Instance created. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/6-lightsail-dashboard-instance-created.png))

Please
 notice the “Terminal” icon right next to the instance’s name. In the
sections below, we will be using it to connect to the instance via SSH
and execute commands on the server.

## Attaching A Static IP [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#attaching-a-static-ip)

When
 the instance is created, the IP assigned to it is “elastic,” which can
change (for instance, when rebooting the server). So we must create a
static IP and attach it to the instance so that it never changes.

For that, head over to the Networking tab and, under “Public IP,” click on “Attach static IP.”

[![Elastic IP](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/7-wordpress-demo-elastic-IP.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/7-wordpress-demo-elastic-IP.png)Elastic IP. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/7-wordpress-demo-elastic-IP.png))

We must provide a name to identify the static IP.

[![Creating a static IP](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/8-creating-static-IP.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/8-creating-static-IP.png)Creating a static IP. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/8-creating-static-IP.png))

Click on “Create and attach,” upon which the server will now have a static IP associated with it.

[![Static IP attached to the instance](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/9-static-IP-attached-instance.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/9-static-IP-attached-instance.png)Static IP attached to the instance. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/9-static-IP-attached-instance.png))

We can now access our WordPress site in the browser under `http://{PUBLIC_IP}`.

[![Accessing the WordPress site](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/10-accessing-wordpress-site.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/10-accessing-wordpress-site.png)Accessing the WordPress site. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/10-accessing-wordpress-site.png))

Hello, WordPress site! 👋

## Accessing The WP Admin [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#accessing-the-wp-admin)

The WordPress admin’s username is `user`, and we need to retrieve the password from the server by connecting to it via SSH.

For
 that, we click on the “Terminal” icon next to the instance name (as
seen earlier), upon which a new window opens up in the browser, with a
CLI running on the instance.

[![Connecting to the instance via SSH](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/11-connecting-instance-via-SSH.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/11-connecting-instance-via-SSH.png)Connecting to the instance via SSH. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/11-connecting-instance-via-SSH.png))

Execute the following command to print the password on the screen.

```text
`cat bitnami_application_password
`
```

[![Printing the admin password](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/12-printing-admin-password.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/12-printing-admin-password.png)Printing the admin password. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/12-printing-admin-password.png))

Then
 highlight the password, and click on the orange clipboard icon (on the
bottom right corner) to copy the password from the popping window.

[![Copying the password to the clipboard](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/13-copying-password-clipboard.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/13-copying-password-clipboard.png)Copying the password to the clipboard. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/13-copying-password-clipboard.png))

Head over to the WordPress admin screen under `http://{PUBLIC_IP}/wp-login.php`, and input the username and password.

[![Logging into the wp-admin](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/14-logging-into-wp-admin.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/14-logging-into-wp-admin.png)Logging into the wp-admin. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/14-logging-into-wp-admin.png))

Voilà, we are in.

[![Logged into the wp-admin](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/15-wordpress-sitelogged-into-wp-admin.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/15-wordpress-sitelogged-into-wp-admin.png)Logged into the wp-admin. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/15-wordpress-sitelogged-into-wp-admin.png))
## Using A Custom Domain [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#using-a-custom-domain)

Accessing the website straight from the public IP is not ideal, so let’s create a custom domain.

In your DNS service, create an `A` record mapping your domain or subdomain to the instance’s public IP (if you don’t have a domain, you can also [register a new one via Lightsail](https://lightsail.aws.amazon.com/ls/webapp/create/route-53-domain?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el)). I use AWS Route 53, but any DNS service will work.

[![Creating a DNS record on Route 53](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/16-create-DNS-record-Route-53.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/16-create-DNS-record-Route-53.png)Creating a DNS record on Route 53. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/16-create-DNS-record-Route-53.png))

We can now access the website via the chosen domain.

[![Accessing site under custom domain](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/17-access-site-under-custom-domain.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/17-access-site-under-custom-domain.png)Accessing site under custom domain. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/17-access-site-under-custom-domain.png))
## Installing SSL [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#installing-ssl)

So far, we have been accessing the website under `http`. If we try `https`, we are told it is not secure.

[![Site under https is unsafe](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/18-site-under-https-unsafe.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/18-site-under-https-unsafe.png)Site under https is unsafe. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/18-site-under-https-unsafe.png))

So it’s time to install an SSL certificate provided via **Let’s Encrypt**. For this, we need to log in to the terminal again and enter the following command:

```text
`sudo /opt/bitnami/bncert-tool
`
```

The program will request to input the list of domains for which to create the certificate (so you can add `yourdomain.com` and `www.yourdomain.com`).

[![Wordpress demo installing ssl](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/19-wordpress-demo-installing-ssl.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/19-wordpress-demo-installing-ssl.png)([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/19-wordpress-demo-installing-ssl.png))

The
 program will then request some more info (including your email) and ask
 if to redirect HTTP traffic to HTTPS (it’s recommended to say yes).
Once it’s all provided, the certificate will be created.

Now, accessing the site under `https` works well:

[![Site under https is OK](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/20-website-under-https-OK.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/20-website-under-https-OK.png)Site under https is OK. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/20-website-under-https-OK.png))

There’s one final step to do: Change the site URL in WordPress from `http` to `https` so that all links in the site point to the secure location, and we avoid the HTTP to HTTPS redirects.

Heading
 to the General Settings screen in WordPress, we see that both the
“WordPress Address (URL)” and “Site Address (URL)” inputs cannot be
edited.

[![General Settings in WordPress](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/21-wordpress-demo-general-settings.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/21-wordpress-demo-general-settings.png)General Settings in WordPress. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/21-wordpress-demo-general-settings.png))

To modify this configuration, we need to edit the `wp-config.php` file via the terminal.

Then connect to the terminal again, and execute this command:

```text
`sudo nano /opt/bitnami/wordpress/wp-config.php
`
```

The command opens the file in the `nano` text editor.

[![Editing the wpconfig.php file with nano](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/22-editing-wpconfig-php-file-with-nano.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/22-editing-wpconfig-php-file-with-nano.png)Editing the `wpconfig.php` file with nano. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/22-editing-wpconfig-php-file-with-nano.png))

Scroll down until finding this code:

```text
`define('WP_SITEURL', 'http://' . $_SERVER['HTTP_HOST'] . '/');
define('WP_HOME', 'http://' . $_SERVER['HTTP_HOST'] . '/');
`
```

And replace it with this code:

```text
`define('WP_SITEURL', 'https://' . $_SERVER['HTTP_HOST'] . '/');
define('WP_HOME', 'https://' . $_SERVER['HTTP_HOST'] . '/');
if (isset($_SERVER['HTTP_CLOUDFRONT_FORWARDED_PROTO']) && $_SERVER['HTTP_CLOUDFRONT_FORWARDED_PROTO'] === 'https') {
    $_SERVER['HTTPS'] = 'on';
}
`
```

Then press Ctrl + O (to save) and Ctrl + X (to exit). Reloading the General Settings screen in WordPress, we see the site URL now uses `https`.

[![General Settings in WordPress updated with https](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/23-wordpress-demo-general-settings-update-https.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/23-wordpress-demo-general-settings-update-https.png)General Settings in WordPress updated with https. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/23-wordpress-demo-general-settings-update-https.png))
## Modifying The Admin Username [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#modifying-the-admin-username)

Lightsail sets the admin’s username as `user`.
 Because WordPress does not allow modification of the username once
registered, if we’d like to modify it, we need to do it directly in the
MySQL database.

To do this, execute the following command in the terminal (in this case, updating the username to `leo`):

```text
`mysql -u root -p$(cat /home/bitnami/bitnami_application_password) -e 'UPDATE wp_users set user_login = "leo" where ID = 1;' bitnami_wordpress
`
```

Going to the admin user’s profile, we can see the username has been updated.

[![Updated admin username](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/24-updated-admin-username-wordpress-demo.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/24-updated-admin-username-wordpress-demo.png)Updated admin username. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/24-updated-admin-username-wordpress-demo.png))
## Storing The Images In An S3 Bucket [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#storing-the-images-in-an-s3-bucket)

When uploading images (or any media asset) to WordPress, these are stored under the server’s folder `wp-content/uploads` and subsequently served from there.

This
 is a concern because the server should be considered expendable so that
 if it crashes and needs to be regenerated, no data will be lost. We can
 create a [snapshot](https://lightsail.aws.amazon.com/ls/docs/en_us/articles/understanding-instance-snapshots-in-amazon-lightsail?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el)
 from the server to backup our data, and that will contain the folder
with the images, but only starting from the moment in which the snapshot
 was taken; any image uploaded afterward would be lost.

Another
issue could arise when hosting the site on multiple servers. If our
traffic goes up, we can increase the computing power in Lightsail by
launching additional servers (accessed behind a [load balancer](https://aws.amazon.com/lightsail/features/load-balancing/?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el), and all of them reading/writing to the same [managed database](https://lightsail.aws.amazon.com/ls/docs/en_us/articles/amazon-lightsail-databases?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el)).

However,
 images hosted in one server are in that server alone; if a request for
that image were handled by a different server, the image would be
missing.

The solution is to host the images in an S3 bucket and have the WordPress site serve the images directly from the bucket.

Let’s do that. In Lightsail, head over to the Storage tab and click on “Create bucket.”

[![Storage dashboard](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/25-amazon-lightsail-storage-dashboard.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/25-amazon-lightsail-storage-dashboard.png)Storage dashboard. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/25-amazon-lightsail-storage-dashboard.png))

Lightsail
 offers the same flat pricing structure for S3 buckets as for EC2
instances: Depending on our storage and transfer needs, we can choose a
plan that costs $1, 3, or 5 per month.

[![Choosing the plan when creating a bucket](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/26-amazon-lightsail-choosing-plan-when-creating-bucket.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/26-amazon-lightsail-choosing-plan-when-creating-bucket.png)Choosing the plan when creating a bucket. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/26-amazon-lightsail-choosing-plan-when-creating-bucket.png))

Make
 sure to choose the same AWS region as the location for the bucket as
you had for the server (to reduce latency when uploading the images).

[![Choosing the location when creating a bucket](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/27-amazon-lightsail-choosing-location-when-creating-bucket.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/27-amazon-lightsail-choosing-location-when-creating-bucket.png)Choosing the location when creating a bucket. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/27-amazon-lightsail-choosing-location-when-creating-bucket.png))

Finally, provide a unique name for the bucket, and click on “Create bucket.”

[![Creating the bucket](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/28-bucket-created-amazon-lightsail.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/28-bucket-created-amazon-lightsail.png)Creating the bucket. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/28-bucket-created-amazon-lightsail.png))

The bucket is now created, but we still need to configure it to update its permissions to make the uploaded assets public.

Click on the bucket name and, under the Permissions tab, select “Individual objects can be made public and read-only.”

[![Bucket permissions](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/29-amazon-lightsail-wordpress-bucket-access-permissions.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/29-amazon-lightsail-wordpress-bucket-access-permissions.png)Bucket permissions. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/29-amazon-lightsail-wordpress-bucket-access-permissions.png))

Under Resource access, attach the server to the bucket (then we can avoid defining our AWS credentials on the WordPress site).

[![Attaching the instance to the bucket](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/30-amazon-lightsail-attaching-instance-to-bucket.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/30-amazon-lightsail-attaching-instance-to-bucket.png)Attaching the instance to the bucket. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/30-amazon-lightsail-attaching-instance-to-bucket.png))

Our Lightsail configuration is done. Next, we need to configure the WordPress site to upload images to the bucket.

This is achieved via [WP Offload Media Lite](https://wordpress.org/plugins/amazon-s3-and-cloudfront/), a free WordPress plugin that automatically uploads to S3 any asset added to the WordPress Media Library.

Head
 over to the plugins screen, search for “WP Offload Media Lite for
Amazon S3,” and install and activate the plugin from the search results.

[![Installing WP Offload Media Lite](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/31-wordpress-demo-installing-WP-offload-media-lite.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/31-wordpress-demo-installing-WP-offload-media-lite.png)Installing WP Offload Media Lite. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/31-wordpress-demo-installing-WP-offload-media-lite.png))

Once activated, head over to `Settings > WP Offload Media` to configure the plugin.

[![Settings for WP Offload Media Lite](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/32-wordpress-demo-site-settings-WP-offload-media-lite.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/32-wordpress-demo-site-settings-WP-offload-media-lite.png)Settings for WP Offload Media Lite. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/32-wordpress-demo-site-settings-WP-offload-media-lite.png))

In
 the Connection Method section, select “My server is on Amazon Web
Services, and I’d like to use IAM Roles,” and save your changes.

[![Connection Method for WP Offload Media Lite](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/33-connection-method-WP-offload-media-lite.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/33-connection-method-WP-offload-media-lite.png)Connection Method for WP Offload Media Lite. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/33-connection-method-WP-offload-media-lite.png))

Next, edit the `wp-config.php` file via the terminal (as explained earlier), and paste the following code anywhere near the top:

```text
`define( 'AS3CF_SETTINGS', serialize( array(
    'provider' => 'aws',
    'use-server-roles' => true,
) ) );
`
```

Back to the plugin settings, there is a `Storage Provider > Bucket tab`, where we must select the bucket we created to host our images.

[![Selecting the bucket for WP Offload Media Lite](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/34-selecting-bucket-WP-offload-media-lite.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/34-selecting-bucket-WP-offload-media-lite.png)Selecting the bucket for WP Offload Media Lite. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/34-selecting-bucket-WP-offload-media-lite.png))

On
 the next screen, we can optionally adjust the permissions to access the
 assets or click on “Keep Bucket Security As Is,” which will finalize
the bucket configuration.

Finally, let’s make the plugin always
retrieve the assets using HTTPS. In the Delivery Settings tab, select
“Force HTTPS” and then “Save Changes.”

[![Media Force HTTPS switched on](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/35-media-force-https-on.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/35-media-force-https-on.png)Media Force HTTPS switched on. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/35-media-force-https-on.png))

The plugin settings are now complete. We test it out by going to `Media > Add New`, uploading an image, and inspecting its file URL. If everything goes well, this should start with the bucket URL.

[![Image uploaded to bucket](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/36-wordpress-demo-settings-image-upload-bucket.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/36-wordpress-demo-settings-image-upload-bucket.png)Image uploaded to bucket. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/36-wordpress-demo-settings-image-upload-bucket.png))
## Distributing Images Via A CDN [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#distributing-images-via-a-cdn)

We
 are almost done configuring the website. There is only one thing left
to do: Add a CDN to access the images, so these will be served from a
location nearby the user, reducing the latency and improving the overall
 performance of the site.

For this, head over to the Networking tab and click on “Create distribution.”

[![Networking dashboard](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/37-amazon-lightsail-networking-dashboard-wordpress.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/37-amazon-lightsail-networking-dashboard-wordpress.png)Networking dashboard. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/37-amazon-lightsail-networking-dashboard-wordpress.png))

In the Create a distribution screen, choose the bucket as the origin of the distribution.

**Note**: *The
 image request will be processed by an edge location near the user,
which will first retrieve the asset from the bucket, cache it, and serve
 it from this location from then on.*

[![Choosing the origin for the CDN distribution](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/38-amazon-lightsail-choosing-origin-CDN-distribution.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/38-amazon-lightsail-choosing-origin-CDN-distribution.png)Choosing the origin for the CDN distribution. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/38-amazon-lightsail-choosing-origin-CDN-distribution.png))

The pricing structure is flat. Choose the 50 GB plan at $2.50/month, which is free for the first year.

Then provide a unique name for the distribution, and click on “Create distribution.”

[![Creating a CDN distribution](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/39-amazon-lightsail-creating-CDN-distribution.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/39-amazon-lightsail-creating-CDN-distribution.png)Creating a CDN distribution. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/39-amazon-lightsail-creating-CDN-distribution.png))

The distribution is now created. On the top right, we can visualize the domain from which to access our assets, of shape `{subdomain}.cloudfront.net` (we can change this to a custom domain under the Custom domains tab).

[![Visualizing the CDN distribution domain](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/40-amazon-lightsail-visualizing-CDN-distribution-doman.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/40-amazon-lightsail-visualizing-CDN-distribution-doman.png)Visualizing the CDN distribution domain. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/40-amazon-lightsail-visualizing-CDN-distribution-doman.png))

We must modify the settings for **WP Offload Media Lite** to indicate to serve images from the CDN.

For that, head over to the Delivery Settings tab and edit the provider (currently set as Amazon S3).

[![Delivery Settings for WP Offload Media Lite](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/41-amazon-lightsail-delivery-settings-WP-offload-media-lite.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/41-amazon-lightsail-delivery-settings-WP-offload-media-lite.png)Delivery Settings for WP Offload Media Lite. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/41-amazon-lightsail-delivery-settings-WP-offload-media-lite.png))

Choose “Amazon CloudFront” and click on “Save Delivery Provider.”

[![Updating the Delivery Provider for WP Offload Media Lite](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/42-amazon-lightsail-updating-delivery-provider-WP-offload-media-lite.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/42-amazon-lightsail-updating-delivery-provider-WP-offload-media-lite.png)Updating the Delivery Provider for WP Offload Media Lite. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/42-amazon-lightsail-updating-delivery-provider-WP-offload-media-lite.png))

Now
 back to the Delivery Settings tab, there is a new section, “Use Custom
Domain Name (CNAME).” Paste there the distribution domain, and click on
“Save Changes.”

[![Updating the distribution domain](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/43-amazon-lightsail-updating-distribution-doman-wordpress-settings.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/43-amazon-lightsail-updating-distribution-doman-wordpress-settings.png)Updating the distribution domain. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/43-amazon-lightsail-updating-distribution-doman-wordpress-settings.png))

To test it out, go once again to `Media > Add New`, upload an image, and check that the file URL now starts with the distribution domain.

[![Validating that the image is served from the CDN](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/44-wordpress-site-settings-validating-image-served-from-CDN.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/44-wordpress-site-settings-validating-image-served-from-CDN.png)Validating that the image is served from the CDN. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/44-wordpress-site-settings-validating-image-served-from-CDN.png))

Success!
 Accessing our WordPress site will now have its assets served by the AWS
 CDN, greatly increasing the performance of the site.

[![WordPress blog post with image](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/45-wordpress-blog-post-with-image.png)](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/45-wordpress-blog-post-with-image.png)WordPress blog post with image. ([Large preview](https://files.smashing.media/articles/wordpress-site-hosted-by-amazon-lightsail/45-wordpress-blog-post-with-image.png))
## We’re Done Here, Now It’s Your Turn [#](https://www.smashingmagazine.com/2023/02/host-wordpress-site-amazon-lightsail/#we-re-done-here-now-it-s-your-turn)

Lightsail
 provides all the power we need to host our websites, as we are used to
from AWS, but making it way easier than ever before. In this article, we
 saw how to launch a WordPress site quickly and easily (the whole
process took me between 15 and 30 minutes).

Lightsail conveniently
 offers a flat pricing structure that takes all surprises away from our
bills. And you can try it without spending a penny: [it’s free for the first three months](https://aws.amazon.com/lightsail/pricing/?trk=7cac8a80-652f-40a3-9cf6-634bd78a89a2&sc_channel=el). So check it out!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
