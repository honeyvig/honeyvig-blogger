# How to Display the Most Popular Content in Your WordPress Sidebar

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-05-13T23:06:00.000-07:00
- **Last updated:** 2014-10-03T08:47:54.147-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2011/05/how-to-display-most-popular-content-in.html](https://honeyvig.blogspot.com/2011/05/how-to-display-most-popular-content-in.html)
- **Blogger post ID:** `6179234673853327259`

---

What is best way to keep your visitors entertained and make them stay longer on your blog? One way is to list the most popular content in your sidebar. The following code will display the top five posts with the most comments in your site. All you need to do is to paste the code below into your sidebar.php file and you are good to go.

```text
`
## Popular Posts:

< ?php $result = $wpdb->get_results ("SELECT comment_count,ID,post_title FROM $wpdb->posts ORDER BY comment_count DESC  LIMIT 0 , 5"); foreach ($result as $post) { setup_postdata($post); $postid = $post->ID; $title = $post->post_title; $commentcount = $post->comment_count; if ($commentcount != 0) { ?>

-  < ?php echo $title ?> {< ?php echo $commentcount ?>}

< ?php } } ?>

`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
