# Routing in MVC5

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-08-28T00:01:00.000-07:00
- **Last updated:** 2015-09-21T00:01:37.835-07:00
- **Labels:** .NET, asp.net, Coding, mvc, MVC5, Routing, WebDevelopment
- **Original article:** [https://honeyvig.blogspot.com/2015/08/routing-in-mvc5.html](https://honeyvig.blogspot.com/2015/08/routing-in-mvc5.html)
- **Blogger post ID:** `4872467317475247660`

---

In old web frameworks like classic ASP, there used to be a direct
relationship between the URL requested and the file on disk. For
example, when we requested http://www.mysite.com/index.aspx, we used to
get the index.aspx file. In contrast, in ASP.NET MVC, URL is generally
mapped to an action method in controller class which decides what is
supposed to be the response.

##
Routing

Routing is the mechanism for URL pattern matching to controller action
method. Simplistically, it maintains a list of patterns in a table and
when a request comes in, it matches those patterns one by one and
returns the first successful match. If none of the patterns match, we
get 404 Not Found error.

We can add new routes by adding to the static routes property of RouteTable class. Let's take a look at

the default code we find in RouteConfig.cs file.

```text
public static void RegisterRoutes(RouteCollection routes)

        {

            routes.IgnoreRoute("{resource}.axd/{*pathInfo}");

            routes.MapRoute(

                name: "Default",

                url: "{controller}/{action}/{id}",

                defaults: new { controller = "Home", action = "Index", id = UrlParameter.Optional }

            );

        }

```

In the code above, routes.MapRoute is setting the name of the route to
Default. The name is not going to affect the URL mapping, it's just
there to uniquely identify the route. The url specifies the pattern to
be matched. So, here it says that controller name, action name and id
are supposed to be separated by forward slash "/". Then defaults as the
names suggests assigns defaults as HomeController and Index action
method. The id does not have a default value but it is specified as
optional.

So when I run the application for the first time without any controller
and action name in URL, I get the response provided by Home Controller's
 Index Action method.

routes.IgnoreRoute is basically an instruction to routing mechanism to
ignore any request that matches this pattern. So the statement will
ignore all the requests which have the extension .axd. On such requests
normal ASP.NET handling will occur which is dependent on existing
HttpHandler mappings.

###
Considerations for Routing

When routing handles URL requests, it tries to match the URL of the
request to a route. Matching a URL request to a route depends on all the
 following conditions:

- The route patterns that we have defined or the default route patterns, if any, that are included in our project type.

- The order in which we added routes to the Routes collection.

- Default values that we have provided for a route, if any.

- Constraints that we have provided for a route, if any.

- Whether we have defined routing to handle requests that match a physical file.

###
Route Debugger

Debugging routes can be frustrating some times. We might think that this
 pattern should match but somehow we don't get the expected result. For
this purpose, I will highly recommend RouteDebugger. Simply add the
Nuget package called RouteDebugger. Once added, we can control the
visibility of the table using this entry in web.config file.

<add key="RouteDebugger:Enabled" value="true" />

###
Conclusion

Routing is pretty easy to start with but it takes a long time to master.
 Routes are also part of the application interface to the user and
having proper intuitive routes improve user experience as well as search
 engine optimization.

I will cover Attribute Routing in my next post. For future updates to my weekly blog, please subscribe to the blog

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
