# How to create SVN repository?

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-28T07:44:00.000-08:00
- **Last updated:** 2011-11-28T07:44:16.699-08:00
- **Labels:** Code, LINUX, server, svn
- **Original article:** [https://honeyvig.blogspot.com/2011/11/how-to-create-svn-repository.html](https://honeyvig.blogspot.com/2011/11/how-to-create-svn-repository.html)
- **Blogger post ID:** `4909552093842601910`

---

This post will help you create a new SVN repository and it assumes  you have the SVN installed & configured on your computer/server.

To create the repository for first time, issue the following command

svnadmin create –fs-type fsfs /var/www/subversion/kpsolution

Then to import your code for first time, go to your base directory of the source tree and then issue the following command

svn import -m “Initial Import” . file:///var/www/subversion/kpsolution/

Now, you have imported your source code into the repository and then use the SVN GUI to checkin/checkout the changes.

For more detailed instruction on setting up the svn, see “http://www.rockfloat.com/howto/gentoo-subversion.html”

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
