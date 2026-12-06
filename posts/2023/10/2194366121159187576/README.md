# How to Install Magento SUPEE 8788 with or without SSH

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-04T02:54:00.000-07:00
- **Last updated:** 2025-10-23T03:10:02.050-07:00
- **Labels:** Magento, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-8788-with.html](https://honeyvig.blogspot.com/2023/10/how-to-install-magento-supee-8788-with.html)
- **Blogger post ID:** `2194366121159187576`

---

Magento releases [Security Patches](https://www.google.com/search?ved=1t:260882&q=Magento+Security+Patches&bbid=9165069509664255576&bpid=2194366121159187576) from time to time to ensure Magento
 stores security against potential threats. It is highly recommended for
 Magento store owners to get these patches installed in their store in
order to have the functioning of the store without any hindrance.

One such Security Patch [***Magento SUPEE 8788***](https://experienceleague.adobe.com/en/docs/commerce-operations/release/notes/overview) was
 released by Magento to provide protection against security issues like
[remote code execution](https://www.google.com/search?ved=1t:260882&q=define+remote+code+execution&bbid=9165069509664255576&bpid=2194366121159187576), [information leaks](https://www.google.com/search?ved=1t:260882&q=define+information+leaks&bbid=9165069509664255576&bpid=2194366121159187576), [cross-site scripting](https://www.google.com/search?ved=1t:260882&q=define+cross-site+scripting&bbid=9165069509664255576&bpid=2194366121159187576), Zend
framework and [payment vulnerabilities](https://www.google.com/search?ved=1t:260882&q=define+payment+vulnerabilities&bbid=9165069509664255576&bpid=2194366121159187576). Moreover, it ensures that
sessions are invalidated after a user logs out. The patch also resolves
compatibility issues with [SUPEE patches 1533](https://www.google.com/search?ved=1t:260882&q=SUPEE+patches+1533&bbid=9165069509664255576&bpid=2194366121159187576) and 3941 faced by merchants
 using [CE 1.8](https://www.google.com/search?ved=1t:260882&q=Magento+CE+1.8&bbid=9165069509664255576&bpid=2194366121159187576) and [EE 1.13](https://www.google.com/search?ved=1t:260882&q=Magento+EE+1.13&bbid=9165069509664255576&bpid=2194366121159187576) and earlier versions. Apart from security
issue, it also resolves the issue with some [third party payment methods](https://www.google.com/search?ved=1t:260882&q=Magento+third+party+payment+methods&bbid=9165069509664255576&bpid=2194366121159187576)
during checkout.

With nearing of [Magento 1 end of life](https://www.google.com/search?ved=1t:260882&q=Magento+1+end+of+life&bbid=9165069509664255576&bpid=2194366121159187576), it is strongly recommended to migrate to the latest [Magento 2.4.6](https://meetanshi.com/blog/magento-2-4-6-release/) rather than installing ***Magento SUPEE-8788***.

## Installing Magento SUPEE 8788

- Revert SUPEE-8788 if you have already installed it.

- Revert SUPEE-1533 if you have already installed it.

- Deploy SUPEE-3941 if it hasn’t already been installed.

- Install the new SUPEE-8788 v2 patch. This patch includes SUPEE-1533, so you don’t need to worry about re-installing it.

To automate the above process, you can use [bash installer script](https://github.com/Bounteous-Inc/magento-SUPEE8788-patcher).

### Method 1: Install Magento SUPEE 8788 using SSH

Contact your hosting provider if you don’t know how to set up [SSH](https://www.google.com/search?ved=1t:260882&q=define+SSH&bbid=9165069509664255576&bpid=2194366121159187576). Download *SUPEE 8788* Patches files for your Magento Version from [here](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)[.](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Upload the patch into your Magento root directory and run the appropriate SSH command:
**For .sh file extension:**

```text
`sh [patch_file_name.sh](https://www.google.com/search?ved=1t:260882&q=Magento+patch+file+patch_file_name.sh&bbid=9165069509664255576&bpid=2194366121159187576)`
```

Example:

```text
`sh PATCH_SUPEE-8788_CE_v2.9.3.2-1.9.3.7_v2-2018-02-23-06-01-40.sh`
```

**For .patch file extension:**

```text
`patch —p0 < patch_file_name.patch`
```

**Note:** Once
 executed the command, refresh the cache in the Admin under “System >
 Cache Management” so that the changes can be reflected. We strongly
recommend that you test all patches in a [test environment](https://www.google.com/search?ved=1t:260882&q=Magento+test+environment&bbid=9165069509664255576&bpid=2194366121159187576) before taking
them live.

### Method 2: Install Magento SUPEE 8788 with PrePatched Files

Download the zip file for your Magento Version for the patch installation. You can also download these [Pre Patched files from GitHub](https://github.com/MeetanshiInc/Magento-Security-Patches-PrePatched-Files/tree/master/SUPEE-8788). After downloading the files, just upload it to your Magento root folder.

**Magento Version****SUPEE 8788**

Magento 1.9.2.4[CE-1.9.2.4v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.9.2.4v2.zip)

Magento 1.9.2.3[CE-1.9.2.3v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.9.2.3v2.zip)

Magento 1.9.2.1[CE-1.9.2.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.9.2.1v2.zip)

Magento 1.9.1.1[CE-1.9.1.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.9.1.1v2.zip)

Magento 1.9.0.1[CE-1.9.0.1v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.9.0.1v2.zip)

Magento 1.8.1.0[CE-1.8.1.0v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.8.1.0v2.zip)

Magento 1.7.0.2[CE-1.7.0.2v2](https://meetanshi.com/blog/wp-content/uploads/PrePatchedFiles/SUPEE-8788/CE-1.7.0.2v2.zip)

### How to check if Magento SUPEE 8788 has been installed correctly?

[magereport.com](https://www.magereport.com/) can be used to check if Security Patch Magento SUPEE 8788 has been installed correctly or not.

### Possible Issues after installing Magento SUPEE 8788:

1.  “Call to undefined function [hash_equals() error](https://www.google.com/search?ved=1t:260882&q=Magento+hash_equals%28%29+error&bbid=9165069509664255576&bpid=2194366121159187576)”
The error means a local override has taken place at **[app/code/local/Mage/Core/functions.php](https://www.google.com/search?ved=1t:260882&q=Magento+app/code/local/Mage/Core/functions.php&bbid=9165069509664255576&bpid=2194366121159187576). **Confirm the override of file and add the following code at the end of it if the file exists.

```text
if (!function_exists('hash_equals')) {     /**      * Compares two strings using the same time whether they're equal or not.      * A difference in length will leak      *      * @param string $known_string      * @param string $user_string      * @return boolean Returns true when the two strings are equal, false otherwise.      */     function hash_equals($known_string, $user_string)     {         $result = 0;           if (!is_string($known_string)) {             trigger_error("hash_equals(): Expected known_string to be a string", E_USER_WARNING);             return false;         }           if (!is_string($user_string)) {             trigger_error("hash_equals(): Expected user_string to be a string", E_USER_WARNING);             return false;         }           if (strlen($known_string) != strlen($user_string)) {             return false;         }           for ($i = 0; $i < strlen($known_string); $i++) {             $result |= (ord($known_string[$i]) ^ ord($user_string[$i]));         }           return 0 === $result;     } }
```

We would find a solution it together! If you are not comfortable installing patches on your own, check out

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
