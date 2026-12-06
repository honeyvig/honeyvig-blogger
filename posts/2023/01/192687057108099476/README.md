# Deploying CSS Logical Properties On Web Apps

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-01-05T00:38:00.000-08:00
- **Last updated:** 2023-06-19T11:23:25.136-07:00
- **Labels:** Browsers, CSS, Responsive Web design
- **Original article:** [https://honeyvig.blogspot.com/2023/01/deploying-css-logical-properties-on-web.html](https://honeyvig.blogspot.com/2023/01/deploying-css-logical-properties-on-web.html)
- **Blogger post ID:** `192687057108099476`

---

You
 may have already heard of CSS logical properties or RTL adaptations but
 are still deciding whether to deploy them widely. To help raise your
awareness of their possibilities, Nicolas Hoffmann shares his experience
 of how he and his team at Proton carried out a massive move from CSS
logical props to production and how you can consider them from a
different perspective in your very own projects.

Localization
 is one of the most interesting fields in terms of user interface: text
length may be different depending on the language, default alignments
for text might vary, reading direction can be mirrored or vertical, and
so many other different cases. In short, it’s an **incredible source of diversity**, which makes our interfaces and our front-end work way stronger, more reliable, and more challenging.

## The Need For Right-To-Left Interfaces [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#the-need-for-right-to-left-interfaces)

Most
 languages, like French or English, are meant to be read for
Left-To-Right (LTR). However, in these cases, some languages like Farsi
(Persian), Arabic, and Hebrew have a different reading direction —
Right-To-Left (RTL).

The question is *how* can we adapt our interfaces to this huge change?

### Before CSS Logical Properties [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#before-css-logical-properties)

Before CSS Logical Properties, we could make RTL adaptations with different methods:

- Adding a dedicated CSS file only for RTL surcharge/layout;

- Surcharging only parts that need to be adapted in the same CSS, e.g. `[dir="rtl"] .float-left { float: right; }`.

Even if these methods are doing the work — I used the second one to create [an Arabic version of the Stand Up for Human rights website](https://www.standup4humanrights.org/ar/) a few years ago — both of them are quite sub-optimal:

- You need to maintain another file for the first one;

- The
 CSS file for the second one is a bit heavier, and there might be some
issues to deal with (specificity, more properties to add, and so on).

For
 sure, we can create huge machinery with Sass to produce several builds
and use some tools like UnCSS to remove what is not needed, but let’s be
 honest: **this is boring, and it can lead to “non-natural” pieces of code**, like in the previous example.

### Why CSS Logical Properties Are A Perfect Fit/Promising [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#why-css-logical-properties-are-a-perfect-fit-promising)

This is where the [CSS Logical Properties](https://www.w3.org/TR/css-logical-1/) module comes into the game. The main idea of this CSS module is to have a **logical abstraction** that enables us to produce one layout that will adapt itself depending on the text direction and writing mode (properties like `writing-mode`, `direction`, and `text-orientation`, or `dir` attribute in HTML). This gives us possibilities like horizontal right-to-left or left-to-right, vertical RTL, and so on.

## Implementation In Practice [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#implementation-in-practice)

### How It Works [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#how-it-works)

There are a few concepts to understand, already explained by Rachel Andrews here in “[Understanding Logical Properties And Values](https://www.smashingmagazine.com/2018/03/understanding-logical-properties-values/)”:

- We no longer think in terms of `left`/`right` but `start`/`end` (the same goes for `top`/`bottom`):

- We no longer say `width` or `height` but instead `inline` and `block` — quite classical. (You’ve probably heard of default `inline` or `block` elements. 😉)

This idea of `start`/`end` is not new. You use it probably every day with things like `justify-content: start`.

Congratulations, you now know — almost — everything! 🎉 Let’s see some practical examples.

### Examples [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#examples)

Let’s start with the basics:

Classical PropertyLogical Property

`width``inline-size`

`height``block-size`

`min-width``min-inline-size`

`min-height``min-block-size`

`max-width``max-inline-size`

`max-height``max-block-size`

Margins follow the same logic:

Classical PropertyLogical Property

`margin-top``margin-block-start`

`margin-bottom``margin-block-end`

`margin-left``margin-inline-start`

`margin-right``margin-inline-end`

The same goes for `padding`. Let’s move to the positioning:

Classical PropertyLogical Property

`top``inset-block-start`

`bottom``inset-block-end`

`left``inset-inline-start`

`right``inset-inline-end`

Simple, isn’t it? `float`, `text-align`, and `border` follow the same path:

Classical Property/ValueLogical Property

`float: left;``float: inline-start;`

`float: right;``float: inline-end;`

`text-align: left;``text-align: start;`

`text-align: right;``text-align: end;`

`border-top``border-block-start`

`border-bottom``border-block-end`

`border-left``border-inline-start`

`border-right``border-inline-end`

I won’t detail some others like `resize` or `scroll-margin-top`, but instead, let’s look at the particular case of `border-radius`:

Classical PropertyLogical Property

`border-top-left-radius``border-start-start-radius`

`border-top-right-radius``border-start-end-radius`

`border-bottom-left-radius``border-end-start-radius`

`border-bottom-right-radius``border-end-end-radius`

A bit different, but easily understandable anyway.

Some possibilities with values are really cool — you can simplify some notations. Here are some further examples:

Classical Property/ValueLogical Property

`margin-left: auto;`
`margin-right: auto;``margin-inline: auto;`

`margin-top: 0;`
`margin-bottom: 0;``margin-block: 0;`

`margin-top: 1em;`
`margin-bottom: 2em;``margin-block: 1em 2em;`

`top: 0;`
`left: 0;`
`bottom: 0;`
`right: 0;``inset: 0;` 🎉

`left: 10%;`
`right: 10%;``inset-inline: 10%;`

This is pure gold in the best world, right? Less code for perfect support of RTL languages! 🎉

Now I’m sorry to brush away some of the stars in your eyes — there are indeed some limitations.

More after jump! Continue reading below ↓

Meet **[Smashing Online Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. On design systems, UX, web performance and CSS/JS. With Brad Frost, Stephanie Troeth and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

### Some Limitations [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#some-limitations)

#### Missing Syntaxes [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#missing-syntaxes)

CSS
 Logical Properties are quite new, even if the support is good on recent
 browsers. However, the CSS Logical Properties module is kind of “young”
 and needs a level 2.

To give a simple example: [our toggle component](https://github.com/ProtonMail/WebClients/blob/main/packages/styles/scss/base/forms/_toggle.scss#L106) is using CSS transforms between different states (loading, active, and so on), mostly because `transform` is a reliable way to have fluid transitions or animations.

So, we have something like this:

```text
`.element {
   transform: translateX(#{$toggle-width - $toggle-width-button});
}
`
```

Unfortunately, there is [no flow-relative syntax for `transform`](https://github.com/w3c/csswg-drafts/issues/1788). So, we have to do something like the following:

```text
`[dir='rtl'] .element {
    transform: translateX(-#{$toggle-width - $toggle-width-button});
}
`
```

If you want to get an idea of missing stuff like this, you can check [opened issues on CSS logical props](https://github.com/w3c/csswg-drafts/labels/css-logical-2).

#### Shorthand Properties [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#shorthand-properties)

Some shorthand notations are not supported for the moment, like the 2, 3, or 4 values for `margin`:

Classical Property/ValueLogical Property

`margin: 1em 2em;``margin-block: 1em; /* top and bottom */`
`margin-inline: 2em /* left and right */`

`margin: 1em 2em 3em;``margin-block: 1em 3em; /* top, bottom */`
`margin-inline: 2em /* left, right */`

`margin: 1em 2em 3em 4em;``margin-block: 1em 3em; /* top, bottom */`
`margin-inline: 4em 2em /* left, right */`

Don’t
 use these classic examples with logical needs. You will encounter
issues as it’s actually not working. It’s better to be explicit. Also,
it’s more readable, in my opinion.

-
          [![Article image](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e60c3636-2f5c-452d-bc3a-d5cc1a9c00e6/progresskendoui-primarylogo-stackedalternate.svg)

Award-winning JavaScript Component Library with all must-have features - paging, sorting, filtering, grouping and many more!

            30-day free trial](https://bit.ly/kendo_ui_2)

## Showing Some Real Issues And Some Solutions [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#showing-some-real-issues-and-some-solutions)

### Images Where Reading Direction Is Important [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#images-where-reading-direction-is-important)

Some images have a direct meaning. Let’s take the example of theme cards:

[![Proton themes in LTR](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/be125ff8-ca58-4db4-b261-9db9e32c17b4/smashing-themes-ltr.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/be125ff8-ca58-4db4-b261-9db9e32c17b4/smashing-themes-ltr.png)Proton themes in LTR ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/be125ff8-ca58-4db4-b261-9db9e32c17b4/smashing-themes-ltr.png))

In this case, if we just apply RTL stuff to this, we would get this:

[![Proton themes in RTL, done wrong](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/da4f9794-f58f-40d5-b994-85346d20bca4/smashing-themes-rtl-wrong.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/da4f9794-f58f-40d5-b994-85346d20bca4/smashing-themes-rtl-wrong.png)Proton themes in RTL, done wrong. ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/da4f9794-f58f-40d5-b994-85346d20bca4/smashing-themes-rtl-wrong.png))

The
 order is RTL, but each image does not look like the interface of an RTL
 user. It’s the LTR version! In this case, it’s because the image
reading direction conveys information.

[![Proton themes in RTL](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9c2093d6-542c-4100-b59e-87460d85a486/smashing-themes-rtl.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9c2093d6-542c-4100-b59e-87460d85a486/smashing-themes-rtl.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9c2093d6-542c-4100-b59e-87460d85a486/smashing-themes-rtl.png))

We have a CSS class helper that makes it really simple to achieve this fix:

```text
`[dir="rtl"] .on-rtl-mirror {
  transform: rotateY(180deg);
}
`
```

This also applies to any image with a reading direction, like an arrow or double chevron icon showing or pointing to something.

### Styles/Values Computed Via JavaScript [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#styles-values-computed-via-javascript)

Let’s
 imagine you have a plugin that calculates some positioning in
JavaScript and provides the value you can use in JS or CSS. The dropdown
 library that we’re using provides only the `left` value in both RTL/LTR contexts, and [we transfer to CSS](https://github.com/ProtonMail/WebClients/blob/main/packages/styles/scss/components/_dropdown.scss#L18) using a CSS Custom property.

So, if we were using this with Logical Properties, i.e. `inset-inline-start: calc(var(--left) * 1px);`, we would get the following by clicking on the user dropdown:

[![User dropdown is opened to the opposite side of the interface, not near its opening button](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/11c74e25-e6ba-4941-b2eb-c62a8e21fb95/smashing-dropdown-positionned-badly.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/11c74e25-e6ba-4941-b2eb-c62a8e21fb95/smashing-dropdown-positionned-badly.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/11c74e25-e6ba-4941-b2eb-c62a8e21fb95/smashing-dropdown-positionned-badly.png))

The solution is simple here. We keep the non-logical property:

```text
`/* stylelint-disable */
top: calc(var(--top) * 1px);
left: calc(var(--left) * 1px); // JS provide left value only
/* stylelint-enable */
`
```

[![User dropdown is opened near its opening button](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7294a007-afdc-4c87-99e4-d4cae4e082f6/smashing-dropdown-positionned-correctly.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7294a007-afdc-4c87-99e4-d4cae4e082f6/smashing-dropdown-positionned-correctly.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7294a007-afdc-4c87-99e4-d4cae4e082f6/smashing-dropdown-positionned-correctly.png))

And we disable our linting for this particular case.

### Mixing RTL And LTR content [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#mixing-rtl-and-ltr-content)

Even
 with the best CSS modules, anyone who has already made some RTL
adaptations will say that mixing RTL and LTR content sometimes (often)
gives crazy stuff.

Let’s take an example on Proton Drive with a component called `MiddleEllipsis`. The goal of this component is to apply ellipsis before the extension of the file to get something like `my-filename-blahblahblah…blah.jpg`.

Nothing crazy: we split the content into two parts and apply `text-overflow: ellipsis` on the first one. You can check [the source of this `MiddleEllipsis` component](https://github.com/ProtonMail/WebClients/blob/main/packages/components/components/ellipsis/MiddleEllipsis.tsx).

Let’s apply some good ol’ RTL — we should then get the following:

[![File display in Proton Drive, better displayed](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/13d4f3a2-24e6-433e-9b20-d62e094c0210/smashing-drive-middle-ellipsis-done-wrong.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/13d4f3a2-24e6-433e-9b20-d62e094c0210/smashing-drive-middle-ellipsis-done-wrong.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/13d4f3a2-24e6-433e-9b20-d62e094c0210/smashing-drive-middle-ellipsis-done-wrong.png))

Strange, right? This is simple to explain, however:

- `MiddleEllipsis` structure is RTL;

- And we inject LTR content. (Remember, we did RTL-cut this LTR content.)

The
 browser does its best, and what is displayed is not wrong from its
point of view, but this makes no sense to a person. In this case, we
chose to keep the LTR display to keep the purpose of the filenames but
aligned it to the right:

[![File display in Proton Drive, better displayed](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7721d8c9-022c-4305-b7fa-3759ff9278ed/smashing-drive-middle-ellipsis-done-better.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7721d8c9-022c-4305-b7fa-3759ff9278ed/smashing-drive-middle-ellipsis-done-better.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/7721d8c9-022c-4305-b7fa-3759ff9278ed/smashing-drive-middle-ellipsis-done-better.png))
### Searching For Native LTR Patterns [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#searching-for-native-ltr-patterns)

The `MiddleEllipsis` example showed that if user-generated content is LTR, then it’s better to display it as LTR.

But we can wonder if there are some patterns that are naturally LTR. The short answer is yes. Below you can find an example.

#### Phone Number [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#phone-number)

The phone number might be the most obvious case here as it’s usually using western numbers, which are meant to be read LTR.

If we apply Logical props directly to it, it might give the following:

[![Phone input displayed in RTL, weird display](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/14c80d39-c7e3-49bf-98d1-7c1c7cdc2871/smashing-phone-rtl-wrong.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/14c80d39-c7e3-49bf-98d1-7c1c7cdc2871/smashing-phone-rtl-wrong.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/14c80d39-c7e3-49bf-98d1-7c1c7cdc2871/smashing-phone-rtl-wrong.png))

While it’s technically not false, it’s a bit weird to display `+33 6 12 34 56 78` like this. In this case, we decided to keep the LTR alignment by default to avoid this strange result.

[![Phone input displayed in LTR](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0202bcc9-9f95-4e02-8703-dfd75fc699d1/smashing-phone-rtl.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0202bcc9-9f95-4e02-8703-dfd75fc699d1/smashing-phone-rtl.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0202bcc9-9f95-4e02-8703-dfd75fc699d1/smashing-phone-rtl.png))

We
 have the same case for a 2FA input using western numbers. We don’t yet
have the case but imagine a 4-part input to enter an IP address. This
would not make sense to display it fully RTL as people would understand `1.0.163.192` instead of `192.163.0.1`.

### Compatibility [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#compatibility)

The biggest issue we faced was mostly in regards to compatibility. This can be seen on [Can I Use tables for Logical Props](https://caniuse.com/css-logical-props):

[![Can I Use tables for Logical Props](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/90118ebb-00fd-4254-98fa-5aeb78a0ca4c/smashing-can-i-use-table-logical-properties.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/90118ebb-00fd-4254-98fa-5aeb78a0ca4c/smashing-can-i-use-table-logical-properties.png)Can I Use tables for Logical Props ([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/90118ebb-00fd-4254-98fa-5aeb78a0ca4c/smashing-can-i-use-table-logical-properties.png))

If
 the target is only recent modern browsers, there is no problem. But if
there is a need for older versions of Safari, for example, the support
is pretty bad. And in this case, CSS Logical Properties are not
gracefully degraded. Thus everything might look broken.

Several options are possible:

- Serve a CSS build for modern browsers and another one for older ones;

- Transpile everything for each case.

In
 Proton’s case, as we were not totally ready to ship an RTL language
when we merged it, and for other reasons, the decision was taken to
transpile everything to good ol’ classical CSS properties. Recently, we
found [a solution](https://github.com/ProtonMail/WebClients/commit/ccc35cc6e7769a426702d94aebb8d213abda3252) for one case that did need RTL support for Farsi language (VPN account):

- We build two CSS files: one modern with Logical props and one legacy;

- We load the modern one;

- We test the correct support of `border-start-start-radius`;

- If it’s not supported, we fall back to legacy.

## Conclusion [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#conclusion)

Even if absolute perfection is out of this world, moving to CSS Logical properties is **a really interesting move and a good bet for the future**:
 we write less code with these CSS Logical Props, and we reduce the
amount of future work by using them, so it really goes in an exciting
direction.

As the last takeaway, and even if it would need more
work, we did some tests of a vertical RTL display to test further CSS
Logical properties.

[![Vertical Right-to-left display, using writing-mode](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c5bac605-24bb-42dd-a649-c616f85f9de7/smashing-vertical-experiment.png)](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c5bac605-24bb-42dd-a649-c616f85f9de7/smashing-vertical-experiment.png)([Large preview](https://cloud.netlifyusercontent.com/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c5bac605-24bb-42dd-a649-c616f85f9de7/smashing-vertical-experiment.png))

Looks quite interesting, doesn’t it? 😉

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

### Related Resources [#](https://www.smashingmagazine.com/2022/12/deploying-css-logical-properties-on-web-apps/#related-resources)

- “[W3C i18n resources](https://www.w3.org/International/)”, W3C.org

- “[RTL Styling 101](https://rtlstyling.com/)”, Ahmad Shadeed

- “[What Languages Use RTL Scripts?](https://www.w3.org/International/questions/qa-scripts.en.html#directions)”, Richard Ishida, W3C

- “[Opened Issues On CSS Logical Props](https://github.com/w3c/csswg-drafts/labels/css-logical-2)”, W3C, GitHub

- “[CSS Logical Properties and Values](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Logical_Properties)”, MDN Web Docs

- “[Unicode Bidirectional Algorithm Basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)”, Richard Ishida, W3C

- “[CSS Logical Properties and Values Level 1](https://www.w3.org/TR/css-logical-1/),” W3C Working Draft

- “[Multilingual Desktop Publishing: Tips & Tricks #3](https://intext.eu/blog/dtp_3.html)”, Kirill Fedotov, InText

- “[Understanding Logical Properties And Values](https://www.smashingmagazine.com/2018/03/understanding-logical-properties-values/)”, Rachel Andrew

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
