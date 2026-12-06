# Analyzing Network Characteristics Using JavaScript And The DOM

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-21T06:06:00.000-08:00
- **Last updated:** 2011-11-21T06:06:33.984-08:00
- **Labels:** javascript, Performance
- **Original article:** [https://honeyvig.blogspot.com/2011/11/analyzing-network-characteristics-using.html](https://honeyvig.blogspot.com/2011/11/analyzing-network-characteristics-using.html)
- **Blogger post ID:** `9143393434072711102`

---

As Web developers, we have an affinity for developing with  JavaScript. Whatever the language used in the back end, JavaScript and  the browser are the primary language-platform combination available at  the user’s end. It has many uses, ranging from silly to  experience-enhancing.

[![Article image](http://www.smashingmagazine.com/wp-content/uploads/2011/10/Network.jpg)](http://www.flickr.com/photos/hertzen/4878410201/in/photostream)

*(Image: [Viktor Hertz](http://www.flickr.com/photos/hertzen/4878410201/in/photostream))*

In this article, we’ll look at some methods of manipulating  JavaScript to determine various network characteristics from within the  browser — characteristics that were previously available only to  applications that directly interface with the operating system. Much of  this was discovered while building the [Boomerang](http://github.com/bluesmoon/boomerang) project to measure real user performance.

### What’s In A Network Anyway?

The network has many layers, but the Web developers among us care most about HTTP, which runs over [TCP](http://en.wikipedia.org/wiki/Transmission_Control_Protocol) and [IP](http://en.wikipedia.org/wiki/Internet_Protocol) (otherwise known jointly as the [Internet protocol suite](http://en.wikipedia.org/wiki/Internet_protocol_suite)). Several layers are below that, but for the most part, whether it runs on copper, fiber or [homing](http://www.faqs.org/rfcs/rfc2549.html) [pigeons](http://en.wikipedia.org/wiki/IP_over_Avian_Carriers) does not affect the layers or the characteristics that we care about.

#### Network Latency

Network latency is typically the time it takes to send a signal  across the network and get a response. It’s also often called roundtrip  time or ping time because it’s the time reported by the `ping`  command. While this is interesting to network engineers who are  diagnosing network problems, Web developers care more about the time it  takes to make an HTTP request and get a response. Therefore, we’ll  define HTTP latency as the time it takes to make the smallest HTTP  request possible, and to get a response with insignificant  server-processing time (i.e. the only thing the server does is send a  response).

**Cool tip:** Light and electricity [travel through fiber](http://en.wikipedia.org/wiki/Optical_fiber) and copper at 66% the speed of light in a vacuum, or 20 × 108 kilometres per second. A good approximation of network latency between points A and B is [four times](http://rescomp.stanford.edu/%7Echeshire/rants/Latency.html) the time it takes light or electricity to travel the distance. [Greg’s Cable Map](http://cablemap.info/)  is a good resource to find out the length and bandwidth of undersea  network cables. I’ll leave it to you to put these pieces together.

#### Network Throughput

Network throughput tells us how well a network is being utilized. We  may have a 3-megabit network connection but are effectively using only 2  megabits because the network has a lot of idle time.

#### DNS

DNS is a little different from everything else we care about. It  works over UDP and typically happens at a layer that is transparent to  JavaScript. We’ll see how best to ascertain the time it takes to do a  DNS lookup.

There is, of course, much more to the network, but determining these  characteristics through JavaScript in the browser gets increasingly  harder.

### Measuring Network Latency With JavaScript

![HTTP Get Request](http://www.smashingmagazine.com/wp-content/uploads/2011/10/http-get.png)

My first instinct was that measuring latency simply entailed sending  one packet each way and timing it. It’s fairly easy to do this in  JavaScript:

`1``var` `ts, rtt, img = ``new` `Image;`

`2``img.onload=``function``() { rtt=(+``new` `Date - ts) };`

`3``ts = +``new` `Date;`

`4``img.src=``"/1x1.gif"``;`

We start a timer, then load a 1 × 1 pixel GIF and measure when its `onload` event fires. The GIF itself is 35 bytes in size and so fits in a single TCP packet even with HTTP headers added in.

This kinda sorta works, but has inconsistent results. In particular,  the first time you load an image, it will take a little longer than  subsequent loads — even if we make sure the image isn’t cached. Looking  at the TCP packets that go across the network explains what’s happening,  as we’ll see in the following section.

#### TCP Handshake and HTTP Keep-Alive

![TCP handshake: SYN-ACK/SYN-ACK](http://www.smashingmagazine.com/wp-content/uploads/2011/10/tcp-handshake.png)

When loading a Web page or image or any other Web resource, a browser  opens a TCP connection to the specified Web server, and then makes an  HTTP `GET` request over this connection. The details of the  TCP connection and HTTP request are hidden from users and from Web  developers as well. They are important, though, if we need to analyze  the network’s characteristics.

The first time a TCP connection is opened between two hosts (the  browser and the server, in our case), they need to “handshake.” This  takes place by sending three packets between the two hosts. The host  that initiates the connection (the browser in our case) first sends a  SYN packet, which kind of means, “Let’s SYNc up. I’d like to talk to  you. Are you ready to talk to me?” If the other host (the server in our  case) is ready, it responds with an ACK, which means, “I ACKnowledge  your SYN.” And it also sends a SYN of its own, which means, “I’d like to  SYNc up, too. Are you ready?” The Web browser then completes the  handshake with its own ACK, and the connection is established. The  connection could fail, but the process behind a connection failure is  beyond the scope of this article.

Once the connection is established, it remains open until both ends decide to close it, by going through a similar handshake.

When we throw HTTP over TCP, we now have an HTTP client (typically a  browser) that initiates the TCP connection and sends the first data  packet (a `GET` request, for example). If we’re using  HTTP/1.1 (which almost everyone does today), then the default will be to  use HTTP keep-alive (`Connection: keep-alive`). This means  that several HTTP requests may take place over the same TCP connection.  This is good, because it means that we reduce the overhead of the  handshake (three extra packets).

Now, unless we have [HTTP pipelining](http://en.wikipedia.org/wiki/HTTP_pipelining) turned on (and most browsers and servers turn it off), these requests will happen serially.

![HTTP keep-alive](http://www.smashingmagazine.com/wp-content/uploads/2011/10/http-keepalive.png)

We can now modify our code a bit to take the time of the TCP handshake into account, and measure latency accordingly.

`01``var` `t=[], n=2, tcp, rtt;`

`02``var` `ld = ``function``() {`

`03``   ``t.push(+``new` `Date);`

`04``   ``if``(t.length > n)`

`05``     ``done();`

`06``   ``else` `{`

`07``     ``var` `img = ``new` `Image;`

`08``     ``img.onload = ld;`

`09``     ``img.src=``"/1x1.gif?"` `+ Math.random()`

`10``                         ``+ ``'='` `+ ``new` `Date;`

`11``   ``}`

`12``};`

`13``var` `done = ``function``() {`

`14``  ``rtt=t[2]-t[1];`

`15``  ``tcp=t[1]-t[0]-rtt;`

`16``};`

`17``ld();`

With this code, we can measure both latency and the TCP handshake  time. There is a chance that a TCP connection was already active and  that the first request went through on that connection. In this case,  the two times will be very close to each other. In all other cases, `rtt`, which requires two packets, should be approximately 66% of `tcp`,  which requires three packets. Note that I say “approximately,” because  network jitter and different routes at the IP layer can make two packets  in the same TCP connection take different

lengths of time to get through.

You’ll notice here that we’ve ignored the fact that the first image  might have also required a DNS lookup. We’ll look at that in part 2.

### Measuring Network Throughput With JavaScript

Again, our first instinct with this test was just to download a large image and measure how long it takes. Then `size/time` should tell us the throughput.

For the purpose of this code, let’s assume we have a global object called `image`, with details of the image’s URL and size in bits.

`1``// Assume global object`

`2``// image={ url: …, size: … }`

`3``var` `ts, rtt, bw, img = ``new` `Image;`

`4``img.onload=``function``() {`

`5``   ``rtt=(+``new` `Date - ts);`

`6``   ``bw = image.size*1000/rtt;    ``// rtt is in ms`

`7``};`

`8``ts = +``new` `Date;`

`9``img.src=image.url;`

Once this code has completed executing, we should have the network throughput in kilobits per second stored in `bw`.

Unfortunately, it isn’t that simple, because of something called [TCP slow-start](http://en.wikipedia.org/wiki/Slow-start).

#### Slow-Start

In order to avoid network congestion, both ends of a TCP connection  will start sending data slowly and wait for an acknowledgement (an ACK  packet). Remember than an ACK packet means, “I ACKnowledge what you just  sent me.” Every time it receives an ACK without timing out, it assumes  that the other end can operate faster and will send out more packets  before waiting for the next ACK. If an ACK doesn’t come through in the  expected timeframe, it assumes that the other end cannot operate fast  enough and so backs off.

[![TCP window sizes for slow-start](http://www.smashingmagazine.com/wp-content/uploads/2011/10/tcp-windows.png)](http://www.smashingmagazine.com/wp-content/uploads/2011/10/tcp-windows.png)

This means that our throughput test above would have been fine as  long as our image is small enough to fit within the current TCP window,  which at the start is set to 2. While this is fine for slow networks, a  fast network really wouldn’t be taxed by so small an image.

Instead, we’ll try by sending across images of increasing size and measuring the time each takes to download.

For the purpose of the code, the global `image` object is now an array with the following structure:

`1``var` `image = [`

`2``    ``{url: …, size: … }`

`3``];`

An array makes it easy to iterate over the list of images, and we can  easily add large images to the end of the array to test faster network  connections.

`01``var` `i=0;`

`02``var` `ld = ``function``() {`

`03``   ``if``(i > 0)`

`04``      ``image[i-1].end = +``new` `Date;`

`05``   ``if``(i >= image.length)`

`06``      ``done();`

`07``   ``else` `{`

`08``      ``var` `img = ``new` `Image;`

`09``      ``img.onload = ld;`

`10``      ``image[i].start = +``new` `Date;`

`11``      ``img.src=image[i].url;`

`12``   ``}`

`13``   ``i++;`

`14``};`

Unfortunately, this breaks down when a very slow connection hits one of the bigger images; so, instead, we add a `timeout` value for each image, designed so that we hit upon common network connection speeds quickly. Details of the image sizes and `timeout` values are listed [in this spreadsheet](https://spreadsheets.google.com/ccc?key=0AplxPyCzmQi6dDRBN2JEd190N1hhV1N5cHQtUVdBMUE&hl=en_GB).

Our code now looks like this:

`01``var` `i=0;`

`02``var` `ld = ``function``() {`

`03``   ``if``(i > 0) {`

`04``      ``image[i-1].end = +``new` `Date;`

`05``      ``clearTimeout(image[i-1].timer);`

`06``   ``}`

`07``   ``if``(i >= image.length ||`

`08``         ``(i > 0 && image[i-1].expired))`

`09``      ``done();`

`10``   ``else` `{`

`11``      ``var` `img = ``new` `Image;`

`12``      ``img.onload = ld;`

`13``      ``image[i].start = +``new` `Date;`

`14``      ``image[i].timer =`

`15``            ``setTimeout(``function``() {`

`16``                       ``image[i].expired=``true`

`17``                    ``},`

`18``                    ``image[i].timeout);`

`19``      ``img.src=image[i].url;`

`20``   ``}`

`21``   ``i++;`

`22``};`

This looks much better — and works much better, too. But we’d see  much variance between multiple runs. The only way to reduce the error in  measurement is to run the test multiple times and take a summary value,  such as the median. It’s a tradeoff between how accurate you need to be  and how long you want the user to wait before the test completes.  Getting network throughput to an order of magnitude is often as close as  you need to be. Knowing whether the user’s connection is around 64 Kbps  or 2 Mbps is useful, but determining whether it’s exactly 2048 or 2500  Kbps is much less useful.

### Summary And References

That’s it for part 1 of this series. We’ve looked at how the packets  that make up a Web request get through between browser and server, how  this changes over time, and how we can use JavaScript and a little  knowledge of statistics to make educated guesses at the characteristics  of the network that we’re working with.

In the next part, we’ll look at DNS and the difference between IPv6  and IPv4 and the WebTiming API. We’d love to know what you think of this  article and what you’d like to see in part 2, so let us know in a  comment.

Until then, here’s a list of links to resources that were helpful in compiling this document.

- [Greg’s Cable Map](http://cablemap.info/), Greg Mahlknecht

Aggregated information about undersea network cables.

- “[Transmission Control Protocol](http://en.wikipedia.org/wiki/Transmission_Control_Protocol),” Wikipedia

This page links to all of the RFCs.

- [*TCP/IP Illustrated, Vol. 1: The Protocols*](http://www.amazon.com/TCP-Illustrated-Vol-Addison-Wesley-Professional/dp/0201633469), by Richard Stevens

A link to the book on Amazon.

- “[Slow-Start](http://en.wikipedia.org/wiki/Slow-start),” Wikipedia

Also, see the links above for congestion control and Nagle’s Algorithm.

- “[Bandwidth Images Sizes](https://spreadsheets.google.com/ccc?key=0AplxPyCzmQi6dDRBN2JEd190N1hhV1N5cHQtUVdBMUE&hl=en_GB),” Google Spreadsheet

This is based on the research done while building Boomerang.

- [Boomerang](http://github.com/bluesmoon/boomerang/)

The Boomerang project on GitHub, where much of this has been implemented.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
