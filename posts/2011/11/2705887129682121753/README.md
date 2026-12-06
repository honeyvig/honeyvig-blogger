# !important CSS Declarations: How and When to Use Them

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-09T07:46:00.000-08:00
- **Last updated:** 2011-11-09T07:46:57.528-08:00
- **Labels:** CSS, Essentials
- **Original article:** [https://honeyvig.blogspot.com/2011/11/important-css-declarations-how-and-when.html](https://honeyvig.blogspot.com/2011/11/important-css-declarations-how-and-when.html)
- **Blogger post ID:** `2705887129682121753`

---

When the [CSS1 specification](http://www.w3.org/TR/REC-CSS1-961217) was drafted in the mid to late 90s, it introduced `!important`  declarations that would help developers and users easily override  normal specificity when making changes to their stylesheets. For the  most part, `!important` declarations have remained the same,  with only one change in CSS2.1 and nothing new added or altered in the  CSS3 spec in connection with this unique declaration.

![Adding !important in Developer Tools](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/overriding-styles-2.jpg)

Let’s take a look at **what exactly these kinds of declarations are all about**, and when, if ever, you should use them.

[**Editor's note**: A must-have for professional Web designers and developers: *The Printed Smashing Books Bundle* is full of practical insight for your daily work.  [Get the bundle right away](http://auslieferung.commindo-media-ressourcen.de/www/delivery/ck.php?oaparams=2__bannerid=2863__zoneid=68__OXLCA=1__cb=98c1448ccd__oadest=https%3A%2F%2Fshop.smashingmagazine.com%2Fprinted-book-bundle.html%3Fpk_campaign%3Dsmashing_books-bundle%26pk_kwd%3Dsm-ta-02)!]

![Article image](http://auslieferung.commindo-media-ressourcen.de/www/delivery/lg.php?bannerid=2863&campaignid=1018&zoneid=68&loc=1&referer=http%3A%2F%2Fcoding.smashingmagazine.com%2F2010%2F11%2F02%2Fthe-important-css-declaration-how-and-when-to-use-it%2F&cb=98c1448ccd)

### A Brief Primer on the Cascade

Before we get into `!important` declarations and exactly  how they work, let’s give this discussion a bit of context. In the past,  Smashing Magazine has covered [CSS specificity](http://www.smashingmagazine.com/2010/04/07/css-specificity-and-inheritance/)  in-depth, so please take a look at that article if you want a detailed  discussion on the CSS cascade and how specificity ties in.

Below is a basic outline of how any given CSS-styled document will  decide how much weight to give to different styles it encounters. This  is a general summary of [the cascade](http://www.w3.org/TR/CSS21/cascade.html#cascade) as discussed in the spec:

- Find all declarations that apply to the element and property

- Apply the styling to the element based on importance and origin  using the following order, with the first item in the list having the  least weight:

- Declarations from the user agent

- Declarations from the user

- Declarations from the author

- Declarations from the author with `!important` added

- Declarations from the user with `!important` added

- Apply styling based on specificity, with the more specific selector “winning” over more general ones

- Apply styling based on the order in which they appear in the stylesheet (i.e., in the event of a tie, last one “wins”)

With that basic outline, you can probably already see how `!important` declarations weigh in, and what role they play in the cascade. Let’s look at `!important` in more detail.

### Syntax and Description

An `!important` declaration provides a way for a stylesheet author to give a CSS value **more weight**  than it naturally has. It should be noted here that the phrase  “!important declaration” is a reference to an entire CSS declaration,  including property and value, with `!important` added (thanks to [Brad Czerniak](http://www.smashingmagazine.com/2010/11/02/the-important-css-declaration-how-and-when-to-use-it/#comment-491663) for pointing out this discrepancy). Here is a simple code example that clearly illustrates how `!important` affects the natural way that styles are applied:

`1``#example {`

`2``    ``font-size``: ``14px` `!important``;`

`3``}`

`4`

`5``#container #example {`

`6``    ``font-size``: ``10px``;`

`7``}`

In the above code sample, the element with the id of “example” will have text sized at 14px, due to the addition of `!important`.

Without the use of `!important`, there are two reasons why  the second declaration block should naturally have more weight than the  first: The second block is later in the stylesheet (i.e. it’s listed  second). Also, the second block has more specificity (`#container` followed by `#example` instead of just `#example`). But with the inclusion of `!important`, the first `font-size` rule now has more weight.

Some things to note about `!important` declarations:

- When `!important` was first introduced [in CSS1](http://www.w3.org/TR/REC-CSS1-961217#important), an author rule with an `!important` declaration held more weight than a user rule with an `!important` declaration; to improve accessibility, this [was reversed in CSS2](http://www.w3.org/TR/CSS2/cascade.html#important-rules)

- If `!important` is used on a shorthand property, this adds “importance” to all the sub-properties that the shorthand property represents

- The `!important` keyword (or statement) must be placed at  the end of the line, immediately before the semicolon, otherwise it  will have no effect (although a space before the semicolon won’t break  it)

- If for some particular reason you have to write the same property twice in the same declaration block, then add `!important`  to the end of the first one, the first one will have more weight in  every browser except IE6 (this works as an IE6-only hack, but doesn’t  invalidate your CSS)

- In IE6 and IE7, if you use a different word in place of `!important` (like `!hotdog`), the CSS rule will still be given extra weight, while other browsers will ignore it

### When Should !important Be Used?

As with any technique, there are pros and cons depending on the  circumstances. So when should it be used, if ever? Here’s my subjective  overview of potential valid uses.

#### Never

`!important` declarations **should not be used unless they are absolutely necessary** after all other avenues have been exhausted. If you use `!important`  out of laziness, to avoid proper debugging, or to rush a project to  completion, then you’re abusing it, and you (or those that inherit your  projects) will suffer the consequences.

If you include it even sparingly in your stylesheets, you will soon  find that certain parts of your stylesheet will be harder to maintain.  As discussed above, CSS property importance happens naturally through  the cascade and specificity. When you use `!important`, **you’re disrupting the natural flow** of your rules, giving more weight to rules that are undeserving of such weight.

If you never use `!important`, then that’s a sign that you understand CSS and give proper forethought to your code before writing it.

That being said, the old adage “never say never” would certainly apply here. So below are some legitimate uses for `!important`.

#### To Aid or Test Accessibility

As mentioned, user stylesheets can include `!important` declarations, allowing **users with special needs** to give weight to specific CSS rules that will aid their ability to read and access content.

A special needs user can add `!important` to typographic properties like `font-size` to make text larger, or to color-related rules in order to increase the contrast of web pages.

In the screen grab below, Smashing Magazine’s home page is shown with  a user-defined stylesheet overriding the normal text size, which can be  done using Firefox’s Developer Toolbar:

![User Style Sheet Added to Smashing Magazine](http://coding.smashingmagazine.com/wp-content/uploads/2010/11/screen-grab-below1.jpg)

In this case, the text size was adjustable without using `!important`,  because a user-defined stylesheet will override an author stylesheet  regardless of specificity. If, however, the text size for body copy was  set in the author stylesheet using an `!important`  declaration, the user stylesheet could not override the text-size  setting, even with a more specific selector. The inclusion of `!important` resolves this problem and **keeps the adjustability of text size within the user’s power**, even if the author has abused `!important`.

#### To Temporarily Fix an Urgent Problem

There will be times when something bugs out in your CSS on a live  client site, and you need to apply a fix very quickly. In most cases,  you should be able to use Firebug or another developer tool to track  down the CSS code that needs to be fixed. But if the problem is  occurring on IE6 or another browser that doesn’t have access to  debugging tools, you may need to do a quick fix using `!important`.

After you move the temporary fix to production (thus making the  client happy), you can work on fixing the issue locally using a more  maintainable method that doesn’t muck up the cascade. When you’ve  figured out a better solution, you can add it to the project and remove `!important` — and the client will be none the wiser.

#### To Override Styles Within Firebug or Another Developer Tool

Inspecting an element in Firebug or Chrome’s developer tools allows  you to edit styles on the fly, to test things out, debug, and so on —  without affecting the real stylesheet. Take a look at the screen grab  below, showing some of Smashing Magazine’s styles in Chrome’s developer  tools:

![Overriding Styles in Chrome's Developer Tools](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/overriding-styles.jpg)

The highlighted background **style rule has a line through it**,  indicating that this rule has been overridden by a later rule. In order  to reapply this rule, you could find the later rule and disable it. You  could alternatively edit the selector to make it more specific, but  this would give the entire declaration block more specificity, which  might not be desired.

`!important` could be added to a single line to give  weight back to the overridden rule, thus allowing you to test or debug a  CSS issue without making major changes to your actual stylesheet until  you resolve the issue.

Here’s the same style rule with `!important` added. You’ll notice the line-through is now gone, because **this rule now has more weight** than the rule that was previously overriding it:

![Adding !important in Developer Tools](http://coding.smashingmagazine.com/wp-content/uploads/2010/10/overriding-styles-2.jpg)

#### To Override Inline Styles in User-Generated Content

One frustrating aspect of CSS development is when user-generated  content includes inline styles, as would occur with some WYSIWYG editors  in CMSs. In the CSS cascade, **inline styles will override regular styles**,  so any undesirable element styling that occurs through generated  content will be difficult, if not impossible, to change using customary  CSS rules. You can circumvent this problem using an `!important` declaration, because a CSS rule with `!important` in an author stylesheet will override inline CSS.

#### For Print Stylesheets

Although this wouldn’t be necessary in all cases, and might be  discouraged in some cases for the same reasons mentioned earlier, you  could add `!important` declarations to your print-only stylesheets to help override specific styles without having to repeat selector specificity.

#### For Uniquely-Designed Blog Posts

If you’ve dabbled in [uniquely-designed blog posts](http://www.smashingmagazine.com/the-death-of-the-blog-post/) (many designers [take issue](http://www.alistapart.com/articles/art-direction-and-design/) with using “art direction” for this technique, and rightly so), as showcased on [Heart Directed](http://heartdirected.com/),  you’ll know that such an undertaking requires each separately-designed  article to have its own stylesheet, or else you need to use inline  styles. You can give an individual page its own styles using the code  presented [in this post](http://digwp.com/2010/02/custom-css-per-post/) on the Digging Into WordPress blog.

The use of `!important` could come in handy in such an  instance, allowing you to easily override the default styles in order to  create a unique experience for a single blog post or page on your site,  without having to worry about natural CSS specificity.

### Conclusion

`!important` declarations are best reserved for special  needs and users who want to make web content more accessible by easily  overriding default user agent or author stylesheets. So you should do  your best to give your CSS proper forethought and **avoid using `!important` wherever possible**. Even in many of the uses described above, the inclusion of `!important` is not always necessary.

Nonetheless, `!important` is valid CSS. You might inherit a  project wherein the previous developers used it, or you might have to  patch something up quickly — so it could come in handy. It’s certainly  beneficial to understand it better and be prepared to use it should the  need arise.

Do you ever use `!important` in your stylesheets? When do you do so? Are there any other circumstances you can think of that would require its use?

### Further Resources

- [!important rules in the CSS2.1 spec](http://www.w3.org/TR/CSS2/cascade.html#important-rules)

- [!important Declarations on SitePoint’s CSS Reference](http://reference.sitepoint.com/css/importantdeclarations)

- [CSS Specificity And Inheritance on Smashing Magazine](http://www.smashingmagazine.com/2010/04/07/css-specificity-and-inheritance/)

- [Everything You Need to Know About !important CSS Declarations](http://www.impressivewebs.com/everything-you-need-to-know-about-the-important-css-declaration/)

- [What are the implications of using “!important” in CSS?](http://stackoverflow.com/questions/3706819/what-are-the-implications-of-using-important-in-css/)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
