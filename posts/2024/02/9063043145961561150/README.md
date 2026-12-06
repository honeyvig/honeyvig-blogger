# A Practical Guide To Designing For Colorblind People

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-02-28T03:41:00.000-08:00
- **Last updated:** 2024-09-04T22:03:34.411-07:00
- **Labels:** Accessibility, Design, design patterns, UX
- **Original article:** [https://honeyvig.blogspot.com/2024/02/a-practical-guide-to-designing-for_28.html](https://honeyvig.blogspot.com/2024/02/a-practical-guide-to-designing-for_28.html)
- **Blogger post ID:** `9063043145961561150`

---

Color
 accessibility is more than just ticking boxes. Even with good contrast,
 some color palettes can make interfaces challenging for users. Here are
 some practical guidelines to ensure more inclusive design for
colorblind people. An upcoming part of [Smart Interface Design Patterns](https://smart-interface-design-patterns.com/).

Too
 often, accessibility is seen as a checklist, but it’s much more complex
 than that. We might be using a good contrast for our colors, but then,
if these colors are **perceived very differently** by people, it can make interfaces extremely difficult to use.

Depending
 on our color combinations, people with color weakness or who are
colorblind won’t be able to tell them apart. Here are **key points for designing with colorblindness** — for better and more reliable color choices.

This article is **part of our ongoing series** on [design patterns](https://www.smashingmagazine.com/category/design-patterns). It’s also a part of the video library on [Smart Interface Design Patterns](https://smart-interface-design-patterns.com/) 🍣 and is available in the [live UX training](https://smashingconf.com/online-workshops/workshops/interface-design-course-vitaly-friedman-spring/) as well.

## Colorweakness and Colorblindness [#](https://www.smashingmagazine.com/2024/02/designing-for-colorblindness/#colorweakness-and-colorblindness)

It’s worth stating that, like any other disability, colorblind users are on the **spectrum**, as [Bela Gaytán](https://www.linkedin.com/in/belagaytan/) rightfully noted. Each experience is unique, and different people perceive colors differently. The grades of colorblindness **vary significantly**, so there is no consistent condition that would be the same for everyone.

[![Different kinds of color weaknesses with the percentage of people having these anomalies.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-for-colorblindness/1-color-weakness-statistics.png)](https://blog.datawrapper.de/colorblindness-part1/)[Different people perceive colors differently](https://blog.datawrapper.de/colorblindness-part1/). Around 300 million people are affected by color weakness or colorblindness. ([Large preview](https://files.smashing.media/articles/designing-for-colorblindness/1-color-weakness-statistics.png))

When
 we speak about colors, we should distinguish between two different
conditions that people might have. Some people experience **deficiencies** in *“translating”*
 light waves into red-ish, green-ish or blue-ish colors. If one of these
 translations is not working properly, a person is at least *colorweak*. If the translation doesn’t work at all, a person is *colorblind*.

Depending
 on the color combinations we use, people with color weakness or people
who are colorblind won’t be able to tell them apart. The most common use
 case is a red-/green deficiency, which **affects 8% of European men** and **0.5% of European women**.

*Note*: the insights above come from “[How Your Colorblind And Colorweak Readers See Your Colors](https://blog.datawrapper.de/colorblindness-part1/),”
 a wonderful three-part series by Lisa Charlotte Muth on how colorblind
and color weak readers perceive colors, things to consider when
visualizing data and **what it’s like to be colorblind**.

## Design Guidelines For Colorblindness [#](https://www.smashingmagazine.com/2024/02/designing-for-colorblindness/#design-guidelines-for-colorblindness)

As [Gareth Robins](https://www.linkedin.com/in/garethrobins/) has kindly noted, the safe option is to either give people a **colorblind toggle with shapes** or use a friendly ubiquitous palette like [viridis](https://cran.r-project.org/web/packages/viridis/vignettes/intro-to-viridis.html). Of course, we should never ever ask a colorblind person, “What color is this?” as they can’t correctly answer that question.

[![How red- and green-blind people perceive pink, turquoise, and grey](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-for-colorblindness/2-red-and-green-blind-palettes.jpeg)](https://blog.datawrapper.de/colorblindness-part1/)For red- and green-blind people, red and green might look like grey. Designed by Lisa Charlotte Muth. ([Large preview](https://files.smashing.media/articles/designing-for-colorblindness/2-red-and-green-blind-palettes.jpeg))

✅ **Red-/green deficiencies** are more common in men.
✅ **Use blue** if you want users to perceive color as you do.
✅ Use any 2 colors as long as they **vary by lightness**.
✅ Colorblind users **can tell red and green apart**.
✅ Colorblind users **can’t tell dark green and brown apart**.
✅ Colorblind users **can’t tell red and brown apart**.
✅ The safest color palette is to **mix blue with orange or red**.

[![How red- and green-blind people perceive purple and blue](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-for-colorblindness/3-purple-blue-colorblindness.jpeg)](https://blog.datawrapper.de/colorblindness-part1/)For red- and green-blind people, red-purple looks like blue. Designed by Lisa Charlotte Muth. ([Large preview](https://files.smashing.media/articles/designing-for-colorblindness/3-purple-blue-colorblindness.jpeg))

🚫 **Don’t mix red, green and brown** together.
🚫 **Don’t mix pink, turquoise and grey** together.
🚫 **Don’t mix purple and blue** together.
🚫 Don’t use green and pink if you use red and blue.
🚫 Don’t mix green with orange, red, or blue of the same lightness.

## Never Rely On Colors Alone [#](https://www.smashingmagazine.com/2024/02/designing-for-colorblindness/#never-rely-on-colors-alone)

It’s worth noting that the safest bet is to **never rely on colors alone**
 to communicate data. Use labels, icons, shapes, rectangles, triangles,
and stars to indicate differences and show relationships. Be careful
when **combining hues and patterns**: patterns change how bright or dark colors will be perceived.

[![WhoCanUse.com, showing how different people with visual impairments see the same color palette](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/designing-for-colorblindness/4-whocanuse-tool.jpeg)](https://www.whocanuse.com/)[WhoCanUse?](https://www.whocanuse.com/), a fantastic little tool to quickly see how a color palette affects different people with visual impairments. ([Large preview](https://files.smashing.media/articles/designing-for-colorblindness/4-whocanuse-tool.jpeg))

[Who Can Use?](https://www.whocanuse.com)
 is a fantastic little tool to quickly see how a color palette affects
different people with visual impairments — from reduced sensitivity to
red, to red/green blindness to cataracts, glaucoma, low vision and even
situational events such as direct sunlight and night shift mode.

**Use lightness to build gradients**,
 not just hue. Use different lightnesses in your gradients and color
palettes so readers with a color vision deficiency will still be able to
 distinguish your colors. And most importantly, always include colorweak
 and colorblind people in usability testing.

### Useful Resources on Colorblindness [#](https://www.smashingmagazine.com/2024/02/designing-for-colorblindness/#useful-resources-on-colorblindness)

- “[How I Live With Color Blindness](https://www.theverge.com/23650428/colorblindness-design-ui-accessibility-wordle),” by Andy Baio

- [Who Can Use This Color Combination?](https://www.whocanuse.com/), by Corey Ginnivan

- [Colorblind Accessibility Manifesto](https://colorblindaccessibilitymanifesto.com/), by Federico Monaco

- “[Designing for Colorblind Access](https://medium.com/queer-design-club/going-beyond-color-9d3830559e10),” by Alex Chen

- “[The UX of Among Us: The Importance of Colorblind-friendly Design](https://uxdesign.cc/the-importance-of-colorblind-friendly-design-case-study-among-us-dcd042c87b9),” by Unma Desai

- “[How To Choose Colors For Data Visualization](https://blog.datawrapper.de/colors/),” by Lisa Charlotte Muth

- “[Improving The UX For Color-Blind Users](https://www.smashingmagazine.com/2016/06/improving-ux-for-color-blind-users/),” by Adam Silver

- “[How To Test With Blind Users: A Cheatsheet](https://www.smashingmagazine.com/2023/06/testing-sites-apps-blind-users-cheat-sheet/),” by Slava Shestopalov, Eugene Shykiriavyi

### Useful Colorblindness Tools [#](https://www.smashingmagazine.com/2024/02/designing-for-colorblindness/#useful-colorblindness-tools)

- [Coblis, Color Blindness Simulator](https://www.color-blindness.com/coblis-color-blindness-simulator/)

- [Colorblindness Web Page Filters](https://www.toptal.com/designers/colorfilter/)

- [Color Blindness Simulator Figma Plugin](https://www.figma.com/community/plugin/733343906244951586/Color-Blind), by Sam Mason de Caires

- [Colorblindly Chrome Extension](https://chrome.google.com/webstore/detail/colorblindly/floniaahmccleoclneebhhmnjgdfijgg), by Andrew Van Ness

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
