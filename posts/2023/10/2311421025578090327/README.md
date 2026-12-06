# How to Install Magento SUPEE 6285 With or Without SSH

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-11T02:43:00.000-07:00
- **Last updated:** 2025-10-23T02:45:05.350-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-6285-with.html](https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-6285-with.html)
- **Blogger post ID:** `2311421025578090327`

---

Magento releases [Security Patches](https://www.google.com/search?ved=1t:260882&q=Magento+security+patches&bbid=9165069509664255576&bpid=2311421025578090327) from time to time in order to
resolve vulnerabilities and security issues. These updates provide new
features and security against potential threats or attacks. It is
essential to get these updates and security patches for [Magento stores](https://www.google.com/search?ved=1t:260882&q=Magento+store+tutorial&bbid=9165069509664255576&bpid=2311421025578090327)
for protection and latest features.

Magento has come up with Security Patch ***[SUPEE 6285](https://experienceleague.adobe.com/en/docs/commerce-operations/release/notes/overview)*** that addresses security issues like [information leaks](https://www.google.com/search?ved=1t:260882&q=information+leaks+security+definition&bbid=9165069509664255576&bpid=2311421025578090327), [request forgeries](https://www.google.com/search?ved=1t:260882&q=request+forgeries+security+definition&bbid=9165069509664255576&bpid=2311421025578090327), and [cross-site scripting](https://www.google.com/search?ved=1t:260882&q=define+cross-site+scripting&bbid=9165069509664255576&bpid=2311421025578090327).

With nearing of [Magento 1](https://www.google.com/search?ved=1t:260882&q=Magento+1+end+of+life&bbid=9165069509664255576&bpid=2311421025578090327) end of life, it is strongly recommended to migrate to the latest [Magento 2.4.8](https://meetanshi.com/blog/magento-2-4-8/) rather than installing ***Magento SUPEE-6285***.

## Installing Magento SUPEE 6285:

There
 are two methods to install [Magento SUPEE patch 6285](https://www.google.com/search?ved=1t:260882&q=Magento+SUPEE+patch+6285&bbid=9165069509664255576&bpid=2311421025578090327); using [SSH](https://www.google.com/search?ved=1t:260882&q=define+SSH&bbid=9165069509664255576&bpid=2311421025578090327) and
without SSH. Here, we have come up with both the methods to choose one
as per your convenience.

## Method 1: Install SUPEE 6285 using SSH

Contact your [hosting provider](https://www.google.com/search?ved=1t:260882&q=Magento+hosting+provider&bbid=9165069509664255576&bpid=2311421025578090327) if you don’t know how to set up SSH. Download ****SUPEE 6285**** Patches files for your Magento Version from [here](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)[.](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Upload the patch into your Magento root directory and run the appropriate SSH command:
**For .sh file extension:**

```text
`sh patch_file_name.sh`
```

Example:

```text
`sh PATCH_SUPEE-6285_CE_v1.9.3.2-1.9.3.7_v1-2018-02-23-06-01-40.sh`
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

## Method 2: Install SUPEE 6285 with PrePatched Files

Download the zip file for your Magento Version for the patch installation. You can also download these [Pre Patched files from GitHub](https://github.com/MeetanshiInc/Magento-Security-Patches-PrePatched-Files/tree/master/SUPEE-6285). After downloading the files, just upload it to your Magento root folder.

**Magento Version****SUPEE 6285**

Magento 1.9.1.0v2-Magento 1.9.1.1v2[CE-1.9.1.0v2-CE-1.9.1.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.9.1.0-CE-1.9.1.1v2.zip)

Magento 1.9.0.1v2[CE-1.9.0.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.9.0.1v2.zip)

Magento 1.8.1.0[CE-1.8.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.8.1.0.zip)

Magento 1.7.0.2[CE-1.7.0.2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.7.0.2.zip)

Magento 1.6.2.0[CE-1.6.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.6.2.0.zip)

Magento 1.6.1.0[CE-1.6.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.6.1.0.zip)

Magento 1.5.1.0[CE-1.5.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.5.1.0.zip)

Magento 1.5.0.1[CE-1.5.0.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.5.0.1.zip)

Magento 1.4.2.0[CE-1.4.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.4.2.0.zip)

Magento 1.4.1.1[CE-1.4.1.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6285/CE-1.4.1.1.zip)

**How to check if Magento SUPEE 6285 has been installed correctly?**

Check if *Magento SUPEE 6285* has been installed correctly or not using [magereport.com](https://www.magereport.com/)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
