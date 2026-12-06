# Solved: Magento 2 Add to Cart Button Not Working

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T05:23:00.000-07:00
- **Last updated:** 2025-10-25T05:23:28.228-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/solved-magento-2-add-to-cart-button-not.html](https://honeyvig.blogspot.com/2025/10/solved-magento-2-add-to-cart-button-not.html)
- **Blogger post ID:** `1411801495052166507`

---

Its
 been almost two years now since [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=1411801495052166507) has been released, and it’s
getting better with each day due to the contributions from the
developers all over the world. However, there are certain issues you may
 face while working with Magento 2. One of them is “***Magento 2*** ***Add to Cart button not working***“.

There
 are many reasons for add to cart not working or stopped working. Some
of them are [infinite redirection loop](https://www.google.com/search?ved=1t:260882&q=infinite+redirection+loop+cause&bbid=9165069509664255576&bpid=1411801495052166507), [3rd party extension conflicts](https://www.google.com/search?ved=1t:260882&q=Magento+2+3rd+party+extension+conflicts&bbid=9165069509664255576&bpid=1411801495052166507),
[form_key mismatch](https://www.google.com/search?ved=1t:260882&q=Magento+2+form_key+mismatch&bbid=9165069509664255576&bpid=1411801495052166507) etc.

## Magento 2 Add to Cart button not working on Home page

Most
 of the time, the issue arises due to change in custom theme, adding
custom CSS, adding products to cart from home page and refreshing the
page doesn’t add the product to cart.

Such a situation arises when there’s something wrong in the cache.

Follow the below steps to solve the issue:

1. Login to Magento 2 backend.

2. Go to **System > [Cache Management](https://www.google.com/search?ved=1t:260882&q=Magento+2+Cache+Management&bbid=9165069509664255576&bpid=1411801495052166507)** and select all of the caching options built in your Magento 2.

3. In the drop-down, select **Enable **and then click on **Submit**.

    ![enabling cache types](https://berqwp-cdn.sfo3.cdn.digitaloceanspaces.com/cache/meetanshi.com/blog/wp-content/uploads/2018/06/enabling-cache-1024x668-png.webp?bwp)

And you’re done!

## Magento 2 Add to Cart button not working on the Categories and Product Page

When
 a user adds a product to cart from categories or product page, he/she
is redirected to the checkout page with an empty cart. This happens
because of the domain change as Magento 2 stores root URL in the third
path without affecting the first version.

To resolve the issue, you need to run additional [SQL query](https://www.google.com/search?ved=1t:260882&q=SQL+query+tutorial&bbid=9165069509664255576&bpid=1411801495052166507):

```text
UPDATE [core_config_data](https://www.google.com/search?ved=1t:260882&q=Magento+2+core_config_data+table&bbid=9165069509664255576&bpid=1411801495052166507) SET value = REPLACE(value, '<old root URL or domain>', '<new root URL or domain>') WHERE path = '[design/head/includes](https://www.google.com/search?ved=1t:260882&q=Magento+2+design/head/includes&bbid=9165069509664255576&bpid=1411801495052166507)';
```

Moreover, delete the cache using the following command:

```text
`rm -rf var/cache/*`
```

Now that you have the solution, don’t let such small issues stop your live Magento 2 store work well. ?

Happy Coding!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
