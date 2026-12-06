# SQLSTATE[HY000]: General error: 1205 Lock wait timeout exceeded try restarting transaction

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-06-23T05:56:00.002-07:00
- **Last updated:** 2013-06-23T05:56:32.189-07:00
- **Labels:** Magento Bug Fixes, Magento Core Hacks, Magento Tips & Tricks
- **Original article:** [https://honeyvig.blogspot.com/2013/06/sqlstatehy000-general-error-1205-lock.html](https://honeyvig.blogspot.com/2013/06/sqlstatehy000-general-error-1205-lock.html)
- **Blogger post ID:** `1484039376585951408`

---

When developing on some customer site, we have met this error in the report file “***SQLSTATE[HY000]: General error: 1205 Lock wait timeout exceeded; try restarting transactio**n*“. We have researched about this issue and we have found people suggests to run this statement via phpMyAdmin “*SET innodb_lock_wait_timeout = 120;*” or restart mysql service. But sometime, we don’t have permission to run this statement and have hosting admin done it.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjOJ9ojBSd0gr8IjwRH5aPuinsxH6UJJZRrx-gpaZsD1_DnyKANSaidQ_IUBYWT9cD_CgtuzedrXikpQr4PHUfIpzRda60flDmmDoeUVkMJyGVjC549sBShXwuQoDesqLUrQh1PSbk-8w/s320/4-8-2013-2-41-49-PM.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjOJ9ojBSd0gr8IjwRH5aPuinsxH6UJJZRrx-gpaZsD1_DnyKANSaidQ_IUBYWT9cD_CgtuzedrXikpQr4PHUfIpzRda60flDmmDoeUVkMJyGVjC549sBShXwuQoDesqLUrQh1PSbk-8w/s1600/4-8-2013-2-41-49-PM.png)

 We have found other quick solution to do by modifying the file ***<Magento root folder>/lib/Zend/Db/Statement/Pdo.php*** at *public function _execute(array ¶ms = null)*

01

02

03

04

05

06

07

08

09

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

25

26

27

28

29

30

31

32

33

`public` `function` `_execute(``array` `$params` `= null)`

`{`

`   ``/*try {`

`      ``if ($params !== null) {`

`         ``return $this->_stmt->execute($params);`

`      ``} else {`

`         ``return $this->_stmt->execute();`

`      ``}`

`   ``} catch (PDOException $e) {`

`      ``#require_once 'Zend/Db/Statement/Exception.php';`

`      ``throw new Zend_Db_Statement_Exception($e->getMessage(), (int) $e->getCode(), $e);`

`   ``}*/`

`   ` 

`   ``$timeoutMessage` `= ``'SQLSTATE[HY000]: General error: 1205 Lock wait timeout exceeded; try restarting transaction'``;`

`   ``$tries` `= 0;`

`   ``do` `{`

`      ``$retry` `= false;`

`      ``try` `{`

`         ``if` `(``$params` `!== null) {`

`            ``return` `$this``->_stmt->execute(``$params``);`

`         ``} ``else` `{`

`            ``return` `$this``->_stmt->execute();`

`         ``}`

`      ``} ``catch` `(PDOException ``$e``) {`

`         ``if` `(``$tries` `< 10 ``and` `$e``->getMessage()==``$timeoutMessage``) {`

`            ``$retry` `= true;`

`         ``} ``else` `{`

`            ``throw` `new` `Zend_Db_Statement_Exception(``$e``->getMessage());`

`         ``}`

`         ``$tries``++;`

`      ``}`

`   ``} ``while` `(``$retry``);`

`}`

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
