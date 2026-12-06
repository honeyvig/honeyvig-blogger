# MySQL Workbench Cannot Connect to Database Server -‘caching_sha2_password’ cannot be loaded

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-22T04:50:00.004-07:00
- **Last updated:** 2022-10-22T04:50:45.754-07:00
- **Labels:** MySQL
- **Original article:** [https://honeyvig.blogspot.com/2022/10/mysql-workbench-cannot-connect-to.html](https://honeyvig.blogspot.com/2022/10/mysql-workbench-cannot-connect-to.html)
- **Blogger post ID:** `946163058607676937`

---

```text
MySQL WorkBench
Cannot Connect to Database Server-
Your connection attempt failed for user 'root' from your hest to server at localhcst:3306: Authentication plugin 'caching_sha2_password' cannot be loaded: The specified module could not be found.
Please:
1 Check that mysql is running on server localhost
2 Check that mysql is running on port 3306 (note: 3306 is the default, but this can be changed)
3 Check the root has rights to connect to localhost from your address (mysql rights define what clients can connect to the server and from which machines)
4 Make sure you are both providing a password if needed and using the correct password for localhost connecting from the host address you're connecting from

```

Steps,

1. Login to your MySQL Command line tool,

2. Execute the command in the below format directly in the command line tool.

```text
ALTER USER 'username'@'ip_address' IDENTIFIED WITH mysql_native_password BY 'password';

```

So as shown in the video as per my PC user name and password is,

```text
ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'root';

```

Hope now you can login in MySQL WorkBench.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
