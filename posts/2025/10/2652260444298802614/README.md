# How to Install Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T05:21:00.000-07:00
- **Last updated:** 2025-10-25T05:21:17.859-07:00
- **Labels:** phpmagento, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-install-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-install-magento-2.html)
- **Blogger post ID:** `2652260444298802614`

---

If you are visiting this post that means you are on the stepping
stone in [E-commerce](https://www.google.com/search?ved=1t:260882&q=define+e-commerce&bbid=9165069509664255576&bpid=2652260444298802614) world! And, you have made the right choice to
select [Magento 2](https://meetanshi.com/blog/what-is-magento/) as the platform. I’ll guide you through the installation process of Magento 2.

Make sure you fulfill some basic [Magento 2.x system requirements](https://meetanshi.com/blog/magento-2-system-requirements/) prior to installing Magento 2. You can also [install Magento 2 via command line](https://meetanshi.com/blog/install-magento-2-4-via-command-line/).

There are three ways to install Magento 2:

## 1. Install Magento 2 from the Archive File

- Visit the [Magento Download Page](https://meetanshi.com/blog/download-magento/). Download the latest Magento 2 package from any of the archive types (zip, tar.gz, tar.bz2), with or without [sample data](https://www.google.com/search?ved=1t:260882&q=Magento+2+sample+data&bbid=9165069509664255576&bpid=2652260444298802614).

- Now upload the zip file to the server and extract it to Magento root directory.

- For [shared hosting](https://www.google.com/search?ved=1t:260882&q=shared+hosting+Magento+2&bbid=9165069509664255576&bpid=2652260444298802614) users, you can unzip or extract the package.

- For the [local server](https://www.google.com/search?ved=1t:260882&q=local+server+Magento+2&bbid=9165069509664255576&bpid=2652260444298802614), follow the commands below:

```text
`# File .tar.gz	 tar zxf   # File .zip unzip `
```

-  Run below command to add write permission for var, app/etc, pub folders.

```text
`chmod 777 -R var chmod 777 -R app/etc chmod 777 -R pub`
```

- Now run Magento setup wizard and finish installation process.

## 2. Install Magento 2 via composer

A composer is a tool for [dependency management in PHP](https://www.google.com/search?ved=1t:260882&q=dependency+management+in+PHP&bbid=9165069509664255576&bpid=2652260444298802614). To learn more about the composer, visit [https://getcomposer.org/doc/00-intro.md](https://getcomposer.org/doc/00-intro.md)

Similar to above method, Magento core code is stored under **/vendor** directory and updating is possible through Magento admin.

Collect your [authentication keys](https://www.google.com/search?ved=1t:260882&q=authentication+keys+Magento&bbid=9165069509664255576&bpid=2652260444298802614) from [here](https://account.magento.com/applications/customer/login/?client_id=10906dd964b2dcc6befafab4f567ce6b&redirect_uri=https%3A%2F%2Fcommercemarketplace.adobe.com%2Fsso%2Faccount%2FoauthCallback%2F&response_type=code&scope=adobe_profile&state=55011d65c95c04e2f66bb3d7bcbee8ec). Navigate to “[My Access Keys](https://www.google.com/search?ved=1t:260882&q=Magento+2+My+Access+Keys&bbid=9165069509664255576&bpid=2652260444298802614)”, enter a descriptive “Name” and generate a new set of keys.

Enter the following command in the terminal:

```text
`composer create-project --repository-url=https://repo.magento.com/ magento/project-community-edition`
```

Your
 public key is the username, and the private key is the password which
is needed to be entered after which the Magento 2 is ready to install.
Just go through the [Setup Wizard](https://www.google.com/search?ved=1t:260882&q=Magento+2+Setup+Wizard&bbid=9165069509664255576&bpid=2652260444298802614) and install it now.

That’s it for the installation of Magento 2 via composer without sample data.

Now
 I’ll show you how to install sample data. Navigate to Magento 2 root
directory through the terminal, and run the following command:

```text
`php bin/magento sampledata:deploy php bin/magento setup:upgrade`
```

When
 you run the above two commands, composer.json file will be updated and
the sample data will be installed. If you are asked to re-run the
Magento compile command, enter the following:

```text
`php bin/magento setup:di:compile`
```

Sit back and wait for some time while the command is being executed.

## 3. Install Magento 2 via Github

Follow the below steps:

- Clone [Magento 2 repo](https://www.google.com/search?ved=1t:260882&q=Magento+2+repo&bbid=9165069509664255576&bpid=2652260444298802614) from [github.com/magento/magento2](https://github.com/magento/magento2) or download a necessary release [github.com/magento/magento2/releases](https://github.com/magento/magento2/releases).

- Create a new empty directory.

- Run the following command:

```text
`git clone git@github.com:magento/magento2.git`
```

- Wait for the deployment to be finished.

- Enter the following command:

```text
`composer install`
```

Install
 Magento 2Example of the command that installs Magento 2. Check the
base-url, db-name, db-password, admin-email, and admin-password to match
 your local setup.

```text
`php -f bin/magento setup:install –base-url=<server-url> --backend-frontname=<admin-url-key> --db-host=<db-host-name> --db-name=<db- name> --db-user=<db-user-name> --db-password=<db-password> --admin-firstname=<admin-firstname> --admin-lastname=<admin-lastname> --admin-email=<admin-mail-id> --admin-user=<admin-user> --admin-password=<admin-password> --language=<your-locale-language> --currency=<default-currency> --timezone=<timezone> –use-rewrites=1`
```

- Open your browser and visit your local link

- Magento 2 is now installed!

To install Magento 2 via [Github](https://www.google.com/search?ved=1t:260882&q=Github&bbid=9165069509664255576&bpid=2652260444298802614) with sample data, follow the below steps:

- Go to the web root which is not Magento 2.

- Run the below command:

```text
`git clone git@github.com:magento/magento2-sample-data.git`
```

- Navigate to cloned Magento 2 directory.

- Run the below command:

```text
`php -f dev/tools/build-sample-data.php -- --ce-source="your Magento CE install dir"`
```

Symlinks to your Magento 2 installation are created.

- For [Linux machine](https://www.google.com/search?ved=1t:260882&q=Linux+machine&bbid=9165069509664255576&bpid=2652260444298802614), you need to set ownership and permissions:

```text
`chown -R :your web server group name find . -type d -exec chmod g+ws {} ;`
```

- Clear cache. Navigate to the Magento 2 var/ folder and run the below command:

```text
`rm -rf cache/* page_cache/* generation/*`
```

- To install the sample data, run the below commands:

```text
`php bin/magento setup:upgrade php bin/magento setup:di:compile`
```

So that was all about Magento 2 installation

You can always refer the [https://experienceleague.adobe.com/docs/commerce-operations/installation-guide/overview.html](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview)

Best wishes for your [online store](https://meetanshi.com/blog/start-online-business/) success with the help of latest [Magento 2.4.6](https://meetanshi.com/blog/magento-2-4-6-release/) features and security!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
