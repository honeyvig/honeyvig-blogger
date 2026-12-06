# mysql_connect v/s mysql_pconnect

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-01T23:05:00.000-07:00
- **Last updated:** 2013-06-29T23:05:28.519-07:00
- **Labels:** MySQL, PHP
- **Original article:** [https://honeyvig.blogspot.com/2013/06/mysqlconnect-vs-mysqlpconnect.html](https://honeyvig.blogspot.com/2013/06/mysqlconnect-vs-mysqlpconnect.html)
- **Blogger post ID:** `5295021647513512477`

---

When you tried to connect to the MySQL database using PHP, you will find two types of functions for connection.

Both are as below:

- mysql_connect()

- mysql_pconnect()

##
mysql_connect

This function will create a new connection to the database once your
script start executing and closes the connection to the database once
script execution ends. This will make a connection to database every
time our script start the execution.

##
mysql_pconnect

When you tries to connect your database using this function, then it
will search for existing connection made to the database using same
username and password, if the connection found then it will return the
resource ID, otherwise it will make the connection and return the
resource ID.

After one time of connection it will just return the resource ID (if
found) and it will not try to make the connection every time the script
calls, it will also not close the connection once the script ends. This
is called persistent connection.

But mysql_pconnect does require some tuning of the servers and you
may need to limit the numbers of connections / children and configure
timeouts and how to deal with idle children.

##
When to use which function?

You should use mysql_pconnect() if your site have high traffic.

If PHP and MySQL are on the same server or local network, the
connection time may be negligible, in which case there is no advantage
to persistent connections.

##
Things to keep in mind while using mysql_pconnect

When you lock a table, normally it is unlocked when the connection
closes, but since persistent connections do not close, any tables you
accidentally leave locked will remain locked, and the only way to unlock
 them is to wait for the connection to timeout or kill the process. The
same locking problem occurs with transactions.

Normally temporary tables are dropped when the connection closes, but
 since persistent connections do not close, temporary tables aren’t so
temporary. If you do not explicitly drop temporary tables when you are
done, that table will already exist for a new client reusing the same
connection. The same problem occurs with setting session variables.

Apache does not work well with persistent connections. When it
receives a request from a new client, instead of using one of the
available children which already has a persistent connection open, it
tends to spawn a new child, which must then open a new database
connection. This causes excess processes which are just sleeping,
wasting resources, and causing errors when you reach your maximum
connections, plus it defeats any benefit of persistent connections.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
