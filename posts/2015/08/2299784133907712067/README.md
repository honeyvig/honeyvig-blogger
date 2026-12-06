# Model and View model in MVC 5

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-08-30T01:30:00.000-07:00
- **Last updated:** 2015-09-20T23:55:16.065-07:00
- **Labels:** .NET, asp.net, business logic, Coding, Model, mvc, MVC5, ViewModel, WebDevelopment
- **Original article:** [https://honeyvig.blogspot.com/2015/08/model-and-view-model-in-mvc-5.html](https://honeyvig.blogspot.com/2015/08/model-and-view-model-in-mvc-5.html)
- **Blogger post ID:** `2299784133907712067`

---

##
Model

Model usually represent the business domain entities. These entities are
 used to interact with the database and in a simple system, they usually
 have one to one relationship with database tables.

###
Battle of Business Logic

This is something that I see most people get wrong in their interviews.
When I ask them where to put the business logic, I usually get the
answer as Controller. The best practices say that all business logic
should be in Model. However, I will not lie, I do some times put
business logic in controller itself if it is something small. I don't
want to do it the hard way for smaller code, especially if I know that
this won't be needed again or if its a test project. However, if its a
substantial code I would recommend putting it in Model only.

The major advantage of keeping the business logic in Model is less
duplicated code. I won't be writing the same thing again and again in
Views or Controller. Secondly, it helps us in isolating the code for
testing. Finally, it also helps in making the view and controller easier
 to read and understand.

##
ViewModel

ViewModels are classes that are used for interaction with Views. Views
which use such viewModels are called strongly typed views. Let's take an
 example of Student class.

Suppose the Model looks like:

```text
public class Student
{

      int Student Id { get; set; }
      string FirstName { get; set; }
      string LastName { get; set; }

}

```

In Add.cshtml we can use this

```text
public class StudentViewModel
{

     [Required]
     string FirstName;

     [Required]
     string LastName;

}

```

Ideally, ViewModel should only have the fields that are required by the
specific View. This not only helps to keep the code clean and easy to
understand but also prevents attacks like OverPosting which I will
explain in a later post.

ViewModels are also useful in the scenario where a single view needs to
show data from multiple models. For example, Student Details page might
have Student detail as well as Department Detail.

```text
public class StudentDetailViewModel
{
     [Required]
     string FirstName;

     [Required]
     string LastName;

     [Required]
     string DepartmentName;
}
```

So when we are filling the ViewModel, we can map the properties which we
 need to read explicitly from Student and Department model and have
complete control on the system. The fields which are supposed to be
hidden should be excluded (or encrypted atleast) from the viewModel so
that user cannot get access to them by any chance.

###
Conclusion

Understanding Model and ViewModel is crucial to have a clean code base
esp in an MVC application. Separating them not only helps us to make our
 code easy to understand but also makes it less prone to bugs.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
