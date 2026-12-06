# How to generate a patch?

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-28T07:42:00.001-08:00
- **Last updated:** 2011-11-28T07:42:50.616-08:00
- **Labels:** LINUX, patch, source
- **Original article:** [https://honeyvig.blogspot.com/2011/11/how-to-generate-patch.html](https://honeyvig.blogspot.com/2011/11/how-to-generate-patch.html)
- **Blogger post ID:** `2091662086308668254`

---

To generate a patch for your modified code. All you have to do is  generate a diff between original and modified source files using the  following command and save the output to the patch file.

diff -rup /home/honey/unmodified_source.c /home/ketan/modified_source.c > patch.source.c

Now to apply patch to the original unmodified source. Use the  following command from the appropriate location (/home/ketan) in our  example.

patch -p0 < patch.source.c

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
