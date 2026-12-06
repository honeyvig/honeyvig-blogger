# How to install Magento SUPEE 9652 with or without SSH

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2018-10-12T03:10:00.000-07:00
- **Last updated:** 2025-10-23T03:11:37.883-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2018/10/how-to-install-magento-supee-9652-with.html](https://honeyvig.blogspot.com/2018/10/how-to-install-magento-supee-9652-with.html)
- **Blogger post ID:** `5402849374885064788`

---

Magento is widely accepted [E-commerce platform](https://www.google.com/search?ved=1t:260882&q=define+e-commerce+platform&bbid=9165069509664255576&bpid=5402849374885064788). Security is a must
for E-commerce and so Magento keeps coming up with Security Patches
which ensures security from potential hacks.

[SUPEE 9652](https://www.google.com/search?ved=1t:260882&q=Magento+SUPEE+9652&bbid=9165069509664255576&bpid=5402849374885064788) was
released by Magento on February 07, 2017 to provide protection against
attacks abusing [Zend library vulnerability](https://www.google.com/search?ved=1t:260882&q=Zend+library+vulnerability&bbid=9165069509664255576&bpid=5402849374885064788).

With nearing of [Magento 1 end of life](https://www.google.com/search?ved=1t:260882&q=Magento+1+end+of+life&bbid=9165069509664255576&bpid=5402849374885064788), it is strongly recommended to migrate to the latest [Magento 2.4.8](https://meetanshi.com/blog/magento-2-4-8/)  rather than installing ***Magento SUPEE-9652***.

## Methods to Install Magento SUPEE 9652

There are two methods, i.e., with and without [SSH](https://www.google.com/search?ved=1t:260882&q=define+SSH&bbid=9165069509664255576&bpid=5402849374885064788), available for the installation, as discussed below:

### Method 1: Install Magento SUPEE 9652 using SSH

Contact your hosting provider if you don’t know how to set up SSH. Download ***Magento*** ****SUPEE 9652**** Patches files for your Magento Version from [here](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)[.](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Upload the patch into your [Magento root directory](https://www.google.com/search?ved=1t:260882&q=Magento+root+directory+location&bbid=9165069509664255576&bpid=5402849374885064788) and run the appropriate [SSH command](https://www.google.com/search?ved=1t:260882&q=SSH+command+example+Magento+patch&bbid=9165069509664255576&bpid=5402849374885064788):
**For .sh file extension:**

```text
`sh patch_file_name.sh`
```

Example:

```text
`sh PATCH_SUPEE-9652_CE_v1.9.3.2-1.9.3.7_v1-2018-02-23-06-01-40.sh`
```

**For .patch file extension:**

```text
`patch —p0 < patch_file_name.patch`
```

**Note:** Once
 execute the command, refresh the cache in the Admin under “System >
Cache Management” so that the changes can be reflected. We strongly
recommend that you test all patches in a [test environment](https://www.google.com/search?ved=1t:260882&q=setup+Magento+test+environment&bbid=9165069509664255576&bpid=5402849374885064788) before taking
them live.

### Method 2: Install Magento SUPEE 9652 with PrePatched Files

Download the zip file for your Magento Version for the patch installation. You can also download these [Pre Patched files from GitHub](https://github.com/MeetanshiInc/Magento-Security-Patches-PrePatched-Files/tree/master/SUPEE-9652). After downloading the files, just upload it to your Magento root folder.

**Magento Version****SUPEE 9652**

Magento 1.9.3[CE-1.9.2.3](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9652/CE-1.9.3.zip)

Magento 1.9.1.1[CE-1.9.1.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9652/CE-1.9.1.1.zip)

Magento 1.9.0.1[CE-1.9.0.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9652/CE-1.9.0.1.zip)

Magento 1.7.0.2[CE-1.7.0.2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9652/CE-1.7.0.2.zip)

Follow any of the above methods to get ***Magento ******SUPEE 9652*** installed in your Magento store easily.

### How to check if Magento SUPEE 9652 has been installed correctly?

[magereport.com](https://www.magereport.com/) can be used to check if **Magento SUPEE 9652** has been installed correctly or not.

If you have any doubt or questions regarding applying *Magento SUPEE 9652*, feel free to ask through comments. If you are unsure and uncomfortable to patch yourself, you can hire us through our [Magento Security Patches Installation](https://meetanshi.com/magento-security-patches-installation-service.html) Service.

Even
 if patching ensures security, it is highly recommended that you upgrade
 Magento to the latest version 1.9.3.2 which includes all the Magento
Security Patches including SUPEE 9652.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
