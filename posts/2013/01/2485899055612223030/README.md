# How to Rename .MDF File and .LDF file

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-01-09T04:41:00.000-08:00
- **Last updated:** 2013-11-27T04:42:08.753-08:00
- **Labels:** MSSQL, Plesk, Windows Server
- **Original article:** [https://honeyvig.blogspot.com/2013/01/how-to-rename-mdf-file-and-ldf-file.html](https://honeyvig.blogspot.com/2013/01/how-to-rename-mdf-file-and-ldf-file.html)
- **Blogger post ID:** `2485899055612223030`

---

Some time in project lifecycle will
definitely required to rename .MDF file , Mostly during deployment at various
stages.

Lets see how we can achieve same !!

For example we have Audit Test as
database in our server as shown

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhbEmA6XyHf2k_iL4VuHJgh-ORa7CRMah797dKmTILp_gVhiU04vSS50oYwlhyqDU7Hkp26nGFlZLdMZp3iU6ew1uc3XWtU_wDV9f15MBUE2dkFfXqo1gAWIn-dUXN28apLCNYW2RXiYLMq/s1600/image_thumb27.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhbEmA6XyHf2k_iL4VuHJgh-ORa7CRMah797dKmTILp_gVhiU04vSS50oYwlhyqDU7Hkp26nGFlZLdMZp3iU6ew1uc3XWtU_wDV9f15MBUE2dkFfXqo1gAWIn-dUXN28apLCNYW2RXiYLMq/s1600/image_thumb27.png)

[http://sqlmentalist.files.wordpress.com/2011/08/image26.png](http://sqlmentalist.files.wordpress.com/2011/08/image26.png)

It have MDF file and LDF file as
shown in following drives @ physical location

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEht8dVX4c0fhsBCuAMaXr-A-KQK1DGZLtXXwQa-2BxHGFjHFL3LWOzlnKCJhI_STPC_vb4gKr9o2xJzpzaTrGVb_tU7BzF9BzlHB16opGlgKso2TvUPM8Xe2A-ygqcVEnGvIXaH9yjk7wRP/s1600/image_thumb28.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEht8dVX4c0fhsBCuAMaXr-A-KQK1DGZLtXXwQa-2BxHGFjHFL3LWOzlnKCJhI_STPC_vb4gKr9o2xJzpzaTrGVb_tU7BzF9BzlHB16opGlgKso2TvUPM8Xe2A-ygqcVEnGvIXaH9yjk7wRP/s1600/image_thumb28.png)

Fire a following query first

ALTER DATABASE AuditTest SET OFFLINE

It will make off the Database as
shown

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-9x0zXf7Bqaa6sh1ztRF0kFbX5S4-RrtH9MvWxz__Yg7beYQFpSJqMTbkX1iIrIV0o0M6m4Z2jBbiPMszVkZtMu1IoEeon32t4MpUentNocHfXuO6lzkGXP4Is3PNdwYUBjyXGkvdRxjv/s1600/image_thumb29.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-9x0zXf7Bqaa6sh1ztRF0kFbX5S4-RrtH9MvWxz__Yg7beYQFpSJqMTbkX1iIrIV0o0M6m4Z2jBbiPMszVkZtMu1IoEeon32t4MpUentNocHfXuO6lzkGXP4Is3PNdwYUBjyXGkvdRxjv/s1600/image_thumb29.png)

Now till the time your database is
off we have to go manually and make rename option to both MDF and LDF file

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7e9QIhFwOTojcv2HOdUtdW6XR66iByYpEkksBweI3aA_ynlFoFe9DezxmINvtQUIMXHI9S1AUCb5uge2rFVq-ERF6Cyhj1d7kwKpxyUL9m8UKGzQziE8yLdJWgWpqjmzWqmtv8cJh1Ok1/s1600/image_thumb30.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7e9QIhFwOTojcv2HOdUtdW6XR66iByYpEkksBweI3aA_ynlFoFe9DezxmINvtQUIMXHI9S1AUCb5uge2rFVq-ERF6Cyhj1d7kwKpxyUL9m8UKGzQziE8yLdJWgWpqjmzWqmtv8cJh1Ok1/s1600/image_thumb30.png)

But we have register this or make
SQL server aware of this event so now type alter script execute the following
script in SSMS

GO

ALTER DATABASE AuditTest

MODIFY FILE (NAME
=AuditTest,

FILENAME =

'C:\Program Files\Microsoft SQL Server\

MSSQL10_50.MSSQLSERVER\MSSQL\DATA\RenameAudit.mdf')

GO

ALTER DATABASE AuditTest

MODIFY FILE (NAME
= AuditTest_log,

FILENAME ='C:\Program Files\Microsoft SQL Server\

MSSQL10_50.MSSQLSERVER\MSSQL\DATA\RenameAudit.ldf')

GO

And set our Database on again for
its usability

ALTER DATABASE AuditTest SET ONLINE

GO

So Output of all above script is
shown

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjn5C1UVVdTlS7wVl8_LqxEF4CH1mk2WtavzPBIEW-RxM48Y3qeOKu3cA-meMrwn4T7nUMHuSdyTTDw54goekhl1k71JmbNd_Fp3ymVe_Nh0nKYeoIqPQ1l2EPfO8JpuP6cDMBFPg3PoAG3/s1600/image_thumb31.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjn5C1UVVdTlS7wVl8_LqxEF4CH1mk2WtavzPBIEW-RxM48Y3qeOKu3cA-meMrwn4T7nUMHuSdyTTDw54goekhl1k71JmbNd_Fp3ymVe_Nh0nKYeoIqPQ1l2EPfO8JpuP6cDMBFPg3PoAG3/s1600/image_thumb31.png)

Hope this helps !!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
