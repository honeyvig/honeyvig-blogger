# How To Develop Websites On Linux

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-12T03:27:00.001-08:00
- **Last updated:** 2014-10-13T00:13:24.915-07:00
- **Labels:** LINUX
- **Original article:** [https://honeyvig.blogspot.com/2011/11/how-to-develop-websites-on-linux.html](https://honeyvig.blogspot.com/2011/11/how-to-develop-websites-on-linux.html)
- **Blogger post ID:** `5041290906128483658`

---

In this article we will look at tools that can help those of you who want to **develop websites on a Linux platform**,  from powerful text editors to desktop and system features. How do you  edit files remotely without FTP plug-ins? What are package managers, and  why they are cool? In which Web browsers can you test your  applications?

I wish I could cover many more topics: using the command line, basics  of Vim, Nautilus features in detail, Nautilus scripting, neat command  line tools, basic server configuration and many others. But if I  addressed all of the issues that arise from time to time on the  Internet, this article would turn into a small book. This isn’t an  article on “How to do X or Y on Linux” or “How to use [insert app name  here].” And we cannot cover more comprehensive IDEs such as Eclipse and  NetBeans, each of which requires separate articles.

You probably already have some idea of how to find and install  applications for your favorite distros. However, we will point you to  the right place anyway to download, for example, scripts and plug-ins.

So, let’s begin!

### 1. Our Tools

Below, for your quick reference, is a list of tools that we will mention or explain in this article.

**Text Editors:**

- Gedit

- Geany

**Browsers:**

- Opera

- Mozilla Firefox

- Epiphany (with the WebKit engine)

- Chromium (for some other WebKit examples)

**General and command line tools:**

- FUSE

- SSHFS

- Vim

- Parcellite

### 2. Gedit

Gedit is the default and simplest text editor for the GNOME  environment. The default installation already comes with some good  resources, although not all of them are activated by default. It is  bundled with some plug-ins; however, you can add many more plug-ins to  make it a nice simple IDE. If you go to *Edit > Preferences > Plugins*,  you’ll see which plug-ins are installed by default. There, you can  configure and activate them. On the same screen, you can configure other  elements of the text editor, such as indentation, line numbering and  current line highlighting.

![Gedit Preferences](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/001.jpg)

Your default installation probably won’t have many plug-ins by  default other than those. Check if your distro has a package to  automatically install a set of plug-ins. The package would be named  gedit-plugins. I recommend installing it because it adds at least five  helpful plug-ins: bracket completion, color picker (quite helpful with  your CSS), session saver, smart spaces and terminal. These are all of  the plug-ins installed with the package:

- Bracket completion

- Charmap select

- Code comment

- Color picker

- Join and split lines

- Session saver

- Smart spaces

- Show tabbar

- Terminal

See the plug-ins section for a fuller overview of them.

Let’s look at the most useful of these basic plug-ins for developers and see how we can configure them, in needed.

#### Snippets

Snippets inserts frequently used pieces of text quickly. To configure  it, check it on the plug-in tab and hit “Configure Plugin.” You can  edit existing snippets, add new ones, import and export snippets and  create global snippets. It is also possible to add tab triggers,  shortcuts and drop targets. To activate a snippet, you must be editing a  file with a corresponding snippet (e.g. if it is a Python snippet, you  should be editing a Python file). If it is a blank pure-text file, just  change its syntax on *View > Highlight Mode*. **Many good snippets are on the Internet**; some that I use are Django and RoR snippets.

![Snippets](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/002.jpg)

#### External Tools

External tools executes external commands and shell scripts. As with  snippets, you can configure those that ship with the plug-in or create  your own. For more complex tasks, **you will need some knowledge of shell-scripting**  and how to use some of the shell tools. We won’t go into how to master  Gedit and its amazing plug-ins (we recommend reading Gedit manuals for  that), but we will give you links to some scripts that you can play  with.

#### Modelines

If you use Vim or Emacs in your daily work, you may know what  modelines are. If you wish you could import them to other text editors,  modelines lets you do exactly that.

For those who aren’t familiar with them, modelines are “definitions” of tabbing, spacing, line ending, tabbing level and so on.

The basic and gedit-plugins packages are the ones I use most often.  Some other functionality can be added only through third-party plug-ins,  which you can find all over the Web; GNOME Live’s Gedit section is a  good start. Have a look at AutoComplete, Better Python Console (the  Python Console that ships with Gedit is only useful for developing gedit  plug-ins), ClassBrowserPlugin and Autosave editing sessions.

Finally, you can customize the look of Gedit with color themes. Gedit comes with a few, but you can find many more.

![Gedit Themed](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/003.jpg)

#### Further Reading

- [Modelines:](http://library.gnome.org/users/gedit/stable/gedit-modelines-plugin.html.en)

Modelines page at GNOME library website.

- [Gedit Plug-ins](http://live.gnome.org/Gedit/Plugins)

Gedit plug-ins repository at GNOME Live

- [External Tools Plug-in](http://live.gnome.org/Gedit/ToolLauncherPlugin)

External Tools plug-in page at Live GNOME.

- [Text-mate like Gedit in a few steps](http://grigio.org/pimp_my_gedit_was_textmate_linux) A guide with resources for making Gedit look more like Text-mate.

- [Using Gedit with Django:](http://code.djangoproject.com/wiki/gedit)

A guide to using Gedit for Django programming

- [Django Snippets:](http://www.paoloferretti.it/blog/2008/01/29/gedit-django-snippets/)

Snippets for Django.

- [RoR Development with Gedit](http://ca.rroll.net/2008/02/05/ruby-on-rails-development-with-gedit/)

A guide to using Gedit for Ruby On Rails programming.

- RoR Snippets

Snippets for Ruby On Rails. There are also [more snippets here](http://blog.olszowka.de/2009/04/10/ruby-rails-rhtml-and-shoulda-snippets-for-gedit/).

- [RHTML integration:](http://robzon.aenima.pl/2007/10/ubuntu-710-rails-gedit-and.html)

A guide to integrating RHTML in Gedit.

### 3. Geany

Unlike Gedit, Geany is more of a general purpose “minimalist” IDE  than text editor. It already comes with such resources as an embed  terminal, compiler tab, messages tab and note-taking tab (Scribble). You  also have a side-pane listing of file symbols (i.e. classes and methods  in Java files, sections and sub-sections in LaTeX files) and documents  that can be extended to include a tab with file browsing. In addition,  Geany comes with a simple completion tool, color picker, finder, simple  project builder and tools for some languages. Its search tool is capable  of searching the whole session or only the current file, with or  without regex, and a “Find in files” option if the browser files plug-in  is on.

![Geany Main Screen](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/004.jpg)

Yet one of the nicest features of Geany is its **Compile and Execute buttons**.  Based on the file you are editing, Geany tries to find the  corresponding compiler/interpreter. So, if you are editing a Java file,  you can compile it with javac and run it right after the compilation  ends. At the same time, you can compile a LaTeX file and preview it in a  really simple DVI viewer without having to change any configuration  parameters. For interpreted languages, you don’t even have to run the  compiler: just hit “Execute.” Of course, if your executable has a  different name (let’s say, *ruby1.8* instead of *ruby*), it will fail and report that it couldn’t find *ruby*. But you simply need to configure that to make things work wonderfully again.

![Geany Compiler output](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/005.jpg)

Another interesting aspect of Geany is its built-in tags information. You can create **.tags*  files for a language or framework that Geany does not support by  default, as well as add support for auto-completion and call tips.  Consult Geany’s documentation for more details

Finally, you can extend Geany with plug-ins (find the plug-ins  manager in the Tools menu) and themes. Or simply configure everything  the way you want: just go to “Preferences” and adjust things to your  taste, from the browser to your shortcuts.

#### Further Reading

- [Geany snippets](http://geany.org/manual/#user-definable-snippets)

A collection of snippets to use with Geany.

- [Integrating with SVN/Git:](http://plugins.geany.org/geanyvc/)

How to use Geany with SVN or Git version control systems.

- [Geany extras](http://www.geany.org/Download/Extras)

Extra goodies to extend Geany.

### 4. What About Remote File Editing?

Nowadays, things are pretty easy, and you almost don’t need to  install plug-ins to access FTP and SSH accounts or to edit files,  because most modern distros comes with FUSE. And if you have GVFS  installed, **GNOME integrates it** so that you can use it on Nautilus.

“But what is it?” you may be asking. In short, it allows you to mount  a virtual file system on your system and work there just as you would  in common directories.

You would just click on a file and start editing it. When you’re  finished, just save and everything is done. A big advantage of this  method over the FTP plug-in method is that you make things available to  more than one application.

![FUSE on action](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/006.jpg)

Note: since my server has only SFTP access, I’m not sure how stable  this is with simple FTP, but it works flawlessly with SFTP.  Nevertheless, when I need to edit a remote file, I prefer to connect via  SSH using a terminal and use Vim to edit the file, only because the  method reminds me that I’m not working locally and to be careful.

#### Further Reading

- [Mounting FUSE file system](http://www.debuntu.org/2006/04/27/39-mounting-a-fuse-filesystem-form-etcfstab)

A quick guide to mounting a FUSE system and adding it to fstab.

- [Creating file systems with Ruby and FUSE](http://www.debian-administration.org/article/Creating_Filesystems_with_Ruby__and_FUSE)

Using FUSE with Ruby

### 5. File Browsing FTP and SSH, Natively

In more recent versions of Nautilus, the GNOME file browser, you have  native access to network protocols, such as WebDAV, FTP, SSH and  Windows shares. You can add other protocols, like SVN, or extend it  through its plug-ins and scripts. (Unfortunately, I cannot cover this  topic here but only point you to an extensions and scripts website.)

You can browser different servers at the same time on different  windows, which can be really helpful for transferring files from one  server to another.

![Nautilus SSH](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/007.jpg)

Of course, you don’t need to be stuck in the graphical portion of  Linux. You can use the command line to perform most of these tasks.

#### Further Reading

- [SVN on Nautilus:](http://code.google.com/p/nautilussvn/)

Nautilus SVN integration project page.

- [Nautilus subversion integration tool. Execute SVN commands with Gnome scripts](http://www.harecoded.com/nautilus-subversion-integration-tool-execute-svn-commands-with-gnome-scripts-96355)

A tutorial on how to integrate and use SVN on Nautilus.

- [Nautilus File Manager Scripts](http://g-scripts.sourceforge.net/)

A page with a good collection of Nautilus scripts.

- [Nautilus on GNOME Live](http://live.gnome.org/Nautilus)

Nautilus page on GNOME Live.

- [Extending Nautilus](http://live.gnome.org/Nautilus/Extending)

A guide on how to write scripts and extensions for the Nautilus File Browser.

### Web Browsers

Linux has a lot of Web browsers to play with, from Mozilla’s family  to console-based browsers. All of them have their pros and cons. But  most of the time, we need only a few for testing, probably Firefox,  Opera and one with the WebKit/KHTML engine.

Because I’m covering the GNOME environment, I chose Epiphany, with  the WebKit engine (Epiphany’s project developers switched from Gecko to  WebKit in the latest versions). Epiphany with WebKit is named  epiphany-webkit on Debian and probably on some other distros

![Epiphany WebKit](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/008.jpg)

If you are on KDE, though, Chromium would probably suit you better  because it does not depend on GNOME libraries or even use Konqueror  (KHTML).

Note: I’m no specialist on rendering engines, so I can’t say for sure  whether testing on more recent versions of Konqueror (which uses KHTML)  would be sufficient for WebKit tests. I do all my testing on Epiphany.

If you really need to test your website in Internet Explorer, you can  use the Wine library with Wine Tricks. Or use VirtualBox images, which  is provided by Microsoft itself. For now, IE8 on Wine is still too  buggy. But IE7 can run on Wine: check the “Further Reading” section  below for more information. Running them on VirtualBox should work  flawlessly.

#### Further Reading

- [Chromium](http://code.google.com/chromium/)

Chromium project page.

- [Epiphany WebKit](http://live.gnome.org/Epiphany/WebKit)

Epiphany WebKit page at GNOME Live.

- [IE 7 on Wine](http://www.wine-reviews.net/wine-reviews/applications/ie-7-on-linux-with-wine.html)

How to run IE7 on Wine.

- [HOWTO: run IE6, IE7, IE8 on Linux in VirtualBox](http://ubuntuforums.org/showthread.php?t=1097080)

How to use VirtualBox to run Microsoft browsers. Another guide

- [Wine Tricks](http://wiki.winehq.org/winetricks)

Wine tricks page at Wine HQ wiki.

### Package Manager: Your Best Friend

If there is one thing I really love on every Linux distro I have  used, it is the package management. Okay, some are better than others,  but generally speaking you need only the command line to take control of  your system applications. Package managers help you find, install and  keep track of security updates and new versions of your applications.  And you can install more than one application at a time, even if they  are not related.

![apt-get on action](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/009.jpg)

Depending on the package manager, when you search for and install new  applications, others that might work well with the ones you have found  are suggested to you, such as GUIs for configuring and managing an FTP  server.

![apt-get suggestions](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/010.jpg)

Some bundles for installing AMP include too many applications (even  on Linux) or are strict in what they have packed. But when using a  package manager on Linux, installing a server environment can be easier  and flexible: you can tailor your installation more efficiently,  choosing only what you need. Why would you install PHP if you are not a  PHP developer? Why install MySQL if SQLite serves your needs? You  probably don’t need an FTP server or an email service either.  Nevertheless, you can install any of them easily if you need to in  future. Also, you needn’t be restricted to Apache if you plan to use,  say, lighttpd.

Open-source version control systems are available for Linux and, even  better, in distro repositories. For Debian, you have Git (as git-core),  Mercurial, CVS, Subversion and Bazaar all in the official repository  (though Bazaar is over the backports and unstable). No need to go to a  bunch of different websites.

![apt-get suggetions](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/011.jpg)

#### Further Reading

- [The Perfect Server: Debian Lenny](http://www.howtoforge.com/perfect-server-debian-lenny-ispconfig3)

Tips and instructions on how to set up a complete server on Debian

- [Debian lighttpd](http://www.debianhelp.co.uk/lighttpd.htm)

How to configure a lighttpd server on Debian

- [Gentoo Tutorials](http://en.gentoo-wiki.com/wiki/Index:Tutorials)

A collection of tutorials at Getoo Wiki. Could be useful for others distro, too.

- CrossFTP Server

An FTP server with an LDAP/database back end and GUI configuration/monitoring.

- GAdmin ProFTPD

GAdmin module for administrating ProFTPD servers using a GUI.

- PureAdmin

PureAdmin is a user and server administration for the pure-ftpd.

### Native Multi-Paste And Multiple Desktops

I started using Linux seriously at the end of 2003, when I got sick  of Windows 98 SE freezing after 20 minutes of use and having to be  reinstalled after 2 weeks.

After installing Debian and exploring KDE features, I discovered how  cool and useful the virtual multi-desktop concept was. Now when I use  other operating systems, this is what I miss most. But really  understanding how it can help you organize your windows and work takes  some time.

![Multiple desktops](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/012.jpg)

Another thing I find really helpful and miss in every other system I  use is being able to buffer two things on the clipboard with any  external tools. (Okay, I know when using Vim you have as many buffers as  keys, but I’d need a whole book to talk about Vim!) All I need to do is  highlight a piece of text and press the middle button to paste it. And  if I have something in the buffer (loaded previously with Control + C), I  won’t lose it.

![Multiple clipboard](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/013.jpg)

You have plenty of options for controlling multiple buffers in the  clipboard. KDE already comes with Klipper, which is great. GNOME comes  with no such tool, but you do have some good options (I use Parcellite).

![Parcelite](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/014.jpg)

One little thing I miss is a native way to call programs without  having to click on their icons or menu entries or call them through the  terminal. GNOME and KDE both have a **native application runner**  that you can call by pressing Alt + F2. Then, just start typing and it  shows your options. Even though QuickSilver, and programs like it, does  something similar and even better, you have to install it.

![Application runner](http://coding.smashingmagazine.com/wp-content/uploads/images/linux-web-development/015.jpg)

#### Further Reading

- [X Window System Multiple Desktops](http://en.wikipedia.org/wiki/Virtual_desktop#X_Window_System_and_Unix)

Wikipedia entry about multiple desktops on X Window System

- Glipper

A GTK clipboard manager.

- Parcellite

Another GTK clipboard manager.

- [GNOME Launch Box](https://help.ubuntu.com/community/GnomeLaunchBox)

A QuickSilver-like tool for the GNOME environment.

- GNOME Do

Another tool inspired by QuickSilver.

- Katapult

KDE’s tool inspired by QuickSilver.

- [GNOME Deskbar](http://projects.gnome.org/deskbar-applet/)

Deskbar is an applet the comes bundled with GNOME with the goal of providing a common search interface.

### A Note About KDE

Linux is a rich world and has many variables to experiment with. I  have never used any of KDE’s specific tools. For programming, I use  NetBeans. I have used KWriter for simple edits but never for programming  (nor Kate). Though I haven’t used KDE4, I can say by experience that,  for file browsing, Konqueror is a killer app: integrated preview for  many file types, native access to SSH, (S)FTP and other network  protocols, extensible, tabbed file browsing and many other great  features.

### Conclusion

We have seen a lot of simple tools to play with, a rich environment  for building testing and development servers and a good range of tools  to improve your workflow. Although Linux isn’t the most popular OS for  desktops, it is not necessarily ill-suited to most kinds of development  work — and it may even be better than more popular OS’s. It is up to you  now to try it if you are not satisfied with your current environment.

#### Further Reading

- [Vim](http://www.vim.org/)

Vim official page

- [Vim doc](http://vimdoc.sourceforge.net/)

A Vim documentation project, with references, tips, FAQs and tutorials. A good resource for any Vim user.

- [Shlomi Fish’s Vim for begginers](http://www.shlomifish.org/lecture/Vim/beginners/)

A good place to start if you want to learn Vim.

- [VIM for Django](http://code.djangoproject.com/wiki/UsingVimWithDjango)

Tips, plug-ins and scripts to make Vim more suitable for Django.

- [Vim for Rails](http://www.vim.org/scripts/script.php?script_id=1567)

A plug-in to enhance Vim for Ruby On Rails.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
