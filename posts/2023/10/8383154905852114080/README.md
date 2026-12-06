# How to Get the List of Installed Magento Patches

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-05T06:01:00.000-07:00
- **Last updated:** 2025-10-25T06:02:44.969-07:00
- **Labels:** github, Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2023/10/how-to-get-list-of-installed-magento.html](https://honeyvig.blogspot.com/2023/10/how-to-get-list-of-installed-magento.html)
- **Blogger post ID:** `8383154905852114080`

---

Just as the recent patch release [Magento SUPEE 11346](https://meetanshi.com/blog/install-magento-supee-11346/), Magento keeps on releasing security patches for protection against [vulnerabilities](https://www.google.com/search?ved=1t:260882&q=Magento+vulnerabilities&bbid=9165069509664255576&bpid=8383154905852114080) and potential [attacks](https://www.google.com/search?ved=1t:260882&q=Magento+security+attacks&bbid=9165069509664255576&bpid=8383154905852114080).

Magento
 store owners find it difficult to keep the track of which patches are
already installed in their store. Also, it’s required to double check
Magento patches are installed successfully. There are two methods to get
 the list of installed Magento patches.

- Using magereport.com

- Via applied.patches.list file

Both methods are listed below to select to check which Magento patches are installed in your website.

## Check for Installed Magento Patches Using Magereport

[magereport.com](https://www.magereport.com/) is
 a great resource that provides the ability to run the test on Magento
websites for vulnerabilities and gives an overview of which patches have
 been installed and the certainty of proper installation.

## Get  Installed Magento Patches using Applied.patches.list File

There
 are commands which can give the details about the [SUPEE patches](https://www.google.com/search?ved=1t:260882&q=Magento+SUPEE+patches&bbid=9165069509664255576&bpid=8383154905852114080)
installed in your store. All patches that were installed without any
errors are logged into **`[app/etc/applied.patches.list](https://www.google.com/search?ved=1t:260882&q=Magento+app/etc/applied.patches.list+file&bbid=9165069509664255576&bpid=8383154905852114080)`** file. Open this file in any text editor to find out all installed patches and files that were customized in the process.

    ![Applied Patches List File](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/07/applied-patches-list-file-png.webp?bwp)

### Commands to List Installed Magento Patches

- To get the list of security patches installed

```text
`$ grep -F '|' app/etc/applied.patches.list|cut -f 2 -d'|'`
```

2. To get the list of security patches installed along with its dates of installation:

```text
`$ grep -F '|' app/etc/applied.patches.list|cut -f 2,1 -d'|'`
```

Run the above commands and you’ll get the required information. This method only works if you have patched Magento using [SSH](https://www.google.com/search?ved=1t:260882&q=SSH+Magento&bbid=9165069509664255576&bpid=8383154905852114080).

You may also try this [module](https://github.com/philwinkle/Philwinkle_AppliedPatches) to see a list of all applied Magento patches from the Magento admin panel!

With the [Magento 1 end of life](https://www.google.com/search?ved=1t:260882&q=Magento+1+end+of+life&bbid=9165069509664255576&bpid=8383154905852114080), it is strongly recommended to migrate to the latest [Magento 2.4.8](https://meetanshi.com/blog/magento-2-4-8/) rather than installing Magento SUPEE patches

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
