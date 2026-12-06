# How to Install Magento SUPEE 9767 with or without SSH

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-12T04:37:00.000-07:00
- **Last updated:** 2025-10-23T04:38:33.001-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-9767-with.html](https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-9767-with.html)
- **Blogger post ID:** `1959998647779116233`

---

The Magento store may be vulnerable to any potential threats and it
is necessary to ensure Magento stores against any harmful attacks.
Magento has come up with Security Patches from time to time to serve
this purpose.

Magento released [***SUPEE 9767***](https://experienceleague.adobe.com/en/docs/commerce-operations/release/notes/overview) which
 is helpful in protecting Magento store against security attacks such as
 [remote code execution](https://www.google.com/search?ved=1t:260882&q=define+remote+code+execution&bbid=9165069509664255576&bpid=1959998647779116233), information leaks, [cross-site scripting](https://www.google.com/search?ved=1t:260882&q=define+cross-site+scripting&bbid=9165069509664255576&bpid=1959998647779116233), etc. We
 give you the patch files here to install SUPEE 9767 for your Magento
store.

With nearing of Magento 1 end of life, it is strongly recommended to migrate to the latest [Magento 2.4.8](https://meetanshi.com/blog/magento-2-4-8/) rather than installing ***Magento SUPEE-9767***.

**Please Note:**
If
 you have previously applied SUPEE 9767 Version 1, to apply new SUPEE
9767 version, you can simply upload SUPEE-9767v1 files on top of it, it
will replace all related files.

## Installation process for SUPEE 9767

Two methods are shown below to install Security Patch Magento SUPEE 9767.

### Method 1: Install Magento SUPEE 9767 using SSH

Contact your hosting provider if you don’t know how to set up [SSH](https://www.google.com/search?ved=1t:260882&q=define+SSH&bbid=9165069509664255576&bpid=1959998647779116233).

Download *SUPEE 9767* Patches files for your Magento Version from [here.](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Upload the patch into your Magento root directory and run the appropriate SSH command:

**For .sh file extension:**

```text
`sh patch_file_name.sh`
```

Example:

```text
`sh PATCH_SUPEE-9767_CE_v2.9.3.2-1.9.3.7_v2-2018-02-23-06-01-40.sh`
```

**For .patch file extension:**

```text
`patch —p0 < patch_file_name.patch`
```

**Note:** Once
 execute the command, refresh the cache in the Admin under “System >
Cache Management” so that the changes can be reflected. It is
recommended that you test all patches in a test environment before
taking them live.

### Method 2: Install Magento SUPEE 9767 with PrePatched Files

Download the zip file for your Magento Version for the patch installation. You can also download these [Pre Patched files from GitHub](https://github.com/MeetanshiInc/Magento-Security-Patches-PrePatched-Files/tree/master/SUPEE-9767). After downloading the files, just upload it to your Magento root folder.

**Magento Version****SUPEE 9769**

Magento 1.9.3.3[CE-1.9.3.3v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.3.3v2.zip)

Magento 1.9.3.2[CE-1.9.3.2v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.3.2v2.zip)

Magento 1.9.3.1[CE-1.9.3.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.3.1v2.zip)

Magento 1.9.3.0[CE-1.9.3.0v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.3.0v2.zip)

Magento 1.9.2.4[CE-1.9.2.4v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.2.4v2.zip)

Magento 1.9.2.3[CE-1.9.2.3v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.2.3v2.zip)

Magento 1.9.2.2[CE-1.9.2.2v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.2.2v2.zip)

Magento 1.9.2.1[CE-1.9.2.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.2.1v2.zip)

Magento 1.9.2.0[CE-1.9.2.0v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.2.0v2.zip)

Magento 1.9.1.1[CE-1.9.1.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.1.1v2.zip)

Magento 1.9.1.0[CE-1.9.1.0v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.9.1.0v2.zip)

Magento 1.8.1.0[CE-1.8.1.0v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.8.1.0v2.zip)

Magento 1.7.0.2[CE-1.7.0.2v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-9767/CE-1.7.0.2v2.zip)

#### How to check if Magento SUPEE 9767 has been installed correctly?

Check if the process you followed to install Magento SUPEE 9676 has been executed properly or not using [magereport.com](https://www.magereport.com/)

#### Possible issues and solution for Magento SUPEE 9767:

Installing security patch **Magento SUPEE 9767** adds form keys to the following forms:**Shipping cart form:**

```text
`app/design/frontend///template/checkout/cart/[shipping.phtml](https://www.google.com/search?ved=1t:260882&q=Magento+shipping.phtml+template&bbid=9165069509664255576&bpid=1959998647779116233)`
```

**Multi-shipping billing checkout form:**

```text
`app/design/frontend///template/checkout/multishipping/billing.phtml`
```

**Multi-shipping shipping checkout form:**

```text
`app/design/frontend///template/checkout/multishipping/shipping.phtml`
```

**Billing checkout form:**

```text
`app/design/frontend///template/checkout/multishipping/shipping.phtml`
```

**Shipping checkout form:**

```text
`app/design/frontend///template/checkout/onepage/shipping.phtml`
```

**Payment checkout form:**

```text
`app/design/frontend///template/checkout/onepage/[payment.phtml](https://www.google.com/search?ved=1t:260882&q=Magento+payment.phtml+template&bbid=9165069509664255576&bpid=1959998647779116233)`
```

**Shipping method checkout form:**

```text
`app/design/frontend///template/checkout/onepage/shipping_method.phtml`
```

**Persistent Billing checkout form:**

```text
`app/design/frontend///template/persistent/checkout/onepage/billing.phtml`
```

On top of that the following JS files have been updated to be compatible with that change:

```text
`js/[varien/payment.js](https://www.google.com/search?ved=1t:260882&q=Magento+varien/payment.js&bbid=9165069509664255576&bpid=1959998647779116233) skin/frontend/base/default/js/[opcheckout.js](https://www.google.com/search?ved=1t:260882&q=Magento+opcheckout.js&bbid=9165069509664255576&bpid=1959998647779116233)`
```

**Solution:**If you’re using with custom versions of those templates, you’ll have to update them by adding the following code into them:

php echo $this->getBlockHtml('formkey') ?>

If
 you’re using a 3rd party checkout module, you’ll have to get in touch
with them so they can provide an updated version of their module.

Also if you have custom versions of the previously listed JS files, you’ll have to update them too.

Follow
 any of the above methods to get the installation complete. If you still
 stuck with something or need our help installing the patch, let me know
 your problems through commenting, I would be glad to help you. Also if
you liked this blog and it has successfully helped you to install
patches, appreciate us with hitting 5 stars below. Also, your
suggestions and feedback are always welcomed!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
