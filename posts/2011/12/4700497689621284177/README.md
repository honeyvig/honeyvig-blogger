# 3 Text Spacing Principles Every Designer Needs to Know

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-12-04T03:58:00.000-08:00
- **Last updated:** 2011-12-04T03:58:23.430-08:00
- **Labels:** Typography
- **Original article:** [https://honeyvig.blogspot.com/2011/12/3-text-spacing-principles-every.html](https://honeyvig.blogspot.com/2011/12/3-text-spacing-principles-every.html)
- **Blogger post ID:** `4700497689621284177`

---

![Article image](http://cdn.designfestival.com/files/2011/01/letterpress.jpg)

Many
 typographic decisions are based on spacing. This is something that has
always been true with printed type, and became applicable to web type
with the advent of CSS. Regardless of whether we’re talking about using
type for print or for the Web, there are two directions in which we can
control spacing — horizontally, and vertically.

###
Horizontal Spacing

**Kerning** and **tracking**
 are two terms you’ll often hear in conversations about horizontal
letter spacing. Kerning is the process of adjusting the space between
individual letters. Often when you’re working with type, you’ll notice
pairs of letters that appear too close together or too far apart. Most
fonts have a set of rules that determine the spacing between specific
characters. The kerning between the letters “Wa,” for instance, should
be — and is — much tighter than the kerning between “WV.” Most of the
time, the rules for the font are sufficient to make the text readable.
If not, you can adjust the individual letter pairs within your image
creation software of choice.

![Kerning examples -- notice the spacing differences](http://i2.sitepoint.com/graphics/type_kerning.thumb.png)

For the text in a web page, it’s impossible to make letter-​​by-​​letter kerning adjustments. What you can do is adjust the `[letter-spacing](http://reference.sitepoint.com/css/letter-spacing)`
 CSS property, which is known in the print world as adjusting the font’s
 tracking. Like kerning, tracking adjusts the horizontal spacing between
 letterforms, but applies to the space between each letter. If you want
your text to have a more open, airy feel, try adding a pixel or two to
the tracking value. Figure 4.9 shows an example of the effect of
spacing. The text in a web page is normally fairly tight, as you can see
 in Figure 4.9, so assigning a negative value here would probably reduce
 your text’s legibility.

Another horizontal spacing option in CSS is provided by the `[word-spacing](http://reference.sitepoint.com/css/word-spacing)` property. This property can take a positive or negative length, or the keyword `normal`. As you might expect, this property affects the amount of whitespace between words.

![Letter spacing example](http://i2.sitepoint.com/graphics/type_letter-spacing.thumb.png)

###
Vertical Spacing

In print design language, the vertical space between lines of text is known as **leading**
 (pronounced to rhyme with “bedding”). This term comes from the early
days of letterpress when blank strips of lead were used to separate
lines of metal type. When there were no added spacers, the lines were
said to be set “solid.” Text with added vertical space is much easier to
 read, but as you can see in the first paragraph in Figure 4.10, the
default spacing between lines of text is very small. In the second
paragraph in Figure 4.10, we’ve adjusted the CSS `[line-height](http://reference.sitepoint.com/css/line-height)` property:

`line-height: 1.5em; `

An **em**
 is a CSS unit that measures the size of a font, from the top of a
font’s cap height to the bottom of its lowest descender. Originally, the
 em was equal to the width of the capital letter M, which is where its
name originated.

![Leading example](http://i2.sitepoint.com/graphics/type_line-height.thumb.png)

###
Text Alignment

Have
 you ever noticed that the text you see in books and magazines is often
aligned along both the left– and right-​​hand sides of the page or
column? This type of text alignment is known as **justification**.
 When text is justified, the letter and word spacing is automatically
adjusted so that each full line of text has a word or letter that lines
up against the left and right edges of the text area. Many print
designers will use justified text for any text block that’s over two
lines long and isn’t too narrow. You can take this same text treatment
to the Web with CSS by setting the `text-alignment` property to `justify`. Before you go and justify the whole Internet, though, let me give you two warnings about justified text:

**A river runs through it.**

Occasionally,
 a gap created by wider spacing in one justified row will line up with a
 gap in the next row, and the next, and the next … and you end up with a
 canyon or river in your type, as shown in Figure 4.11. This can be
distracting for the reader. Print designers can makes adjustments to fix
 this sort of thing, but on the Web, it’s difficult to predict and
impossible to fix.

**What? Are? You? Saying?**

The
 river problem gets even worse with narrow columns. Words will often get
 isolated against the left and right margin or stretched over the entire
 width of the column. Most word processing programs fix this problem by
hyphenating words where necessary. Browsers cannot do this kind of
auto-​​hyphenation, so web designers should avoid using justified text
in narrow spaces.

![Justification problems -- can you spot the three other rivers present in this lorem ipsum text?](http://i2.sitepoint.com/graphics/type_justification-problems.thumb.png)

If
 you don’t want to change the text-​​alignment of your text to justify,
your other options are left, right, or center. When text is centered or
aligned along the left or right edge of the page or column, the spacing
between the characters and words remains constant. The river problem can
 occur with any text block, but it’s much less likely to cause
legibility issues in text that’s centered, or justified on one
side only.

If you want to see how some HTML text will look with
different leading, tracking, and alignment settings applied, a great
tool to check out is Marko Dugonji’s [Typetester](http://typetester.maratz.com/).

Typetester
 gives you an interface to which you can apply any conceivable text
options to three columns of text; you can then compare the displays side
 by side. Once you have some settings you like, you can click on the
Tools tab to obtain the CSS that creates the effect.

What text spacing tips do you use to sharpen up your designs? Share them in the comments.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
