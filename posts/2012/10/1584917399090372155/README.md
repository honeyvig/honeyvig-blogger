# jsf library richfaces not setup properly- Netbeans IDE

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-10-16T05:41:00.001-07:00
- **Last updated:** 2022-10-16T05:50:59.640-07:00
- **Labels:** JSF
- **Original article:** [https://honeyvig.blogspot.com/2012/10/jsf-library-richfaces-not-setup.html](https://honeyvig.blogspot.com/2012/10/jsf-library-richfaces-not-setup.html)
- **Blogger post ID:** `1584917399090372155`

---

On creating new JSF Richfaces application in Netbeans, the error shown above comes because of not adding JSF libraries.

```text
JSF library RichFaces not setup properly:
No complete Richfaces library found. See list of Mandatory JARs.

```

Now to import the libraries,

- Click on more button.

- It will show all the jars required for RichFaces as shown. Click on Create Library now.

- You can download the jars here.Valid RichFaces Library:

RichFaces library has to contain:

[richfaces-components-api-4.x.O.Final.jar](https://chillyfacts.com/richfaces-components-api-4-x-o-final-jar/)

[richfaces-components-ui-4.x.O.Final.jar](https://chillyfacts.com/richfaces-components-ui-4-0-0-final-jar/)

[richfaces-core-api-4.x.O.Finaljar](https://chillyfacts.com/download-richfaces-core-api-4-0-0-final-jar/)

[richfaces-core-impl-4.x.O.Final jar](https://chillyfacts.com/download-richfaces-core-impl-4-2-3-final-jar/)RichFaces library should contain:

[guava jar (Google Guava)](https://chillyfacts.com/download-guava-jar-google-guava/)

[sac.jar (Simple API for CSS)](https://chillyfacts.com/download-sac-jar-simple-api-css/)

[cssparser.jar (CSS Parser)](https://chillyfacts.com/download-cssparser-jar-css-parser/)

-
After Downloading the jars create the library name.

-
Now import all the jars as shown.

-
After Importing the error would have been gone. And you can proceed for creating the Project.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
