# 𝗚𝗿𝗮𝗽𝗵𝗤𝗟 vs 𝗴𝗥𝗣𝗖 vs 𝗥𝗘𝗦𝗧

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-07-13T07:11:00.002-07:00
- **Last updated:** 2023-07-13T07:12:49.276-07:00
- **Labels:** application architecture architecture GraphQL gRPC REST
- **Original article:** [https://honeyvig.blogspot.com/2022/07/vs-vs.html](https://honeyvig.blogspot.com/2022/07/vs-vs.html)
- **Blogger post ID:** `4077542981547106507`

---

Developers can pick from a
variety of client-server communication protocols when it comes to
designing an application. Utilizing GraphQL, gRPC, and REST is rather
common in contemporary projects. Each protocol can provide a variety of
advantages depending on the requirements of your application.

𝗚𝗿𝗮𝗽𝗵𝗤𝗟
 is a flexible approach for making data requests that focuses on
specific requests and provides only what is necessary. The fact that
GraphQL is client-driven distinguishes it from other APIs. Instead of
handling it the standard way, where the client makes all the decisions.
Its 𝗮𝗱𝘃𝗮𝗻𝘁𝗮𝗴𝗲𝘀 are that it is language agnostic, requests are
made through a single endpoint, and it is strongly typed, as it has
schemas.

𝗥𝗘𝗦𝗧 is
the most popular one. It is a great fit when a domain can be described
as a set of resources. REST is a stateless architecture for data
transfer. Some 𝗮𝗱𝘃𝗮𝗻𝘁𝗮𝗴𝗲𝘀 of REST are that is a
well-established standard, it is simple to use, and have good caching
support.

𝗴𝗥𝗣𝗖 is a
method that offers a lightweight and rapid system for obtaining data.
Here, the primary distinction is in the way it describes its contract
negotiations. It relies on contracts; the architecture is not what
governs the negotiation; it is the relationship between the server and
the client. While handling and calculations are delegated to a remote
server housing the resource, the majority of power is used on the client
 side. Its main 𝗮𝗱𝘃𝗮𝗻𝘁𝗮𝗴𝗲𝘀 are that it has lightweight
clients, it is highly efficient as it uses protocol buffers to
send/receive data, and it's open source too.

The comparative chart is given below,

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEifNHLY9UrJkVPUpzX84zapaGP_eiLAn4YLsOupjqgZScKrg_XYIaREP3BrU2SGNGt2RF-BZjS0LDISIPAPAxAatrKTetm_SWrLuvK2fVHi8ODSKZtwCWFnaZyWeKiDu5r1v-8XDVJZFtSiu6mM0q1lCsddvX1CPHKx7Zdj8QPUBkFFsFYHDajeJYLE/w442-h388/grpc%20vs%20rest.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEifNHLY9UrJkVPUpzX84zapaGP_eiLAn4YLsOupjqgZScKrg_XYIaREP3BrU2SGNGt2RF-BZjS0LDISIPAPAxAatrKTetm_SWrLuvK2fVHi8ODSKZtwCWFnaZyWeKiDu5r1v-8XDVJZFtSiu6mM0q1lCsddvX1CPHKx7Zdj8QPUBkFFsFYHDajeJYLE/s838/grpc%20vs%20rest.png)

So, 𝘄𝗵𝗲𝗻 𝘁𝗼 𝗰𝗵𝗼𝗼𝘀𝗲 each of those protocols:

- Use 𝗥𝗘𝗦𝗧 if you're building a CRUD-style web application or you work with well-structured data.

-  Use 𝗴𝗥𝗣𝗖 if your API is private and it's about actions. Also, if performances are important.

- Use
 𝗚𝗿𝗮𝗽𝗵𝗤𝗟 if you are having public API which needs to be flexible
in customizing requests and you want to add data from different sources
into a public API.

As
 you can see, each of these choices has specific uses and benefits. In
this case, there is no clear winner, so what you should use or, more,
what you want to use depends on your objectives and strategy.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
