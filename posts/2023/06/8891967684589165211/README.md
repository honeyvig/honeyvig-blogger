# Design Patterns Are A Better Way To Collaborate On Your Design System

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-06-23T17:31:00.001-07:00
- **Last updated:** 2023-07-24T07:21:56.971-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/06/design-patterns-are-better-way-to.html](https://honeyvig.blogspot.com/2023/06/design-patterns-are-better-way-to.html)
- **Blogger post ID:** `8891967684589165211`

---

Every
 company and team has to have deep collaboration between engineering and
 design to get the value out of a design system (and not go nuts).
Building design patterns first is a better way to work. It unblocks
people to work in parallel, keeps people synced up, and results in
reusable modules that speed up your next project.

True
 collaboration to create or maintain a design system is really important
 to making superb product design, but working with other humans is
always tricky. The collaborative nature of a design system can have a
lot of pitfalls. In its best form, it is the product of close alignment
between developers and designers, but it doesn’t always happen that way.

Some painful memories:

- A
 brilliant designer I worked with made a gorgeous new set of elements
and examples for the company to use, but the other designers in the
company ran into many situations where it was more expedient to just
copy and remake (i.e., detach) the component. The design system was used
 less and less since contributing to it was always a lower priority than
 working on a product opportunity.

- A developer I worked with
built the design system components such that the padding in every text
input, button, and so on always had to be the same in every layout,
leading to awkward results when (for example) a button included
double-byte characters, only icons, or just longer labels.

- I did
 a lot of work on variations of nested components (button bar, toggle
buttons, segmented controls) that were designed to use the same style
properties as base components (like a button), but the developers I was
working with made brand new components for each that didn’t. So, I had
to document and specify the many, many identical sets of style values
for many, many sets of slightly different components.

The list goes on. I’m sure you have your own examples.

## Getting Aligned [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#getting-aligned)

I’ve
 worked in many kinds of teams, in large companies and start-ups, where
these collaboration issues kept getting in the way, even (or especially)
 with very talented and smart individual contributors. Getting aligned
with my teammates doesn’t happen automatically or just because we go to
lots of meetings. In fact, it’s very easy to start a project together
and get pretty far into it before finding out we all had very different
ideas about what we were doing. When it comes to complex questions of
re-using an existing component vs. making something new or how to stay
on the same page without blocking each other, alignment takes practice
for any team.

The method for making design systems I’ll talk about
 probably works best in environments where you are a sole designer (or
among a small number of designers) on a cross-functional team, including
 front-end or full-stack developers, led by a product owner. You might
collaborate with other designers in other teams, but this is your “first
 team.” In this context, you have a lot of freedom but also a lot of
responsibility.

You need an idea for nurturing the design system
that doesn’t depend on organizational mandates or a specific “process”
and one you can apply yourself. After all, a **design system is a product with users**, and we know how to balance the user’s needs with product opportunities, right? (Yes!)

The
 approach described below is not common or widely used, but in my
experience, it has solved many team collaboration problems, including:

- **Eliminating the “hand-off” step**: a truly perverse mini-waterfall built into many relationships between designers and developers.

- Ensuring that **all designers and developers contribute to the design system as a part of regular product work**.

- **Connecting design systems to product impact**: measurably speeding things up by making more reusable elements and modules in design and development.

## A New Use For An Old Idea [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#a-new-use-for-an-old-idea)

What
 has worked for me in these kinds of teams is a twist on an old idea:
design patterns. Elsewhere, design patterns are described as “a toolkit
of solutions to common problems” ([Refactoring.Guru](https://refactoring.guru/design-patterns)) or “description or template for how to solve a problem that can be used in many different situations” ([SourceMaking](https://sourcemaking.com/design_patterns)). My favorite definition of the concept is from [*The Timeless Way of Building*](https://www.patternlanguage.com/bookstore/timeless-way-of-building.html):

“Even the most complicated, sophisticated things are defined by a small number of composable patterns.”

— Christopher Alexander

[![Three examples of design patterns from software engineering, urban planning, and architecture](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/1-examples-design-patterns.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/1-examples-design-patterns.png)A
 “factory” design pattern in Java, an “adaptive building footprint”
design pattern in urban planning, and a “vaulted ceiling” pattern in
architecture. ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/1-examples-design-patterns.png))

You
 probably don’t think of your own design activities as a
“pattern-making” practice, but the idea has a lot of very useful overlap
 with the practice of making a design system. The trick is to
collaborate with your team to find the design patterns in your own
product design, the parts that repeat in different variations that you
can reuse. Once you find them, they are a powerful tool for making
design systems work with a team.

More after jump! Continue reading below ↓

Meet **[Smashing Workshops](https://www.smashingconf.com/online-workshops/)** on **front-end & UX**, with practical takeaways, live sessions, **video recordings** and a friendly Q&A. On design systems, UX, web performance and CSS/JS. With Brad Frost, Christine Vallaure and [so many others](https://smashingconf.com/online-workshops/workshops).

[Jump to the workshops ↬](https://smashed.by/smashing-workshops)

[![Feature Panel](https://www.smashingmagazine.com/images/smashing-cat/cat-scubadiving-panel.svg)](https://smashed.by/smashing-workshops)

## Design Patterns For Design Systems [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#design-patterns-for-design-systems)

To
 see how, first, let’s get specific about the definition of “design
pattern” in our product design context. Let’s call a “design element” a
small isolated component like a “button,” “chip,” or “card,” and let’s
describe a design pattern as a **reusable combination of elements for a purpose**, a larger module that can do some product experience work on its own.

[![Some elements of the MUI design system](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/2-elements-mui-design-system.png)](https://mui.com)What most people think of when you say “design system.” (Source: [mui.com](https://mui.com)) ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/2-elements-mui-design-system.png))

The
 elements are the focus of the design systems in most companies I have
worked at, and creating them is important and a lot of work. I am sorry
to say, however,

[Having
 a good set of elements doesn’t help you get the value out of a design
system, save you much time, or by itself ensure designers and engineers
are aligned.](https://twitter.com/share?text=%0aHaving%20a%20good%20set%20of%20elements%20doesn%e2%80%99t%20help%20you%20get%20the%20value%20out%20of%20a%20design%20system,%20save%20you%20much%20time,%20or%20by%20itself%20ensure%20designers%20and%20engineers%20are%20aligned.%20%0a&url=https://smashingmagazine.com%2f2023%2f05%2fdesign-patterns-collaborate-design-system%2f)

“

For this reason (and the availability of great existing elements from [Tailwind](https://tailwindcss.com/), [Bulma](https://bulma.io/), [Skeleton](http://getskeleton.com/), or of course, [MUI](https://mui.com/))
 I have de-emphasized them in my own work, often just restyling elements
 created by others. The elements are important, and you do need a set
that everyone uses, but they don’t do the work of implementing a feature
 or valuable experience.

You might be thinking that many of these
systems do come with combinations of elements, like the “pre-built
components” that MUI ships with for a “Data Grid” or the “blueprints” in
 the Salesforce Lightning Web system for a “List Builder.” Are these the
 patterns that can help us?

[![The DataGrid component from the MUI design system](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/3-datagrid-component.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/3-datagrid-component.png)The [Data Grid](https://mui.com/x/react-data-grid/) “pre-built” component in MUI. ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/3-datagrid-component.png))

Unfortunately,
 they are not. These are patterns for sure, but they probably aren’t
useful as-is for you. Your product has its own needs. You can use them
as a starting point, but in my experience, it takes longer to rework
them into something that solves the problem.

To be useful for you, a design pattern has to come out of and express some reusable part of *your* particular product experience — those parts of the design you find yourself making again and again.

Here are some examples of these useful, **product-specific design patterns** in products:

- A **tile**
 in a TV app, which people use to browse things to watch in lists. This
is sort of a “card” pattern, but not really! Every streaming service has
 its own particular kind of tile and includes different content and
controls that suit that product best.

[![A streaming TV service with some tiles of programs to watch](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/4-streaming-tv-service.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/4-streaming-tv-service.jpg)A streaming TV service with tiles representing programs to watch. ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/4-streaming-tv-service.jpg))

- A **dashboard meter**
 in a data-visualization app like Google Analytics. Again, this is sort
of a “panel” pattern, but not really! Each part of the dashboard might
have different kinds of meters, with titles, category labels, “big
numbers,” charts, text snippets, or filtering controls, and the number
of elements in a meter varies by app.

- A **tree view**
 in a social genealogy app that lets users see relationships between
people in a way that adapts for display on small devices. Some products
focus on researching your family, others on visualizing relationships.

[![A family tree](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/5-family-tree.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/5-family-tree.jpg)A family tree, with nodes for each person and controls to do research. ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/5-family-tree.jpg))

In
 each of these cases, designers and developers made their own
product-specific patterns. Those patterns are valuable because once a
team has defined them, the next project that the team does gets easier.
They develop and grow a kit of parts that save them time (and that they
can polish and refine). The patterns, not the elements, are the heart of
 this (better) kind of design system.

Taking this a step further, I would say that a lesson from these patterns is that

[All
 designers and developers can make their design system better and more
effective by focusing on patterns first (instead of the elements),
making sure that each is completely reusable and polished for any
context in their product.](https://twitter.com/share?text=%0aAll%20designers%20and%20developers%20can%20make%20their%20design%20system%20better%20and%20more%20effective%20by%20focusing%20on%20patterns%20first%20%28instead%20of%20the%20elements%29,%20making%20sure%20that%20each%20is%20completely%20reusable%20and%20polished%20for%20any%20context%20in%20their%20product.%0a&url=https://smashingmagazine.com%2f2023%2f05%2fdesign-patterns-collaborate-design-system%2f)

“

Pattern work can be a fully integrated part of both getting some immediate work done and maintaining a design system.

## Design Patterns For Collaboration [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#design-patterns-for-collaboration)

This
 kind of design pattern activity can be a direct path for designers and
developers to collaborate, to align the way things are designed with the
 way they are built, and vice-versa. For that purpose, a **pattern does not have to be a polished design**.
 It can be a rough outline or wireframe that designers and developers
make together. It needs no special skills and can be started and
iterated on by all. And collaborating on this form of a design pattern
makes it possible for designers and developers to work in parallel.

That’s all pretty abstract. It’s easier just to try an example.

[![A mockup of a phone with an app start screen for the example WeTrip](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/6-wetrip-app-logo.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/6-wetrip-app-logo.jpg)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/6-wetrip-app-logo.jpg))

-
          [![Article image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e60c3636-2f5c-452d-bc3a-d5cc1a9c00e6/progresskendoui-primarylogo-stackedalternate.svg)

Add advanced JavaScript components such as data grids, charts, schedulers, and calendars with just a few lines of code.

            30-day free trial](https://bit.ly/kendo_ui_march)

## A Design Pattern Story [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#a-design-pattern-story)

Let’s say that we’re on a team together, working on an app called “WeTrip.”

The
 product opportunity comes from the reality we have all probably dealt
with: when a group of people or a family travels together, they usually
have a lot of trouble deciding what to do or where to eat.

This
app makes group travel easier by giving people an easy way to propose
and vote on the plan for each day. Instead of having to have long
conversations that feature such sentences as “I dunno, what do you want
to do?” travelers have a tool so people can have less trouble with the
logistics of a vacation or a trip.

The app has some seed funding,
but in order to survive needs some “minimum viable” version of itself to
 prove that it’s something needed and valuable. Everyone on the team
wants to get going! Nobody wants to be waiting for a design.

The
designers, engineers, and product people all meet and pick the names of
some basic objects and their properties. They start with a “Person,”
someone on the trip who votes on places to go together for a meal or
sightseeing. They sketch things out on a whiteboard.

[![Sketches of a team brainstorming on a Person pattern](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/7-person-pattern.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/7-person-pattern.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/7-person-pattern.png))

This is their first pattern.

They move on, describing things like a “Place,” a location someone wants to visit.

[![Sketches of a team brainstorming on a Place pattern](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/8-place-pattern.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/8-place-pattern.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/8-place-pattern.png))

And an “Occasion” pattern, a time the group will do things together like eat, and so on.

[![Sketches of a team brainstorming on an Occasion pattern](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/9-occasion-patern.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/9-occasion-patern.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/9-occasion-patern.png))

The
 process can work with a physical whiteboard, shared document,
collaboration app, or whatever. All that is important is that everyone
participates so they are aligned and get the details they need to start
work.

With this rough outline, they can see that some of the parts
 of these patterns are elements they can pull from existing design
systems.

They decided to use some restyled MUI elements. Those
have defined properties (named attributes of a component, like “color”
or “content”) already and will be a nice shortcut. They pull them into
Figma (their design tool of choice) and development (a React web app
with the MUI library as a dependency). They add some of these MUI
elements and their standard properties to each pattern.

[![Sketches of a team brainstorming on a Person pattern with annotations for some standard elements from the MUI design system](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/10-person-pattern-mui-design-system.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/10-person-pattern-mui-design-system.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/10-person-pattern-mui-design-system.png))

For
 each pattern, they create a page in a shared Notion document that
everyone can edit and update. They start by adding properties from the
MUI elements they’ve chosen.

[![An example of a shared document for a design pattern, stored in Notion](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/11-example-shared-document-design-pattern.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/11-example-shared-document-design-pattern.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/11-example-shared-document-design-pattern.png))

The
 team combines the properties from the MUI elements with others they’ve
sketched out and flattens the properties a bit. They group the
properties so that it’s clear what is most important and secondary.

[![An example of a shared document for a design pattern, stored in Notion](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/12-example-shared-document-design-pattern.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/12-example-shared-document-design-pattern.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/12-example-shared-document-design-pattern.png))

The Figma component will have a different variant for each important property (like `activity` or `actionsAvalable`).
 And each of the element properties will become part of the component in
 development, of course. In this way, the design and development are
aligned — not necessarily completely the same in every detail, but in
the ways that matter, moving in the same direction.

The team talks about more ideas for each pattern. Adding properties doesn’t mean they *will* appear in the final design, just that an idea *could* be part of the experience, so it’s a low-stakes conversation where final decisions don’t need to be made.

[![An example of a shared document for a design pattern, stored in Notion](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/13-example-shared-document-design-pattern.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/13-example-shared-document-design-pattern.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/13-example-shared-document-design-pattern.png))

After
 going through the same process for the “Place” and “Occasion” patterns,
 the designers and developers have a lot of what they need to make
progress. They have agreed on the names of things and what the important
 properties are. The patterns are defined in a form that the whole team
can see and edit, and they start work.

An engineer might stub out a
 “Person” component like the one below while a designer is sketching it
out in Figma with no bottlenecks.

[![A screenshot of a Person component in Typescript](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/14-person-component-typescript.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/14-person-component-typescript.png)Components in TypeScript (based on the pattern, not a design). ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/14-person-component-typescript.png))[![A screenshot of a Person component in Figma](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/15-screenshot-person-component-figma.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/15-screenshot-person-component-figma.png)Design work in Figma (without keeping engineers waiting). ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/15-screenshot-person-component-figma.png))

Of course, the engineers figure out that there are some properties they need that they missed at first, like a `presence`
 property for a user (after all, in order to know how to show a user
notification, it helps to know if that user is using the app right now
or a notification would be better). They add that to the document and
message the rest of the team.

[![Design pattern with presence property](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/16-design-pattern-presene-property.png)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/16-design-pattern-presene-property.png)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/16-design-pattern-presene-property.png))

At
 the same time, the designers are fleshing out the patterns, using the
MUI Figma library where possible, and adding new components where
needed. When the team sees the addition of a `presence`
property to the Person pattern, they decide to make a presence indicator
 and group it with the primary elements. As long as they are keeping the
 simple pattern document up to date, there is no handoff or waiting
around.

Sometimes there are big questions to resolve about the
experience. But that is the occasion for the next meeting about what the
 primary views in the app should be.

The team meets again and
comes up with a “People” view (a list of people on the trip, with their
status), a “Schedule” view (with a list of occasions and the plan for
each day), and a “Proposals” view (to see and propose places to go) —
more design patterns. For this pattern documentation, one of the product
 owners wants to use a wireframing tool instead of an outline (as in the
 previous example). That’s fine. Pretty much anything works to describe
patterns as long as it shows elements and groups (and it’s what a team
likes using).

[![A wireframe for a People List view](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/17-wireframe-people-list-view.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/17-wireframe-people-list-view.jpg)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/17-wireframe-people-list-view.jpg))[![A wireframe for a Proposals List view](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/18-wireframe-proposals-list-view.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/18-wireframe-proposals-list-view.jpg)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/18-wireframe-proposals-list-view.jpg))[![A wireframe for a My trip view](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/19-wireframe-my-trip-view.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/19-wireframe-my-trip-view.jpg)([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/19-wireframe-my-trip-view.jpg))

In
 these patterns, lists of Person, Occasion, and Place patterns are
nested inside of each view. It becomes clear that there will have to be
two versions of a Person pattern in the app, so the property is added to
 that pattern.

As they work, if an engineer gets a little ahead of
 whatever design work exists, they can either use standard MUI
components or add a proposal to the patterns document. And designers can
 add new components if the design starts to need them. All parties are
able to make changes without blocking each other.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Organizational Needs [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#organizational-needs)

Now,
 I should pause here to note that there are plenty of teams where this
kind of pattern definition is not the primary product definition
activity and where other stakeholders (engineering managers and so on)
have a say in how the design system is built. Not all teams are small
and have as much ownership. Even in larger companies, however, I believe
 design patterns can be very useful and help make a case for development
 work (since they show how the design system is helping teams get things
 done). But in those contexts, design patterns may be small parts of
other organizational processes and not as important overall.

In
this small team, the struggle to justify time on a design system is for a
 different reason: there’s a great temptation to put it off because
everyone wants very badly to ship something sooner, and it feels
“extra.” But every member of the team also knows that the minute they
want to iterate on their product, that work will be easier if they have
created a design system, and so they keep their good practice going.

## Putting It All Together [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#putting-it-all-together)

Once
 the patterns are established as a way for the entire team to
collaborate, final designs and views come together more quickly (because
 the entire team was able to start together and finish together). The
visual design happens at the end rather than being a bottleneck before
people can start work.

[![The finished WeTrip app mockup](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/design-patterns-collaborate-design-system/20-finished-wetrip-app-mockup.jpg)](https://files.smashing.media/articles/design-patterns-collaborate-design-system/20-finished-wetrip-app-mockup.jpg)The finished product. ([Large preview](https://files.smashing.media/articles/design-patterns-collaborate-design-system/20-finished-wetrip-app-mockup.jpg))
## Integrating Patterns In Product Planning [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#integrating-patterns-in-product-planning)

As working with patterns becomes more established and mature, **patterns can be broken out into separate repositories and polished on their own**,
 either as a separate library in Figma or a set of modules in
development. If a team gets larger, there might even be an official
owner for each pattern who handles bugs or polishes details.

Each
pattern properties list can be turned into an API once a module is
trustworthy to use in new design and development. In the WeTrip example,
 the scrolling list of places for today is reused in a search results
view when it’s added later.

Since patterns are by their nature
only the reusable parts that save designers and developers time,
patterns can make working on the design system something with a
hard-core product improvement impact. Re-use can be captured as a key
metric and a factor in prioritization. The amount of reusable work being
 generated can be tracked automatically in design and development tools
(much like [test coverage](https://www.smashingmagazine.com/2020/07/react-apps-testing-library/)).

If the reuse of patterns becomes common enough that it needs careful management, patterns can become part of a [federated module build process](https://webpack.js.org/concepts/module-federation/)
 (like what is built into WebPack 5). In short: patterns lend themselves
 very well to being part of the toolchain of many modern development
processes.

## Your Turn [#](https://www.smashingmagazine.com/2023/05/design-patterns-collaborate-design-system/#your-turn)

I
 imagine that there are many teams that already practice some of these
concepts in the collaboration between design and development, and I am
very eager to hear about that! It has been a happy improvement as a
method for myself and the people I have worked with, and I would love to
 hear your stories.

For others, I hope this has been a good
introduction to a vision for you and your team of an alternate reality
where you can seamlessly collaborate on design systems without as many
pitfalls. I wish the best to you and your team as you find your way to
such harmony and a happy design outcome!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
