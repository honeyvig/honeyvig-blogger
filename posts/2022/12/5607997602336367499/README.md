# Progress update: network mapping tool thing

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-12-06T03:59:00.000-08:00
- **Last updated:** 2022-12-06T03:59:06.829-08:00
- **Labels:** c, Networking, smp
- **Original article:** [https://honeyvig.blogspot.com/2022/12/progress-update-network-mapping-tool.html](https://honeyvig.blogspot.com/2022/12/progress-update-network-mapping-tool.html)
- **Blogger post ID:** `5607997602336367499`

---

The last 6 months have become very busy, so I decided to take a break
 from the breaking (and fixing) of our servers and get back to the
program I’ve been working on to map network information (for which I
still have no real name for).

Progress had been going quite well; by around December last year, I had worked out:

- How to identify and store system information (adapters, MAC address, IP address, hostname)

- How to import configuration settings to determine which network adapter a capture should be opened for

- How to open a capture on a specific system adapter and capture one packet that is either LLDP or CDP

- Dissect the packet further and extract the VLAN and Switchport ID

- Upload all of this data as a string to a database and store it in a table

- Display all the table data

 

 

Eventually, I figured I would try it out on our clients. I used a *FOG* snapin
 to push the program out to all the clients, and within 5 minutes, all
PCs that were turned on had managed to deploy the snapin and upload
their results to my database.

[http://www.troliver.com/wp-content/uploads/2015/08/results1.png](http://www.troliver.com/wp-content/uploads/2015/08/results1.png)

It was a great feeling – suddenly seeing a hodge-podge of a program
that ran on just one or two desktops now actually returning actual
information (the IPs are fine, just anonymised for the post). It managed
 to acquire about 150 or so sets of information, so here’s the thoughts
from this:

- Hostnames look fine

- IPs are fine

- Dates are fine

- VLANs are nearly all wrong

- Switchport IDs are.. mostly ok. Lots seem wrong though

- MAC addresses and switch IPs I have to include sometime

- All computers need to have WinPcap installed

One thing to do for the future, which would be cool, is to see if I
can create a single executable with all the code it needs to do packet
capture *without *relying on a packet capture driver being already installed on the system. Is that even possible?

The other thing that needs to be done is to sort out the VLAN and
switchport information – the cause of some of the apparently malformed
is that I’m currently “guessing” where the packet data is, based on
packets that I had seen from the computer I was working on and had
pulled apart in *Wireshark*:

 

I knew this would be an issue, however, since data lengths are
variable, depending on the size of some of the information (switch name,
 IP and port ID can all be different lengths). So to fix this, I need a
way to read the entire packet and work out what exactly is at which
point; luckily, both LLDP and CDP packets use *TLV* formats – that is, each consecutive sets of bytes within the packet are all logically separated into **T**ype, **L**ength and **V**alues.
 You can’t tell from a random location what that information is,
however, so you absolutely must read the entire packet in and determine
what the type is, followed by its length and then finally you can get an
 entire set of data as the value (usually).

Today has been spent working on that and I’m nearly done – so a next post will break it down!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
