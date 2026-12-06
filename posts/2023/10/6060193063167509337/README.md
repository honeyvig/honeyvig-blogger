# How to Install Magento SUPEE 5994 With or Without SSH

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-04T02:45:00.000-07:00
- **Last updated:** 2025-10-23T02:46:29.229-07:00
- **Labels:** Nagento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-5994-with.html](https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-5994-with.html)
- **Blogger post ID:** `6060193063167509337`

---

Magento releases Security Patches and Version upgrades frequently to
provide new features and safety to Magento stores. It is necessary for
the store owners to keep an eye on this releases and implement them on
their online stores in order to continue smooth and secure functioning
of their store.

Magento released Security Patch ***[SUPEE 5994](https://experienceleague.adobe.com/en/docs/commerce-operations/release/notes/overview)***  on May 14, 2015 to ensure the safety of Magento stores from security attacks.

The issues addressed in the Security Patch *Magento SUPEE 5994* are :

- Exposing the login path

- Retrieve address information

- Output of server paths

- Code injection via spreadsheet

- Cross-site scripting via Authorize.net

- Malware via shop extensions

With nearing of Magento 1 end of life, it is strongly recommended to migrate to the latest [Magento 2.4.8](https://meetanshi.com/blog/magento-2-4-8/) rather than installing ***Magento SUPEE-5994***.

## Methods to Install Magento SUPEE 5994

There are two methods, i.e., Install Magento SUPEE 5994 with or without SSH, available for the installation, as discussed below:

### Method 1: Install Magento SUPEE 5994 using SSH

Contact your hosting provider if you don’t know how to set up SSH. Download ****SUPEE 5994**** Patches files for your Magento Version from [here](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)[.](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Upload the patch into your Magento root directory and run the appropriate SSH command:

**For .sh file extension:**

```text
`sh patch_file_name.sh`
```

Example:

```text
`sh PATCH_SUPEE-5994_CE_v1.9.3.2-1.9.3.7_v1-2018-02-23-06-01-40.sh`
```

**For .patch file extension:**

```text
`patch —p0 < patch_file_name.patch`
```

**Note:** Once
 execute the command, refresh the cache in the Admin under “System >
Cache Management” so that the changes can be reflected. We strongly
recommend that you test all patches in a test environment before taking
them live.

### Method 2: Install Magento SUPEE 5994 with PrePatched Files

Download the zip file for your Magento Version for the patch installation. You can also download these [Pre Patched files from GitHub](https://github.com/MeetanshiInc/Magento-Security-Patches-PrePatched-Files/tree/master/SUPEE-5994). After downloading the files, just upload it to your Magento root folder.

**Magento Version****SUPEE 5994**

Magento 1.9.1.0-Magento 1.9.1.1[CE-1.9.1.0-CE-1.9.1.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.9.1.0-CE-1.9.1.1.zip)

Magento 1.9.0.1[CE-1.9.0.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.9.0.1.zip)

Magento 1.8.1.0[CE-1.8.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.8.1.0.zip)

Magento 1.7.0.2[CE-1.7.0.2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.7.0.2.zip)

Magento 1.6.1.0-1.6.2.0[CE-1.6.1.0-CE-1.6.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.6.1.0-CE-1.6.2.0.zip)

Magento 1.5.1.0[CE-1.5.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.5.1.0.zip)

Magento 1.4.2.0[CE-1.4.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.4.2.0.zip)

Magento 1.4.1.0-Magento 1.4.1.1[CE-1.4.1.0-CE-1.4.1.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-5994/CE-1.4.1.0-CE-1.4.1.1.zip)

Follow any of the above methods to get ***Magento ******SUPEE 5994*** installed in your Magento store easily.

### How to check if Magento SUPEE 5994 has been installed correctly?

The easiest way to check if the Security Patch SUPEE 5994 has been installed correctly is with [magereport.com](https://www.magereport.com/).

We are happy to help you with the installation process. Also visit [Magento Security Patches Installation](https://meetanshi.com/magento-security-patches-installation-service.html) Service.

Even if you can patch, it is strongly recommended that you upgrade Magento to1.9.2.0 for better security and new features.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
