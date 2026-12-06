# Export MySQL table To Excel or CSV without any Software

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-22T04:17:00.002-07:00
- **Last updated:** 2022-10-22T04:17:10.792-07:00
- **Labels:** MySQL
- **Original article:** [https://honeyvig.blogspot.com/2022/10/export-mysql-table-to-excel-or-csv.html](https://honeyvig.blogspot.com/2022/10/export-mysql-table-to-excel-or-csv.html)
- **Blogger post ID:** `7420813951249281305`

---

I have shown how you can export a MySQL table to excel or CSV without any third party software.

All you can use CMD prompt to export export the table.

1. First login to your MySQL database through command prompt.

2. Now use the database in which you have the table to export.

3. Now I am going to export a table ‘attendance_time_shifts’ in the database ‘hr’

The command to be used to export is shown below,

```text
select * from 'table_name' into outfile 'path'  fields terminated by ',' lines terminated by '\n'

```

So in our example the command will be

```text
select * from attendance_time_shifts into outfile "G:\\jinu\\attendance_time_shifts.csv" fields terminated by ',' lines terminated by '\n'

```

4. After executing the above command, The data of the table should have exported to the location specified.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
