# Tips for Coding a Solid Frontend Interface in HTML5/CSS3

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2013-01-26T07:34:00.000-08:00
- **Last updated:** 2013-01-26T07:34:00.314-08:00
- **Labels:** Design, Web Design
- **Original article:** [https://honeyvig.blogspot.com/2013/01/tips-for-coding-solid-frontend.html](https://honeyvig.blogspot.com/2013/01/tips-for-coding-solid-frontend.html)
- **Blogger post ID:** `1592952607175036562`

---

Website interfaces often require a large starting point to get going.
 You’ll need to spend some time planning out a design style or simple
prototype in advance. But how do you go about starting the HTML5/CSS3
development cycle?

[![Featured Image - custom HTML and CSS code editor](http://webdesignledger.com/wp-content/uploads/2012/10/01-featured-image-html-css-editor.jpg)](http://www.flickr.com/photos/tucamon/5712845614/)

In this article I would like to share a few tips and tricks for
coding a spectacular frontend. Web development has never been easier to
learn, but there are also a lot of ideas to follow along with.
Experienced developers know what to look for and how to construct their
pages for easy readability. These models are great to use not just for
your own personal projects, but also on collaborations and with open
source code releases.

###
Make your Documents Simple

This is my golden rule which I cannot pass onto enough developers.
There is a tendency to overuse HTML elements and implement a lot of
different classes within your markup. However I feel that any amount of
space saved will improve the final result.

For example, most of my core div IDs are composed of the fewest letters possible. I’ll use **#w**
 for my wrapper div since it’s a quick reference and easy to identify. I
 would suggest carrying this method further into your CSS classes,
because those are often used repeatedly in a webpage.

[![CSS document properties and stylesheet design](http://webdesignledger.com/wp-content/uploads/2012/10/02-css-properties-selectors-stylesheet.jpg)](http://www.flickr.com/photos/natachavonbraun/4645212202/)

As another example I will often use **.c** for my
container classes. These are often set to a maximum width and contain
internal elements within a layout. Utilize this naming scheme to the
point where you can still quickly recognize the conventions without
becoming overly confusing. Obviously the class **.tag** is still shorter and easier than *.linktag* or *.linkTag*.

Data markup should also be fairly straightforward and easy to scroll
through. Use HTML elements where they are appropriate – list items for
lists, code/pre tags for source code, and [tables for displaying tabular data](http://webdesignledger.com/tips/how-when-to-build-website-content-using-tables).

###
Perform Browser Checks

This rule should be relative to your layout but still pertains onto
all web developers. When you’re coding a website layout it’s commonplace
 to initially test your changes in a single browser. This is just easier
 since you don’t want to open 3 or 4 browsers after every little change.

[![Reddit.com on Mac OS X Opera Web Browser](http://webdesignledger.com/wp-content/uploads/2012/10/03-reddit-website-opera-browser-osx.jpg)](http://www.flickr.com/photos/lukeroberts/2973868330/)

But it’s important that you do take the time for browser-specific
updates and bug fixes. You would be surprised how many valid HTML5
layouts will still break when ported over into Safari, Opera, or IE9. A
good strategy is to build your layout to fit perfectly into whatever you
 normally use for a web browser. Then after you feel the job is complete
 enough go back and run some tests in all the other various rendering
engines.

My default list includes Google Chrome, Mozilla Firefox, Internet
Explorer 7-9, Opera, and Safari. If you are building a responsive layout
 it’s not a bad idea to check on mobile browsers, too. Both iOS and any
Android smartphones will have different screen resolutions. These come
into play if your responsive media queries aren’t implemented correctly.

###
Frontend Code Validation

This isn’t a requirement in the coding process but it’s nice to get
into the habit of validating your webpages. The newest models do not
cater to every meta tag and older XHTML specifications, so it’s common
to find errors in your validation. But keep in mind this doesn’t mean
your website is improperly coded. And it definitely doesn’t mean you
must go back and “fix” your code.

[![Mozilla Firefox web browser validator html/css](http://webdesignledger.com/wp-content/uploads/2012/10/04-firefox-browser-validator-www-internet.jpg)](http://www.flickr.com/photos/cyberdees/5544255850/)

For some clients these validation services may be mandatory. Not
everybody will care about these labels since they are exactly that –
just a label. But for those interested here is a nice [HTML5 validator](http://validator.w3.org/nu/) put out by the W3C(World Wide Web Consortium).

The W3C is full of people who debate the rules for new specs such as
HTML5 and CSS3, so their website is certainly an authority on
development techniques. They also have a [CSS Validator](http://jigsaw.w3.org/css-validator/) if you want to give that a shot, too. There are many properties which will return an error such as **-webkit-text-size-adjust**.
 This is completely valid for mobile webkit browsers, and although it’s
just an example you should try to ignore these egregious blacklistings
of vendor-specific prefixes.

###
Learning from Past Mistakes

I think we all make mistakes at times because we’re only human. But
mistakes come with the responsibility of admitting you were wrong and
changing your techniques in the future. Not everybody will do this last
step, and so they’ll continue making the same mistakes repeatedly.

It can be rough to accept there are parts of a website layout that
you’ve completely overlooked. It can be helpful to have a couple web
developers who you trust look over any skeptical source code. There are
times when you’re staring at a project for hours and just cannot find
the problem. It has happened to me a number of times and the quickest
solution is often through a third party.

If you are not familiar with [Stack Overflow](http://stackoverflow.com/)
 then I definitely recommend setting up an account. You can register
with an e-mail/password or through another service like Twitter or
Google. OAuth is a very secure method since it’s one-click login without
 memorizing another password. The community is extremely helpful and
very intelligent on a number of languages.

[![Flying above San Francisco, California houses](http://webdesignledger.com/wp-content/uploads/2012/10/05-san-francisco-from-the-air-california.jpg)](http://www.flickr.com/photos/trexcali/2141631016/)

But my final point is to **never get discouraged** and
never give up! Other developers are usually very friendly and happy to
offer support where possible. Just be sure you can learn from other devs
 and take their lessons to heart. In a big world there will always be
people with more knowledge on these topics. Advancing your education is
all about what you do with this knowledge and how you apply any new
found skills into your future projects.

###
Final Thoughts

Web development encompasses such a wide spectrum of languages and
server knowledge. You really do need to spend a long time studying
techniques and practicing your ideas before you will feel completely
comfortable. But what a better time to advance your knowledge than right
 now?

I hope this article can offer just a few ideas to get you focused on
bare-bones frontend development. HTML5/CSS3/JS are all individual
languages within themselves. But as you go through the process to learn
each one you’ll understand how they fit into the grandiose schematic for
 brilliant websites. Along with my suggested links feel free to share
your own ideas with us in the post discussion area below.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
