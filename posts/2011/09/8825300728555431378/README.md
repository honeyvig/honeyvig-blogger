# http-equiv: Meta Attribute Values for http-equiv

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-09-12T06:18:00.001-07:00
- **Last updated:** 2011-09-12T06:18:42.158-07:00
- **Labels:** Browser, HTML, Web Development
- **Original article:** [https://honeyvig.blogspot.com/2011/09/http-equiv-meta-attribute-values-for.html](https://honeyvig.blogspot.com/2011/09/http-equiv-meta-attribute-values-for.html)
- **Blogger post ID:** `8825300728555431378`

---

The http-equiv attribute is used by servers to gather information about a  page using the HTTP header.  The meta tag’s  http-equiv attribute set  is similar to a http header. The attribute lets you to send additional  information to the browser in the http header.  I rarely use any  http-equiv meta elements other than content-type, and had never really  thought about them for any purpose other than caching, So, as I looked  deeper into the possible values, I thought I would “share”. There isn’t  as much depth to this post as my usual endeavors, but hopefully this  will make a good resource to bookmark.
### Structure of Meta Element

The structure of the meta element is:

`http-equiv="*value*" content="*value***" />`

Do **not** include the name attribute in the meta when the http-equiv attribute is included.

**Do** include the content attribute. Below are the various values for the http-equiv attribute:

### Values for `http-equiv`

content-type” content=”*type*; charset=*charset*” />
*http-equiv=”content-type”* indicates the type of data sent  to the browser, enabling the browsers to know what to do with  data  received. The  element, in all its forms, are optional.  Content-type is the one you really don’t want to omit. For English sites  use . There are many other possible values for  content, such as  for Japanese sites.
expires” content=”*date*” />
The *date* indicates the date and time that the document is  set to expire. When the date is reached, the document will be reloaded  even if the document is stored in the cache. This  element  is used to disable caching of the document: simply put a date that has  passed in the date, and this will cause the browser to fetch new files.  Put a date far into the future if you want the page to be cached. Note  that IE6 will fetch the content of a users home page when a new browser  window is opened, even if you set it to cache.
set-cookie” content=”*name*=*value*; expires=*date*; path=*url*“” />
The *name* is the name of the cookie.The* value *is the value to be set for that named cookie. The *date*  is the date and time when the cookie will be deleted from the the  computer. The date is optional. If you don’t include an expiration date  and time, the cookie  will be deleted when you exit the browser. You can  include more than one http-equiv=”**set-cookie**” if you need to set more than one cookie name/value pair.
content-encoding” content=”*data encoding*” />
Indicates the encoding of the returned data; usually the compression type. For g-zipped documents, use content-encoding” content=”gzip” />
allow” content=”*methods*” />
Supposedly you include methods supported by server, but I’ve never seen this in action.
date” content=”*date*” />
Include the date and time that the page was created.
last-modified” content=”*date*” />
The content is the date and time the page was last modified.
location” content=”*n; url*” />

refresh” content=”*n*;url=*url*” />
ex.
ex. *n*  is the interval at which time the page should be refreshed: in our  example, the page will refresh every 12 seconds. If included, *url *is  the location the page will redirect to. Our second example would cause  the page to redirect to Community MX after 3 seconds. Please do NOT use  this method to redirect to a new URL. It is not accessible.**
window-target” content=”*location*” />
The http-equiv=”**window-target**” specifies the “named  window” of the current page. The main use is to  prevent a page from  appearing inside another framed page: . Usually this means that  the Web browser will force the page to go the top frameset.
www-authenticate” content=”" />
http-equiv=”**www-authenticate**” is one method of  providing basic access authentication, but providing such authentication  in such a visible manner is not recommended for security reasons.
 pics-label” content=’*labellist*‘ />
The Platform for Internet Content Selection (PICS) is a standard for  labeling online content: basically online content rating. To generate  the *labelist*, visit [safesurf](http://www.safesurf.com/classify/) or another [labellist generator](http://vancouver-webpages.com/VWP1.0/VWP1.0.gen.html). Note that the content attribute uses single quotes, because the PICS label syntax uses double quotes.
pragma” content=”*option*” />
cache-control” content=”*option*” />
You can use the http-equiv=”expires” with a past date to ensure that  the browser retrieves fresh files from the server (rather than  caching). Since not all client browsers and caching devices (e.g. proxy  servers) are known to successfully implement all no-caching options,  include multiple no-caching options, including:
```text

```

 content-language” content=”*language*-*Country*” />
Enables language specification, enabling search engines to accurately categorize the document into language and country. The *language* is the main language code, and the *country*  is the country where the dialect of the language is more specific, such  as en-US versus en-GB, US English versus English spoken in Great  Britain. content-language” content=”de-AU” /> would be German as is spoken in Austria.
content-script-type” content=”*language*“>
The default script language for the script element is javascript. If  you aren’t using JavaScript as your default, declare  informs the  browser which type of scripting language you are using by default: is  this case, Visual Basic.
page-enter” content=”revealtrans(duration=*seconds*,transition=*num*)” />

page-exit” content=”revealtrans(duration=*seconds*,transition=*num*)” />
Page-enter and page-exit are Microsoft proprietary transitions that  only work in Internet Explorer. The seconds is how long the transition  should take, and num is an integer between 0 and 23, correlated with a  specific type of transition (23 is random).. There are 23  transitions, from 0 – 22. A transition with value of 23 is allows  Internet Explorer to randomly select from the 23 available transitions.  page-enter” content=”blendTrans(duration=*sec*)” /> is another value.
imagetoolbar” content=”no”>
Another IE specific (which means you shouldn’t use it) http-equiv  value is “imagetoolbar”. In some versions of Internet Explorer, when an  image is hovered, an image toolbar appears.  enables the disabling of the  image toolbar. **Notes**:

The following characters appearing within the content must be escaped using SGML entities:

 ‘ ‘ single quote

 & & ampersand

 > > greater than

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
