# How to chage the server time zone in cpanel

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-08-01T03:49:00.001-07:00
- **Last updated:** 2012-08-01T03:49:28.419-07:00
- **Labels:** cPanel
- **Original article:** [https://honeyvig.blogspot.com/2012/08/how-to-chage-server-time-zone-in-cpanel.html](https://honeyvig.blogspot.com/2012/08/how-to-chage-server-time-zone-in-cpanel.html)
- **Blogger post ID:** `5716158255135230862`

---

The following article explains how to set the time and time zone
in cPanel. The time zone can either be based on the location of the
server (EST) or a time zone of your choosing.

##
To set the time and time zone, please follow these steps:

- Open a web browser and connect to your cPanel Control Panel
located at https://*ip address*:2087.

- Login as the Administrator using the information sent to you in
your setup email.

- From the **Server Configuration** menu, click
**Server Time**. ![Article image](http://www.hosting.com/support/cpanelvps/timezone/images/timezone1.gif)

- Select your time zone from the drop down list. ![Article image](http://www.hosting.com/support/cpanelvps/timezone/images/timezone2.gif)

- Click **Change TimeZone**.

- Click **Sync Time with Time Server** to sync the
time with the time zone.

**On Shared Server**

#
Can I change the server clock or time zone?

The server clock is set to Central Standard Time. You cannot change the time on a shared server's clock.

You can change the time zone being displayed with a PHP script.
(Unfortunately, I cannot tell you where to put this code. You will need
to consult with the program developer.) Here are two sample codes:

<?php

putenv("TZ=Europe/Amsterdam");

?>

<?php

date_default_timezone_set("America/Los_Angeles");

?>

You can set the timezone in .htaccess as well. (You can create a New
File and name it ".htaccess", or you can edit the existing one. The
.htaccess file belongs in /public_html/ - or a subdirectory if for a
subdomain or addon domain). Add the line:

SetEnv TZ America/Indianapolis

Here is a list of [supported timezones.](http://www.php.net/manual/en/timezones.php)

##
How do I change the timestamp on my emails?

Each webmail client has a timezone setting, which is set to the server clock by default.

**SquirrelMail**

- Go inside the webmail program and click Options at the top.

- Click the first link called Personal Information.

- Under Timezone Options, look for "Your current timezone:"

- Change the drop down to your time zone.

- Click the Submit button.

**Horde**

- Go inside the webmail program and click Options at the top.

- Click the second link called Locale and Time.

- Look for "Your current time zone:"

- Change the drop down to your time zone.

- Click the Save Options button.

**RoundCube**

- Go inside the webmail program and click Personal Settings at the top right.

- Under User Interface, look for "Time zone"

- Change the drop down to your time zone.

- Click the Save button.

**Outlook 2007** - At any time, you can change the time zone in
Outlook so that it matches your current geographic location. Please
consult the Outlook Help menu for assistance with other versions.

- On the Tools menu, click Options.

- Click Calendar Options.

- Click Time Zone.

- Under Current time zone, type a name for the current time zone in the Label box.

- In the Time zone list, click the time zone that you want to use.

- If you want your computer clock to automatically adjust for daylight
 saving time (DST) changes, select the Adjust for daylight saving time
check box. This option is available only in time zones that use daylight
 saving time (DST).

- Click OK and you are done.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
