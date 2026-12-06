# How To Build a Speedy WordPress Sandbox VM

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-10-31T00:14:00.000-07:00
- **Last updated:** 2011-10-31T00:16:12.327-07:00
- **Labels:** Installation, PHP, Wordpress
- **Original article:** [https://honeyvig.blogspot.com/2011/10/if-youre-planning-to-break-into-world.html](https://honeyvig.blogspot.com/2011/10/if-youre-planning-to-break-into-world.html)
- **Blogger post ID:** `2664693216601545533`

---

If you’re planning to break into the world of WordPress development, it makes sense to set up a dedicated development environment — and one of the best ways to do it is with a virtual machine.  I prefer VMs to my Mac’s built-in server or servers like MAMP because you can run them only when you need them, pack them away when you’re done, set up as many different ones as you need, and share them with friends and co-workers with ease. And if you’re new to web server administration, setting up and maintaining a Linux VM is the perfect beginner project to practice your skills.

In this article, we’ll take a look at setting up a Linux virtual server with all the bits and pieces required to support a WordPress installation. If the words “Linux”, “administer”, and “server” give you the heebie-jeebies, you’re in luck — we’ll also show you how to use a pre-packaged WordPress server that takes just minutes to install and requires no knowledge of the command line. What’s more, since we’ll be making use of free and open source software, all it costs is a bit of your time and hard drive space!

GA_googleFillSlot("InArticle_728x90_1");

## Download and Install VirtualBox

Your first step is to acquire a virtualisation system for your desktop machine. We’ll be concentrating on VirtualBox, a free and open source virtualisation system for Windows, Mac, and Linux — [you can grab it for free from the VirtualBox website.](http://www.virtualbox.org/)

[http://www.virtualbox.org/](http://www.virtualbox.org/)Those of you who have shelled out for another application, like VMWare Fusion or Parallels, never fear — you can still set up these VMs in the system you already have, but you’ll need to consult your product’s documentation for how to do this.

## Setting Up a Ubuntu Virtual Machine

If you’re confident with the command line — or you’d like to become confident — installing and configuring a VM from scratch might be the method for you.[http://blogs.sitepoint.com/build-your-own-dev-server-with-virtualbox/](http://blogs.sitepoint.com/build-your-own-dev-server-with-virtualbox/) The steps to do so here in 2011 are largely the same, so there’s no need for us to repeat every step in this article — go ahead and check out that article for the full play-by-play. Before you do so, however, keep these three things in mind:

- In the article, Louis shows us how to set up port forwarding with an XML configuration file. In the latest version of VirtualBox, you can now also set up port forwarding in the VM’s **Network Adapter** settings panel. You can see these settings in figures 1 and 2, below.

[![The Network panel with the Advanced twistie open, showing the port forwarding button](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-portforwarding.png)](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-portforwarding.png)

[![Port forwarding setup in VirtualBox](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-portforwarding2.png)](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-portforwarding2.png)

- During the installation process, the Ubuntu 10.10 Server installer will ask you to choose the type of system you’d like to run. We’re after a LAMP server and we’d like to be able to log in using OpenSSH, so be sure to select that when asked.  You can see this panel in figure 3, below:

[![Choose the right packages for this server.](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-choosepackages.png)](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-choosepackages.png)

Doing so ensures that Apache, MySQL, PHP, and the OpenSSH packages are downloaded and installed from the outset.

- This process takes a while, and you’ll need to set a few passwords and answer quite a few prompts — go brew up some tea or coffee, and pay close attention to every question, *especially* the ones that ask you for a password.

If you followed Louis’ instructions to the letter, and if all went well, you should now have a working Linux web server. Test this out by opening a web browser and heading over to [http://localhost:8888](http://localhost:8888/). If you see a page that exclaims “It works!”, you’re on the right track.

[![Article image](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-itworks-e1301340737829.png)](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-itworks.png)

In your VM window, you should also be greeted by a login prompt. Log in now, using the admin username and password you chose when you installed Ubuntu.

### Grab WordPress

While it’s possible to install WordPress using Ubuntu’s package manager, it’s kind of idiosyncratic and fiddly. [WordPress’ famous five-minute install](http://codex.wordpress.org/Installing_WordPress) is called that for a reason, and it works perfectly, so let’s install it this way, instead.  First, head on over to the web directory, which should be `/var/www`:

[http://www.blogger.com/post-create.g?blogID=9165069509664255576#](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

- cd /var/www  

```text
`cd /var/www
`
```
To grab the latest WordPress version, save yourself some tedious FTP-ing and have your VM download it direct with `wget`:

- wget http://wordpress.org/latest.tar.gz  

```text
`wget http://wordpress.org/latest.tar.gz
`
```
Now, unpack the zip:

[http://www.blogger.com/post-create.g?blogID=9165069509664255576#](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

- tar -zvxf latest.tar.gz  

```text
`tar -zvxf latest.tar.gz
`
```
All the WordPress files will be unpacked into a subdirectory of your website called `wordpress`. I’d prefer my blog to live at the root directory of my website, so I’ll be moving all these up one level:

[http://www.blogger.com/post-create.g?blogID=9165069509664255576#](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

- mv wordpress/* /var/www  

```text
`mv wordpress/* /var/www
`
```
The default `index.html` file (that’s the one that says “It works!”) and empty `wordpress` directory can be removed:

- rm -r index.html wordpress  

```text
`rm -r index.html wordpress
`
```

### Create A Database User and Password

During the Ubuntu installation process, the wizard asked you to specify a “root” password for MySQL. You’ll need that now, as we’re about to create a database for WordPress to use. [The process for doing so is explained over on the WordPress codex,](http://codex.wordpress.org/Installing_WordPress#Using_the_MySQL_Client) and goes a little something like this:

[http://www.blogger.com/post-create.g?blogID=9165069509664255576#](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

- raena@wordpress:~$ mysql -u root -p  

- Enter password:  

- Welcome to the MySQL monitor.  Commands end with ; or \g.  

- ...  

- mysql>  

```text
`raena@wordpress:~$ mysql -u root -p
Enter password:
Welcome to the MySQL monitor.  Commands end with ; or \g.
...
mysql>
`
```
Now, you’ll create the new database:

[http://www.blogger.com/post-create.g?blogID=9165069509664255576#](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

- mysql> CREATE DATABASE wordpress;  

- Query OK, 1 row affected (0.00 sec)  

```text
`mysql> CREATE DATABASE wordpress;
Query OK, 1 row affected (0.00 sec)
`
```
Next, set up a database user:

- mysql> GRANT ALL PRIVILEGES ON wordpress.*  

-     -> TO "wp_user"@"localhost"  

-     -> IDENTIFIED BY "password";  

```text
`mysql> GRANT ALL PRIVILEGES ON wordpress.*
    -> TO "wp_user"@"localhost"
    -> IDENTIFIED BY "password";
`
```
Clean up after yourself, and you’re done:

[http://www.blogger.com/post-create.g?blogID=9165069509664255576#](http://www.blogger.com/post-create.g?blogID=9165069509664255576#)

- mysql> FLUSH PRIVILEGES;  

- mysql> EXIT  

- Bye  

- raena@wordpress:~$  

```text
`mysql> FLUSH PRIVILEGES;
mysql> EXIT
Bye
raena@wordpress:~$
`
```
Easy!  You can now start installing WordPress using the web-based installer — head on over to [http://localhost:8888](http://localhost:8888/) again and [follow the instructions from the WordPress Codex.](http://codex.wordpress.org/Installing_WordPress#Step_5:_Run_the_Install_Script)

## Setting Up A Pre-Packaged WordPress Appliance

If you’re less confident with the command line, or if you’d prefer a simpler and faster installation process, a pre-packaged VM appliance might be the solution for you. A VM appliance is a virtual machine file that’s already been installed and configured, with little or no need for adjustments on your part. WordPress’ Codex suggests two appliances: [BitNami’s WordPress VM](http://bitnami.org/stack/wordpress), and [TurnKey Linux’s WordPress Appliance.](http://www.turnkeylinux.org/wordpress) The TurnKey Linux VM is the most user-friendly, particularly for less confident Linux users, and it’s the one we’ll use for this example.

First of all, you’ll need to grab the appliance.  TurnKey provides appliances in a number of different formats, one of which is the Open Virtualisation Format, or OVF. This is a common format for appliances, and bundles up all the software a VM needs in one easy-to-digest package. [Look for the OVF link in the download bar, near the top of the TurnKey WordPress page.](http://www.turnkeylinux.org/wordpress)

[http://www.turnkeylinux.org/wordpress](http://www.turnkeylinux.org/wordpress)Once you have that file, simply open it in VirtualBox — you’ll be asked to confirm the settings inside it. There should be little need to play with anything you find here, except perhaps the name of the virtual machine (`vm` is the default — a little generic, right?). VirtualBox will import the file and convert it into a virtual machine; when it’s complete, you’ll see it appear in the left of your VirtualBox window.

Next, start the machine and keep an eye on the screen. You’ll set up your machine through a wizard, which will ask you to set up usernames and passwords for the machine’s `root` account, for MySQL, and for WordPress’ administration account. You can see the wizard in action in figure 5, below:

[![TurnKey Linux's wizard asking for a password](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-passwordsetup-e1301340857387.png)](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-passwordsetup.png)

Be sure to make a note of these passwords. You’ll also be asked to set up [the TurnKey cloud backup service](http://www.turnkeylinux.org/blog/announcing-tklbam), daily security checks, and whether you’d like to update your machine right away. It’s fine to skip the TurnKey backup setup for the time being (you can always enable it later), but it’s definitely important to set up your security updates now.  It’ll take a few minutes, so grab a cup of tea or coffee while your machine does its thing.  When it’s finished, you’ll see the TurnKey configuration console, which tells you everything you need to know to reach your website and to administer it — check it out in the figure below. Your WordPress blog is installed and ready for action at the address specified under “Web”, and you can administer your new server’s other goodies using the command line or the easy Webmin interface.  Double-check now that you can log in to your system and that the WordPress site is definitely installed.

[![The TurnKey Appliance Configuration window](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-turnkey-e1301340975965.png)](http://blogs.sitepoint.com/wp-content/uploads/2011/03/wpvm-turnkey.png)

Since your appliance may have originally been created days or even weeks ago, you may find that you need to update some of your plugins, or even WordPress itself. Once you’ve done that, though, you’re ready to rumble!

## Conclusion

Now that you’re up and running, you’re ready to fill your blog with interesting test content and start hacking on your plugins or themes.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
