# Power Tips For WordPress Template Developers

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-10-31T00:10:27.372-07:00
- **Last updated:** 2026-10-31T00:10:27.373-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/10/power-tips-for-wordpress-template.html](https://honeyvig.blogspot.com/2026/10/power-tips-for-wordpress-template.html)
- **Blogger post ID:** `5937770152799096760`

---

With its latest releases, WordPress has extended its potential well beyond blogging, moving toward an advanced, robust and very powerful content management solution. By default, WordPress delivers a very lightweight, minimal system that offers only basic functionalities. But where the WordPress core falls short, there are a wealth of plug-ins that extend its limitations.

Plug-ins often offer simple solutions, but they are not always elegant solutions: in particular, they can add a noticable overhead, e.g. if they offer more functionality than needed. In fact, some general and frequently needed WordPress-functionalities can be added to the engine without bloated plugins, using the software itself.

This article presents **8 tips for WordPress template developers that address common CMS implementation challenges**, with little to no plug-in dependence. These examples are written for WordPress 2.7+ and should also work in the latest WordPress-version.

## 1. Associating pages with post categories 

WordPress enables administrators to identify any page as the *posts page*: this is ideal for CMS implementations featuring a single news or blog feed. However, **WordPress provides no simple, out-of-the-box mechanism to configure a site with multiple, independent feeds**.

Here’s a common use case: a company wants a simple and casual blog, and a seperate and more formal feed for press releases *inside* their “About Us” section. Let’s list a few requirements mandated by a sample client seeking just that:

- At no point should these two feeds be displayed as one.

- Links to these feeds need to appear in page navigation.

- The Press Release page needs to have static, maintainable content above its feed.

- For SEO purposes, these feeds should have a page-like permalink structure: in other words, “mysite.com/*category*/press-releases” is unacceptable; the goal is “mysite.com/about-us/press-releases”.

![The proposed sitemap](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9c782e3d-9005-41f2-9abe-3bee57c24218/goalsitemap.gif)

As is often the case, there are several approaches one can take. Major considerations used to guage the best approach include the number of standalone feed pages (one, in this case: Press Releases) and the necessity for a “primary” feed requiring multiple category support. For this example, let us assume that “Our Blog” *does* need to behave like a full featured blog with categories.

### Preparing the site 

This approach to **“pages with single feeds” is built upon an association created between a *page* and a *post category***. The “primary” blog will simply be the “posts page” with a few template adjustments that will exclude posts from the “Press Releases” feed. To meet the SEO requirement for a logical and consistent URL structure, we will need to carefully configure and set permalinks.

- In the “Reading” settings, ensure that the “Front page displays” option is set to “A static page”, and that the “Posts page” is set to “Our Blog”.

- In the “Permalinks” settings for WordPress, ensure that “Custom Structure” is selected. The structure should be: **/%category%/%postname%/**.

- In the page list, identify the the permalink (or slug) for the “About Us” page (using our example sitemap: let’s say “about-us”). Identify the slug for the Press Releases page (“press-releases”).

- Two corresponding categories must be added: an “About Us” category with a matching permalink (“about-us”), and a “Press Releases” category with a matching permalink (“press-releases”) and its parent category set to “About Us”.

- Create a post in the “Press Releases” category for testing purposes.

![The proposed sitemap](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/81071056-5827-46bc-861c-067220b9b92b/wp-cat-config.gif)

### Excluding a category from the blog page 

To exclude a category from the main blog page (which shows all posts across categories), the post query used for the [blog page template](https://codex.wordpress.org/Template_Hierarchy#Home_Page_display) must be modified.

The WordPress codex [outlines the solution](https://codex.wordpress.org/Template_Tags/query_posts#Exclude_Categories_From_Your_Home_Page). Simply identify the category ID for the “Press Releases” category (hovering the mouse over the category name in the admin panel and looking at the URL in the status bar is an easy way to find the ID - let’s use 5 for the example), and insert the following code above the post loop:

```text
`query_posts("cat=-5");`
```

Copy

Note that many templates also include a list of categories in the sidebar, recent post lists, and other components that may not exclude posts from the “press releases” category. These will also need to be modified to exclude the category; this is easily supported by most WordPress calls.

### Enabling the individual feed page 

The feed page will require a [custom page template](https://codex.wordpress.org/Pages#Creating_Your_Own_Page_Templates). For this example, we named the template “Press Release Feed”, and used the generic “page.php” template as a starting point (copying it and renaming it “page_press.php”).

```text
`.$category[0]->cat_ID);`
```

Copy

Note that there is one significant downside to this approach – only some category can be passed to the list categories function. So if a post is assigned to multiple categories, only the first category will be highlighted. However, if a site has distinct categories (say a news feed and an editorial feed), this can help a template developer treat the category more like a page navigation item.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
