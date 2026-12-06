# How to remove all comments in a file

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-28T07:49:00.001-08:00
- **Last updated:** 2011-11-28T07:49:34.795-08:00
- **Labels:** LINUX, PHP, Tips
- **Original article:** [https://honeyvig.blogspot.com/2011/11/how-to-remove-all-comments-in-file.html](https://honeyvig.blogspot.com/2011/11/how-to-remove-all-comments-in-file.html)
- **Blogger post ID:** `4123612886567945615`

---

If you are ever stuck in situation where you want to remove all the  comments regardless of what they are in a source file. Here’s a small  command that you can issue in VIM. It is for pattern search and replace  using regex.

Open the file in VIM then

:g/\/\/.\+/s

Above command will look for anything after including the “//”  characters which is basically a comment in C, C++, php and several other  languages.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
