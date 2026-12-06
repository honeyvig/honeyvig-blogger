# Connect MySQL database using PHP and Select values from Table

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-22T04:53:00.002-07:00
- **Last updated:** 2022-10-22T04:53:26.013-07:00
- **Labels:** MySQL, PHP
- **Original article:** [https://honeyvig.blogspot.com/2022/10/connect-mysql-database-using-php-and.html](https://honeyvig.blogspot.com/2022/10/connect-mysql-database-using-php-and.html)
- **Blogger post ID:** `5369776739382497247`

---

I have shown how you can Connect to your MySQL database and select values from the table in that database.

Here in this example I am connecting to local host MySQL database

Connect to Database with below code

```text
`<?php
 echo 'Hello<br>';
 $hostname='localhost';
 $username='root';
 $password='root';
 $database='test';
 $conn=new mysqli($hostname,$username,$password,$database);
  if(!$conn){
   die('Error In connection'.mysqli_connect_error());
  }else{
   echo 'Connection Success<br>';
  }
mysqli_close($conn);
?>`

Copy

```

After running the above page in localhost server

Connect to Database and Select a value from the table.

```text
`<?php
echo 'Hello<br>';
$hostname='localhost';
$username='root';
$password='root';
$database='test';
$conn=new mysqli($hostname,$username,$password,$database);
  if(!$conn){
    die('Error In connection'.mysqli_connect_error());
   }else{
    echo 'Connection Success<br>';
   }
  $sql = "SELECT * FROM codes";
  $result = $conn->query($sql);
 if ($result->num_rows > 0) {
  while($row = $result->fetch_assoc()) {
    echo "sl_no: " . $row["sl_no"]. " - Name: " . $row["name"]. "<br>";
  }
 } else {
 echo "0 results";
}
mysqli_close($conn);
?>`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
