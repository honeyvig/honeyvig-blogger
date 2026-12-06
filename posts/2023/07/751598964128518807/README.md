# Send Email using Python through Gmail, Sendgrid and Elasticmail

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-07-09T05:17:00.003-07:00
- **Last updated:** 2023-07-09T05:17:27.826-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/07/send-email-using-python-through-gmail.html](https://honeyvig.blogspot.com/2023/07/send-email-using-python-through-gmail.html)
- **Blogger post ID:** `751598964128518807`

---

We have the lot of use case to send the email through the code.  For
that purpose, I had post this to send email / notification through the **python** **smtp**.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhF6f07lcvG3wVzzMz046azZ8f-48tYhR_484u1bbc6KfM1_1WYVDq9bQ2FsPvzSBpqPRv1I2Ilp1Dzh8Ux7FPX9yGtqnum_sOWwGltGG_jIeVAOMoDlKJeXnCrOoghqf0E7dttSox-gZk/s640/paper-plane-icon.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhF6f07lcvG3wVzzMz046azZ8f-48tYhR_484u1bbc6KfM1_1WYVDq9bQ2FsPvzSBpqPRv1I2Ilp1Dzh8Ux7FPX9yGtqnum_sOWwGltGG_jIeVAOMoDlKJeXnCrOoghqf0E7dttSox-gZk/s1600/paper-plane-icon.png)

####
Description

     We have to send the email using the python code. That will use the
third party smtp library to send email. For this we have to get the smtp
 configuration from the **email service provider**.  Based on the
configuration we can send the normal email or attached one. But this
will help us to send the marketing email / notification and other
purpose.

####
Pre-requesting 

Have to install python on your machine. And have to install **smtplib** library with the help of  pip or other tool. Have to get the gmail smtp information

####
Use cases :

Now a days with out email notification none of the application
delivered.  That would help to boom the sales or reach out the right
customer.

####
Sample code

```text
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
```

```text
import smtplib;

import email.utils

def send_email():

    gmail_user = "honeywebcreator@gmail.com"

    gmail_pwd = "*************"

    FROM = 'Honey Vig'

honey

    SUBJECT = "Testing Mail sent via Python"

    TEXT = "The mail may contain the warm message so please be secure while reading.... "

    # Prepare actual message

    message = """\From: %s\nTo: %s\nSubject: %s\n\n%s

    """ % (FROM, ", ".join(TO), SUBJECT, TEXT)

    try:
        server = smtplib.SMTP('smtp.gmail.com:587')

 server.ehlo()

 server.starttls()

        server.login(gmail_user, gmail_pwd)

        server.sendmail(FROM, TO, message)

        #server.quit()

        server.close()

        print 'successfully sent the mail'

    except Exception as ex:

        print "failed to send mail",ex

# Sending email
send_email()

```

The above code Send the mail to Listed to address using the gmail smtp
mail server. The login credential is your gmail user name and password.

 Then the to address must be a list.

 Need to configure the smtp server to gmail smtp server. for example smtp.gmail.com:587

Then call the login method to process login in gmail account. after that
 we need to send the mail so call the sendmail() function.

**
**
**Note : **

**    **we can send the email using the different smtp provider. The some SMTP providers detail given below,

**Gmail SMTP  **detail  - the detail  link is [https://support.google.com/a/answer/176600?hl=en](https://support.google.com/a/answer/176600?hl=en)

**SendGrid SMTP** detail - the detail link is [https://sendgrid.com/docs/API_Reference/SMTP_API/integrating_with_the_smtp_api.html](https://sendgrid.com/docs/API_Reference/SMTP_API/integrating_with_the_smtp_api.html)

**ElasticMail SMTP** detail - https://elasticemail.com/resources/settings/smtp-api/

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
