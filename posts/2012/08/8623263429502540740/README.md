# Magento - Add additional fields to the Contact Form

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-08-02T21:50:00.000-07:00
- **Last updated:** 2012-08-02T21:50:11.042-07:00
- **Labels:** add fields, contact form, Magento
- **Original article:** [https://honeyvig.blogspot.com/2012/08/magento-add-additional-fields-to.html](https://honeyvig.blogspot.com/2012/08/magento-add-additional-fields-to.html)
- **Blogger post ID:** `8623263429502540740`

---

If you need to add additional fields to [Magento's](http://www.magentocommerce.com/)
 default contact form, read on! First open the form.phtml file located
in your
/magento_root/app/design/frontend/YOUR_INTERFACE/YOUR_THEME/template/contacts/form.phtml.
 So, we are going to add a subject field to this contact form so that
customers tell us the subject of their email. Open the file for editing
in your favorite editor.

Find this section in the file below (this should be around line 39):

```text

`<div ``class``=``"input-box"``>`

`    ``<label ``for``=``"name"``><?php ``echo` `Mage::helper(``'contacts'``)->__(``'Name'``) ?> <span ``class``=``"required"``>*</span></label><br />`

`    ``<input name=``"name"` `id=``"name"` `title=``"<?php echo Mage::helper('contacts')->__('Name') ?>"` `value=``"<?php echo $this->htmlEscape($this->helper('contacts')->getUserName()) ?>"` `class``=``"required-entry input-text"` `type=``"text"``/>`

`</div>`

```

We are going to add another field above this one for the
subject of the email. Copy and paste this code above the block of code
(name field) referenced above.

```text

`<div ``class``=``"input-box"``>`

`    ``<label ``for``=``"subject"``><?php ``echo` `Mage::helper(``'contacts'``)->__(``'Subject'``) ?> <span ``class``=``"required"``>*</span></label><br />`

`    ``<input name=``"subject"` `id=``"subject"` `title=``"<?php echo Mage::helper('contacts')->__('Subject') ?>"` `value=``""` `class``=``"required-entry input-text"` `type=``"text"``/>`

`</div>`

```

As far as Magento is concerned, it doesn't care what fields we
add to this form. It is written in such a way that it accepts all of the
 field posted for processing and send that out to the transactional
e-mail form that you create. Now, go to System->Transactional E-mails
 in the Magento Admin section. Click "Add New Template" and from the
"Template" dropdown box select "Contact Form" then "Load Template".
Under template content you will see:

```text

`Name: {{var data.name}}`

`E-mail: {{var data.email}}`

`Telephone: {{var data.telephone}}`

 

`Comment: {{var data.comment}}`

```

Add your new field before Name: {{var data.name}} so that now it should looks like this:

```text

`Subject: {{var data.subject}}`

`Name: {{var data.name}}`

`E-mail: {{var data.email}}`

`Telephone: {{var data.telephone}}`

 

`Comment: {{var data.comment}}`

```

Enter a new name under "Template Name" to save your new
Template and click on "Save Template". Now we need to tell Magento to
use this new template for the Contact form. Go to
System->Configuration and select "Contacts". Under "Email Options",
select your new template under the "Email Template" dropdown box. Click
on "Save Config".

That's it! ![Wink](http://www.richardcastera.com/sites/all/modules/smileys/packs/Roving/wink.png)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
