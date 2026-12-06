# Create a “Share on Facebook” Button for Your WordPress Blog

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-05-13T23:11:00.001-07:00
- **Last updated:** 2011-05-13T23:11:41.028-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2011/05/create-share-on-facebook-button-for.html](https://honeyvig.blogspot.com/2011/05/create-share-on-facebook-button-for.html)
- **Blogger post ID:** `7828172482516931713`

---

I will show you how you can add a “Share on Facebook” button in your WordPress blog to bring in more visitors. This is very simple, just like the Twitter button tutorial.

Open your single post file (single.php) file from your theme directory and insert the following code within the loop:

```text
`[Share on Facebook](http://www.facebook.com/sharer.php?u=%3C?php%20the_permalink();?%3E&t=%3C%20?php%20the_title();%20?%3E)`
```
To make things more interesting, you can use getTinyUrl() function to send a short URL to Facebook:

```text
`< ?php $turl = getTinyUrl(get_permalink($post->ID)); ?>
[Share on Facebook](http://www.facebook.com/sharer.php?u=%3C?php%20echo%20$turl;?%3E&t=%3C%20?php%20the_title();%20?%3E)`
```
That’s it! Now your readers will able to share your posts in their Facebook. This is a great way to boost your site’s traffic!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
