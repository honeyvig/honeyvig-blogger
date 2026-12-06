# ASP.NET Core Web API – .NET Core Service Configuration

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-08-24T02:00:00.006-07:00
- **Last updated:** 2022-08-24T02:00:49.693-07:00
- **Labels:** asp.net, C#
- **Original article:** [https://honeyvig.blogspot.com/2022/08/aspnet-core-web-api-net-core-service.html](https://honeyvig.blogspot.com/2022/08/aspnet-core-web-api-net-core-service.html)
- **Blogger post ID:** `3631314480238703942`

---

.NET Core configuration differs greatly from the standard .NET projects. We don’t have anymore a `web.config` file but instead, we use a built-in Configuration framework that comes with the .NET Core.

Therefore having a good understanding of how to configure your
project and how to configure the services, which you will use until the
end of the development process, is a must.

In this post, we are going to explain how to use the configuration
methods in the Startup class. Also, we are going to learn how to
register different services and to use extension methods to help us in
the process.

Let’s start.

## Creating a New Project and Modifying LaunchSettings.json File

## we are going to create a Visual Studio
project for our server part of the application. Let’s open Visual Studio
 and create a new ASP.NET Core Web API project and in the next window
name it  `AccountOwnerServer`.

Then in the next window, we have to provide a couple of information:

- Framework – for this series, we are going to choose .NET 6.0, but
you can choose .NET 5 as well if you want to (the code is pretty much
the same)

- Authentication type – we’ll leave it at None

- Configure for HTTPS – we will leave it checked

- We are not going to enable Docker

- Use controllers – we want to check this since we will use controllers in our API

- Enable OpenAPI support – we are going to uncheck this since we don’t want [Swagger](https://code-maze.com/swagger-ui-asp-net-core-web-api/) implementation now

 

After the project creation, we are going to modify the `launchSettings.json` file which is quite an important file for the .NET Core configuration. Let’s change the `applicationUrl` property to a new value and the `launchBrowser` property to `false`, to prevent a web browser to start when the project starts.

In the Solution Explorer, let’s expand the Properties and double click on the `launchSettings.json` file:

{

  "$schema": "https://json.schemastore.org/launchsettings.json",

  "iisSettings": {

    "windowsAuthentication": false,

    "anonymousAuthentication": true,

    "iisExpress": {

      "applicationUrl": "http://localhost:40700",

      "sslPort": 44360

    }

  },

  "profiles": {

    "AccountOwnerServer": {

      "commandName": "Project",

      "dotnetRunMessages": true,

      "launchBrowser": false,

      "launchUrl": "weatherforecast",

      "applicationUrl": "http://localhost:5000",

      "environmentVariables": {

        "ASPNETCORE_ENVIRONMENT": "Development"

      }

    },

    "IIS Express": {

      "commandName": "IISExpress",

      "launchBrowser": false,

      "launchUrl": "weatherforecast",

      "environmentVariables": {

        "ASPNETCORE_ENVIRONMENT": "Development"

      }

    }

  }

}

For the sake of simplicity, we are using just `http://localhost:5000` without the HTTPS URI. If you want, feel free to leave the HTTPS address as well on 5001.

## Program.cs Class Explanation

Let’s inspect the `Program.`cs class, to see the code it contains:

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.

builder.Services.AddControllers();

var app = builder.Build();

// Configure the HTTP request pipeline.

app.UseHttpsRedirection();

app.UseAuthorization();

app.MapControllers();

app.Run();

When we compare this class to the same one from the .NET 5 version:

public static void Main(string[] args)

{

    CreateHostBuilder(args).Build().Run();

}

public static IHostBuilder CreateHostBuilder(string[] args) =>

    Host.CreateDefaultBuilder(args)

        .ConfigureWebHostDefaults(webBuilder =>

        {

            webBuilder.UseStartup<Startup>();

        });

We can see three main changes:

- Top-level statements

- Implicit using directives

- And there is no usage of the Startup class

“**Top-level statements**” means the compiler generates
the namespace, class, and method elements for the main program in our
application. You can read more about this in our [Top Level Statements article](https://code-maze.com/csharp-top-level-statements/).

“**Implicit using directives**” mean the compiler
automatically adds a different set of using directives based on a
project type, so we don’t have to do that manually. We can find those
using directives stored inside the `obj/Debug/net6.0` folder with the `...GlobalUsings.g.cs` name part.

Finally, we can see that now in the `Program` class, we
can add services to the service collection right below the comment that
states exactly that. In .NET 5, we would have to do this in the `ConfigureServices`
 method. Also, we have a section (also marked with a comment) where we
can add different middleware components to the application’s pipeline.
In .NET 5, we had the `Configure` method for this purpose.

## Extension Methods and CORS Configuration

An extension method is inherently the static method. They play a
great role in .NET Core configuration because they increase the
readability of our code for sure. What makes it different from the other
 static methods is that it accepts “this” as the first parameter, and
“this” represents the data type of the object which uses that extension
method. An extension method must be inside a [static class](https://code-maze.com/static-classes-csharp/). This kind of method extends the behavior of the types in .NET.

So, let’s start writing some code.

Let’s create a new folder `Extensions` in the main project and a new class inside with the name `ServiceExtensions`. We are going to make that class static and it will consist of our service extension methods:

namespace AccountOwnerServer.Extensions

{

    public static class ServiceExtensions

    {

    }

}

First, we need to configure CORS in our application. [CORS (Cross-Origin Resource Sharing)](https://code-maze.com/enabling-cors-in-asp-net-core/)
 is a mechanism that gives rights to the user to access resources from
the server on a different domain. Because we will use Angular as a
client-side on a different domain than the server’s domain, configuring
CORS is mandatory. So, let’s add this code to the `ServiceExtensions` class:

public static void ConfigureCors(this IServiceCollection services)

{

      services.AddCors(options =>

      {

          options.AddPolicy("CorsPolicy",

              builder => builder.AllowAnyOrigin()

              .AllowAnyMethod()

              .AllowAnyHeader());

      });

}

We are using the basic settings for adding CORS policy because for
this project allowing any origin, method, and header is quite enough.
But we can be more restrictive with those settings if we want. Instead of the `AllowAnyOrigin()` method which allows requests from any source,** **we could use the `WithOrigins("http://www.something.com")` which will allow requests just from the specified source.** **Also, instead of `AllowAnyMethod()` that allows all HTTP methods,** ** we can use `WithMethods("POST", "GET")`** **that will allow only specified HTTP methods. Furthermore, we can make the same changes for the `AllowAnyHeader()`** **method by using, for example, the `WithHeaders("accept", "content-type")`** **method to allow only specified headers.

## IIS Configuration as Part of .NET Core Configuration

Additionally, we need to configure an IIS integration that will help us with the IIS deployment. So, let’s modify the `ServiceExtensions` class:

public static void ConfigureIISIntegration(this IServiceCollection services)

{

      services.Configure<IISOptions>(options =>

      {

      });

}

We do not initialize any of the properties inside the options because
 we are just fine with the default values. For more pieces of
information about those properties, look at the explanation:

To call these extension methods, we are going to modify the `Program` class:

using AccountOwnerServer.Extensions;

using Microsoft.AspNetCore.HttpOverrides;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.

builder.Services.ConfigureCors();

builder.Services.ConfigureIISIntegration();

builder.Services.AddControllers();

var app = builder.Build();

// Configure the HTTP request pipeline.

if (app.Environment.IsDevelopment())

    app.UseDeveloperExceptionPage();

else

    app.UseHsts();

app.UseHttpsRedirection();

app.UseStaticFiles();

app.UseForwardedHeaders(new ForwardedHeadersOptions

{

    ForwardedHeaders = ForwardedHeaders.All

});

app.UseCors("CorsPolicy");

app.UseAuthorization();

app.MapControllers();

app.Run();

In the first part, CORS, and IIS
configuration have been added. Furthermore, the CORS configuration has
been added to the application’s pipeline inside the second part of the
class reserved for adding components to a pipeline. The important thing to notice here is that we call the `UseCors` method above the `UseAuthorization` method.  This is the best practice, which Microsoft recommends.

But as you may notice, there is a little more code. Therefore, we are going to explain it now:

- `app.UseForwardedHeaders` will forward proxy headers to the current request. This will help us during the Linux deployment.

- `app.UseStaticFiles()` enables using static files for the request. If we don’t set a path to the static files, it will use a `wwwroot` folder in our solution explorer by default.

### Startup class for .NET 5

If you are using the .NET 5 version, in the Startup class, we are going to change the `ConfigureServices` and `Configure` methods:

public void ConfigureServices(IServiceCollection services)

{

    services.ConfigureCors();

    services.ConfigureIISIntegration();

    services.AddControllers();

}

public void Configure(IApplicationBuilder app, IWebHostEnvironment env)

{

    if (env.IsDevelopment())

    {

        app.UseDeveloperExceptionPage();

    }

    app.UseHttpsRedirection();

    app.UseStaticFiles();

    app.UseForwardedHeaders(new ForwardedHeadersOptions

    {

        ForwardedHeaders = ForwardedHeaders.All

    });

    app.UseRouting();

    app.UseCors("CorsPolicy");

    app.UseAuthorization();

    app.UseEndpoints(endpoints =>

    {

        endpoints.MapControllers();

    });

}

## Conclusion

Concerning the .NET Core configuration, we could say that this is
quite enough. Now you know how to modify the launchSetting.json file,
the purpose of the Program class, how to configure services, and finally
 how to create and use extension methods.

 

##

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
