# Reset PostgreSQL password on Windows

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-20T06:32:00.002-07:00
- **Last updated:** 2023-09-02T01:26:57.988-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2022/10/reset-postgresql-password-on-windows.html](https://honeyvig.blogspot.com/2022/10/reset-postgresql-password-on-windows.html)
- **Blogger post ID:** `8245045114724924044`

---

1. First locate the pg_hba.conf file inside the installation
directory of PostgreSQL. In this example the file is located in
‘C:\Program Files\PostgreSQL\12\bin’.
![Article image](https://chillyfacts.com/wp-content/uploads/2020/10/locate-pg_hba.jpg)

2. Open the file in notepad and comment the below lines by putting # at the beginning.
![Article image](https://chillyfacts.com/wp-content/uploads/2020/10/comment-this-2-lines.jpg)

3. Screenshot after commenting this lines is shown below.
![Article image](https://chillyfacts.com/wp-content/uploads/2020/10/003_linescommented.jpg)

4. Now paste the below 2 line of codes to the file at the bottom and save the file.

```text
`host all all 127.0.0.1/32 trust
host all all ::1/128 trust`
```

5. Screenshot after adding the above code is shown below.
![Article image](https://chillyfacts.com/wp-content/uploads/2020/10/004_addthecode.jpg)

6. Now restart the postgreSQL service from windows services. After
opening the services window. Just right click on postgres service and
click on restart.
![Article image](https://chillyfacts.com/wp-content/uploads/2020/10/005_restart_services.jpg)

7. Now open command prompt and login in postgreSQL as shown below.
Use the below command to login from Command Prompt.
`psql -U postgres -h localhost`
![Article image](https://chillyfacts.com/wp-content/uploads/2020/10/006_logininpgthrucd.jpg)

8. After successful login, Execute the below command to reset the password into the desired one.
`ALTER USER <user> WITH PASSWORD '<password>';
eg : ALTER USER postgres WITH PASSWORD 'Pgsq1p@ssword';`
Now the password should have changed to the new one you have given.

9. Once the password is changed. Revert the changes you have done in the steps 3 and 4.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
