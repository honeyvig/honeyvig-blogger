# Hidden vs. Disabled In UX

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-06-17T07:04:00.000-07:00
- **Last updated:** 2024-06-17T07:04:45.833-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2024/06/hidden-vs-disabled-in-ux.html](https://honeyvig.blogspot.com/2024/06/hidden-vs-disabled-in-ux.html)
- **Blogger post ID:** `754848938920628540`

---

Should you hide or disable a feature? You’ve probably been there before.
 Here are some considerations for hiding versus disabling, along with
possible alternatives to improve UX.

Both **hiding and disabling features can be utterly confusing**
 to users. And for both, we need very, very good reasons. Let’s take a
closer look at what we need to consider when it comes to hiding and
disabling — and possible alternatives that help enhance the UX.

## Show What’s Needed, Declutter The Rest

You’ve probably been there before: Should you hide or disable a feature? When we hide a feature, we risk **hurting discoverability**.
 When we disable it without any explanation, we risk that users get
frustrated. So, what’s the best way to design for those instances when
some options might be irrelevant or unavailable to users?

[![Hidden vs. disabled features in UX](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/hidden-vs-disabled-ux/1-hidden-vs-disabled.jpeg)](https://files.smashing.media/articles/hidden-vs-disabled-ux/1-hidden-vs-disabled.jpeg)To
 hide or not to hide? There are very good reasons for hiding or
disabling features and options for a user. But we need to be careful
when doing so to not harm the UX. ([Large preview](https://files.smashing.media/articles/hidden-vs-disabled-ux/1-hidden-vs-disabled.jpeg))

As
 a rule of thumb, disable if you want the user to know a feature exists
but is unavailable. Hide if the value shown is currently irrelevant and
can’t be used. But **never hide buttons or key filters by default** as users expect them to persist.

Unlike hidden features, disabled features can help users learn the UI, e.g., to **understand the benefits of an upgrade**.
 So, instead of removing unavailable options or buttons, consider
disabling them and allowing the user to “Hide all unavailable options.”
Be sure to explain why a feature is disabled and also how to re-enable
it.

Another thing to watch out for: When we allow users to switch
between showing and hiding a feature, we also need to ensure the switch
doesn’t cause any **layout shifts**.

[![Hidden vs. disabled features in UX](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/hidden-vs-disabled-ux/2-hidden-vs-disabled.png)](https://carbondesignsystem.com/patterns/disabled-states/)[Disabled state](https://carbondesignsystem.com/patterns/disabled-states/) in Carbon Design System, with variations for ready-only, default disabled and hidden. ([Large preview](https://files.smashing.media/articles/hidden-vs-disabled-ux/2-hidden-vs-disabled.png))

For
 both hiding and disabling, we need very thorough considerations of
available alternatives, e.g., enabled buttons, read-only state, better
empty states, hide/reveal accordions, error messages, and customization.
 We need to **show what’s needed and de-clutter the rest**.

Whenever possible, I try to keep buttons and features in their default state — **enabled**,
 accessible, and legible. When a user interacts with that feature, we
can explain why they can’t use it, how to enable it, and how to keep it
enabled. Possible exceptions are confirmation codes and
loading/processing states.

## Hiding vs. Disabling Roadmap

As Sam Salomon [suggests](https://solomon.io/hide-or-disable/), if you’re unsure whether hiding or disabling is the best option for your use case, ask yourself the following question: “**Will a given user ever be able to interact with this element?**” Depending on your answer, follow the steps below.

**✅ Yes**

→ **Disable it** (as disabled buttons or read-only state).
↳ For temporary restrictions or filter incompatibility.
↳ When a value or status is relevant but not editable.
↳ When an action isn’t available yet (e.g., “Export in progress…”).

**🚫 No**

→ **Hide it** (remove from a toolbar, collapse in accordion).
↳ E.g., due to permissions, access controls, safety, and security.
↳ For inaccessible features: e.g., admin buttons, overrides.
↳ Hide such controls by default and reveal them once a condition is met.

## Key Takeaways

- **Hiding important features** hurts their discoverability.

- **Disabling features** is frustrating without an explanation.

- But some options might be **irrelevant/unavailable to users**.

- Users might expect a feature to exist but won’t find it.

- We need to show what’s needed and de-clutter the rest.

- Avoid **disruptive layout shifts** as you show and hide features.

- **Don’t remove unavailable options** or buttons automatically.

- Instead, disable them and allow it to “Hide all unavailable options.”

- Allow users to hide sections with a lot of disabled functionality.

- **Explain why a feature is disabled** and how to re-enable it.

## Hidden vs. Disabled In Design Systems

The design systems below provide useful **real-world examples** of how products design their hidden and disabled states.

- [Carbon](https://carbondesignsystem.com/patterns/disabled-states/) (disabled state)

- [Carbon](https://carbondesignsystem.com/patterns/read-only-states-pattern/) (read-only state)

- [Unity](https://www.foundations.unity.com/fundamentals/ux-essentials)

- [Vaadin](https://dsp.demo.vaadin.com/components/actions/button)

- [SAP](https://experience.sap.com/fiori-design-web/ui-element-states/#hidden)

- [Motif](https://ux.folio.org/docs/guidelines/ux-patterns/hiding-vs-disabling-elements-ux-pattern/)

- [Emplifi](https://soul.emplifi.io/latest/patterns/patterns/disabled-states-NpPW6TcE)

## Useful Resources

- [Disabled Buttons And What To Do Instead](https://adamsilver.io/blog/the-problem-with-disabled-buttons-and-what-to-do-instead/), by Adam Silver

- [Hidden vs. Disabled States](https://uxpsychology.substack.com/p/hidden-vs-disabled-states), by Maria Panagiotidi

- [Making Disabled Buttons Inclusive](https://css-tricks.com/making-disabled-buttons-more-inclusive/), by Sandrina Pereira

- [Hide or Disable](https://solomon.io/hide-or-disable/), by Sam Solomon

- [The Disabled State In UI Design (Sketchnotes)](https://uxknowledgebase.com/the-disabled-state-in-ui-design-8c091d72868), by Krisztina Szerovay

- [Usability Pitfalls of Disabled Buttons](https://www.smashingmagazine.com/2021/08/frustrating-design-patterns-disabled-buttons/), by yours truly Vitaly Friedman

- [Alternative Design Patterns For Disabled Features](https://uxdesign.cc/why-your-design-team-hates-disabled-features-1c7ef6bfdc03), by Katie Jacquez

- [Designing Filters UX That Works](https://www.smashingmagazine.com/2021/07/frustrating-design-patterns-broken-frozen-filters/), by yours truly Vitaly Friedman

- [UI Traps: Disabled Buttons and Inputs](https://www.carletondesign.com/2023/06/15/disabled-buttons/), by James Carleton

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
