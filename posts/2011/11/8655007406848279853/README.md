# Find Sizes of SubDirectories In One Command on Linux

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-28T08:00:00.001-08:00
- **Last updated:** 2011-11-28T08:00:21.260-08:00
- **Labels:** LINUX
- **Original article:** [https://honeyvig.blogspot.com/2011/11/find-sizes-of-subdirectories-in-one.html](https://honeyvig.blogspot.com/2011/11/find-sizes-of-subdirectories-in-one.html)
- **Blogger post ID:** `8655007406848279853`

---

Today, I was running out of disk space on my laptop; not quite  unusual to happen. However, with this situation of out of disk, I had to  get rid of the directories or files which are using most space and I no  longer need.

Now, I can easily find the size of folder by issuing ‘du -skh  ’. But this gets tedious if you have 50 folders in  one directory. I didn’t want to run same command fifty times. So, I had  two options :

- Write a script

- Or find a command to take care of this situation

A one line command is way better than script any time for me. So, I cooked up an easy to use command:

find * -maxdepth 1 -exec du -skh {} \;

This one line command gave me the size and filename/foldername besides it. Exactly what I wanted. Hope this helps you!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
