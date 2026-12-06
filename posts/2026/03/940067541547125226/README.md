# Progress Trackers in Web Design: Examples and Best Practices

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2026-03-13T10:06:00.000-07:00
- **Last updated:** 2026-11-07T09:06:29.263-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2026/03/progress-trackers-in-web-design.html](https://honeyvig.blogspot.com/2026/03/progress-trackers-in-web-design.html)
- **Blogger post ID:** `940067541547125226`

---

In this article, we will look at various uses of progress trackers and see how they’ve been implemented, what they are doing well, and what they are not doing well.

When designing a large website, especially one that contains a store, you may be required to design a system for ordering online, or a multi-step process of another sort. Walking users through this process by making it easy and intuitive is key to helping increase conversion rates. Any frustration along the way may cause them to leave and pursue other options. **Progress trackers** are designed to help users through a multi-step process and it is vital that such trackers be well designed in order to keep users informed about what section they are currently on, what section they have completed, and what tasks remain.

## What are Progress Trackers? 

You may not be familiar with the term ’progress tracker’, also called a ’progress indicator’ — but chances are good that you have encountered one at one time or another. They are used in online stores when placing an order, signing up to an online product or service, or even when booking a holiday online. Progress trackers guide the user through a number of steps in order to complete a specified process.

[![Progress Tracker Example](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f8a03185-fbbe-47f2-bf18-753ff84b0fd5/game-pr.gif)](https://www.game.co.uk/)An example of a progress tracker at [Game](https://www.game.co.uk)
## The Difference Between Progress Trackers and Breadcrumbs 

As we have detailed previously in [Breadcrumbs In Web Design: Examples And Best Practices](https://www.smashingmagazine.com/2009/03/17/breadcrumbs-in-web-design-examples-and-best-practices-2/), breadcrumbs are a way of enhancing navigation by revealing a user’s current location. Initially, breadcrumbs and progress trackers may seem very similar and in many ways they are, however, there are significant differences.

Breadcrumbs show you only where you have been (or what sections are above the current section in the application’s hierarchy), whereas progress trackers indicate a set path that a user follows to complete a specific task. Progress trackers show you not only where you are currently located, but also what steps you have previously taken, and what steps you are about to take.

[![Breadcrumbs Example](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/2306b0ff-f6eb-4f62-9101-db5bd63b98cb/breadcrumbs-pr.gif)](https://coolspotters.com/musicians/michael-jackson/and/albums/thriller)Example of breadcrumbs at [Coolspotters](https://coolspotters.com)

Progress trackers are best used when there is a specific goal to achieve. They are synonymous with conversion and are used as a way of improving usability — which is key when [optimizing conversion rates](https://www.smashingmagazine.com/2009/05/15/optimizing-conversion-rates-its-all-about-usability/). Conversion is all about selling online so you will see a progress tracker in some form in almost every online store.

Now that we’ve reviewed what a progress tracker is, let’s look at situations that would require or even benefit from the implementation of a well-designed progress tracker.

## Uses of Progress Trackers 

As mentioned previously, progress trackers can be used in a variety of contexts. The following three are the most common.

**1. Online Ordering**
By far the most common application of progress trackers is in conjunction with online purchasing, since this usually involves multiple steps.

![HMV Online Order Progress Tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9c9c1ce6-9aaf-40af-a70f-1d94b34f0638/hmv-pr.gif)

The progress tracker used by HMV.[![Etsy Progress Tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/fc23de15-7cf4-4702-b1d3-a1def5b27e80/etsy-pr.gif)](https://www.etsy.com)The progress tracker used at [Etsy](https://www.etsy.com).

**2. Feature Tour Guides**
Progress trackers are also used to guide users through the features of online products and services, as demonstrated in the following examples:

[![Search Inside Video’s Progress Tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/a56e8531-90bf-49da-87b4-f644abb1d9be/searchinsidevideo-pr.gif)](https://searchinsidevideo.com)Progress tracker as used by [Search Inside Video](https://searchinsidevideo.com).[![Flickr’s tour page](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d389da07-0fe5-41ff-96b9-0d6c2c9bd139/flickr.jpg)](https://www.flickr.com/tour/)[Flickr’s tour page](https://www.flickr.com/tour/) provides a look at the features of their service.

**3. Multi-Step Forms**
If a form requires a lot of user input, it may be best to split the form into multiple steps.

![Livestream’s Channel Creation Form](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1b416834-8bd9-4062-9659-b6fb3ae3a2a1/livestream-pr.gif)

Livestream’s progress tracker design.![Buffalo’s Project Planner Form](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/fbd5028a-51b3-4f5c-b224-57419b904006/buffalo-pr.gif)

The progress tracker used on Buffalo’s Project Planner form
## Best Practices in Progress Tracker Design 

**Indicating a Logical Progression**
Most progress trackers are designed to display the steps from left to right. In most lands, people read from left to right, so it makes sense that progress trackers follow that pattern. That isn’t enough though — there has to be something that informs the user that they are performing a multi-step process.

[![Blockbuster’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/59d340f2-a5ca-4e88-9d6d-f5e0905dd493/blockbuster-pr.gif)](http://www.blockbuster.com)[Blockbuster](http://www.blockbuster.com) have included both arrows and numbers in their progresstracker, thus clearly communicating a logical progression.

**Keeping the User Informed of their Location**
One key aspect of good progress tracker design is keeping the user informed of where the user is in the process. This complements the logical progression because the user will know where they are in relation to where they have been, and what sections are to follow.

[![Urban Original’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ad0a1121-2372-4b00-96da-8a7cd4340624/mrandmrssmith-pr.gif)](https://www.mrandmrssmith.com/)[Mr and Mrs Smith](https://www.mrandmrssmith.com/) indicates the user’s current location byclearly highlighting the current step and turning the arrow downwards.

**Positioning**
Since progress trackers are a form of navigation, it is best to place them below the primary and secondary navigation (such as breadcrumbs) and above the content that the progress tracker relates to. Also, while a progress tracker can act as a page title, it is best to place the title of the current section underneath the progress tracker, to reinforce the current location.

![Gamestation’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6abb9b36-cadf-462f-b4e2-94bb91bb7cd0/gamestation.jpg)

Gamestation places their progresstracker clearly below the primary and secondary navigation.

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Implementations of Progress Trackers 

**Plain Text**
Below is an example of a plain text progress tracker on [Media Temple’s website](https://mediatemple.net). One benefit of a plain text progress tracker is that it can be edited easily.

[![Media Temple’s Progress Tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/686e4014-1e3d-4fbb-9483-6475afd7dd7f/mediatemple-pr.gif)](https://mediatemple.net)
### Sprite-Based 

[Sovereign](https://www.sovereign.com) uses the popular CSS sprites technique to build their progress tracker and reduce HTTP requests going through the online booking process.

[![Sovereign sprite image](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/fba1e244-0abb-4d7d-9650-62a7029d1ae8/sovereign-pr.gif)](https://www.sovereign.com)
## Design Mistakes to Avoid 

**Indistinguishable from Breadcrumbs**
TypePad’s Design Assistant can be very easily confused with a breadcrumb navigation system.

![TypePad Design Assistant](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/35da0751-b337-4988-bbca-432e83c2347a/typepad.jpg)

### Not Enough Information 

[easyJet](https://easyjet.com)’s old progress tracker on their booking path was poorly executed. Although it gave you the total number of steps in the process, it didn’t indicate which steps you’ve completed or which were remaining.

[![easyJet’s Old Booking Path](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4bccb7a2-785b-4023-8bf0-be07248f7f0b/easyjet-pr.gif)](https://easyjet.com)

Their new progress tracker, launched within the last few weeks, is a big improvement, indicating current location, past steps, and steps to come. They now also make good use of the page title which has descriptive wording to complement the current progress tracker label.

[![Easyjet’s New Booking Path](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/52989631-add0-48b6-a644-8adc181dd767/easyjetnew-pr.gif)](https://easyjet.com)
### No Sense of Progression 

[daniblack](https://www.daniblack.com) incorrectly uses a tab system for their progress tracker. The problem with this is that tabs don’t offer any visual representation of progress. The addition of numbers or arrows would give at least some sort of indication of progression in this example.

![Progress tracker on daniblack](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/28aef6e4-15fe-4366-94aa-94a633ae0127/daniblack-pr.gif)

## Progress Tracker Showcase 

Now that we know what a progress tracker is, how it is used, and the best approach to its design, let’s look at a number of well-designed progress trackers currently in use.

[Battle.net](https://battle.net) uses the method of incrementally filling a bar as you progress through the steps in their sign-up form.

[![Battle.net’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/173075d0-3ceb-4035-a6df-8d4b37656f5c/battlenet.jpg)](https://battle.net)

[Ikea](https://www.ikea.com)

[![Ikea’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ffb98b7e-26b9-45bf-8f47-014d951762b2/ikea-pr.gif)](https://www.ikea.com)

[Amazon](https://www.amazon.com/) has a shopping trolley travelling across their progress tracker, leaving an orange line marking where it has been.

[![Amazon’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4fdf2528-2541-4f8b-9a14-71a32c1b0de3/amazon-pr.gif)](https://www.amazon.com/)

[Threadless](https://www.threadless.com/)

[![Threadless’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/bdcabb5c-04d2-4505-939f-1b8c930010f5/threadless-pr.gif)](https://www.threadless.com/)

[Urban Originals](https://www.uo.com.au/)

[![Urban Original’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/9dab7d24-05bc-48c1-b2ff-3d850b094262/urbanoriginals-pr.gif)](https://www.uo.com.au/)

[Firebox](https://firebox.com/)

[![Firebox’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d5634686-1a8a-4b28-b617-4721d020679a/firebox-pr.gif)](https://firebox.com/)

[Apple](https://www.apple.com/)

[![Apple’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/71e52743-d464-472b-a407-12a93e9c7887/apple-pr.gif)](https://www.apple.com/)

[Vitradirect](https://www.vitradirect.com/)

[![Vitradirect’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/a1e82b46-3f0f-41b3-8de0-f448a47aafbd/vitradirect-pr.gif)](https://www.vitradirect.com/)

[CafePress](https://www.cafepress.co.uk/)

[![CafePress’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4c6d1ff3-6386-497f-822f-4d18efd1692c/cafepress-pr.gif)](https://www.cafepress.co.uk/)

[Topshop](https://www.topshop.com/)

[![Topshop’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/0293d908-b074-4e47-8eb8-ad4037377c57/topshop-pr.gif)](https://www.topshop.com/)

[John Lewis](https://johnlewis.com/) uses an image of a truck travelling along their progress tracker.

[![John Lewis’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4cd9fbb2-9868-40e8-8d9f-c176e8892723/johnlewis-pr.gif)](https://johnlewis.com/)

[Comet](https://comet.co.uk/) ticks off sections that have already been completed.

![Comet’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/bd8b08f5-d518-4f94-89bd-c28ee081c2fd/comet-pr.gif)

[Boots](https://www.boots.com/)’ Progress tracker spans the width of the page.

[![Boots’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/954681ca-bb68-4be1-9bf7-26124f0a59a2/boots-pr.gif)](https://www.boots.com/)

[Web MD](https://www.webmd.com/diet/weight-loss-surgery/weight-loss-surgery-health-check/default.htm) uses a progress bar and percentage values as a way of tracking progress on their health check questionnaires.

[![Web MD’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d88549c6-b6b0-4e77-bc9c-85b682ebd04c/webmd-pr.gif)](https://www.webmd.com/diet/weight-loss-surgery/weight-loss-surgery-health-check/default.htm)

[Argos](https://www.argos.co.uk/)

[![Argos’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4f3e9b01-d7c2-43c0-8d03-b9e6d3190335/argos-pr.gif)](https://www.argos.co.uk/)

[Altrec](http://www.altrec.com/)

[![Altrec’s progress tracker](https://www.smashingmagazine.com/wp-content/uploads/2009/10/altrec_pr.gif)](http://www.altrec.com/)

[SurfRide](https://www.surfride.com)

[![SurfRide’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/a56c10be-c545-42da-a35c-8324e044dea9/surfride-pr.gif)](https://www.surfride.com)

[Zumiez](https://www.zumiez.com)

[![Zumiez’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/649fb651-43dd-42e0-95b0-3b29dab86fc4/zumiez-pr.gif)](https://www.zumiez.com)

[Toys”R”Us](https://www.toysrus.com/)

[![Toys"R"Us’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f6cbc5f2-1ca6-4ed7-a557-00270a4fd042/toysrus-pr.gif)](https://www.toysrus.com/)

[eBags](https://www.ebags.com)

[![eBags’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6aa1f5af-6965-4c2c-883f-3358500c064e/ebags-pr.gif)](https://www.ebags.com)

[Foot Locker](https://www.footlocker.com)

[![Foot Locker’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/05927117-831c-4a5c-b7b4-acca0453e20f/footlocker-pr.gif)](https://www.footlocker.com)

[The Ultimate Green Store](https://www.theultimategreenstore.com)

[![The Ultimate Green Store’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4fa6a714-b604-47f3-8993-d68134301b3e/theultimategreenstore-pr.gif)](https://www.theultimategreenstore.com)

[Crate and Barrel](https://www.crateandbarrel.com)

[![Crate and Barrel’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/5f8955f5-ca50-47f8-90c6-42164419614f/crateandbarrel-pr.gif)](https://www.crateandbarrel.com)

[American Apparel](https://www.americanapparel.com)

[![American Apparel’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4eee45fa-740e-4dcd-b711-021570c72836/americanapparel-pr.gif)](https://www.americanapparel.com)

[PC World](https://www.pcworld.co.uk)

[![PC World’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f95a522f-36a9-4a07-b550-64018db77937/pcworld-pr.gif)](https://www.pcworld.co.uk)

[Abel & Cole](https://www.abelandcole.co.uk)

[![Abel and Cole’s progress tracker](https://www.smashingmagazine.com/wp-content/uploads/2009/10/abelandcole_pr.gif)](https://www.abelandcole.co.uk)

[Ecco USA](http://www.eccousa.com)

[![Ecco USA’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f5182deb-ae79-46de-9331-fbfae1525908/ecco-pr.gif)](http://www.eccousa.com)

[Design Public](https://www.designpublic.com)

[![Design Public’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/a1eb5a26-6a63-4a02-8d57-9e247194fe1f/designpublic-pr.gif)](https://www.designpublic.com)

[PETCO](https://www.petco.com)

[![PETCO’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b1741158-08d7-4c96-ad00-99c74fed462d/petco-pr.gif)](https://www.petco.com)

[Football Fanatics](https://www.footballfanatics.com)

[![Football Fanatics’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/d8b88b14-c258-4674-95c5-ed98c493525a/footballfanatics-pr.gif)](https://www.footballfanatics.com)

[The Habitat Company](https://www.habitat.com)

[![The Habitat Company’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/1194cf9f-4de0-4062-b0dc-15c0d60a741a/habitat-pr.gif)](https://www.habitat.com)

[Walton Garden Buildings](https://www.waltons.co.uk)

[![Walton Garden Buildings’ progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/20b3a19c-3bfe-4b22-80c6-885e8bbaf400/walton-pr.gif)](https://www.waltons.co.uk)

[lookfantastic](https://www.lookfantastic.com) uses icons to visually enhance their progress tracker.

[![lookfantastic’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/8510c9fa-7e6b-4a82-9260-913905551345/lookfantastic-pr.gif)](https://www.lookfantastic.com)

[B&Q](https://www.diy.com)

[![B&Q’s progress tracker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/4a83a8fa-dd40-4fc7-b49c-5c41dce00071/bq.gif)](https://www.diy.com)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
