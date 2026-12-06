# How to Install Magento SUPEE 10752 [With or Without SSH]

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2018-04-05T05:18:00.000-07:00
- **Last updated:** 2025-10-25T05:19:57.861-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2018/04/how-to-install-magento-supee-10752-with.html](https://honeyvig.blogspot.com/2018/04/how-to-install-magento-supee-10752-with.html)
- **Blogger post ID:** `6320369002752275982`

---

Magento released [SUPEE 10752](https://www.google.com/search?ved=1t:260882&q=SUPEE+10752&bbid=9165069509664255576&bpid=6320369002752275982) on June, 27 containing multiple enhanced security to help close authenticated Admin user remote code execution (RCE), cross-site request forgery (CSRF) and other vulnerabilities. We request all [Magento 1.x versions](https://www.google.com/search?ved=1t:260882&q=Magento+1+versions+documentation&bbid=9165069509664255576&bpid=6320369002752275982) users to install Magento SUPEE 10752 to secure Magento stores from potential threats and to integrate security enhancements.

With nearing of Magento 1 end of life, it is strongly recommended to migrate to the latest [Magento 2.4.8](https://www.google.com/search?ved=1t:260882&q=Magento+2.4.8+documentation&bbid=9165069509664255576&bpid=6320369002752275982)  rather than installing Magento SUPEE-10752.
The installation process for Magento SUPEE 10752:

NOTE: Conflicts during installation of the patch SUPEE-10752 are caused most often by having version 1 of the previous patch installed (SUPEE-10570v1). Please make sure to remove SUPEE-10570v1 and install SUPEE-10570v2 prior to installation of SUPEE-10752.

There are 2 ways to install Magento SUPEE patches: with [SSH](https://www.google.com/search?ved=1t:260882&q=what+is+SSH&bbid=9165069509664255576&bpid=6320369002752275982) or without SSH. , Here I’ve come up with both the methods to easily patch your Magento.
1. Install Magento SUPEE 10752 using SSH:

Contact your hosting provider if you don’t know how to set up SSH. Download Magento SUPEE 10752 Patch files for your Magento Version from here. Upload the patch into your Magento root directory and run the appropriate SSH command:

For .sh file extension:

sh patch_file_name.sh

Example:

sh PATCH_SUPEE-10752_CE_v1.9.1.1_v1-2018-06-11-04-32-08.sh

For .patch file extension:

patch —p0 < patch_file_name.patch

For [Linux OS](https://www.google.com/search?ved=1t:260882&q=Linux+OS&bbid=9165069509664255576&bpid=6320369002752275982) or [Ubuntu](https://www.google.com/search?ved=1t:260882&q=Ubuntu+OS&bbid=9165069509664255576&bpid=6320369002752275982) derived machines:

On Linux OS or Ubuntu derived machines, using sh will throw an error as sh is supposed to be used only with purely POSIX compliant scripts and Magento scripts are not 100% POSIX compliant. Instead, on Ubuntu and derived OSes such as Linux Mint, you should use

bash patch.sh

Note: After the command execution, refresh the admin cache under “System > Cache Management” to reflect the changes. It’s strongly recommended to test all the patches in a test environment before installing them in live.
2. Install SUPEE 10752 with PrePatched Files (without SSH method):

Download the zip file for your Magento Version for the patch installation. You can also download these Pre Patched files from GitHub. After downloading the files, just upload it to your Magento root folder.
Magento version    SUPEE-10752
Magento 1.9.3.8    SUPEE-10752-1.9.3.8
Magento 1.9.3.7    SUPEE-10752-1.9.3.7
Magento 1.9.3.6    SUPEE-10752-1.9.3.6
Magento 1.9.3.4    SUPEE-10752-1.9.3.4
Magento 1.9.3.3    SUPEE-10752-1.9.3.3
Magento 1.9.3.2    SUPEE-10752-1.9.3.2
Magento 1.9.3.1    SUPEE-10752-1.9.3.1
Magento 1.9.3.0    SUPEE-10752-1.9.3.0
Magento 1.9.2.4    SUPEE-10752-1.9.2.4
Magento 1.9.2.3    SUPEE-10752-1.9.2.3
Magento 1.9.2.2    SUPEE-10752-1.9.2.2
Magento 1.9.2.1    SUPEE-10752-1.9.2.1
Magento 1.9.2.0    SUPEE-10752-1.9.2.0
Magento 1.9.1.0 – 1.9.1.1    SUPEE-10752-1.9.1.0-1.9.1.1
Magento 1.9.0.0 – 1.9.0.1    SUPEE-10752-1.9.0.0-1.9.0.1
Magento 1.8.1.0    SUPEE-10752-1.8.1.0
Magento 1.7.0.2    SUPEE-10752-1.7.0.2
Magento 1.6.0.0 – 1.6.2.0    SUPEE-10752-1.6.0.0 – 1.6.2.0
Magento 1.5.0.1 – 1.5.1.0    SUPEE-10752-1.5.0.1 – 1.5.1.0
How to check if Magento SUPEE 10752 has been installed correctly?

The best, quick and easiest method to check for the patches installed is using [magereport.com](https://www.google.com/search?ved=1t:260882&q=magereport.com&bbid=9165069509664255576&bpid=6320369002752275982).

Another way to check for the patches installed is, using SSH. Every installed patch can be found in your store content specifically logged in to [app/etc/applied.patches.list](https://www.google.com/search?ved=1t:260882&q=Magento+app/etc/applied.patches.list&bbid=9165069509664255576&bpid=6320369002752275982).

So you can use the ‘grep’ command to access the list:

grep  ‘|' app/etc/applied.patches.list

You’ll get output like this:

2018-06-28 08:32:35 IST | SUPEE-10752_CE_v1.9.1.1 | CE_1.9.1.1 | v1 | c66147e3fab4aa1006706c1656feeee87f8b4570 | Tue Jun 5 02:12:52 2018 +0300 | ce-1.9.1.1-dev

How to revert a patch if you are facing any issue?

Run the following SSH Command to revert your patch.

sh patch-file-name.sh -R

Let me know if you face any issue while installing Magento SUPEE 10752 to get our help solving it. Make sure you comment down your Magento version along with issue to help you out quicker and better.

We highly recommend upgrading your Magento to the latest version 1.9.3.9 which includes all the security patches including SUPEE 10752. If you need any help regarding [Magento Version Upgrade](https://www.google.com/search?ved=1t:260882&q=Magento+version+upgrade+service&bbid=9165069509664255576&bpid=6320369002752275982), Checkout our [Magento Upgrade Service](https://www.google.com/search?ved=1t:260882&q=Magento+upgrade+service&bbid=9165069509664255576&bpid=6320369002752275982).

We can also help you install SUPEE 10752 professionally

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
