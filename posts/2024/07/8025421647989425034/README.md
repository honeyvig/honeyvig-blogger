# Decision Trees For UI Components

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-07-15T01:22:00.000-07:00
- **Last updated:** 2024-09-04T21:55:01.210-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2024/07/decision-trees-for-ui-components.html](https://honeyvig.blogspot.com/2024/07/decision-trees-for-ui-components.html)
- **Blogger post ID:** `8025421647989425034`

---

magine finally resolving never-ending discussions about UI decisions for
 good. Here are some practical examples of decision trees for UI
components and how to use them effectively.

How do you know what UI component to choose? **Decision trees**
 offer a systematic approach for design teams to document their design
decisions. Once we’ve decided what UI components we use and when, we can
 avoid never-ending discussions, confusion, and misunderstanding.

Let’s explore a few examples of **decision trees for UI components** and how we can get the most out of them.

## B2B Navigation and Help Components: Doctolib [#](https://www.smashingmagazine.com/2024/05/decision-trees-ui-components/#b2b-navigation-and-help-components-doctolib)

[Doctolib Design System](https://oxygen.doctolib.design/60b411768/p/77fd2d-oxygen)
 is a very impressive design system with decision trees, B2B navigation
paths, photography, PIN input, UX writing, and SMS notifications — and
thorough guides on **how to choose UI components**.

[![Onboarding selection UI toolkit](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/decision-trees-ui-components/onboarding-selection-ui-toolkit.png)](https://oxygen.doctolib.design/60b411768/p/962135-b2b-navigation-patterns)One of the many [decision trees on Doctolib](https://oxygen.doctolib.design/60b411768/p/962135-b2b-navigation-patterns): from B2B navigation to help components. ([Large preview](https://files.smashing.media/articles/decision-trees-ui-components/onboarding-selection-ui-toolkit.png))

- [B2B Navigation Patterns Decision Tree](https://oxygen.doctolib.design/60b411768/p/962135-b2b-navigation-patterns)

- [Form Components Decision Tree](https://oxygen.doctolib.design/60b411768/p/70925f-choosing-form-components)

- [Actions and Calls To Actions Decision Tree](https://oxygen.doctolib.design/60b411768/p/7334c9-choosing-actions)

- [Error Design Decision Tree](https://oxygen.doctolib.design/60b411768/p/8918c1-designing-better-errors/b/20a65e)

- [Help Component Decision Tree](https://oxygen.doctolib.design/60b411768/p/704279-choosing-a-help-component)

I love how practical these decision trees are. Each shows an example of what a component looks like, but I would also add **references to real-life UI examples and flows**
 of where and how these components are used. A fantastic starting point
that documents design decisions better than any guide would.

## Decision Trees For UI Components: Workday [#](https://www.smashingmagazine.com/2024/05/decision-trees-ui-components/#decision-trees-for-ui-components-workday)

The team behind [Workday’s Canvas design system](https://canvas.workday.com/)
 created a fantastic set of design decision trees for notifications,
errors and alerts, loading patterns, calls to action, truncation, and
overflow — with **guidelines, examples, and use cases**, which can now only be retrieved from the archive:

[![A decision tree for notifications](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/decision-trees-ui-components/decision-trees-ui-components-workday.png)](https://web.archive.org/web/20230629075654im_/https://canvas.workday.com/static/ed85f63d5aa360f3db4328c1c586519b/ae94e/button-decision-tree.png)A decision tree for [notifications](https://web.archive.org/web/20240118144833/https://canvas.workday.com/patterns/notifications/#tab=usage): it’s not as straightforward as one might think. ([Large preview](https://files.smashing.media/articles/decision-trees-ui-components/decision-trees-ui-components-workday.png))

- [Notifications Decision Tree](https://web.archive.org/web/20240118144833/https://canvas.workday.com/patterns/notifications/#tab=usage)

- [Errors and Alerts Decision Tree](https://web.archive.org/web/20240229153559/https://canvas.workday.com/patterns/errors-and-alerts/#tab=usage)

- [Loading UX Decision Tree](https://web.archive.org/web/20240118144613/https://canvas.workday.com/patterns/loading/#tab=usage)

- [Calls to Action Decision Tree](https://web.archive.org/web/20240118144311/https://canvas.workday.com/patterns/calls-to-action/#tab=usage)

- [Truncation and Overflow Decision Tree](https://web.archive.org/web/20240118144316/https://canvas.workday.com/patterns/overflow/#tab=usage)

For each decision tree, the Workday team has put together a few **context-related questions**
 to consider first when making a decision before even jumping into the
decision tree. Plus, there are thorough examples for each option
available, as well as a very detailed alternative text for every image.

## Form Components Decision Tree: Lyft [#](https://www.smashingmagazine.com/2024/05/decision-trees-ui-components/#form-components-decision-tree-lyft)

A choice of a **form component** can often be daunting. When should you use radio buttons, checkboxes, or dropdowns? Runi Goswami from Lyft has [shared](https://medium.com/tap-to-dismiss/a-better-segmented-control-9e662de2ef57) a detailed form components decision tree that helps their team choose between form controls.

[![A detailed form components decision tree](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/decision-trees-ui-components/decision-tree-form-controls.png)](https://files.smashing.media/articles/decision-trees-ui-components/decision-tree-form-controls.png)A decision tree for [form controls](https://medium.com/tap-to-dismiss/a-better-segmented-control-9e662de2ef57): notably, use dropdown as a method of last resort, with many long options. ([Large preview](https://files.smashing.media/articles/decision-trees-ui-components/decision-tree-form-controls.png))

We
 start by exploring whether a user can select more than one option in
our UI. If it’s indeed multi-select, we use toggles for short options
and checkboxes for longer ones.

If only one option can be selected, then we use tabs for filtering, **radios for shorter options**,
 a switch for immediately applicable options, and a checkbox if only one
 option can be selected. Dropdowns are used as a last resort.

## Choosing Onboarding Components: NewsKit [#](https://www.smashingmagazine.com/2024/05/decision-trees-ui-components/#choosing-onboarding-components-newskit)

Onboarding comes in various forms and shapes. Depending on how **subtle or prominent**
 we want to highlight a particular feature, we can use popovers, badges,
 hints, flags, toasts, feature cards, or design a better empty state.
The Newskit team has put together an [Onboarding Selection Prototype in Figma](https://www.figma.com/community/file/1154730991789332817/choosing-onboarding-methods-and-components).

[![A decision toolkit for onboarding UX](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/decision-trees-ui-components/decision-toolkit-onboarding-ux.png)](https://www.figma.com/community/file/1154728777780695374)[A decision toolkit for onboarding UX](https://www.figma.com/community/file/1154728777780695374): the more integrated the onboarding is, the more effective it is. ([Large preview](https://files.smashing.media/articles/decision-trees-ui-components/decision-toolkit-onboarding-ux.png))

The choice depends on whether we want to **interrupt** the users to display details (usually isn’t very effective), **show** a feature subtly during the experience (more effective), or **enable discovery** by highlighting a feature within the context of a task a user tries to accomplish.

The toolkit asks a designer a couple of questions about the **intent of onboarding**, and then suggests options that are likely to perform best — a fantastic little helper for streamlined onboarding decisions.

## Design System Process Flowcharts: Nucleus [#](https://www.smashingmagazine.com/2024/05/decision-trees-ui-components/#design-system-process-flowcharts-nucleus)

How
 do you decide to add a new component to a design system or rather
extend an existing one? What’s the process for contributions,
maintenance, and the overall design process? Some design teams **codify their design decisions** as design system process flowcharts, as shown below.

[![A design system maintenance process flowchart](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/decision-trees-ui-components/design-system-maintenance-process.jpeg)](https://britishgas.design/guidelines/process/)The design system maintenance process by [British Gas design system](https://britishgas.design/guidelines/process/). ([Large preview](https://files.smashing.media/articles/decision-trees-ui-components/design-system-maintenance-process.jpeg))

- [Contribution Process at British Gas](https://britishgas.design/guidelines/process/)

- [Contributing Guidelines at Nordhealth](https://nordhealth.design/contributing/)

- [Processes at Aviva](https://standards.aviva.com/ion/start-your-project/processes.html)

- [Contribution Process at OpenCollective](https://docs.opencollective.com/help/contributing/design/contribution-guidelines)

- [Contribution Process at Zalando](https://medium.com/zalando-design/zalandos-design-system-contribution-model-73ab36f8591e)

And here are helpful decision trees for **adding new components** to a design system:

- [New Component Decision Tree at Boston Scientific](https://miro.com/app/board/uXjVNZBdYuA=/)

- [Handling New Patterns at GitHub](https://primer.style/guides/contribute/handling-new-patterns)

- [Design System Governance Process](https://bradfrost.com/blog/post/a-design-system-governance-process/) by Brad Frost

- [New Component Decision Tree](https://www.figma.com/community/file/989121626983620108/new-component-decision-tree) by Louis Ouriach

- [Design System Contribution Template](https://www.figma.com/community/file/1026922247130382011) by Chad Bergman

- [How To Launch A New Component](https://medium.com/razorpay-design/behind-the-scenes-of-designing-a-design-system-component-7969636fabf4) + [Figma template](https://www.figma.com/community/file/1042406919054488163) by Rama Krushna Behera

## Make Decision Trees Visible [#](https://www.smashingmagazine.com/2024/05/decision-trees-ui-components/#make-decision-trees-visible)

What
 I absolutely love about the decision tree approach is not only that it
beautifully visualizes design decisions but that it also serves as a **documentation**. It establishes shared standards across teams and includes examples to follow, with incredible value for new hires.

Of
 course, exceptions happen. But once you have codified the ways of
working for design teams as a decision tree and made it front and center
 of your design work, it **resolves never-ending discussions** about UI decisions for good.

[![Handling new patterns at Github](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/decision-trees-ui-components/handling-new-patterns-github.jpg)](https://primer.style/guides/contribute/handling-new-patterns/)The entire process at GitHub summarized as a flowchart. ([Large preview](https://files.smashing.media/articles/decision-trees-ui-components/handling-new-patterns-github.jpg))

So
 whenever a debate comes up, document your decisions in a decision tree.
 Turn them into posters. Place them in kitchen areas and developer’s and
 QA workspaces. Put them in design critique rooms. **Make them visible** where design work happens and where code is being written.

It’s worth mentioning that every project will need its own custom trees, so please see the examples above as an **idea to build upon** and customize away for your needs.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
