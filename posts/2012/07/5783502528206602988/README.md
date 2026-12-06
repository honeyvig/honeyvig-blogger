# SharePoint 2010 - Access denied for users that have full control on the site

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-07-22T08:20:00.002-07:00
- **Last updated:** 2012-07-22T08:20:35.699-07:00
- **Labels:** access denied, sharepoint 2010
- **Original article:** [https://honeyvig.blogspot.com/2012/07/sharepoint-2010-access-denied-for-users.html](https://honeyvig.blogspot.com/2012/07/sharepoint-2010-access-denied-for-users.html)
- **Blogger post ID:** `5783502528206602988`

---

**Scenario:**

- Users get "Access Denied" over the whole site, despite having Full Control permission

- Site Collection Administrators have no problem logging in

**Explanation:**

**

**

A SharePoint 2010 site that uses claims-based authentication has been
extended to Intranet zone that uses AD as well as FBA. The site has
number of users in the default owners and members groups.

All the site users always get access denied over the whole site even
though they clearly have access to the site through the site groups.

Site Collection Administrators are allowed to access the site and have no problems logging in.

**Resolution:**

**

**

Make sure that all the Master page, CSS files, any other files that are required are published.

If there are files that are required in the master pages and are not
published, users will get access denied even if they have full control
on the site.

If you are ok with giving all authenticated users atleast road-only
access to all files inorder to prevent the access denied problem, then
you can try the below.

Add
 a new "User Policy" for the web application that allows "All
Authenticated Users" the permissions "Full Read" on the desired zone.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgWVeSxhAaog-LiH3S1TetOjKHpgVkb9LGT17WIg-RuUcIbS0Nwb6bJF3E1DxUdrx7zFb4hCN4IhCDTvpweo5IbS77i4Cu_WV10cdEGxfBTuOmWQeNq8crOW5HaqWA4wVhtY93ypIiVeik/s320/UserPolicy.JPG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgWVeSxhAaog-LiH3S1TetOjKHpgVkb9LGT17WIg-RuUcIbS0Nwb6bJF3E1DxUdrx7zFb4hCN4IhCDTvpweo5IbS77i4Cu_WV10cdEGxfBTuOmWQeNq8crOW5HaqWA4wVhtY93ypIiVeik/s1600/UserPolicy.JPG)

To add a new User Policy:

Go to Central Administration

Click on Application Management

Click on Manage Web Applications

Choose the desired web application:

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhsFPJRGpPnkgwrVaTo4y5OnRwjBCsoVxPwvETcTXPu54syQINkbB5ugXvTBddJ-yIvWxCHSCHOWUu2c60mJTgNNaHp6UTJGl8OwJjApPvPZZCLJ4u_dGMGyBZ459fa1Xn_jt2Ig4B8NKY/s320/Web+Apps.JPG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhsFPJRGpPnkgwrVaTo4y5OnRwjBCsoVxPwvETcTXPu54syQINkbB5ugXvTBddJ-yIvWxCHSCHOWUu2c60mJTgNNaHp6UTJGl8OwJjApPvPZZCLJ4u_dGMGyBZ459fa1Xn_jt2Ig4B8NKY/s1600/Web+Apps.JPG)

Click on "User Policy"

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgd-TTUAXT6HxNojpaJ-1hfa6sQELtUVFPtkMCfsOrBcWL80zYla9-HibG78koLZLsplaK5tNaPp60ngi_NS79MBSp7CqtMU9mMR8Q3b8cdXq_XDKngdAoiYwmoxYsjt3NfzcE4TNPD1IA/s320/Web+Apps+User+Policies.JPG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgd-TTUAXT6HxNojpaJ-1hfa6sQELtUVFPtkMCfsOrBcWL80zYla9-HibG78koLZLsplaK5tNaPp60ngi_NS79MBSp7CqtMU9mMR8Q3b8cdXq_XDKngdAoiYwmoxYsjt3NfzcE4TNPD1IA/s1600/Web+Apps+User+Policies.JPG)

Click on "Add Users" to add a new User Policy:

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj8ZQ9y-0-n6tz4oPvNuB9O2Zyp5kC0KWfVQRywgRoYeZwgQZ7QCUuv_eddSdmGaWeBk6elw4X24YqEgiPbdMfwUpp_wSf5owVmKTVRe8hcM1fhAkzcJosItwbTQxDAchMOdijSLb6HBcw/s320/Choose+Zone.JPG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj8ZQ9y-0-n6tz4oPvNuB9O2Zyp5kC0KWfVQRywgRoYeZwgQZ7QCUuv_eddSdmGaWeBk6elw4X24YqEgiPbdMfwUpp_wSf5owVmKTVRe8hcM1fhAkzcJosItwbTQxDAchMOdijSLb6HBcw/s1600/Choose+Zone.JPG)

Select the zone that you want to apply the new policy to. If you are not
 sure what to choose, leave the defaut value selected (All Zones) and
cick next

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjlBZ8n8yuTXH6Q9dQTqu-_C7JMNsu1X8oElEhbDWVmGGQU6srYnkQOmgRh8fJHTqVn6uinSsriIHtHXt37tXurepid2odm5Qm9vp8jfa8aEirexlx9l1j1S-y_skX-CCQtDxUv_syC104/s320/Add+User.JPG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjlBZ8n8yuTXH6Q9dQTqu-_C7JMNsu1X8oElEhbDWVmGGQU6srYnkQOmgRh8fJHTqVn6uinSsriIHtHXt37tXurepid2odm5Qm9vp8jfa8aEirexlx9l1j1S-y_skX-CCQtDxUv_syC104/s1600/Add+User.JPG)

Choose the permissions that you would like to give to the user(s) in
this new user policy. If you do not want to give the user(s) full
permission, choose "Full Read". This permission ensures that all the
users in this policy can atleast access the site. Then click on "Browse"
 icon in the "Choose Users" area.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1xWa7SKo_h3YInSEUU5-qBKSuJUa0QfusHtwe25izDb7mp-xF7ukiq91ag2qFw2w9om3o5yGHcShQzOCASt9aESEqcXivjZH6U85RcIL0N-T0KmuMHE5yAWhZUUopVeJ2dBP3Pogyg9g/s320/Add+Authenticated+Users.JPG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1xWa7SKo_h3YInSEUU5-qBKSuJUa0QfusHtwe25izDb7mp-xF7ukiq91ag2qFw2w9om3o5yGHcShQzOCASt9aESEqcXivjZH6U85RcIL0N-T0KmuMHE5yAWhZUUopVeJ2dBP3Pogyg9g/s1600/Add+Authenticated+Users.JPG)

If you would ike to give All Authenticated Users / AD users / FBA users
"Full Read" access, then choose the appropriate group(s).

In the next screens, click OK to get out of the wizard.

Your new user policy should be ready now.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
