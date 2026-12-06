# C# Register a Url Protocol

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-04-17T01:15:00.000-07:00
- **Last updated:** 2022-04-17T01:15:00.322-07:00
- **Labels:** c-sharp, protocol, url
- **Original article:** [https://honeyvig.blogspot.com/2022/04/c-register-url-protocol.html](https://honeyvig.blogspot.com/2022/04/c-register-url-protocol.html)
- **Blogger post ID:** `8831345635262691788`

---

This tutorial will show you how to register a custom **Url Protocol** for your application. Basically, you can control your application by simply clicking an Url address like this one:

**myApp:doSomething**

##### In this tutorial, I’ll name the custom protocol **myApp** - but you can use any name you want.

## 1.Editing the Registry

In order to create your custom url protocol, you must first add it to
 the computer’s Registry so it will know which application is associated
 with that protocol.

The method below creates all the **subkeys** needed:

```text
`

`
```

```text
`

```text
static void RegisterMyProtocol(string myAppPath)  //myAppPath = full path to your application
{
      RegistryKey key = Registry.ClassesRoot.OpenSubKey("myApp");  //open myApp protocol's subkey

      if (key == null)  //if the protocol is not registered yet...we register it
      {
          key = Registry.ClassesRoot.CreateSubKey("myApp");
          key.SetValue(string.Empty, "URL: myApp Protocol");
          key.SetValue("URL Protocol", string.Empty);

          key = key.CreateSubKey(@"shell\open\command");
          key.SetValue(string.Empty, myAppPath + " " + "%1");
         //%1 represents the argument - this tells windows to open this program with an argument / parameter
      }

      key.Close();
}

```

`
```

## 2.Get the arguments in the Application

Now when you access a url like this: **myApp:SomeValue** Windows will automatically open your program and send to it the argument’s value (which is “SomeValue”).

Finally get the arguments supplied, by using **Environment.GetCommandLineArgs()**.

```text
`

`
```

```text
`
```text
static void Main()
{
      string[] args = Environment.GetCommandLineArgs();

      //args[0] is always the path to the application
      RegisterMyProtocol(args[0]);
      //^the method posted before, that edits registry

      try
      {
          //if there's an argument passed, write it
          Console.WriteLine("Argument: " + args[1].Replace("myapp:", string.Empty));
      }
      catch
      {
          Console.WriteLine("No argument(s)");  //if there's an exception, there's no argument
      }

      Console.ReadLine(); //pauses the program - so you can see the result
}

```
`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
