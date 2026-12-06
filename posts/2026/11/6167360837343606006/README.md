# The Definitive Guide To Styling Links With CSS

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-11-06T02:18:28.774-08:00
- **Last updated:** 2026-11-06T02:18:28.774-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/11/the-definitive-guide-to-styling-links.html](https://honeyvig.blogspot.com/2026/11/the-definitive-guide-to-styling-links.html)
- **Blogger post ID:** `6167360837343606006`

---

Hyperlinks (or links) connect Web pages. They are what make the Web work, enabling us to travel from one page to the next at the click of a button. As Web Standardistas put it, “without hypertext links the Web wouldn’t be the Web, it would simply be a collection of separate, unconnected pages.”

So without links, we’d be lost. We look for them on the page when we want to venture further. Sure, we pause to read a bit, but inevitably we end up clicking a link of some sort.

## Styling Links 

When you style links, remember that users don’t read; they scan. You’ve heard that before, and it’s true. So, make sure your links are obvious. They should also **indicate where they will take the user**.

Let’s start by looking at CSS selectors and pseudo-classes:

- `a:link { }` Unvisited link.

- `a:visited { }` Visited links.

- `a:hover { }` The user mouses over a link.

- `a:focus { }` The user clicks on a link.

- `a:active { }` The user has clicked a link.

[![tlc](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d4428b72-260d-4a38-a3ed-99abecb36c1f/tlc1.gif)](https://www.thetlc.org.uk)

*The TLC uses not only plaint text links, but also icons to communicate the corresponding file types.*

### Ensure Contrast 

Links should stand out not only from the background but from the surrounding text. If the font color is black and the link color is black, you have a problem. Make your links stand out by using one or more than one of the following techniques.

- `text-decoration: underline;` Underline.

- `font-weight: bold;` Bold.

- `font-size: 1.4em;` Enlarge.

- `color: #ed490a;` Color.

- `background-color: #c0c0c0;` Background.

- `border-bottom: 2px solid #a959c3;` Border.

If you decide to make links blue, then make sure no other text (including headings) is blue, because users will expect it to be a link, too.

Also, **don’t underline text that isn’t linked** because users expect underlined text to be a link. And keep in mind **users with poor sight**. Red won’t stand out to someone who is color blind, so consider underlining or bolding links, in addition to changing the color.

![komodo](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c841091f-9f45-4160-84d0-fb26712a2d7f/komodo.gif)

![hicks](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7ae47c9d-f132-4c4c-a0b6-d606581c698c/hicks.gif)

A helpful technique that I always use is to **slightly blur the focus**. Links with good contrast should still stand out when you look at the page.

### Don’t Forget About Visited Links 

Visited links are often overlooked, but they are very helpful, especially on larger websites. Knowing where they’ve been before is helpful for users, whether because they want to avoid pages they’ve visited or to make a point of visiting them again.

**Give visited links a darker shade of color**, so that they stand out but aren’t as obvious as unvisited links.

![google](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/42c00ce1-d6ad-47e2-9130-5d1c81447a44/google.gif)

![lee](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/34914358-f8e1-40ea-bc89-d70328bc901f/lee.gif)

### Use the Title Attribute [#](https://www.smashingmagazine.com/2010/02/the-definitive-guide-to-styling-web-links/#use-the-title-attribute)

The title attribute is usually overlooked, but it’s a convenient way to add descriptions to your links and can be especially useful for those who rely on screen readers.

```text
`<a href="example.com" title="This is an example link">Example</a>`
```

Copy

### Use Button Styles 

To make really important links stand out—say, **a call to action** or a “More info” link at the bottom—use a button style. And you can reuse the style again and again without having to edit any graphics.

![notable](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d10c81a1-9663-4c07-8ee7-27ff54cf5e2a/notable.gif)

![ux](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/695201d2-c433-4c87-b8ca-6b53dd76111e/ux.gif)

For more information, check out “[Super-Awesome Buttons With CSS3 and RGBA](https://www.zurb.com/article/266/super-awesome-buttons-with-css3-and-rgba)” and “[Call to Action Buttons](https://www.leemunroe.com/call-to-action-buttons/).”

### Hover State 

**Offering feedback to users that they’re hovering over a link** is good practice. The best way to do this is to change the background color, change the text color or remove the underline.

```text
`a:hover { text-decoration:none;
text-shadow: 0 0 2px #999;
}`
```

Copy

![adii](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f847de01-da82-49ce-834f-7cbe45025834/adii.gif)

![cars](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1ace32d7-8cbc-497c-b87e-60c0a1fdad8e/cars.gif)

The mouse pointer usually turns from an arrow into a hand when the user hovers over a link. But this functionality is sometimes lost; for example, in IE when the link contains a `span` element, or on “Submit” buttons. Fix this by **adding the cursor type** via CSS.

```text
`a:hover span { cursor: pointer }`
```

Copy

### Active State 

Provide visual feedback to the user to indicate that they have clicked a link, so that they know to wait. One nice effect is to move the link down one or two pixels, which gives the link the appearance of being pressed.

```text
`a:active { padding-top: 2px; }`
```

Copy

![tim](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/40eb791a-1a4c-49ab-8696-3bf8051bc0c7/tim.gif)

![elliot](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/913c82af-f237-4441-bc9e-af5283b8e2bb/elliot.gif)

### Apply Padding [#](https://www.smashingmagazine.com/2010/02/the-definitive-guide-to-styling-web-links/#apply-padding)

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

Here is a good usability tip. **Add padding to your links**. This way, the user doesn’t have to hover over the exact point of the text. Instead, they can hover in proximity and still be able to click. This works well for navigation links.

```text
`a { padding: 5px; }`
```

Copy

![simple](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/980ba1bd-dd1b-4154-8ce7-4b3ffd78f5a6/simple.gif)

### Use Icons for File Types 

If your links point to files in various formats, **inform the user of as much using icons**. This prepares them for the file type they are about to open, whether it’s PDF or JPEG, for example.

![tlc](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d4428b72-260d-4a38-a3ed-99abecb36c1f/tlc1.gif)

For some great resources, check out [Fam Fam Fam Silk Icons](https://www.famfamfam.com/lab/icons/silk/).

### Use Icons for Recognition [#](https://www.smashingmagazine.com/2010/02/the-definitive-guide-to-styling-web-links/#use-icons-for-recognition)

Just as you would use icons for file types, **use icons to identify where links go** or what they do. This user can more quickly absorb a visual icon than text.

![sam](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6d88d643-0d35-427e-bd18-4a57fc5e3eef/sam1.gif)

![wufoo](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/724a3d02-92be-4c33-a0b4-58ccfff0881a/wufoo.gif)

### Make Anchor Text Descriptive 

Use meaningful text, not “Click here.” The problem with the latter is that it forces the user to read around the link to understand why they should “Click here.” Anchor text such as “See Britney on a beach” speaks for itself. It’s also more SEO-friendly.

![clickhere](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/fc2c7960-93a7-492c-b603-b4677f38983a/clickhere.gif)

### Link Your Logo 

**Always link your logo to the home page.** Most users expect this convention across the Web. That said, don’t assume that users know this. Regular surfers expect it, but a number of users still look for the “Home” link.

```text
`<h1><a href="/" title="Homepage">Site name</a></h1>`
```

Copy

```text
`h1 a {
background: url(images/logo.gif) no-repeat top left;
display: block;
text-indent: -9999px;
width: 200px;
height: 60px;
}`
```

Copy

### Don’t Open New Windows [#](https://www.smashingmagazine.com/2010/02/the-definitive-guide-to-styling-web-links/#don-t-open-new-windows)

Just don’t do it. **Let the user decide when and where to open a new tab or window**. [Users expect links to open in the same window](https://www.smashingmagazine.com/2008/07/should-links-open-in-new-windows/). If you really must do it, at least add an icon to show that this will happen. There are exceptions; for example, it you don’t want to break the flow of a check-out process.

### Micro-Formats 

As the Web becomes more semantic, **consider incorporating [microformats](https://www.smashingmagazine.com/2007/05/microformats-what-they-are-and-how-to-use-them/) into your link structures**, to help machines understand how a link fits into a page and its relationship to other pages. For example, the following…

```text
`<a href="https://myfriend.example.com" rel="friend met">My Friend</a>`
```

Copy

tells search bots that this text links to a friend who I’ve met, which is useful for discovering connections between links. You can also [read more about microformats](https://www.smashingmagazine.com/2007/05/microformats-what-they-are-and-how-to-use-them/).

## Further Reading 

- [Padded Link Targets for Better Mousing](https://37signals.com/svn/posts/1048-padded-link-targets-for-better-mousing), 37 Signals

- [Top Ten Mistakes in Web Design](https://www.useit.com/alertbox/9605.html), Useit

- [Guidelines for Visualizing Links](https://www.useit.com/alertbox/20040510.html), Useit

- [Styling Text Links](https://www.andyrutledge.com/styling-text-links.php), Andy Rutledge

- [Showing Hyperlink Cues With CSS](https://www.askthecssguy.com/2006/12/showing_hyperlink_cues_with_cs_1.html)

- [Don’t Lose Your Focus](https://24ways.org/2009/dont-lose-your-focus)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
