# C# Connect to MySql

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-04-06T01:40:00.001-07:00
- **Last updated:** 2022-04-06T01:42:04.014-07:00
- **Labels:** c-sharp, MySQL
- **Original article:** [https://honeyvig.blogspot.com/2012/04/c-connect-to-mysql.html](https://honeyvig.blogspot.com/2012/04/c-connect-to-mysql.html)
- **Blogger post ID:** `7943245559205384854`

---

**MsSql** or **MySql** ? What to use ?

I prefer **MySql** because I work with it more often. Unfortunately **.NET** doesn’t support by default this kind of database…

There’s a solution!

It’s a small library called **Connector/NET**, available [on MySql’s official website](https://dev.mysql.com/downloads/connector/net/1.0.html#downloads). You just have to install it.

After installation, create a new project (console or form) and make
sure you have a MySql server running (if you don’t have one, just
download and install Xampp).

Then go into **Solution Explorer**, right click on **References**->**Add reference**->**.NET**: from here, select **MySql.Data** then click Ok.

Before starting to code, add into your project:

```text
`

`
```

```text
`

```text
using MySql.Data.MySqlClient;

```

`
```

In this tutorial I work with a table called **members**:

**Name**
**Email**

User-1
user-1@mail.com

User-2
user-2@mail.com

 

The connection to the database is made using a string which contains
all the information required: host, database name, username and
password.

This string has the following structure:

```text
`

`
```

```text
`

```text
string str_con = "Server=server_address;Database=database_name;Uid=username;Pwd=password";

```

`
```

Using this we get:

```text
`

`
```

```text
`

```text
string str_con = "Server=localhost;Database=tutorial;Uid=root;Pwd=";  //my server has no password

MySqlConnection connection = new MySqlConnection(str_con);  //we create a MySql connection

try
{
      connection.Open();  //we try to open the connection
}
catch(Exception ex)
{
      Console.Writeline(ex.Message);  // if we got here => db is offline
}

```

`
```

Until now…we managed to establish a connection to the **MySql** server…

To execute commands, like **INSERT, SELECT, DELETE.** use the following code:

```text
`

`
```

```text
`

```text
MySqlCommand command = connection.CreateCommand(); //we create a command
command.CommandText = "SELECT * FROM memers"; // in CommandText, we write the Query

```

`
```

*One thing to note: the code must be adjusted depending on the command’s type.*

What does that mean? We use a different code snippet if we expect a result from our query: if we use **SELECT**, we expect the MySql server to return some data, but if we use **DELETE** we won’t expect any result from the database - I think you got the point.

## SELECT Example

```text
`

`
```

```text
`

```text
MySqlDataReader reader = command.ExecuteReader();  //execute the SELECT command, which returns the data into the reader

while (reader.Read())  //while there is data to read
{
        Console.WriteLine(reader["name"] + " " + reader["email"]);  //finally, displaying what we got from our server
}

```

`
```

We need the **reader** only for the commands that return something.

## INSERT Example

For a simple…**INSERT**, the following lines would be enough:

```text
`

`
```

```text
`

```text
command.CommandText = "INSERT INTO members VALUES ('User-3', 'user-3@mail.com')";  //we add a new member in our table

command.ExecuteNonQuery();

```

`
```

This code goes for every MySql query that does not return a value,
so, you can just modify the query and use everything you need.

Once the queries are executed, the connection must be closed using the following line:

```text
`

`
```

```text
`
```text
connection.Close();

```
`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
