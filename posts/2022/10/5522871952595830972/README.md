# ORA-12560: TNS:protocol adaptor error SOLVED

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-21T07:59:00.005-07:00
- **Last updated:** 2022-10-21T07:59:58.519-07:00
- **Labels:** Error, Oracle
- **Original article:** [https://honeyvig.blogspot.com/2022/10/ora-12560-tnsprotocol-adaptor-error.html](https://honeyvig.blogspot.com/2022/10/ora-12560-tnsprotocol-adaptor-error.html)
- **Blogger post ID:** `5522871952595830972`

---

ORA-12560: TNS:protocol adaptor error.

This error comes when the oracle service ‘OracleServiceORCL’ gets
stopped in the PC or Server. Here I have shown you 2 methods to solve
it.

**Method 1 – Turn on the service from windows services**
1. Open run window by pressing Cntl+R or by searching Run from start Menu. Now enter the ‘Services.msc’ and press enter.

2. Now locate the service  ‘OracleServiceORCL’ from the service list, Right clink on the service and click start.

3. Once the status is shown as Running. The error would have gone now.

**Method 2 – Start the service from Command Prompt**
1. Open command prompt in Administrator Mode
2. Execute the below commands,
   ` set oracle_sid=ORCL
    net start oracleserviceORCL `
 3.  It will show the message service started successfully. The error would have gone now.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
