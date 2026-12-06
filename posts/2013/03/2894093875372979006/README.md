# Detecting DDos Attacks Using the Netstat Command

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-03-20T00:48:00.000-07:00
- **Last updated:** 2013-11-27T00:56:37.554-08:00
- **Labels:** DDOS Attack, Firewalls, Netstat, Network
- **Original article:** [https://honeyvig.blogspot.com/2013/11/detecting-ddos-attacks-using-netstat.html](https://honeyvig.blogspot.com/2013/11/detecting-ddos-attacks-using-netstat.html)
- **Blogger post ID:** `2894093875372979006`

---

Take a look at these handy netstat
commands below that will surely help you determine wether your under attack or
are part of an attack.

netstat
-na

Display all active Internet
connections to the server and only established connections are included.

netstat
-an | grep :80 | sort

Show only active Internet connections
to the server on port 80 and sort the results. Useful in detecting a single
flood by allowing you to recognize many connections coming from one IP.

netstat
-n -p|grep SYN_REC | wc -l

To find out how many active SYNC_REC
are occurring on the server. The number should be pretty low, preferably less
than 5. On DoS attack incidents or mail bombs, the number can jump to pretty
high. However, the value always depends on system, so a high value may be
average on another server.

netstat
-n -p | grep SYN_REC | sort -u

List all IP addresses involved.

netstat
-n -p | grep SYN_REC | awk '{print $5}' | awk -F: '{print $1}'

List all the unique IP addresses of
the nodes that are sending SYN_REC connection status.

netstat
-ntu | awk '{print $5}' | cut -d: -f1 | sort | uniq -c | sort -n

Use netstat command to calculate and
count the number of connections each IP address makes to the server.

netstat
-anp |grep 'tcp\|udp' | awk '{print $5}' | cut -d: -f1 | sort | uniq -c | sort
-n

List the number of connections the
IPs are making to the server using TCP or UDP protocol.

netstat
-ntu | grep ESTAB | awk '{print $5}' | cut -d: -f1 | sort | uniq -c | sort -nr

Check on ESTABLISHED connections
instead of all connections, and display the number of connections for each IP.

netstat
-plan|grep :80|awk {'print $5'}|cut -d: -f 1|sort|uniq -c|sort -nk 1

Show a list IP address’s and its
number of connections that are connecting to port 80 on the server. Port 80 is
used mainly by the HTTP protocol.

**A quick and usefull command for checking if a server is under ddos is:**

netstat -anp |grep 'tcp\|udp' | awk '{print $5}' | cut -d: -f1 | sort | uniq -c | sort -n

That will list the IPs taking the most amount of connections to a
server. It is important to remember that the ddos is becoming more
sophistcated and they are using fewer connections with more attacking
ips. If this is the case you will still get low number of connections
even while you are under a DDOS.

===========

Denial-of-service attack (DoS attack) or Distributed
Denial-of-service attack (DDoS attack) is an attempt to make a machine
or network resource unavailable to its intended users. This attack
generally target sites or services hosted on high-profile web servers
such as banks, credit card payment gateways, and even root nameservers.
DoS attacks are implemented by either forcing the targeted computer to
reset, or consuming its resources so that it can no longer provide its
services or obstructs the communication media between the users and the
victim so that they can no longer communicate adequately.

This blog provides you an overview on how to identify DDOS attack using netstat command.

#netstat -na

Display all active Internet connections to the server and only established connections are included.

#netstat -an | grep :80 | sort

Show only active Internet connections to the server on port 80 and
sort the results. Useful in detecting a single flood by allowing you to
recognize many connections coming from one IP.

#netstat -n -p|grep SYN_REC | wc -l

To find out how many active SYNC_REC are occurring on the server. The
 number should be pretty low, preferably less than 5. On DoS attack
incidents or mail bombs, the number can jump to pretty high. However,
the value always depends on system, so a high value may be average on
another server.

#netstat -n -p | grep SYN_REC | sort -u

List all IP addresses involved.

#netstat -n -p | grep SYN_REC | awk ‘{print $5}’ | awk -F: ‘{print $1}’

List all the unique IP addresses of the nodes that are sending SYN_REC connection status.

#netstat -ntu | awk ‘{print $5}’ | cut -d: -f1 | sort | uniq -c | sort -n

Use netstat command to calculate and count the number of connections each IP address makes to the server.

#netstat -anp |grep ‘tcp\|udp’ | awk ‘{print $5}’ | cut -d: -f1 | sort | uniq -c | sort -n

List the number of connections the IPs are making to the server using TCP or UDP protocol.

#netstat -ntu | grep ESTAB | awk ‘{print $5}’ | cut -d: -f1 | sort | uniq -c | sort -nr

Check on ESTABLISHED connections instead of all connections, and display the number of connections for each IP.

#netstat -plan|grep :80|awk {‘print $5′}|cut -d: -f 1|sort|uniq -c|sort -nk 1

Show a list IP addresses and its number of connections that are
connecting to port 80 on the server. Port 80 is used mainly by the HTTP
protocol.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
