# Efficient stylesheet minification in C#

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-09-29T08:31:00.001-07:00
- **Last updated:** 2011-09-29T08:32:31.424-07:00
- **Labels:** .NET, asp.net, IE bugs, IE CSS, IIS 7.0, Web.config, website, Website performance
- **Original article:** [https://honeyvig.blogspot.com/2011/09/i-was-encouraged-to-post-code-that-does.html](https://honeyvig.blogspot.com/2011/09/i-was-encouraged-to-post-code-that-does.html)
- **Blogger post ID:** `4483094782242068249`

---

I was encouraged to post the code that does the actual minification.

public static string RemoveWhiteSpaceFromStylesheets(string body)

{

  body = Regex.Replace(body, @"[a-zA-Z]+#", "#");

  body = Regex.Replace(body, @"[\n\r]+\s*", string.Empty);

  body = Regex.Replace(body, @"\s+", " ");

  body = Regex.Replace(body, @"\s?([:,;{}])\s?", "$1");

  body = body.Replace(";}", "}");

  body = Regex.Replace(body, @"([\s:]0)(px|pt|%|em)", "$1");

  // Remove comments from CSS

  body = Regex.Replace(body, @"/\*[\d\D]*?\*/", string.Empty);

  return body;

}

The method takes a string of CSS and returns a minified version of it. The method have been modified for demo purposes, so you might want to optimize the code yourself.

[http://www.winhost.com/go/go.aspx?i=12517](http://www.winhost.com/go/go.aspx?i=12517)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
