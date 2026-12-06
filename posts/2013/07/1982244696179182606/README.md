# Exim Remove All messages From the Mail Queue

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-07-22T04:54:00.000-07:00
- **Last updated:** 2013-11-27T04:57:01.972-08:00
- **Labels:** Centos, cPanel, Exim, Mail Manage, Mail Queues, WHM
- **Original article:** [https://honeyvig.blogspot.com/2013/07/exim-remove-all-messages-from-mail-queue.html](https://honeyvig.blogspot.com/2013/07/exim-remove-all-messages-from-mail-queue.html)
- **Blogger post ID:** `1982244696179182606`

---

Question:

 I'm using Exim mail server under CentOS Linux. How do I remove all messages from the Exim mail queue using a shell prompt?

Answer:

Exim is a mail
transfer agent (MTA) used on Unix-like operating systems. It aims to be a
 general and flexible mailer with extensive facilities for checking
incoming e-mail.

##
To print a list of the messages in the queue, enter:

`# exim -bp`

##
To remove a message from the queue, enter:

`# exim -Mrm {message-id}`

##
**To remove all messages from the queue, enter:**

`# exim -bp | awk '/^ *[0-9]+[mhd]/{print "exim -Mrm " $3}' | bash`

[Dallas Marlow](http://www.cyberciti.biz/faq/exim-remove-all-messages-from-the-mail-queue/#comment-39266), suggested following clean command:

`# exim -bp | exiqgrep -i | xargs exim -Mrm`

**DELETE FROZEN MAILS **

```text
/usr/sbin/exim -bp | awk '$6~"frozen" { print $3 }' | xargs /usr/sbin/exim -Mrm
```

**REMOVE MAILS FROM SENDER **

```text
/usr/sbin/exiqgrep -i -f (MAIL ADDRESS HERE) | xargs /usr/sbin/exim -Mrm 
```

OR 

/usr/sbin/exim -bp | awk '$4~"info@domain.com" { print $3 }' | xargs /usr/sbin/exim -Mrm

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
