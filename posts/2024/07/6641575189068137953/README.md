# 2-Page Login Pattern, And How To Fix It

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-07-16T02:53:00.000-07:00
- **Last updated:** 2024-09-04T21:53:33.096-07:00
- **Labels:** Design, User experience, UX
- **Original article:** [https://honeyvig.blogspot.com/2024/07/2-page-login-pattern-and-how-to-fix-it.html](https://honeyvig.blogspot.com/2024/07/2-page-login-pattern-and-how-to-fix-it.html)
- **Blogger post ID:** `6641575189068137953`

---

The
 2-page login pattern is becoming pervasive. Here are the reasons behind
 this design choice and alternative solutions to create a more efficient
 and user-friendly authentication experience.

Why do we see **login forms split into multiple screens**
 everywhere? Instead of typing email and password, we have to type
email, move to the next page, and then type password there. This seems
to be inefficient, to say the least.

Let’s see why login forms are split across screens, what problem they solve, and how to design a better experience for [better authentication UX](https://www.youtube.com/watch?v=3mwZztmGgbE) (video).

This article is **part of our ongoing series** on [design patterns](https://www.smashingmagazine.com/category/design-patterns). It’s also an upcoming part of the 10h-video library on [Smart Interface Design Patterns](https://smart-interface-design-patterns.com/) 🍣 and the [upcoming live UX training](https://smashingconf.com/online-workshops/workshops/interface-design-course-vitaly-friedman/) as well. Use code [BIRDIE](https://smart-interface-design-patterns.com/) to save 15% off.

## The Problem With Login Forms [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#the-problem-with-login-forms)

If
 there is one thing we’ve learned over the years in UX, it’s that
designing for people is hard. This applies to login forms as well. **People are remarkably forgetful**.
 They often forget what email they signed up with or what service they
signed in with last time (Google, Twitter, Apple, and so on)

[![A list of various login options](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/1-login-options.png)](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/1-login-options.png)One of the many: plenty of login options to choose from, and people usually don't remember their last choice. ([Large preview](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/1-login-options.png))

One idea is to remind customers what they signed in with last time and perhaps make it a **default option**. However, it reveals directly what the user’s account was, which might be a privacy or security issue:

[![A highlighted sign-in option that a user used last time](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/2-highlighted-sign-in-option.jpg)](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/2-highlighted-sign-in-option.jpg)Highlighting what a user has signed in with last time. An example from Spectrum (no longer available). ([Large preview](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/2-highlighted-sign-in-option.jpg))

What if instead of showing *all* options to all customers all the time, we **ask for email first**,
 and then look up what service they used last time, and redirect
customers to the right place automatically? Well, that’s exactly the
idea behind **2-page logins**.

## Meet 2-Page-Logins [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#meet-2-page-logins)

You
 might have seen them already. If a few years ago, most login forms
asked for email and password on one page, these days it’s more common to
 ask **only for email first**. When the user chooses to continue, the form will ask for a password in a separate step. Brad [explores some problems](https://bradfrost.com/blog/post/dont-get-clever-with-login-forms/) of this pattern.

[![Shopify login, asking only for email](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/3-shopify-login.png)](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/3-shopify-login.png)2-page-login at Shopify: email first, the rest later. (Image source: [Brad Frost](https://bradfrost.com/blog/post/dont-get-clever-with-login-forms/)) ([Large preview](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/3-shopify-login.png))

A common reason for splitting the login form across pages is **Single Sign-On (SSO) authentication**.
 Large companies typically use SSO for corporate sign-ins of their
employees. With it, employees log in only once every day and use only
one set of credentials, which improves enterprise security.

### The UX Intricacies of Single Sign-On (SSO) [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#the-ux-intricacies-of-single-sign-on-sso)

SSO also helps with **regulatory compliance**,
 and it’s much easier to provision users with appropriate permissions
and revoke them later at once. So, if an employee leaves, all their
accounts and data can be deleted at once.

To **support both business customers and private customers**,
 companies use 2-step-login. Users need to type in their email first,
then the validator checks what provider the email is associated with and
 redirects users there.

[![Before and after: 1-page login and 2-page login options](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/4-two-page-login.jpg)](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/4-two-page-login.jpg)[2-page-login issues](https://joshwayne.com/posts/two-page-login/), neatly put together by Josh Wayne. ([Large preview](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/4-two-page-login.jpg))

[Users rarely love this experience](https://joshwayne.com/posts/two-page-login/). Sometimes, they have multiple accounts (private and business) with one service. Also, 2-step-logins often **break autofill and password managers**. And for most users, login/pass is way faster than 2-step-login.

Of course, typically, there are **dedicated corporate login pages**
 for employees to sign in, but they often head directly to Gmail, Figma,
 and so on instead and try to sign in there. However, they won’t be able
 to log in as they must sign in through SSO.

**Bottom line**: the pattern works well for SSO users, but for non-SSO users, it results in a **frustrating UX**.

## Alternative Solution: Conditional Reveal of SSO [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#alternative-solution-conditional-reveal-of-sso)

There is a **way to work around** these challenges (see the image below). We could use a **single-page look-up**
 with email and password input fields as a default. Once a user has
typed in their email, we detect if the SSO authentication is enabled.

[![A Segment login page, which shows email and password by default at first](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/5-segment-login.png)](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/5-segment-login.png)An alternative: show email and password by default at first. ([Large preview](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/5-segment-login.png)) (+ [video preview](https://www.linkedin.com/posts/vitalyfriedman_ux-design-activity-7203698969481265152-ztv3))

If Single Sign-On (SSO) is **enabled for that email**, we show a Single Sign-On option and default to it. We could also make the password field optional or disabled.

[![A segment login page with a Single Sign-On option](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/6-segment-login-sso.png)](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/6-segment-login-sso.png)An alternative: show email and password by default at first. ([Large preview](https://files.smashing.media/articles/2-page-login-pattern-how-fix-it/6-segment-login-sso.png)) (+ [video preview](https://www.linkedin.com/posts/vitalyfriedman_ux-design-activity-7203698969481265152-ztv3))

If **SSO isn’t enabled**
 for that email, we proceed with the regular email/password login. This
is not much hassle, but it saves trouble for both private and business
accounts.

## Key Takeaways [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#key-takeaways)

🤔 People often forget what email they signed up with.
🤔 They also forget the auth service they signed in with.
🤔 Companies use Single Sign-On (SSO) for corporate sign-in.
🤔 Individual accounts still need email and password for login.
✅ 2-step login: ask for email, then redirect to the right service.

✅ 2-step-login replaces “social” sign-in for repeat users.
✅ It directs users rather than giving them roadblocks.
🤔 Users still keep forgetting the email they signed in with.
🤔 Sometimes, users have multiple accounts with one service.
🚫 2-step logins often break autofill and password managers.
🚫 For most users, login/pass is way faster than 2-step-login.

✅ Better: start with one single page with login and password.
✅ As users type their email, detect if SSO is enabled for them.
✅ If it is, reveal an SSO-login option and set a default to it.
✅ Otherwise, proceed with the regular password login.
✅ If users must use SSO, disable the password field — don’t hide it.

## Wrapping Up [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#wrapping-up)

Personally, I haven’t tested the approach, but it might be a **good alternative to 2-page logins** — both for SSO and non-SSO users. Keep in mind, though, that SSO authentication *might* or *might not* require a password, as sometimes login happens via Yubikey or Touch-ID or third parties (e.g., OAuth).

Also, eventually, users will be locked out; it’s just a matter of time. So, do use **magic links**
 for password recovery or access recovery, but don’t mandate it as a
regular login option. Switching between applications is slow and causes
mistakes. Instead, nudge users to enable 2FA: it’s both usable and
secure.

And most importantly, **test your login flow**
 with the tools that your customers rely on. You might be surprised how
broken their experience is if they rely on password managers or security
 tools to log in. Good luck, everyone!

### Useful Resources [#](https://www.smashingmagazine.com/2024/06/2-page-login-pattern-how-fix-it/#useful-resources)

- [When To Use A Two-Page Login](https://joshwayne.com/posts/two-page-login/), by Josh Wayne

- [Don’t Get Clever With Login Forms](https://bradfrost.com/blog/post/dont-get-clever-with-login-forms/), by Brad Frost

- [Why Are Email And Password On Two Different Pages?](https://www.twilio.com/en-us/blog/why-username-and-password-on-two-different-pages), by Kelley R.

- [Six Simple Steps To Better Authentication UX](https://www.linkedin.com/pulse/six-simple-steps-better-authentication-ux-vitaly-friedman/), by yours truly

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
