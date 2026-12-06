# How to Back Up Magento 2 Using Command Line, Admin Panel, and Manually

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T05:24:00.000-07:00
- **Last updated:** 2025-10-25T05:24:45.329-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-back-up-magento-2-using-command.html](https://honeyvig.blogspot.com/2025/10/how-to-back-up-magento-2-using-command.html)
- **Blogger post ID:** `5653199844848080642`

---

Data is power!

Do you remember when did you last replicate
[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=5653199844848080642) and stored safely? Most of Magento 2 store owners don’t care
about backups until it’s too late. When the Magento 2 store is running
smoothly, no one bothers to think about the unplanned event that can
damage your store spontaneously. The perfect time to backup your Magento
 2 store is now which can save tons of time and bucks at the hour of
need.

Irrespective of the business size and type, taking
regular backups of the data is a must. Though Magento 2 is a secure
platform, there is always a threat of hack. Moreover, by mistake, a
critical file or folder can be deleted. At such times, ***Magento 2*** ***backup ***serves as a blessing!

Being on the safer side is always advisable and so I have come up with methods to ***[backup Magento 2](https://www.google.com/search?ved=1t:260882&q=backup+Magento+2&bbid=9165069509664255576&bpid=5653199844848080642).***

## There are three methods to backup Magento 2:

### 1. Backup Magento 2 via Command Line

Switch
 to the [Magento file system owner](https://www.google.com/search?ved=1t:260882&q=Magento+file+system+owner&bbid=9165069509664255576&bpid=5653199844848080642) and use the backup command. Using
below command switches a store into [maintenance mode](https://www.google.com/search?ved=1t:260882&q=define+maintenance+mode&bbid=9165069509664255576&bpid=5653199844848080642); database, media,
[system file backups](https://www.google.com/search?ved=1t:260882&q=system+file+backups&bbid=9165069509664255576&bpid=5653199844848080642); switches off the maintenance mode.

```text
`magento setup:backup [--code] [--media] [--db]`
```

**Command Options****Meaning**

–codeBacking up whole Magento system excluding var and pub/static folders

–mediaBacking up pub/media folder

–db[Backing up Magento 2 database](https://www.google.com/search?ved=1t:260882&q=Backing+up+Magento+2+database&bbid=9165069509664255576&bpid=5653199844848080642)

### 2. Backup Magento 2 via Admin Panel

Login to Admin panel and navigate to **System > Tools > Backups.**
Follow the below steps:

1. Select the backup type from the following:

    ![Choose Backup Type](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/06/1_Choose-Backup-Type-png.webp?bwp)

- **[System Backup](https://www.google.com/search?ved=1t:260882&q=Magento+2+System+Backup&bbid=9165069509664255576&bpid=5653199844848080642):** Creates
 and saves a complete copy of the database and the file system. You may
include to backup the media folder as per your choice.

- **[Database and Media Backup](https://www.google.com/search?ved=1t:260882&q=Magento+2+Database+and+Media+Backup&bbid=9165069509664255576&bpid=5653199844848080642):** Creates a full copy of the current database and the media folder

- **[Database Backup](https://www.google.com/search?ved=1t:260882&q=Magento+2+Database+Backup&bbid=9165069509664255576&bpid=5653199844848080642):** Only forms and stores a copy of the database

    ![Backup options](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/06/2_Backup-options-png.webp?bwp)

- **Backup Name: **Provide your backup with a name. Use only a-z/A-Z letters, 0-9 numbers, and spaces when creating a backup name.

- **Maintenance Mode:** You
 may enable the maintenance mode in your store during the backup which
will result in reduced page speed but the site will be inaccessible at
the time of the process until the maintenance mode is turned off again.

- **Exclude: **You can exclude media folder from taking backup.

2.
 Check if the backup process went on smoothly without any errors which
is indicated by a message saying “The backup is complete.” If not,
you’ll have to solve the errors with the help of this [guide](https://experienceleague.adobe.com/en/docs/commerce-knowledge-base/kb/troubleshooting/miscellaneous/backup-issues).

### 3. Magento 2 Manual Backup

**Follow the below steps:**

1. Backup files
Access your hosting account’s file structure and navigate to the **/public_html** directory of your account;
When your site is stored in a subfolder, you’ll have to find a necessary folder within the **/public_html** directory, download the directory to your computer or copy and save it to another hosting folder.

2. Create a MySQL database backup used on your Magento 2 website

- Navigate to [cPanel](https://www.google.com/search?ved=1t:260882&q=cPanel+hosting+control+panel&bbid=9165069509664255576&bpid=5653199844848080642) and select the [phpMyAdmin service](https://www.google.com/search?ved=1t:260882&q=phpMyAdmin+service&bbid=9165069509664255576&bpid=5653199844848080642).

- Select the database name used for your website.

- Store the database on the local computer as an SQL file by clicking on the “**Export**” button.

- With “**quick**” exporting method and SQL as the file format, click “**Go**“

### Rolling Back to a Magento 2 Backup via the Command Line

Follow the below steps:

1. Switch to the Magento file system owner.

2. Enter **[magento info:backups:list](https://www.google.com/search?ved=1t:260882&q=magento+info:backups:list+command&bbid=9165069509664255576&bpid=5653199844848080642)** into the command line to know the name of the latest backup you require.

3. Roll back to a previous backup with this command:

```text
`magento setup:rollback [-c|--code-file=""] [-m|--media-file=""] [-d|--db-file=""]`
```

You’ll get a success message. If not, please visit [here](https://developer.adobe.com/commerce/docs/).

You
 have gone through all the methods, so you may start back up now! Every
Magento store owner must have a system to back up the database regularly
 to avoid exploits, bugs, hacks, crashes, and any such data loss
mistakes

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
