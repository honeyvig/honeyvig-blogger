# Salesforce Missing Organization Feature: CommonPortal null

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-05-05T05:57:00.001-07:00
- **Last updated:** 2023-07-13T05:59:20.488-07:00
- **Labels:** failed missing organization, feature, lighning app installation, Salesforce package install failed
- **Original article:** [https://honeyvig.blogspot.com/2015/05/salesforce-missing-organization-feature.html](https://honeyvig.blogspot.com/2015/05/salesforce-missing-organization-feature.html)
- **Blogger post ID:** `6112788106422514028`

---

**Issue in install package :**

       We got app managed package installation failed error like **"Missing Organization Feature: CommonPortal **null" ,  and we received the below error mail 

*"Your request to install package "********" was unsuccessful. None of the data or setup information in your [salesforce.com](http://salesforce.com/)organization was affected.**
**If
 your install continues to fail, contact Salesforce CRM Support through
your normal channels and provide the following information.*

*Organization: ******************

*User: **************

*Package: ************

*Problem:**
**1.  Missing Organization Feature: CommonPortal**null"*

**Solution**:

       After  done the much analysis (create number of packages in
personal org and change the code snippets) , came to know that the issue
 is due to "**IsportalEnabled**" standard field in User object.

       

       The issue has been resolved after we removed the field (**IsportalEnabled**) reference from the all the components. After that we able to install the package in customer orgs.

      Else  on workaround is, the** "Common portal"** license need to enable at client level to resolve the issue. (**setup->customize->Customer Portal->Settings->Enable**).

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
