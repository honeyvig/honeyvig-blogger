# Block Quotes and Pull Quotes: Examples and Good Practices

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-10-24T20:58:36.249-07:00
- **Last updated:** 2026-10-24T20:58:36.250-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/10/block-quotes-and-pull-quotes-examples.html](https://honeyvig.blogspot.com/2026/10/block-quotes-and-pull-quotes-examples.html)
- **Blogger post ID:** `6113581051465151601`

---

**Quotes** are used to emphasize excerpts of text. Since users almost never read but scan we need to provide them with some focus anchors to fix their attention to the most important parts of our articles. Furthermore, quotes are always used for testimonials and sometimes for blog comments. They can be styled using graphics, CSS and a little bit of JavaScript. Sometimes, creative dynamic solutions can be applied as well.

This post presents **creative examples and best practices for design of pull quotes**. We’ve tried to identify some common solutions and interesting approaches you may want to use or develop further in your projects.

## Aren’t all these quotes the same? 

No. First of all: quote ≠ block quote ≠ pull quote. **Pull quotes** are short excerpts from the presented text. They are used to pull a text passage out of the reader’s flow and give it a more dominant position in the post or the article.

**Quotes** are used to emphasize excerpts of text. Since users almost never read but scan we need to provide them with some focus anchors to fix their attention to the most important parts of our articles. Furthermore, quotes are always used for testimonials and sometimes for blog comments. They can be styled using graphics, CSS and a little bit of JavaScript. Sometimes, creative dynamic solutions can be applied as well.

This post presents **creative examples and best practices for design of pull quotes**. We’ve tried to identify some common solutions and interesting approaches you may want to use or develop further in your projects.

## Aren’t all these quotes the same? 

No. First of all: quote ≠ block quote ≠ pull quote. **Pull quotes** are short excerpts from the presented text. They are used to pull a text passage out of the reader’s flow and give it a more dominant position in the post or the article.

[https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d6d568c5-f35b-44c1-a124-178537bade53/andy.gif)

*Pull quote included into an article. The pulled out passage is mentioned few blocks further.*

Just like a pull quote **blockquote** (actually *block quotations*) are also set off from the main text as a distinct paragraph or block. However, they refer to some external citation which isn’t already mentioned in the article. Block quotations are usually placed within the reader’s flow.

Finally, “normal” **quotes** cite the content found in some other sources and are included to support the content rather than dominate over it.

## Blockquote vs. Q vs. Cite 

According to HTML specifications, there are three elements which are supposed to semantically mark up quotations, namely `<blockquote>`, `<q>` and `<cite>`. Although all intended to markup quotes, they should be used in different contexts. So when should you use what? [HTML Dog](https://htmldog.com/reference/htmltags/) provides a nice and compact overview of these elements:

###

 

**blockquote** is a large quotation. The content of a blockquote
element must include block-level elements such as headings, lists, paragraphs
or div’s. This element can also have an optional attribute `cite`
that specifies the location (in the form of a URI) where the quote has come from. Example:

```text
`<blockquote cite="https://www.htmldog.com/reference/htmltags/blockquote/">

 <p>A large quotation. The content of a blockquote element must include block-level elements such as headings, lists, paragraphs or div's.</p>
 <p>cite can be used to specify the location (in the form of a URI) where the quote has come from.</p>

</blockquote>
`
```

Copy

### <q> [#](https://www.smashingmagazine.com/2008/06/block-quotes-and-pull-quotes-examples-and-good-practices/#lt-q-gt)

**q** is a small quotation. The content of this element is an in-line quote. Modern browsers know how to interpret `<q>` which is why you can style quotations using this HTML-elements via CSS. Example:

```text
`<p>Bob said <q>sexy pyjamas</q> but Chris said <q>a kimono</q></p>`
```

Copy

Although `<q>` is almost never used, it has some useful properties. For instance, you can **specify the appearance of quotes** within the `<q>`-element via CSS. That’s reasonable as different languages use different quotation marks for the same purpose. For instance, these ones:

```text
`Q {}
Q { quotes: '»' '«' }
Q { quotes: '„' '“' }`
```

Copy

Modern browsers support this way of styling. Of course, Internet Explorer (even in its 8th version) doesn’t support it although it knows `<q>` pretty well. In particular, since some problems with encoding of quotes can appear sometimes it’s useful to provide numeric values (see below).

According to standards you can even specify the appearance of quotation marks depending on the browser’s language of the user. This is how a W3C-example looks like:

```text
`:lang(fr) > Q { quotes: '« ' ' »' }
:lang(de) > Q { quotes: '»' '«' '2039' '203A' }`
```

Copy

As lovely as they may be, pull quotes have inherent problems in the way they are placed in the middle of HTML content. To a visual, CSSenabled browser all might seem hunky-dory, but to those browsers that are not CSS-abled and fall back on the plain HTML or to screen readers for visually impaired users, the pull quotes will appear slap bang in the middle of the main content. A quote suddenly appearing between two paragraphs is clearly out of place and will confusingly break the flow.

If you are using pull-quotes, it is wise to provide a little extra information for users who would stumble on this problem. In the XHTMLyou can provide a message, hidden from view with CSS that reads something like “Start of pull-quote” before the quote and then “endquote” after it.You could even have a link similar to the “skip navigation” link, which would offer the user the ability to skip the pull-quote and continue to the main content.

### <cite> 

**cite** defines an in-line citation or reference to another source. Example:

```text
`<p>And <cite>Bob</cite> said <q>No, I think it's a banana</q>.</p>`
```

Copy

Summing up: for large quotes use *blockquote*, for small quotes use *q* and for references to another sources *cite* should be used. In practice, usually only *blockquote* and *q* are used.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Gallery of Pull Quotes and Citations 

Quotes, braces, lines, dialogue boxes, balloons — there are some paths a designer can take to create a beautiful and **memorable quote**. Design solutions vary in colors, forms, and sizes. Different techniques produce different result: However, it is important that it is clear to the visitors that the quote is a quote. Otherwise, it becomes easy to keep track on the content.

Keep in mind: pull quotes shouldn’t be used too often, they shouldn’t be too large, and they shouldn’t be included for the wrong purposes. In most cases an ordinary article should have at most 1-2 pull quotes. Otherwise, they lose their appeal, and the article becomes harder to scan.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e9d74c26-9e9b-46e9-b555-70ebefab9a16/99.gif)

Take a look at the example above. 99designs uses a block quotation to emphasize what the site is about. However, the text put in the quotes actually isn’t a quotation. We do not know why quotation mark is used in this case. We do know, though, that they shouldn’t be used in this context.

## 1. Simple indentation 

In most cases simple indentation is enough. In this case, the **structure of the content makes clear** that the intended content is taken out from the main content flow. However, using this approach you need to make sure you have a very intuitive typographic and visual hierarchy and the indentation won’t be misunderstood. Often *italics* are used to indicate that the content is a quote, and sometimes quotation is centered. The latter technique, however, is used quite rarely.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8072a25a-f29c-4ab8-b855-980b964de687/webr.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/87436544-6690-408c-b07e-aa8340e8a9a6/prax.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d1c133a2-8241-4a67-9cd4-642cd17a3553/matt.jpg)

## 2. Quotes and indentation 

Another standard approach for design of pull quotes is to use the quote itself as a visual element to clearly indicate what the text passage is supposed to stand for. This technique is by far the most popular one and there is a good reason behind it: it unambiguously communicates the meaning of the text block. Surprisingly, the quote visuals are almost always **placed on the left of the quote**. You may try to experiment with quote on the right, or at the bottom of the passage.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b8f162e6-11cb-4a4f-a6e5-13ca7957f08c/block.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f1e31adf-8a80-4e86-9771-159356eab4d0/ala.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f3c6d218-cd33-45f9-af5c-84f100547960/dville.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/547422d0-1df9-4db2-bcd6-a9391ab06e04/artyp.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/2a15015e-857c-4d1f-8d40-7de42f7882dc/shaun.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/be842b52-58f4-4cbd-881e-e6c52b5b71ac/456.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/979040a6-3e67-4369-be6b-8bb3d2cbf523/el.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f89def57-a52b-4534-98bd-e71c7e9ebd82/webstr.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9ce51ccd-6028-40cc-ac5a-430d4f0025a2/mezzo.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/38d4435d-f714-4601-a85f-86ad1274fe5d/wish.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/74ad47db-22be-489a-a6fc-231a2d70d5b0/45rb.jpg)

## 3. Lines and indentation 

Standard, most usual and recommended way of designing blockquotes.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/548a4f96-b77e-4c91-b6c8-de90c9eb7af6/coda.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9615a296-9cd9-42a5-b3c5-1543f4fd7e49/oneman.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/fa12a104-3471-4d6e-8708-f5b492a75c27/sfl2.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/68f77873-6ed0-42cc-8210-ef8b8f631e03/sh1.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0822dadb-9b32-475b-9d0d-d153b2e74fcd/sh2.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8524fa6d-8474-4ef7-8d3b-288c97de7292/ilove.jpg)

## 4. Quotations highlighted with a color 

Frequently designers use indentation together with a **variation of **color which is applied to the quote. Usually if the layout is dark quotes are presented in colors which are darker than the main content. And if the layout is light the quote is presented in lighter colors. If quotes need to be strongly emphasized vibrant colors are used. For modest highlighting usually slight variations of main colors suffices to indicate the difference between the main content and cited text.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7c75c1df-ea9c-44ca-ab92-3d80c70cabbf/sfl.jpg)

*Natalie Jost displays a random quote from the Bible on her blog*![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/58b04635-b4d8-4372-8221-74244988d98e/croft.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6fd4e7a1-8e70-4564-ab04-e820f8d05632/jesse.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e4f00dd1-c588-4bc1-9986-4f75498962cf/matt2.jpg)

## 5. Pull Quotes 

Actually we know it from print where *quotes-neighbours* are supposed to **emphasize some important message** or interview excerpts. Pull quotes are placed not within, but next to the content. Such quotes are usually short and don’t provide any additional information as they can also be found in the article. In Web the technique is seen rather rarely, but it has a charm of its own and — if used properly and for the right purposes — may strongly support the content. To clearly separate the “neighbours” from the main content designers often use lines or a large amount of whitespace.

It is important to understand that in such cases pull quotes break the usual content flow which may make it harder for the readers to actually follow the argumentation of the article. In some cases it is more effective to avoid quotes (e.g. if a complex matter is described) while in other cases quotes can quicken and simplify the understanding (e.g. the main statement in the interview).

Quotes-neighbours are **usually placed on the right side** of the content in order to not break the reader’s flow and remain passive.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/558819eb-a2b5-42b8-aebd-8418ea751779/dweb2.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f2d5d549-3647-4107-9100-4a008ed09360/garr.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4447350e-ab4f-404f-9558-d5020f067b08/freelance.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d5873be0-0e4b-4e8d-9d2e-8ef0088ae48f/ianjames.jpg)

## 6. Creative solutions 

Sometimes designers come up with creative solutions one actually wouldn’t expect from such an element as a quote. Here are some of them. Hopefully, they’ll help you to come up with further interesting ideas for the design of pull quotes.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/08b0e270-2fff-4e35-8401-486f36248ec5/mega.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b6b61bdb-b506-4059-80b9-efe8276cbec2/wdindia.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/70830e0b-68ad-40a2-aefe-f116b9d2edb6/miss.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/21072cab-d7cd-48f6-9cdc-164389c05385/spr.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f4dde717-e161-4306-ac57-e1957e6599d5/trff4.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d91bc6e7-049c-4c1f-b568-c6b558c3c529/mhv.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/31c64ba8-6524-448d-b1ee-08867a51795c/eton.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/95ab77a6-e320-4bbf-b0e2-6e9027140f62/cnet.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/76086784-75ef-491c-a517-9a5bb954ef63/eguest.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0a1a5cec-b5ed-4a44-aed9-be2930aa83c4/bild10.jpg)

## 7. Quotations as a standalone element 

Often quotations are used and designed not inside an article, but as a standalone design element which is given the dominant position in the design. This is often the case in **testimonials** where companies present quotes from their customers and clients to confirm the quality they actually promise. In such cases quotations are usually big, bold and clearly visible.

In testimonials quotes are sometimes “rotated” meaning that among 5-7 testimonials only one is displayed at once.

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6bc6da5d-ad29-4681-bca8-3ef0e0685880/dweb.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b3a1c127-eadc-4d4f-93d1-c71ed79a3193/cog.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/131e6405-cad0-475f-b57b-211e0fd4e0f3/tony.jpg)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/38a3b468-1fe2-48ed-b9ec-22e587a755f7/listpilot.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4ebd514c-f889-4f6e-b971-cb89e36f4f83/trale.gif)

![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/07a4a2d2-3f67-4d98-89de-9ec1424d8ad3/45r.jpg)

## 8. Bonus: Footnotes 

In books and scientific documents citations are often provided with a **footnote reference** to the original document. In the Web, where references are commonly just linked to, this technique has never managed to become popular, however footnotes aren’t difficult to achieve with pure CSS.

For instance, if you’d like to cite an excerpt from a book, instead of providing the corresponding title and page number you can simply refer to a footnote below the article. Thus, you can avoid overloading your article with too many references. Footnotes, hence, can **make it easier for your readers to read your article** and provide details “on-demand” — only when they are needed.

Sometimes footnotes are also used by authors to provide some remarks to the article (similar to books). However, it is not always reasonable to use footnotes for links. The Web is a dynamic medium and links are extremely powerful - you don’t have to send your visitors to the footer of the page first to be able to follow a given link.

![Screenshot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d2f6c3a8-dd29-4eb5-a2c4-cbae2cd421d3/nznr.jpg)

Take a look at the following example. Naz Hamid uses both a blockquote (label 2 in the image above) and a footnote in his articles. The reference to the footnote and the footnote itself are interconnected: visitors can click on the reference and jump to the footnote. And in the footnote the “return”-icon allows the user to jump from the footnote to the place in the article where it is referred to. The author uses the footnotes to provide a personal remark on what has been mentioned in the article (labels 1 and 2).

With footnotes you can offer your visitors some traditional, classic layout feeling without overwhelming them with long references to citations you provide.

## Tutorials 

- [Simple CSS Blockquotes and Pullquotes](https://blogsolid.com/ideas/2007/simple-css-blockquotes-and-pullquotes/)

- [Swooshy Curly Quotes Without Images](https://24ways.org/2005/swooshy-curly-quotes-without-images)
[![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/53fbf71e-a736-46c4-aa01-169a0b8563ea/curly-finished.gif)](https://24ways.org/2005/swooshy-curly-quotes-without-images) 

- [Automatic pullquotes with JavaScript and CSS](https://www.456bereastreet.com/archive/200609/automatic_pullquotes_with_javascript_and_css/)
![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/92be6bbf-51e4-4ca5-b53a-c0cff2c8756f/jquery.gif) 

- [Automatic Pull-quotes with Behaviour and CSS](https://webservices.blog.gustavus.edu/2007/03/21/automatic-pull-quotes-with-behaviour-and-css/)

- [Pull Quotes, Article at fonts.com](https://www.fonts.com/AboutFonts/Articles/fyti/PullQuotes.htm)
[![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ad5722a3-b0ee-4b3c-a87f-129426492f1e/fontscom.gif)](https://www.fonts.com/AboutFonts/Articles/fyti/PullQuotes.htm) 

- [Better Pull Quotes: Don’t Repeat Markup](https://css-tricks.com/better-pull-quotes/)
[![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1e3a808f-d6ea-47ed-9eea-d9268d5eeb4c/sitepoint.gif)](https://www.sitepoint.com/examples/pullquotes/) 

- [Snazzy Pullquotes for Your Blog](https://www.pearsonified.com/2006/09/snazzy_pullquotes_for_your_blo.php)

- [HTML Dog: Pull Quotes](https://www.htmldog.com/articles/pullquotes/)
[![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4db8d31f-a704-4ba1-ac17-7ef642ab1779/dog.gif)](https://www.htmldog.com/articles/pullquotes/) 

- [How To Use Pull-quotes](https://desktoppub.about.com/cs/pagelayout/ht/pull_quotes.htm)

- [Making a WordPress Pull Quote](https://green-beast.com/blog/?p=189)
[![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b35a2d6d-490b-4803-9626-befe4a96e29b/wordpress.gif)](https://green-beast.com/blog/?p=189)

- [Footnotes with CSS and Javascript](https://www.brandspankingnew.net/archive/2006/01/footnotes-with-css-and-javascript.html)
A XHTML+CSS+Javascript solution for displaying and marking up footnotes. There is also an updated [sidenotes version](https://www.brandspankingnew.net/specials/footnote_4.html) which displays footnotes in the sidebar of a page instead of the footer of the page. Advantages: you don't have to worry about numbering, the footnotes can be edited at their insertion point, you could give users the choice of how footnotes are formatted, or whether they are shown at all.[![Screenshot Pullquote](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/5a049c92-0747-4c38-b699-b5e02cc56570/footn.jpg)](https://www.brandspankingnew.net/archive/2005/07/format_footnote.html)

Look at the “Escaping Boundaries” section (fourth from the top). Pull-quotes are an example of a design element that presents an opportunity to break out of your established visual flow.

The older version of Andy Rutledge’s Design View used interesting pull-quotes that broke the visual flow of the column.

Doing this places greater emphasis on the pull-quotes than if they were kept within the content of the column.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
