# How to Install Magento SUPEE 6482 with or without SSH

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-12T02:42:00.000-07:00
- **Last updated:** 2025-10-23T02:43:35.586-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-6482-with.html](https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-6482-with.html)
- **Blogger post ID:** `8577436694437254769`

---

Magento releases [Security Patches](https://www.google.com/search?ved=1t:260882&q=Magento+security+patches&bbid=9165069509664255576&bpid=8577436694437254769) frequently to confirm the security
of Magento stores from potential threats or attacks which will affect
the smooth functioning of the store. Magento store owners must keep an
eye on these releases and get the Security Patches installed in their
store on time.

Magento has come up with Magento Security Patch [***SUPEE 6482***](https://experienceleague.adobe.com/en/docs/commerce-operations/release/notes/overview) to address security issues such as:

**For Community edition:**

- [Autoloaded File Inclusion in Magento SOAP API](https://www.google.com/search?ved=1t:260882&q=Autoloaded+File+Inclusion+in+Magento+SOAP+API+vulnerability&bbid=9165069509664255576&bpid=8577436694437254769)

- [SSRF Vulnerability in WSDL File](https://www.google.com/search?ved=1t:260882&q=SSRF+Vulnerability+in+WSDL+File&bbid=9165069509664255576&bpid=8577436694437254769)

**For Enterprise edition:**

- [Cross-site Scripting Using Unvalidated Headers](https://www.google.com/search?ved=1t:260882&q=Cross-site+Scripting+Using+Unvalidated+Headers+vulnerability&bbid=9165069509664255576&bpid=8577436694437254769)

- [XSS in Gift Registry Search](https://www.google.com/search?ved=1t:260882&q=XSS+in+Gift+Registry+Search+Magento&bbid=9165069509664255576&bpid=8577436694437254769)

- Autoloaded File Inclusion in Magento SOAP API

- SSRF Vulnerability in WSDL File

With nearing of [Magento 1 end of life](https://www.google.com/search?ved=1t:260882&q=Magento+1+end+of+life&bbid=9165069509664255576&bpid=8577436694437254769), it is strongly recommended to migrate to the latest [Magento 2.4.8](https://meetanshi.com/blog/magento-2-4-8/) rather than installing ***Magento SUPEE-6482***.

## Installing Magento SUPEE 6482

There are two methods for Magento SUPEE 6482 installation process which are discussed here:

### Method 1: Install Magento SUPEE 6482 using SSH

Contact your hosting provider if you don’t know how to set up [SSH](https://www.google.com/search?ved=1t:260882&q=define+SSH&bbid=9165069509664255576&bpid=8577436694437254769). Download *Magento SUPEE 6482* Patches files for your Magento Version from [here](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)[.](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Upload the patch into your Magento root directory and run the appropriate SSH command:
**For .sh file extension:**

```text
`sh patch_file_name.sh`
```

Example:

```text
`sh PATCH_SUPEE-6482_CE_v1.9.3.2-1.9.3.7_v1-2018-02-23-06-01-40.sh`
```

**For .patch file extension:**

```text
`patch —p0 < patch_file_name.patch`
```

**Note:** Once
 executed the command, refresh the cache in the Admin under “System >
 Cache Management” so that the changes can be reflected. We strongly
recommend that you test all patches in a test environment before taking
them live.

### Method 2: Install Magento SUPEE 6482 with PrePatched Files

Download the zip file for your Magento Version for the patch installation. You can also download these [Pre Patched files from GitHub](https://github.com/MeetanshiInc/Magento-Security-Patches-PrePatched-Files/tree/master/SUPEE-10570). After downloading the files, just upload it to your Magento root folder.

Magento VersionSUPEE 6482

Magento 1.9.2.0[CE-1.9.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.9.2.0.zip)

Magento 1.9.0.0-Magento 1.9.1.1[CE-1.9.0.0-CE-1.9.1.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.9.0.0-CE-1.9.1.1.zip)

Magento 1.8.0.0-Magento 1.8.1.0[CE-1.8.0.0-CE-1.8.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.8.0.0-CE-1.8.1.0.zip)

Magento 1.7.0.2[CE-1.7.0.2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.7.0.2.zip)

Magento 1.6.2.0[CE-1.6.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.6.2.0.zip)

Magento 1.6.1.0[CE-1.6.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.6.1.0.zip)

Magento 1.5.1.0[CE-1.5.1.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.5.1.0.zip)

Magento 1.5.0.1[CE-1.5.0.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.5.0.1.zip)

Magento 1.4.2.0[CE-1.4.2.0](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.4.2.0.zip)

Magento 1.4.1.1[CE-1.4.1.1](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-6482/CE-1.4.1.1.zip)

###

### How to check if Magento SUPEE 6482 has been installed correctly?

[magereport.com](https://www.magereport.com/) is the easy way to check if the Magento SUPEE 6482 has been installed correctly.

Hopefully, we are able to help you secure your Magento store with the above discussed methods.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
