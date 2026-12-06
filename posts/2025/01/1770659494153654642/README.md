# Lesser Known Uses Of Better Known Attributes

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-01-30T01:09:00.000-08:00
- **Last updated:** 2025-07-16T00:21:18.232-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2025/01/lesser-known-uses-of-better-known.html](https://honeyvig.blogspot.com/2025/01/lesser-known-uses-of-better-known.html)
- **Blogger post ID:** `1770659494153654642`

---

- [HTML
 attributes are like little instructions that we add to the markup of
elements to make them do certain things or behave in certain ways. For
example, most of us know that the `target` attribute with a value of `_blank` opens the link in a new tab or window. But did you know that you can use it on the `form` element, too? John Rhea presents several lesser-known uses for common HTML attributes.](https://www.smashingmagazine.com/category/html)

The
 list of attributes available in HTML is long and well-documented. Even
if you haven’t memorized them (and there’s totally nothing wrong with an
 author… er… random person off the street, who has), there are a bunch
of places where HTML attributes you’re familiar with will have different
 or more specific jobs. Let’s take a look.

## `name` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#name)

You may have heard of the `name`
 attribute, giving a name/label to information sent through a form. And
more specifically you may have used it to bring together a set of radio
buttons, but you can also use it with the `details` element to have only one of a set of accordions open at a time.

Like
 if you have more than one refrigerator in the office at work, any
respectable person would only open one door at a time. Right, Bob?

```text
`<details name="office-kitchen">
  <summary>Refrigerator 1</summary>
  Lunches, condiments, yogurt et al.
</details>
<details name="office-kitchen">
  <summary>Refrigerator 2</summary>
  More Lunches, leftovers from client meeting, stray cans of off-brand soda et al.
</details>
<details name="office-kitchen">
  <summary>Refrigerator 3</summary>
  Cookie dough someone bought from somebody’s child’s fundraiser, expired milk, unidentifiable meat et al.
</details>
`
```

See the Pen [Name [forked]](https://codepen.io/smashingmag/pen/pvzWbmR) by [Undead Institute](https://codepen.io/undeadinstitute).

Meet [**Smashing Email Newsletter**](https://www.smashingmagazine.com/the-smashing-newsletter/) with useful tips on front-end, design & UX. Subscribe and **get “Smart Interface Design Checklists”** — a **free PDF deck** with 150+ questions to ask yourself when designing and building almost *anything*.

Your (smashing) email

*Once a week. Useful tips on [front-end & UX](https://www.smashingmagazine.com/the-smashing-newsletter/). Trusted by 207.000 friendly folks.*

![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-firechat.svg)

## `title` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#title)

You’ve probably heard of the universal attribute `title`. It’s typically thought of as the built-in tooltip text, but three elements have special semantics for the title attribute: `input` and the rarely used gems, the definition (`dfn`) element, and the abbreviation (`abbr`) element.

If you’re using a `pattern` attribute on an `input`
 to provide some regex-based error correction, then you should
definitely tell the user how to meet the criteria you’re using. The `title` attribute can be used both as a tooltip and as the message shown when the user doesn’t meet that criteria.

```text
`<form method="post" action="#">
  <label>Who took my <em>well labeled</em> yogurt from the company fridge? I know it was you, Bob.<br>
    <input type="text" pattern="Bob [A-Za-z].+" title="There are many Bobs. The only question is which one it was. Please limit your answers to Bob and his/her last name.">
  </label><br>
  <button type="submit">Submit</submit>
</form>
`
```

See the Pen [Title - Input [forked]](https://codepen.io/smashingmag/pen/OPLxXeJ) by [Undead Institute](https://codepen.io/undeadinstitute).

For a `dfn` element, if you use the `title` attribute, then it has to include the term being defined. `dfn` should still have text in it, but it can be an abbreviation or a different form of the term.

```text
`<p><dfn title="Office Yogurt Thief">OYG</dfn>’s are a pox on humanity. Stealing yogurts from the office fridge even when they are labeled.</p>
`
```

See the Pen [Title - dfn [forked]](https://codepen.io/smashingmag/pen/ZYzXOdJ) by [Undead Institute](https://codepen.io/undeadinstitute).

A `title` on an `abbr` element not only sets the tooltip but explicitly has the expansion of the abbreviation or acronym. As it says in [the spec](https://html.spec.whatwg.org/#the-abbr-element):
 “The [title] attribute, if specified, must contain an expansion of the
abbreviation, and nothing else.” That’s the specification’s equivalent
of threatening a mafia hit if you aren’t careful with your `title` attributes. You have been warned, Bob.

```text
`When dealing with a suspected yogurt thief, we must create a <abbr title="Human Resources Special Task Force on Yogurt Theft">HRSTFYT</abbr> to deal with the problem.
`
```

See the Pen [Title - abbr [forked]](https://codepen.io/smashingmag/pen/ogvGLrQ) by [Undead Institute](https://codepen.io/undeadinstitute).
## `value` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#value)

The `value` attribute is well known for setting default values on `input`s, but you can also use it on a list item (`li`) within an ordered list (`ol`)
 to change the number of that item and all that follow it. It only takes
 integers, but you can use it no matter what type of ordered list you
use (numeric, alphabetical, or Roman numerals).

```text
`<h1>Favorite Co-workers</h1>
<ol>
  <li>Tina</li>
  <li>Keesha</li>
  <li>Carlos</li>
  <li>Jamal</li>
  <li>Scott</li>
  <li value="37">Bob</li>
  <li>Bobbie</li>
  <li>Bobby</li>
  <li>"Rob"</li>
</ol>
`
```

See the Pen [Value [forked]](https://codepen.io/smashingmag/pen/WbeZxVx) by [Undead Institute](https://codepen.io/undeadinstitute).
## `datetime` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#datetime)

You might have used a `datetime` attribute on a `time` element to provide a machine-readable format of the time and/or date represented in the `time` element’s text:

```text
`<time datetime="2024-12-09">Dec. 12, 2024</time>
`
```

The same attribute can also be used with the `ins` and `del` elements (used for notating an addition/insertion and deletion of content, respectively). The `datetime` attribute on `ins` and `del`
 provides a machine-readable date (and optionally a time) for when the
change was made. You can show it to the visitor if you like, but it’s
mainly intended for private use.

Check out the edits of the original version of an earlier example:

```text
`When dealing with a <ins datetime="2024-11-17">suspected</ins> yogurt thief <del datetime="2024-11-17">, like Bob,</del> we must create a <abbr title="Human Resources Special Task Force on Yogurt Theft">HRSTFYT</abbr> to deal with <del datetime="2024-11-17">Bob</del> <ins datetime="2024-11-17">the problem</ins>.
`
```

See the Pen [Datetime [forked]](https://codepen.io/smashingmag/pen/VYZMjog) by [Undead Institute](https://codepen.io/undeadinstitute).

As an added note, screenreaders do *not* announce the `datetime` attribute in this context.

## `cite` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#cite)

Sticking with our oft-neglected friends `ins` and `del`, the `cite` attribute that you use on `blockquote` and `q` elements to provide a URL of the source of the quotation can also be used on `ins` and `del` to provide the URL of a document explaining the changes.

```text
`When dealing with a <ins datetime="2024-11-17" cite="https://codepen.io/undeadinstitute/full/VYZeaZm">suspected</ins> yogurt thief <del datetime="2024-11-17" cite="https://codepen.io/undeadinstitute/full/VYZeaZm">, like Bob,</del> we must create a <abbr title="Human Resources Special Task Force on Yogurt Theft">HRSTFYT</abbr> to deal with <del datetime="2024-11-17" cite="https://codepen.io/undeadinstitute/full/VYZeaZm">Bob</del> <ins datetime="2024-11-17" cite="https://codepen.io/undeadinstitute/full/VYZeaZm">the problem</ins>.
`
```

See the Pen [Cite [forked]](https://codepen.io/smashingmag/pen/QwLqKLK) by [Undead Institute](https://codepen.io/undeadinstitute).

Again, these dates are not announced in assistive tech, like screen readers.

## `multiple` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#multiple)

You probably know the `multiple`
 attribute as that more-than-meets-the-eye attribute that transforms a
dropdown menu into a multi-select box, like a co-worker who lets you
choose two donuts from the box. (I’m lookin’ at you, Tina.) But it has
two other uses as well. You can add it to both a file `input` and an `email` input to accept multiple files and emails, respectively.

```text
`<form method="post" action="#">
  <label>Upload complaint forms (about Bob) <input type="file" multiple> </label><br>
  <label>Email all of Bob’s bosses: <input type="email" multiple></label><br>
  <button type="submit">Submit</submit>
</form>
`
```

Just be sure that the emails are comma-separated.

See the Pen [Multiple [forked]](https://codepen.io/smashingmag/pen/JoPrRPB) by [Undead Institute](https://codepen.io/undeadinstitute).
## `for` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#for)

In your travels across the internet, you’ve probably come across the `for` attribute when it’s used to associate a `label` element with a form field (`input`, `select`, `textarea`, etc.), but you can also use it to explicitly associate the elements of a calculation with an `output` element.

Unlike a `label`-`input` relationship, which is a one-to-one relationship (i.e., one label for one field), the `for` attribute used on an `output` can hold an unordered, space-separated list of IDs of the fields that contributed to the calculation.

```text
`<form method="post" action="#" id="comeuppance">
  <fieldset><legend>Defendant name</legend>
    <label>First Name: <input name="fname" type="text"></label>
    <label>Last Name: <input name="lname" type="text"></label>
  </fieldset>
  <label>Number of yogurts stolen (unlabeled):
    <input name="numunlbld" id="numstolen-unlbld" type="number">
  </label> *
  <label>Unlabeled Multiplier:
    <input name="multiunlbld" id="multi-unlbld" type="number" value="0.5">
  </label> +
  <label>Number of yogurts stolen (labeled):
    <input name="numlbld" id="numstolen-lbld" type="number">
  </label> *
  <label>Labeled Multiplier:
    <input name="multilbld" id="multi-lbld" type="number" value="1.5">
  </label> =
  <label>Suggested prison term (in years):
    <output id="answer" for="numstolen-unlbld numstolen-lbld multi-unlbld multi-lbld"></output>
  </label>
</form>
`
```

See the Pen [For [forked]](https://codepen.io/smashingmag/pen/pvzWEoe) by [Undead Institute](https://codepen.io/undeadinstitute).
## `target` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#target)

Just like you can use a `target` attribute to open a link in a new tab/window, you can use the same `target` attribute and value `_blank` to have a `form` open the response in a new tab/window.

```text
`<form method="post" action="#" id="comeuppance" target="_blank">
  [...]
</form>
`
```

## `disabled` [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#disabled)

You may have used the `disabled` attribute to knock out an individual form field, but you can also use it to disable every descendant of a `fieldset` element.

No matter what HR says and its innocent-until-proven-guilty ethos, we all know Bob did it. Don’t we?

```text
`<form method="post" action="#" id="comeuppance">
  <fieldset disabled><legend>Defendant name</legend>
    <label>First Name: <input name="fname" type="text" value="Bob"></label>
    <label>Last Name: <input name="lname" type="text" value="McBobberson"></label>
  </fieldset>
  [...]
</form>
`
```

See the Pen [Disabled [forked]](https://codepen.io/smashingmag/pen/emOGdme) by [Undead Institute](https://codepen.io/undeadinstitute).
## Attribute Selectors [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#attribute-selectors)

While
 not technically an HTML tip, attributes can also be used as selectors
in CSS. You put square brackets around the attribute name and you’ll
select all elements that contain that attribute.

```text
`<style>
  [title] {
    background-color: red;
  }
</style>
<h1>List of <del>Suspects</del><ins>Co-workers</ins></h1>
<ol>
  <li>Fred</li>
  <li>Rhonda</li>
  <li>Philomina</li>
  <li>Cranford</li>
  <li>Scott</li>
  <li title="the guilty one">Bob</li>
  <li>Bobbie</li>
  <li>Bobby</li>
  <li>"Rob"</li>
</ol>
`
```

See the Pen [Attribute Selector [forked]](https://codepen.io/smashingmag/pen/OPLxRVV) by [Undead Institute](https://codepen.io/undeadinstitute).

There’s actually a whole lot more you can do with attribute selectors, but that’s the topic of another article — [literally](https://www.smashingmagazine.com/2018/10/attribute-selectors-splicing-html-dna-css/).

## Wrapping Up [#](https://www.smashingmagazine.com/2025/01/lesser-known-uses-better-known-attributes/#wrapping-up)

Okay,
 now that we’ve learned some trivia we can use to properly prosecute
Bob’s office and yogurtorial transgressions, do you have a favorite HTML
 attribute I didn’t discuss? Show off your personal life-of-the-party
energy in the comments. (And, yes, cool people have a favorite HTML
attribute… really cool people… right? Right?? Right!?!?!?!?!)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
