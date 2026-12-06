# How to Create New Admin User in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T05:24:00.000-07:00
- **Last updated:** 2025-10-27T05:24:04.723-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-create-new-admin-user-in-magento.html](https://honeyvig.blogspot.com/2025/10/how-to-create-new-admin-user-in-magento.html)
- **Blogger post ID:** `7815900193662613686`

---

Sometimes,
 Magento 2 store is managed by multiple people. There may be the
requirement when all the [store managers](https://www.google.com/search?ved=1t:260882&q=store+manager+responsibilities&bbid=9165069509664255576&bpid=7815900193662613686) don’t need the full rights or
the store owner may need to limit access to managers based on their
responsibilities. Also, there is the time when you require providing the
 [temporary access](https://www.google.com/search?ved=1t:260882&q=grant+temporary+access&bbid=9165069509664255576&bpid=7815900193662613686) to your store. It’s when you require to create new
[admin user](https://www.google.com/search?ved=1t:260882&q=define+admin+user&bbid=9165069509664255576&bpid=7815900193662613686) in Magento 2.

Creating multiple admin users
simplify the store’s administration and management. Each admin plays a
unique role in the store’s functioning. After done with this in[Magento 2 create admin menu](https://meetanshi.com/blog/create-admin-menu-in-magento-2/) which will help you access any custom page in the admin panel.

Losing [admin passwords](https://www.google.com/search?ved=1t:260882&q=admin+password+security&bbid=9165069509664255576&bpid=7815900193662613686) is also a possibility when these methods will be useful to you!

## Methods to Create New Admin User in Magento 2:

## 1. Using the Command Line

Launch
 the [SSH terminal](https://www.google.com/search?ved=1t:260882&q=what+is+SSH+terminal&bbid=9165069509664255576&bpid=7815900193662613686) and connect to your Magento 2 store. Go to the root
directory of your Magento 2 store and run the below command:

```text
php bin/magento admin:user:create --admin-user=admin --admin-password=admin123 --admin-email=test@meetanshi.com --admin-firstname=the --admin-lastname=meetanshi
```

When the execution of the command is completed, the success message is displayed.

## 2.  Using the Admin Panel

- Login to admin panel and navigate to **System -> All Users.**

- On clicking **[Add New User](https://www.google.com/search?ved=1t:260882&q=Magento+2+Add+New+User&bbid=9165069509664255576&bpid=7815900193662613686), **you’ll land on the user information tab, where account information is to be filled.

    ![1_added-users](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/09/1_added-users-png.webp?bwp)

- Activate the account and input the password.

    ![2_Add-new-user](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/09/2_Add-new-user-png.webp?bwp)

- Assign the [user role](https://www.google.com/search?ved=1t:260882&q=Magento+2+user+roles&bbid=9165069509664255576&bpid=7815900193662613686) as per your requirement as shown below.

    ![3_User-role](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/09/3_User-role-png.webp?bwp)

- Save the user and its done!

Hopefully, you’d get the solution you’re looking for!

Thank You!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
