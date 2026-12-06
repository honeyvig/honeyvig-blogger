# Run command prompt commands from PHP page

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-21T08:16:00.003-07:00
- **Last updated:** 2022-10-21T08:16:33.559-07:00
- **Labels:** PHP, shell
- **Original article:** [https://honeyvig.blogspot.com/2022/10/run-command-prompt-commands-from-php.html](https://honeyvig.blogspot.com/2022/10/run-command-prompt-commands-from-php.html)
- **Blogger post ID:** `5997851453711009246`

---

I have shown how you can run command prompt commands from PHP page.
shell_exec(‘ ‘) can be used for executing cmd commands from php page.

We can run the same command from PHP page. The code is as below.

```text
`
<?php

$out=shell_exec('ipconfig/all');

echo '<pre>'.$out.'</pre>';

?>`

Copy

```

On running the above code in server, You can see the command prompt
command has executed and the output has shown on the web page.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
