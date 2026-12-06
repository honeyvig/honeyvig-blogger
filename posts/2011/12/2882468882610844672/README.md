# How to Test Your HTML Email Newsletter Before You Hit Send

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-12-04T00:29:00.000-08:00
- **Last updated:** 2011-12-04T00:29:10.726-08:00
- **Labels:** General, Testing
- **Original article:** [https://honeyvig.blogspot.com/2011/12/how-to-test-your-html-email-newsletter.html](https://honeyvig.blogspot.com/2011/12/how-to-test-your-html-email-newsletter.html)
- **Blogger post ID:** `2882468882610844672`

---

![Article image](http://cdn.designfestival.com/files/2011/01/mailbox.jpg)

So,
 you’ve come up with a HTML email design you’re happy with. Woo! Before
you start mailing it out, you’re going to need to test it. There are so
many email web apps and desktop clients out there with differing
requirements, and ensuring that your newsletter looks great for the
overwhelming majority of readers is incredibly important. I use a
two-​​step testing process that includes preliminary testing using a
desktop client and a small test group, and final testing using your
mailing list web app of choice, such as Mailchimp or Campaign Monitor.

##
Preliminary Testing

Although there are plenty of alternatives for sending your test emails, I found Thunderbird the easiest.

Once you have Thunderbird set up:

- Select and copy your HTML template to your clipboard.

- Create a new email in Thunderbird, then select and delete any signatures automatically included.

- Click inside the text area and go to **Insert > HTML**—a text box will pop up, allowing you to paste your HTML in.

- Hit “**Insert**” and you’ll be ready to send.

However
 you may not currently use Thunderbird as your default mail client, and
indeed, may not wish to. If this is the case, consider creating a new
Gmail account and using Gmail’s SMTP/​POP server settings to send your
test mail from Thunderbird. This will keep your everyday email clean and
 separate from your testing mail.

You can also set up groups in
Thunderbird (referred to as “Mailing Lists”) that enable you to send to a
 number of different addresses (and clients) from one address. For my
own early testing stage, my group included:

- my default Thunderbird account

- a Gmail account

- a Yahoo mail account

- an MS Outlook 2007 account.

These
 certainly aren’t the only clients you might consider for early testing,
 but they gave us a reasonable snapshot of where we were at throughout
the process.

Getting the Outlook 2007 test bed running was the
most troublesome. I originally tried downloading the trial from
Microsoft. Unfortunately, the installer then informed me it was happy to
 install Word, Access, PowerPoint, and every other app. *Except* Outlook 2007 — which for unknown reasons was grayed out. Oh joy!

Eventually
 I tracked down and installed the full version. Again, to keep things
clean, I set up a brand-​​spanking new Gmail account, solely dedicated
to receiving mail for Outlook 2007.

While it might be tempting to
consider using a service such as Campaign Monitor to allow you to
generate Outlook 2007 screenshots, the practicalities of tuning your
HTML via an online service are questionable — you’ll need to do lots of
tweaking and this will be slow and expensive.

The one really useful thing we did discover during this phase is that, like IE, Outlook *does*
 support conditional comments. While in many ways this is cold comfort,
it at least allows you to remove items that have no chance of working in
 Outlook 2007 (such as forms and complex positioning CSS).

However, beware. This is dark magic, so use it with care — and not at all if you can help it.

##
Final Testing

Okay,
 so you have a template that appears to be behaving itself in your
smaller test group. It’s probably time to bite the bullet and go to an
email testing service. We’ve used Campaign Monitor but I know that
MailChimp runs an excellent equivalent service too.

After
uploading and importing your HTML, the Campaign Monitor service allows
you to test your template in around 20 different mail clients — although
 at busy times some clients have been known to time out.

However,
keep in mind that a single set of tests costs around $5.00 and can take
up to an hour to generate, so you would want to be fairly confident your
 template was close to finished before starting this stage of testing.
This is not a time for incremental tweaking.

The Campaign Monitor test suite breaks down into three major groups:

**Web-​​based email clients**

- AOL Web

- Comcast

- Earthlink

- Gmail

- Mail​.com

- MSN Hotmail

- Windows Live Hotmail

- Yahoo! Classic

- Yahoo! Mail

**Desktop email clients**

- AOL 9

- Lotus Notes 6.5.4

- Outlook 2003

- Outlook 2007

- Outlook Express 6

- Outlook XP

- Thunderbird

- Windows Mail (actually, what is that?)

**Mobile email clients**

- Blackberry

- Windows Mobile 5

- Windows Mobile 6

We also had our own Apple Mail clients and iPhones available to test the design.

While
 this certainly seems like a pretty comprehensive test list (especially
compared to the five or six browsers you might typically test a web
design on), it’s still not quite enough for you to let your guard
down — as we found out the hard way.

As we were preparing to send
the first edition of the new Tech Times template, my teammate still
reported seeing serious layout issues in Gmail. Yet I’d put quite a lot
of time into smoothing over the Gmail issues and could see none of the
problems he was reporting.

After arguing over IM for about
30 minutes, we realized that I was viewing the template in Gmail in
Firefox, and he was viewing the same template in Gmail in Internet
Explorer 7!

Of course, this is common sense when you think about
it, but it effectively means you really need to see four versions of
each of the nine web-​​based clients tested — each webmail client in
Firefox, IE7, Safari, and Opera.

Starting to feel warm and fuzzy about IE6 yet? I thought so.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
