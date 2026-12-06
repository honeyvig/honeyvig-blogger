# How to install laravel on windows xampp

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-08-23T23:57:00.002-07:00
- **Last updated:** 2015-08-23T23:57:46.706-07:00
- **Labels:** laravel, PHP, Programming
- **Original article:** [https://honeyvig.blogspot.com/2015/08/how-to-install-laravel-on-windows-xampp.html](https://honeyvig.blogspot.com/2015/08/how-to-install-laravel-on-windows-xampp.html)
- **Blogger post ID:** `8450293593774746514`

---

##
How to install laravel on windows xampp :-

Now time of frameworks in php like laravel, codeigniter etc and easy  to install php frameworks on local server like xampp, wamp etc. Below we  will see installation steps of a php framework laravel on windows  xampp. Let’s see **how to install laravel on windows xmapp**. for this we need some server requirements, some of software installation.

**Below are the steps of **How to install laravel on windows xampp** using composer:-

****Server requirement**:-

PHP >= 5.4

MCrypt PHP Extension

**Installation steps** :-

**1.** Laravel requires Composer to manage its dependencies. so first need to download [composer](https://getcomposer.org/Composer-Setup.exe).

**A.** After download composer, install composer on your system using below options:-

**a.** **Shell menus:-** Run composer from Windows Explorer by right clicking folder items.(optional)

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEibocXw8HnnilrhBC-MlgdJQWUzLHonZedDnMa2iOgw4tXnUCtxA5czctaxlRZzOmrr3PXwzUIFQn3_RXQLf3vyU1921XKHaUg3Nw8ZgIBBxsbCPtzyiAnUp9ceS7ypXTwf7GdHxdXltg/s320/cm1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEibocXw8HnnilrhBC-MlgdJQWUzLHonZedDnMa2iOgw4tXnUCtxA5czctaxlRZzOmrr3PXwzUIFQn3_RXQLf3vyU1921XKHaUg3Nw8ZgIBBxsbCPtzyiAnUp9ceS7ypXTwf7GdHxdXltg/s1600/cm1.png)

**b.** next step require `php.exe` which is normally in `xampp/htdocs/php` folder. and continue with more instructions and click next to finish installation.

**2.** Installation process also requires [Git](https://windows.github.com/) to be installed on the server to successfully complete the installation.

If you not have GIT installed on your system:-

**a.** Download [Git](https://windows.github.com/) and install it.

**3.** Now download latest version of [laravel](http://laravel.com/docs/installation) and unzip into your local server.

For example you have put into your local server where the directory is `D:\xampp\htdocs\laravel\`.

**Using Shell menus** (works if you already selected shell menus option on installation of composer) :-

**1.** Right click on your laravel folder and click on `Use Composer here`.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhM6SEDTFCtLfF_tsOsHlga85sgZFtwqaMMsF9UZwZ8MWz-4bz-0Z87VVHT-lvAjhSu0d8DYjEX1K7QhwzDQgge46wpjStTDk-2LmMvG1ZUpSl9nr0uJtSC88D3X4QW5EA_kDjSgNaW1w/s320/cm2.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhM6SEDTFCtLfF_tsOsHlga85sgZFtwqaMMsF9UZwZ8MWz-4bz-0Z87VVHT-lvAjhSu0d8DYjEX1K7QhwzDQgge46wpjStTDk-2LmMvG1ZUpSl9nr0uJtSC88D3X4QW5EA_kDjSgNaW1w/s1600/cm2.png)

**2.** will open CMD and enter command `composer install` and press enter key.

**3.** Now wait until process completed. it will take few time to download in your computer.

**Using CMD with direct download** :-

**1.** Open the CMD (start>serch for “cmd”> click
on cmd.exe)in your computer and change the directory according to your
laravel directory.(ex:- D:\xampp\htdocs\laravel>)

**2.** enter command `composer install` and press enter key.(ex:- D:\xampp\htdocs\laravel>composer install)

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgw8Db4WYA4tMVDh4W3g3V8-uhgPu9WVfnIj9SXaoYmZOCot8JNvomei9YIzvSH7Y_Iq6ol2KBpo1HgJ4SIMrbdFGJdTH9xBPP7Io22EagiAz0xsTY2To85H23Hf2gD7aS9qxGdZVa2Pg/s320/cm3.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgw8Db4WYA4tMVDh4W3g3V8-uhgPu9WVfnIj9SXaoYmZOCot8JNvomei9YIzvSH7Y_Iq6ol2KBpo1HgJ4SIMrbdFGJdTH9xBPP7Io22EagiAz0xsTY2To85H23Hf2gD7aS9qxGdZVa2Pg/s1600/cm3.png)

**3.** Now wait until process completed. it will take few time to download in your computer.

**Using CMD create project command** :-

**1.** Open the CMD (start>serch for “cmd”> click
on cmd.exe)in your computer and run below command. “–prefer-dist” will
be preferred location where you want to install laravel.

```text
# install laravel using create project command
composer create-project laravel/laravel --prefer-dist
#composer create-project laravel/laravel d:\xampp\htdocs\laranew

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhTcwk4MZRJXJCYFfpVqR7ZEV8Ef9CO-Mj82Bqd_Uzmn1xlDdf1P-daw5iKeVtEG2EgUTKmDhmtoBtwQyXbNExxN7kmbk_f3eIpbf-mT3MtSdYHqAe0GTZBizjnyFgvXlLadlYzNPSwLA/s320/laravel_win3.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhTcwk4MZRJXJCYFfpVqR7ZEV8Ef9CO-Mj82Bqd_Uzmn1xlDdf1P-daw5iKeVtEG2EgUTKmDhmtoBtwQyXbNExxN7kmbk_f3eIpbf-mT3MtSdYHqAe0GTZBizjnyFgvXlLadlYzNPSwLA/s1600/laravel_win3.png)

```

**2.** Now wait until process completed. and you done.

After successfully installed you can access `http://localhost/laravel/public/`

Now you have finished installation steps of laravel using composer.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
