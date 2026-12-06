# How to create custom configuration in laravel

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-08-25T12:30:00.000-07:00
- **Last updated:** 2015-08-25T12:30:00.597-07:00
- **Labels:** configuration in laravel, laravel, Web Developers
- **Original article:** [https://honeyvig.blogspot.com/2015/08/how-to-create-custom-configuration-in.html](https://honeyvig.blogspot.com/2015/08/how-to-create-custom-configuration-in.html)
- **Blogger post ID:** `910209391000713971`

---

##
How to create custom configuration in laravel :-

All configuration files of Laravel framework stored in the `app/config` directory.

so if we need to create custom configuration values it would be better to keep separate our custom configuration in custom file.

so we need to create custom file in `app/config` directory. laravel auto read this file as a config file and will auto manage it

In this topic we are working with custom configuration in laravel and get configuration value in controller or view.

##
Create custom configuration in laravel :-

create a file in `app/config/custom.php` which have config keys and value like:-

```text
`
return array(
  'my_val' => 'mysinglelue',
  'my_arr_val' => array('1', '2', '3'),
);`
```

Now need to get these config values in view/controller so we will use Config class `get()` method for this

**syntax :-** `echo Config::get('filename.arraykey');`

where filename is the config file’s name, custom in our case, and key is the array key of the value you’re wanting to access.

```text
`
echo Config::get('custom.my_val');`
```

**Create run time configuration in laravel** :-

Configuration values which are set at run-time are will set for the current request, not be carried over to subsequent requests.

```text
`
Config::set('custom.my_val', 'mysinglelue');`
```

For more information about [laravel configuration](http://laravel.com/docs/configuration).

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
