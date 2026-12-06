# Custom Error And Stack Trace in MVC

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-09-09T00:21:00.000-07:00
- **Last updated:** 2015-09-21T00:21:37.095-07:00
- **Labels:** .NET, asp.net, Custom Error, custom error in web config, hide stack trace, mvc, MVC5, Security, Security in MVC, set custom error, set custom error in .net, Stack trace, WebDevelopment
- **Original article:** [https://honeyvig.blogspot.com/2015/09/custom-error-and-stack-trace-in-mvc.html](https://honeyvig.blogspot.com/2015/09/custom-error-and-stack-trace-in-mvc.html)
- **Blogger post ID:** `418523882997030980`

---

In today's blog post, we will be discussing how harmful can a visible stack trace be and how we can avoid it.

###
Stack Trace

When the application throws an exception, we see the stack trace in the
browser. This information is very valuable to someone who is trying to
compromise your web application. The stack trace exposes the internal
code structure and framework information. It also shows what caused the
exception and it gives insight to the outsider how he can make the
application fail.

###
Custom Error

In order to avoid leaking such information, we must set the customError
mode in the config file. Inside system.web section of the web.config, we
 can set custom errors like this:

    <customErrors mode="On" defaultRedirect="/Error/Error">

      <error statusCode="403" redirect="/Error/UnAuthorized"/>

    </customErrors>

The mode can be set to On, Off or RemoteOnly - depending on the
application needs. defaultRedirect is set to the path to which to
redirect once an unhandled exception occurs. We can also set specific
paths for different status codes. For example, for 403 Forbidden, we
might want to show a separate view.

Here is how the ErrorController looks like:

```text
public class ErrorController : Controller

    {

        public ActionResult Error()

        {

            return View();

        }

        public ActionResult UnAuthorized()

        {

            return View();

        }

    }

```

###
Conclusion

Proper Configuration for custom error is important for the safety of the
 web application. Custom Error setting in web config allows us to hide
the sensitive information from being misused.

For future updates to my weekly blog, please subscribe to my blog via
 the "Subscribe By Email" feature at the right.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
