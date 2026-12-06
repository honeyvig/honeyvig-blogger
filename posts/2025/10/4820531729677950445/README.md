# How to Uninstall and Remove a Magento 2 Extension

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T03:54:00.000-07:00
- **Last updated:** 2025-10-25T03:54:33.021-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-uninstall-and-remove-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-uninstall-and-remove-magento-2.html)
- **Blogger post ID:** `4820531729677950445`

---

Once you [install Magento 2](https://meetanshi.com/blog/install-magento-2/), usually you require to install [Magento 2 extensions](https://meetanshi.com/magento-2-extensions.html) to
 build a fully functional store. As the time and website grow, you
realize that some of the extensions are not best-fit or some forfeit
their usefulness or their functionality is no longer required or you
require reinstallation, it’s time when you want to ***[uninstall and remove a Magento 2 extension](https://www.google.com/search?ved=1t:260882&q=how+to+uninstall+Magento+2+extension&bbid=9165069509664255576&bpid=4820531729677950445)***.

Moreover,
 when there are a large number of extensions in Magento 2 store, it
affects various factors adversely, although offering its functionality.
Such factors are the increase in loading time, conflictions occurring
between two extensions, [SQL errors](https://www.google.com/search?ved=1t:260882&q=SQL+errors+explained&bbid=9165069509664255576&bpid=4820531729677950445) due to third-party extensions. Due to
 these reasons, you may require to uninstall a Magento 2 extension.

Also, you may want to remove a module that offers the same functionality as an already installed extension.

A
 large number of extensions also results in the complexity of store
structure. Isn’t this enough reason to remove the unwanted extensions?
Let’s see how the process can be done.

Uninstalling an
extension should be a simple task but not always. They leave behind data
 in a number of places in the database which occupy unnecessary space
and affects the store’s performance. Today, I have come up with 2
methods to uninstall and remove a Magento 2 extension.

The extension uninstallation method depends on its installation process.

## Method 1: Uninstall and Remove a Magento 2 Extension Manually

**Step 1:** Connect via SSH to the root of your Magento installation (the folder that has the app folder in it)** **and** go through** the list of all extensions including their enable/disable status

```text
`php bin/magento module:status`
```

**Step 2:**  Disable the extension by executing the given commands:

```text
`php bin/magento module:disable <ExtensionProvider_ExtensionName> --clear-static-content php bin/magento setup:upgrade`
```

**Step 3:** Remove the extension files

```text
`cd app/code/<ExtensionProvider>/ rm -rf <ExtensionName>`
```

**Note:** Don’t
 make the mistake to remove the shared extension from a common vendor.
You may end up deleting the dependency pack that serves as a base for
all their extensions.

**Example:** Suppose you
are using [Magento 2 Flat Rate Shipping Extension](https://www.google.com/search?ved=1t:260882&q=Magento+2+Flat+Rate+Shipping+Extension&bbid=9165069509664255576&bpid=4820531729677950445) by [Meetanshi](https://www.google.com/search?ved=1t:260882&q=Meetanshi&bbid=9165069509664255576&bpid=4820531729677950445) and you
want to uninstall it and remove all associated files:

```text
`php bin/magento module:disable [Meetanshi_Flatshipping](https://www.google.com/search?ved=1t:260882&q=Meetanshi+Flatshipping+extension&bbid=9165069509664255576&bpid=4820531729677950445) --clear-static-content php bin/magento setup:upgrade cd app/code/Meetanshi/ rm -rf Flatshipping`
```

## Method 2: Composer Uninstallation Method

**Step 1: **Connect via SSH to the root of your Magento installation (the folder that has the app folder in it)** **and** **check the list of all modules including their enable/disable status

```text
`php bin/magento module:status`
```

**Step 2:** Disable the module by executing the given commands:

```text
`php bin/magento module:disable <ExtensionProvider_ExtensionName> --clear-static-content php bin/magento setup:upgrade composer remove VendorName/VendorExtensionRepository`
```

- You can find the exact match for ExtensionProvider and ExtensionName in composer.json file associated with the module.

- Also, you can get VendorName and VendorExtension in **composer.json** file associated with the **extension.or** under yourmagentoinstallation**/com/vendor/<VendorName>/<VendorExtension>**

- If you are asked for composer username and password while the uninstallation process, navigate to **var/composer_home/auth.json**.

**Example:** Let’s
 take the example of the same extension for this method as well. First
of all, disable the extension, run the setup upgrade and finally remove
the files via composer:

```text
`php bin/magento module:disable Meetanshi_Flatshipping --clear-static-content composer remove meetanshi/m2-meetanshi-flatshipping php bin/magento setup:upgrade`
```

**Note: **Along
 with removing the extension, you would want to remove the extension
attribute or product attribute that might be created. If so, remove the
extension attribute from the table with this method:

go to [phpmyadmin](https://www.google.com/search?ved=1t:260882&q=phpmyadmin&bbid=9165069509664255576&bpid=4820531729677950445) -> search table “[eav_attribute](https://www.google.com/search?ved=1t:260882&q=eav_attribute+Magento+2&bbid=9165069509664255576&bpid=4820531729677950445)”
and remove that extension attribute from the table

I have tried to present the easy ways to uninstall a Magento 2 module.

Also, you can always follow the [Magento DevDoc to uninstall modules](https://developer.adobe.com/commerce/docs/).

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
