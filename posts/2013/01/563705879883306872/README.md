# The Basics of Creating a CMS with PHP

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-01-17T00:50:00.002-08:00
- **Last updated:** 2013-01-17T01:28:08.204-08:00
- **Labels:** CMS, PHP, Tutorials
- **Original article:** [https://honeyvig.blogspot.com/2013/01/the-basics-of-creating-cms-with-php.html](https://honeyvig.blogspot.com/2013/01/the-basics-of-creating-cms-with-php.html)
- **Blogger post ID:** `563705879883306872`

---

When people want to build a website for someone, they usually need to create a

Content Management System (CMS) that allows the client to manage their own

content. And while there are thousands of prebuilt CMSes that can get the job

done, it can be very helpful to learn how to build one yourself.

##
What a CMS should do

They don't have to be extremely difficult and should only do as much as needed.

If your grandmother wants a website to sell pies, then she only needs a way to

add, update and remove various flavors.

##
How a CMS should work

There are two popular methods (that I'm aware of) for creating content

management systems. The first uses a separate area for all administrative

controls. This is my personal choice because it allows the admin area to scale

and provide more features.

The second is what I would call an inline approach, where all backend controls

are done inside the same frontend website. Implementing this approach it

helps keep your code DRY (don't repeat yourself) by keeping you from writing

the code to display pages and content twice.

Each of of these methods have their benefits and detriments. By separating the

administrative controls you have to rewrite most of the code to display the

content again. But, when using an inline approach it's difficult to add a page

to statistically show popular products (or pies). As a result, every website will need a

system tailored to improve the usability for the client.

##
Getting Started

The CMS we will be creating will be more of an inline approach. It
will be a very basic site that allows me to store a list of my favorite
websites.

Therefore we only need three pages.

- A home page that shows all of my favorite websites.

- A form to that lets us create and edit websites.

- A page that deletes a website from our list.

This is the file structure that I've chosen for our CMS. We will be creating

more files later on, but this should be plenty to get you started.

```text

.

```

```text

├── global.php // will store our connection to the database

```

```text

├── index.php // will list our favorite websites

```

```text

└── models/

```

```text

└── website.php // will be a class to store each website into an object

```

```text

```

```text

1 directory, 3 files

```

##
Creating our Database

We won't be creating a large database for this tutorial. We only want to provide

an easy way to manage our favorite websites.

```text

CREATE TABLE  `cmsTutorial`.`websites` (

```

```text

`id` INT NOT NULL AUTO_INCREMENT PRIMARY KEY ,

```

```text

`url` VARCHAR( 150 ) NOT NULL ,

```

```text

`title` VARCHAR( 100 ) NOT NULL ,

```

```text

`author` VARCHAR( 75 ) NOT NULL

```

```text

) ENGINE = INNODB;

```

This table will hold all the information we need about our favorite website.

Where to access it (the url field), what the title is, and who is the primary

author on the website.

This article is not designed to teach you SQL, so you may need to copy and

paste your way through for the time being. [W3 Schools has some SQL tutorials](http://www.w3schools.com/sql/default.asp)

that you may find helpful.

##
Connecting to the Database with PDO

PHP offers multiple interfaces for connecting and interacting with databases,

but I think we'll find [PHP Data Objects](http://php.net/pdo) the easiest to use.

```text

<?php

```

```text

/*

```

```text

 * global.php

```

```text

 */

```

```text

```

```text

// tries to open a mysql connection

```

```text

try {

```

```text

$dbh = new PDO('mysql:host=localhost;dbname=cmsTutorial', 'user', 'pass');

```

```text

}catch( PDOException $e ) {

```

```text

echo $e->getMessage();

```

```text

}

```

##
Add Some Data

To make it easier for us begin working with our database we need some

information. The code below will go ahead an insert two rows into our table with

some websites that I like.

```text

<?php

```

```text

/*

```

```text

 * index.php

```

```text

 */

```

```text

```

```text

include 'global.php';

```

```text

```

```text

/*********************

```

```text

* Remove this line and below

```

```text

* once you've loaded the page

```

```text

*********************/

```

```text

```

```text

// Prepare our SQL query

```

```text

$stmt = $dbh->prepare("INSERT INTO `websites` (`url`, `title`, `author`) VALUES (:url, :title, :author)");

```

```text

```

```text

// An array of items to insert

```

```text

// notice how the keys reflect our query's [:url, :title, :author]

```

```text

$websites = array(

```

```text

array(

```

```text

'url' => 'http://css-tricks.com',

```

```text

'title' => 'CSS-Tricks',

```

```text

'author' => 'Chris Coyier'

```

```text

),

```

```text

```

```text

array(

```

```text

'url' => 'http://net.tutsplus.com',

```

```text

'title' => 'NetTuts+',

```

```text

'author' => 'Jeffrey Way'

```

```text

)

```

```text

);

```

```text

```

```text

// loop through each website and

```

```text

// execute the query with the website data

```

```text

foreach( $websites as $website ) {

```

```text

if( !$stmt->execute($website) ) {

```

```text

echo '<pre>', print_r($stmt->errorInfo(), true), '</pre>';

```

```text

}

```

```text

}

```

##
Displaying our Favorite Websites

Now that `index.php` has been cleared we can go ahead and add the code that we

need to make this website functional.

 

```text

<?php

```

```text

/*

```

```text

 * index.php

```

```text

 */

```

```text

```

```text

include 'global.php';

```

```text

```

```text

// this will give us access to the Website class

```

```text

include 'models/website.php';

```

```text

```

```text

// this time we'll run PDO::query because the SQL is static

```

```text

$stmt = $dbh->query("SELECT `id`, `url`, `title`, `author` FROM `websites`");

```

```text

```

```text

// get all websites through our Website class

```

```text

$websites = $stmt->fetchAll(PDO::FETCH_CLASS, 'Website');

```

```text

?>

```

```text

<!DOCTYPE html>

```

```text

<html lang="en">

```

```text

<head>

```

```text

<title>My Favorite Website</title>

```

```text

```

```text

</head>

```

```text

<body>

```

```text

```

```text

  <ol>

```

```text

    <!-- loop through each website -->

```

```text

    <?php foreach( $websites as $website ) : ?>

```

```text

      <li>

```

```text

        <!-- output: <a href="__URL__">__TITLE__</a> by: __AUTHOR__ -->

```

```text

        <a href="<?php echo $website->url ?>"><?php echo $website->title ?></a>

```

```text

        from: <?php echo $website->author ?>

```

```text

      </li>

```

```text

    <?php endforeach; ?>

```

```text

  </ol>

```

```text

```

```text

  <a href="new.php">New Website</a>

```

```text

</body>

```

```text

</html>

```

 

This is all we need for our website class

```text

<?php

```

```text

/*

```

```text

 * models/website.php

```

```text

 */

```

```text

```

```text

class Website {

```

```text

```

```text

// for our own reference of what's available

```

```text

public $url,

```

```text

$title,

```

```text

$author;

```

```text

```

```text

// allows us to easily set attributes

```

```text

// on the class

```

```text

function __construct(array $data = null) {

```

```text

if( empty($data) )

```

```text

return;

```

```text

```

```text

foreach( $data as $field => $value ) {

```

```text

$this->$field = $value;

```

```text

}

```

```text

}

```

```text

```

```text

}

```

##
Creating the Form

We are going to create a single file for the form because it will be used when

adding and editing website details.

```text

<form method="POST">

```

```text

```

```text

  <div class="field">

```

```text

    <label for="url">URL:</label>

```

```text

    <input type="text" for="url" name="website[url]" value="<?php echo $website->url ?>" />

```

```text

  </div>

```

```text

```

```text

  <div class="field">

```

```text

    <label for="title">Title:</label>

```

```text

    <input type="text" for="title" name="website[title]" value="<?php echo $website->title ?>" />

```

```text

  </div>

```

```text

```

```text

  <div class="field">

```

```text

    <label for="author">Author:</label>

```

```text

    <input type="text" for="author" name="website[author]" value="<?php echo $website->author ?>" />

```

```text

  </div>

```

```text

```

```text

  <div class="field">

```

```text

    <input type="submit" name="save_website" />

```

```text

  </div>

```

```text

</form>

```

There are two important things to note inside of our form.

- Each input is set into a `website[]` array

```text

<?php

```

```text

/*

```

```text

 * new.php

```

```text

 */

```

```text

```

```text

include 'global.php';

```

```text

include 'models/website.php';

```

```text

```

```text

// check if the form was submitted

```

```text

if( isset($_POST['save_website']) ) {

```

```text

```

```text

// create the website object

```

```text

$website = new Website($_POST['website']);

```

```text

```

```text

// prepare an SQL query

```

```text

$stmt = $dbh->prepare("INSERT INTO `websites` (`url`, `title`, `author`) VALUES (:url, :title, :author)");

```

```text

```

```text

// run the SQL query

```

```text

if( $stmt->execute(array(

```

```text

'url' => $website->url,

```

```text

'title' => $website->title,

```

```text

'author' => $website->author

```

```text

))

```

```text

) {

```

```text

```

```text

// if successful then go back to home page

```

```text

header("Location: index.php");

```

```text

}else {

```

```text

```

```text

// display an error if it failed

```

```text

echo "<p>failed to add website</p>";

```

```text

}

```

```text

```

```text

```

```text

}else {

```

```text

// create the variabel so that we have access to it in our form

```

```text

$website = new Website;

```

```text

}

```

```text

?>

```

```text

<!DOCTYPE html>

```

```text

<html lang="en">

```

```text

<head>

```

```text

<title>My Favorite Website</title>

```

```text

```

```text

</head>

```

```text

<body>

```

```text

```

```text

  <?php include '_form.php' ?>

```

```text

```

```text

</body>

```

```text

</html>

```

[https://gist.github.com/3850401#file-new-php](https://gist.github.com/3850401#file-new-php)

Notice how we check to see if a form has been submitted right at the beginning.

This let's us choose whether we want to try and insert a new row or display

the form.

Both sides of the `if` statement create the `$website` variable for the form.

This is cool because it will automatically fill in the inputs if the value has

been added to the object.

##
Editing a Website

The first thing we need to do is add a link to `edit.php`

```text

<?php // this goes in index.php ?>

```

```text

<li>

```

```text

<!-- output: <a href="__URL__">__TITLE</a> by: __AUTHOR__ -->

```

```text

<a href="<?php echo $website->url ?>"><?php echo $website->title ?></a>

```

```text

  from: <?php echo $website->author ?> |

```

```text

  <a href="edit.php?id=<?php echo $website->id ?>">Edit</a>

```

```text

</li>

```

This will create a link to `edit.php?id=xxx` which we will be able to grab with

`$_GET['id']`.

```text

<?php

```

```text

/*

```

```text

 * edit.php

```

```text

 */

```

```text

```

```text

include 'global.php';

```

```text

include 'models/website.php';

```

```text

```

```text

// the id wasn't passed

```

```text

if( !isset($_GET['id']) )

```

```text

header("Location: index.php");

```

```text

```

```text

// the form wasn't submitted

```

```text

// then find the current website

```

```text

if( !isset($_POST['save_website']) ) {

```

```text

```

```text

// prepare the query to find the website by id

```

```text

$stmt = $dbh->prepare("SELECT `id`, `url`, `title`, `author` FROM `websites` WHERE `id` = :id");

```

```text

```

```text

// execute the query with the current id

```

```text

$stmt->execute(array(

```

```text

'id' => $_GET['id']

```

```text

));

```

```text

```

```text

// set the website variable for the form

```

```text

$website = $stmt->fetchObject('Website');

```

```text

}else { // the form was submitted

```

```text

```

```text

// prepare the query to update the website's information

```

```text

$stmt = $dbh->prepare("UPDATE `websites` SET `url` = :url, `title` = :title, `author` = :author WHERE `id` = :id");

```

```text

```

```text

// try to update the current website

```

```text

if( $stmt->execute($_POST['website'] + array('id' => $_GET['id'])) ) {

```

```text

header("Location: index.php");

```

```text

}else {

```

```text

echo "<p>Failed to update the website</p>";

```

```text

}

```

```text

}

```

```text

```

```text

?>

```

```text

<!DOCTYPE html>

```

```text

<html lang="en">

```

```text

<head>

```

```text

<title>My Favorite Website</title>

```

```text

```

```text

</head>

```

```text

<body>

```

```text

```

```text

  <?php include '_form.php' ?>

```

```text

```

```text

</body>

```

```text

</html>

```

This requires a little more logic than when inserting a new record because we

have to find a current record and then update it.

Most of what I've done in this file is the same as the last few examples,

perhaps the most complex part is at

```text

if( $stmt->execute($_POST['website'] + array('id' => $_GET['id'])) ) {

```

basically it's concatenating the two arrays together resulting in

```text

array(

```

```text

'url' => '...',

```

```text

'title' => '...',

```

```text

'author' => '...',

```

```text

'id' => 123 // the new item

```

```text

)

```

##
Deleting Records

The first thing we need to do is add a link to `delete.php` in `index.php`

```text

<?php // this goes in index.php ?>

```

```text

<!-- output: <a href="__URL__">__TITLE</a> by: __AUTHOR__ -->

```

```text

```

```text

from: <?php echo $website->author ?> |

```

```text

<a href="edit.php?id=<?php echo $website->id ?>">Edit</a> |

```

```text

<a href="delete.php?id=<?php echo $website->id ?>">Delete</a>

```

```text

<?php

```

```text

/**

```

```text

 * delete.php

```

```text

 */

```

```text

```

```text

include 'global.php';

```

```text

// the id wasn't passed

```

```text

if( !isset($_GET['id']) ) {

```

```text

header("Location: index.php");

```

```text

}

```

```text

```

```text

// prepare the query to find the website by id

```

```text

$stmt = $dbh->prepare("DELETE FROM `websites` WHERE `id` = :id");

```

```text

```

```text

// execute the query with the current id

```

```text

if( $stmt->execute(array('id' => $_GET['id'])) ) {

```

```text

header("Location: index.php");

```

```text

}

```

```text

```

```text

echo "failed to delete the item";

```

There really isn't anything really special in this part. Once you've added a

page for inserting and updating, deleting is as easy is falling off a log.

##
Conclusion

The hardest part of creating a CMS is learning the SQL, which means you'll have

to practice, practice, practice. Once you have a basic understanding of how to

write/run different queries based on what needs to be done you'll be good to go.

For practice I recommend creating a few basic websites to challenge yourself.

A blog that has posts, comments and categories would be a great start.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
