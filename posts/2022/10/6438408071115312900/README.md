# MySQL server is running with the –secure-file-priv [SOLVED]

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-22T04:04:00.000-07:00
- **Last updated:** 2022-10-22T04:04:00.477-07:00
- **Labels:** MySQL
- **Original article:** [https://honeyvig.blogspot.com/2022/10/mysql-server-is-running-with-secure.html](https://honeyvig.blogspot.com/2022/10/mysql-server-is-running-with-secure.html)
- **Blogger post ID:** `6438408071115312900`

---

how you can solve the error “MySQL server is running with the –secure-file-priv”.

This example is shown in Windows 10 PC.

**1. How to see the default MySQL uploads folder.**

The error comes because MySQL is limiting the upload file from only one specific folder.

To see the current folder for upload, Just execute the below command after login in to your MySQL command line.

```text
SHOW VARIABLES LIKE "secure_file_priv";
```

By default the folder will be “C:\ProgramData\MySQL\MySQL Server 8.0\uploads”

**2. How to change the default upload folder MySQL.**

Locate the my.ini file inside the path “C:\ProgramData\MySQL\MySQL Server 8.0”.

By default programdata folder will be a hidden folder in windows. You
will have to opt for View Hidden files option in folder options of
windows to see the folder in C drive.

Inside the my.ini file there is a line # Secure File Priv.

You can update the path to any other path as your need.

After saving the file just restart the MySQL service from your PC.

```text
 
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
