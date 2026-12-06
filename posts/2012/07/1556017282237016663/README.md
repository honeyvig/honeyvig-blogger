# How to fix "System.NullReferenceException: Object reference not set to an instance of an object. at Microsoft.SharePoint.SPField.GetTypeOrBaseTypeIfTypeIsInvalid" ?

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-07-22T08:22:00.001-07:00
- **Last updated:** 2012-07-22T08:22:31.682-07:00
- **Labels:** exception, sharepoint 2010 error
- **Original article:** [https://honeyvig.blogspot.com/2012/07/how-to-fix-systemnullreferenceexception.html](https://honeyvig.blogspot.com/2012/07/how-to-fix-systemnullreferenceexception.html)
- **Blogger post ID:** `1556017282237016663`

---

**What?**

I suddenly started to see an exception "An unexpected error has
occurred" in our SharePoint 2010 site when I tried to access the site's
landing page.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjyGXVP2N3FfZ9HId_Sv6EJ6nw_mgwLngJzte2Ck3aN0ZOtZQM8D3MmxbWZCommqUKjAX8ypJkHvsWq4J52OgiKWOuuEIdiPeFLAQUrBdCIE5VaybIfYmiEuLLAhJwFYJOIEKAFt2UQo9o/s400/Exception.PNG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjyGXVP2N3FfZ9HId_Sv6EJ6nw_mgwLngJzte2Ck3aN0ZOtZQM8D3MmxbWZCommqUKjAX8ypJkHvsWq4J52OgiKWOuuEIdiPeFLAQUrBdCIE5VaybIfYmiEuLLAhJwFYJOIEKAFt2UQo9o/s1600/Exception.PNG)

After digging through the logs, the exception actually is:

"System.NullReferenceException:
 Object reference not set to an instance of an object. at
Microsoft.SharePoint.SPField.GetTypeOrBaseTypeIfTypeIsInvalid"

Google has returned no results for this unique exception.

The same exception has shown up on every page in the root site. All the sub-sites were doing fine.

**Why?**

It is obvious that this exception is specific to one site's pages library. All the pages in other sub-sites are working fine.

**How?**

I went into the pages library settings and then found that there are number of invalid fields.

I have also seen a strange link that appeared next to each invalid field that says "Delete this invalid field".

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjFUz3hMbzJtNWrx_fx6EBL8S1J0fNrpEZl2KJZXwHO9WxiD-YTmVGIbmNTbv3uQKBOU-NaG6e4ST9XjfFU7n_nNBP6_a_s-Y2cCkaomwcqlyqNUnVITJFVWpjShIjJcGtc-Mesu8cv0Bo/s640/Delete+This+invalid+field.PNG)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjFUz3hMbzJtNWrx_fx6EBL8S1J0fNrpEZl2KJZXwHO9WxiD-YTmVGIbmNTbv3uQKBOU-NaG6e4ST9XjfFU7n_nNBP6_a_s-Y2cCkaomwcqlyqNUnVITJFVWpjShIjJcGtc-Mesu8cv0Bo/s1600/Delete+This+invalid+field.PNG)

I went ahead and deleted all the invalid fields and woohoo all the pages in the root site are back and working properly.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
