# Misunderstanding Markup: XHTML 2/HTML 5 Comic Strip

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-10-30T06:30:13.488-07:00
- **Last updated:** 2026-10-30T06:30:13.488-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/10/misunderstanding-markup-xhtml-2html-5.html](https://honeyvig.blogspot.com/2026/10/misunderstanding-markup-xhtml-2html-5.html)
- **Blogger post ID:** `2144498536017232517`

---

Since the official announcement of W3C to stop working on the development of XHTML 2 in the end of 2009 and increase resources on HTML 5 instead, there has been a lot of confusion and various debates about the “proper” markup language for modern and future web-development.

Now that the development of XHTML 2 is discontinued, should we stick to XHTML 1.0 or move forward to HTML 5 or better prefer the old HTML 4? Let’s set things straight once and for all. In this post we are trying to clear up the confusion, explain what is what and describe what markup language you can use for your web-sites. You can also [see the comic in the larger version](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg).

[![HTML 5 vs. XHTML 2](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/beb9040f-b419-480a-8727-b4791436a83e/part1.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg)

#

- 2 min read

- [Coding](https://www.smashingmagazine.com/category/coding),
[XHTML](https://www.smashingmagazine.com/category/xhtml),
[HTML5](https://www.smashingmagazine.com/category/html5),
[HTML](https://www.smashingmagazine.com/category/html)

- Share on [Twitter](https://TwItTeR.CoM/intent/tweet?text=Misunderstanding%20Markup%3a%20XHTML%202%2fHTML%205%20Comic%20Strip&url=https%3A%2F%2Fwww.smashingmagazine.com%2f2009%2f07%2fmisunderstanding-markup-xhtml-2-comic-strip%2f&via=smashingmag), [LinkedIn](https://data.smashing.services/ball?uri=//www.linkedin.com/shareArticle?url=https://www.smashingmagazine.com%2f2009%2f07%2fmisunderstanding-markup-xhtml-2-comic-strip%2f&title=Misunderstanding%20Markup%3a%20XHTML%202%2fHTML%205%20Comic%20Strip)

[![Brad Colbow](https://www.smashingmagazine.com/images/authors/brad-colbow.jpg)](https://www.smashingmagazine.com/author/brad-colbow/)

#### About The Author

Brad Colbow is a [web designer](https://colbowdesign.com/) living and working in Cleveland Ohio (USA). He is also the creator of the weekly web comic “[The Brads](https://www.bradcolbow.com/archive.php/)” about two web …
[More about
Brad ↬](https://www.smashingmagazine.com/author/brad-colbow/)

#### Email Newsletter

Your (smashing) email

*[Weekly tips on front-end & UX](https://www.smashingmagazine.com/the-smashing-newsletter/).
Trusted by 182,000+ folks.*

- [![Boost your skills online, with our friendly online workshops on front-end and design.](https://mcusercontent.com/16b832d9ad4b28edf261f34df/images/f92a1920-1806-97df-e3c3-228c96636a45.png)

*How To Measure UX and Design Impact, 8h video + UX training*](https://measure-ux.com)

- [![Boost your skills online, with our friendly online workshops on front-end and design.](https://files.smashing.media/partners/smashing/remi-parmentier.png)

*Building Modern HTML Emails with Rémi Parmentier*](https://smashingconf.com/online-workshops/workshops/html-email-remi-parmentier/)

- [![Boost your skills online, with our friendly online workshops on front-end and design.](https://files.smashing.media/partners/smashing/dark.png)

*Smart Interface Design Patterns, 45 lessons + UX training*](https://smart-interface-design-patterns.com)

- [![Netlify - Celebrating 10 million developers](https://files.smashing.media/partners/netlify/netlify-jan26.png)

*Celebrating 10 million developers*](https://ntl.fyi/3ZbIzAN)

- [![Boost your skills online, with our friendly online workshops on front-end and design.](https://files.smashing.media/partners/smashing/paul-boag.png)

*Designing Websites That Convert with Paul Boag*](https://smashingconf.com/online-workshops/workshops/converting-websites-paul-boag/)

Since the official announcement of W3C to stop working on the development of XHTML 2 in the end of 2009 and increase resources on HTML 5 instead, there has been a lot of confusion and various debates about the “proper” markup language for modern and future web-development.

Now that the development of XHTML 2 is discontinued, should we stick to XHTML 1.0 or move forward to HTML 5 or better prefer the old HTML 4? Let’s set things straight once and for all. In this post we are trying to clear up the confusion, explain what is what and describe what markup language you can use for your web-sites. You can also [see the comic in the larger version](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg).

[![HTML 5 vs. XHTML 2](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/beb9040f-b419-480a-8727-b4791436a83e/part1.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg)

Meet **[Smashing Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end, design & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. With Brad Frost, Stéph Walter and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

[![HTML 5 vs. XHTML 2](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7a2a8fa6-f9ca-4a9f-9159-30d48de02ec0/part2.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg)

[![HTML 5 vs. XHTML 2](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/de9fca00-be87-4a2d-a810-5665c2f5d6ec/part3.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg)

[![HTML 5 vs. XHTML 2](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/3bd8eb55-9191-475e-b41b-4c1f2d6a6035/part4.jpg)](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/33abfa66-b660-464a-8708-77f7f8994150/comic-960px.jpg)

### Links mentioned in the article 

- Link 1: [An Unofficial Q&A about the Discontinuation of the XHTML2 WG](https://hsivonen.iki.fi/xhtml2-html5-q-and-a/)

- Link 2: [In defense of web developers](https://www.zeldman.com/2009/07/07/in-defense-of-web-developers/)

- [Bruce’s Quote](https://html5doctor.com/html-5-xml-xhtml-5/)

-
### About the authors 

[Jeremy Keith](https://adactio.com/) is an Irish web developer living in Brighton, England where he works with the web consultancy firm [Clearleft](https://clearleft.com/). He has written two books, [DOM Scripting](https://domscripting.com/) and [Bulletproof Ajax](https://bulletproofajax.com/), but what he really wants to do is direct. His latest project is [Huffduffer](https://huffduffer.com/), a service for creating podcasts of found sounds. When he is not making websites, Jeremy plays bouzouki in the band [Salter Cane](https://saltercane.com/). His loony bun is fine benny lava.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
