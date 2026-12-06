# Java Server Faces- JSF RichFaces Hello World Project

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-16T05:34:00.004-07:00
- **Last updated:** 2022-10-16T05:34:50.634-07:00
- **Labels:** JSF
- **Original article:** [https://honeyvig.blogspot.com/2022/10/java-server-faces-jsf-richfaces-hello.html](https://honeyvig.blogspot.com/2022/10/java-server-faces-jsf-richfaces-hello.html)
- **Blogger post ID:** `172698110593391336`

---

This tutorial shows step by step method for a JSF RichFaces Hello World project in Netbeans IDE.

- First Create a Web Project with Richfaces JSF component enabled.

1.1 Go to new Project and select Java Web > Web Application Project

1.2 Enter the Project Name and click next.

1.3 select the server, here we are selecting server as Tomcat

1.4 Select Framework as Java Server Faces and Component as Richfaces. If you are doing this first it will ask for

adding richface library.

- It would have created the default index.xhtml page

```text
<?xml version='1.0' encoding='UTF-8' ?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml"
   xmlns:h="http://xmlns.jcp.org/jsf/html">
   <h:head>
     <title>Facelet Title</title>
   </h:head>
   <h:body>
     Hello from Facelets
     <br />
     <h:link outcome="welcomeRichfaces" value="Richfaces welcome page" />
    </h:body>
   </html>

```

- welcomeRichfaces.xhtml

```text
<?xml version='1.0' encoding='UTF-8' ?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml"
 xmlns:rich="http://richfaces.org/rich"
 xmlns:h="http://java.sun.com/jsf/html">
 <h:head>
 <title>Richfaces Welcome Page</title>
 </h:head>
 <h:body>
 <rich:panel header="Welcome to Richfaces">
 RichFaces is an advanced UI component framework for easily integrating Ajax capabilities into business applications using JSF. Check out the links below to lear more about using RichFaces in your application.
 <ul>
 <li><h:outputLink value="http://richfaces.org" >Richfaces Project Home Page</h:outputLink></li>
 <li><h:outputLink value="http://showcase.richfaces.org" >Richfaces Showcase</h:outputLink></li>
 <li><h:outputLink value="https://community.jboss.org/en/richfaces?view=discussions" >User Forum</h:outputLink></li>
 <li><h:outputLink value="http://www.jboss.org/richfaces/docs" >Richfaces documentation...</h:outputLink>
 <ul>
 <li><h:outputLink value="http://docs.jboss.org/richfaces/latest_4_X/Developer_Guide/en-US/html_single/" >Development Guide</h:outputLink></li>
 <li><h:outputLink value="http://docs.jboss.org/richfaces/latest_4_X/Component_Reference/en-US/html/" >Component Reference</h:outputLink></li>
 <li><h:outputLink value="http://docs.jboss.org/richfaces/latest_4_X/vdldoc/" >Tag Library Docs</h:outputLink></li>
 </ul>
 </li>
 </ul>
 </rich:panel>
 </h:body>
</html>

```

-
Just run the project by right click the index.xhtml and click run file.

http://localhost:8080/RichFaceHelloWorld/faces/index.xhtml

```text

```

-
http://localhost:8080/RichFaceHelloWorld/faces/welcomeRichfaces.xhtml

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
