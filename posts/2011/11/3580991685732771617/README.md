# Image Manipulation With jQuery and PHP GD

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-11-09T03:42:00.000-08:00
- **Last updated:** 2011-11-09T03:42:45.395-08:00
- **Labels:** Images, jQuery
- **Original article:** [https://honeyvig.blogspot.com/2011/11/image-manipulation-with-jquery-and-php.html](https://honeyvig.blogspot.com/2011/11/image-manipulation-with-jquery-and-php.html)
- **Blogger post ID:** `3580991685732771617`

---

One of the numerous advantages brought about by the explosion of  jQuery and other JavaScript libraries is the ease with which you can  create interactive tools for your site. When combined with server-side  technologies such as PHP, this puts a serious amount of power at your  finger tips.

In this article, I’ll be looking at how to combine JavaScript/jQuery  with PHP and, particularly, PHP’s GD library to create an image  manipulation tool to upload an image, then crop it and finally save the  revised version to the server. Sure, there are plugins out there that  you can use to do this; but this article aims to show you what’s behind  the process. You can [download the source files](http://coding.smashingmagazine.com/wp-content/uploads/2011/04/manipulation_img_crop.zip) (*updated*) for reference.

We’ve all seen this sort of Web application before — Facebook,  Flickr, t-shirt-printing sites. The advantages are obvious; by including  a functionality like this, you alleviate the need to edit pictures  manually from your visitors, which has obvious drawbacks. They may not  have access to or have the necessary skills to use Photoshop, and in any  case why would you want to make the experience of your visitors more  difficult?

### Before You Start

For this article, you would ideally have had at least some experience  working with PHP. Not necessarily GD — I’ll run you through that part,  and GD is very friendly anyway. You should also be at least intermediate  level in JavaScript, though if you’re a fast learning beginner, you  should be fine as well.

A quick word about the technologies you’ll need to work through this  article. You’ll need a PHP test server running the GD library, either on  your hosting or, if working locally, through something like [XAMPP](http://www.apachefriends.org/). GD has come bundled with PHP as standard for some time, but you can confirm this by running the `phpinfo()`  function and verifying that it’s available on your server.  Client-side-wise you’ll need a text editor, some pictures and a copy of  jQuery.

### Setting Up The Files

And off we go, then. Set up a working folder and create four files in it: *index.php*, *js.js*, *image_manipulation.php* and *css.css*. *index.php* is the actual webpage, *js.js* and *css.css* should be obvious, while *image_manipulation.php* will store the code that handles the uploaded image and then, later, saves the manipulated version.

In *index.php*, first let’s add a line of PHP to start a PHP session and call in our *image_manipulation.php* file:

`1```

After that, add in the DOCTYPE and skeleton-structure of the page  (header, body areas etc) and call in jQuery and the CSS sheet via script  and link tags respectively.

Add a directory to your folder, called *imgs*, which will  receive the uploaded files. If you’re working on a remote server, ensure  you set the permissions on the directory such that the script will be  able to save image files in it.

First, let’s set up and apply some basic styling to the upload facility.

### The Upload Functionality

Now to some basic HTML. Let’s add a heading and a simple form to our  page that will allow the user to upload an image and assign that image a  name:

`1``<``h1``>Image uploader and manipulator`h1``>``

`2``<``form` `method``=``"POST"` `action``=``"index.php"` `enctype``=``"multipart/form-data"` `id``=``"imgForm"``>`

`3``    ``<``label` `for``=``"img_upload"``>Image on your PC to upload`label``>``

`4``<``input` `name``=``"img_upload"` `id``=``"img_upload"` `type``=``"file"``>`

`5` 

`6``    ``<``label` `for``=``"img_name"``>Give this image a name`label``>``

`7``<``input` `name``=``"img_name"` `id``=``"img_name"` `type``=``"text"``>`

`8``<``input` `name``=``"upload_form_submitted"` `type``=``"submit"``>`

`9```form``>``

Please note that we specify *enctype=’multipart/form-data’* which is necessary whenever your form contains file upload fields.

As you can see, the form is pretty basic. It contains 3 fields: an  upload field for the image itself, a text field, so the user can give it  a name and a submit button. The submit button has a name so it can act  as an identifier for our PHP handler script which will know that the  form was submitted.

Let’s add a smattering of CSS to our stylesheet:

`1``/* -----------------`

`2``| UPLOAD FORM`

`3``----------------- */`

`4``#imgForm { ``border``: ``solid` `4px` `#ddd``; ``background``: ``#eee``; ``padding``: ``10px``; ``margin``: ``30px``; ``width``: ``600px``; ``overflow``:``hidden``;}`

`5``    ``#imgForm label { ``float``: ``left``; ``width``: ``200px``; ``font-weight``: ``bold``; ``color``: ``#666``; ``clear``:``both``; ``padding-bottom``:``10px``; }`

`6``    ``#imgForm input { ``float``: ``left``; }`

`7``    ``#imgForm input[type=``"submit"``] {``clear``: ``both``; }`

`8``    ``#img_upload { ``width``: ``400px``; }`

`9``    ``#img_name { ``width``: ``200px``; }`

Now we have the basic page set up and styled. Next we need to nip into *image_manipulation.php* and prepare it to receive the submitted form. Which leads nicely on to validation…

### Validating The Form

Open up *image_manipulation.php*. Since we made a point above  of including it into our HTML page, we can rest assured that when it’s  called into action, it will be present in the environment.

Let’s set up a condition, so the PHP knows what task it is being asked to do. Remember we named our submit button *upload_form_submitted*? PHP can now check its existence, since the script knows that it should start handling the form.

This is important because, as I said above, the PHP script has two  jobs to do: to handle the uploaded form and to save the manipulated  image later on. It therefore needs a technique such as this to know  which role it should be doing at any given time.

`1``/* -----------------`

`2``| UPLOAD FORM - validate form and handle submission`

`3``----------------- */`

`4` 

`5``if` `(isset(``$_POST``[``'upload_form_submitted'``])) {`

`6``    ``//code to validate and handle upload form submission here`

`7``}`

So if the form was submitted, the condition resolves to `true`  and whatever code we put inside, it will execute. That code will be  validation code. Knowing that the form was submitted, there are now five  possible obstacles to successfully saving the file: 1) the upload field  was left blank; 2) the file name field was left blank; 3) both these  fields were filled in, but the file being uploaded isn’t a valid image  file; 4) an image with the desired name already exists; 5) everything is  fine, but for some reason, the server fails to save the image, perhaps  due to file permission issues. Let’s look at the code behind picking up  each of these scenarios, should any occur, then we’ll put it all  together to build our validation script.

Combined into a single validation script, the whole code looks as follows.

`01``/* -----------------`

`02``| UPLOAD FORM - validate form and handle submission`

`03``----------------- */`

`04` 

`05``if` `(isset(``$_POST``[``'upload_form_submitted'``])) {`

`06` 

`07``    ``//error scenario 1`

`08``    ``if` `(!isset(``$_FILES``[``'img_upload'``]) || ``empty``(``$_FILES``[``'img_upload'``][``'name'``])) {`

`09``        ``$error` `= ``"Error: You didn't upload a file"``;`

`10` 

`11``    ``//error scenario 2`

`12``    ``} ``else` `if` `(!isset(``$_POST``[``'img_name'``]) || ``empty``(``$_FILES``[``'img_upload'``])) {`

`13``        ``$error` `= ``"Error: You didn't specify a file name"``;`

`14``    ``} ``else` `{`

`15` 

`16``        ``$allowedExtensions` `= ``array``(``'jpg'``, ``'jpeg'``, ``'gif'``, ``'png'``);`

`17``        ``preg_match(``'/\.('``.implode(``$allowedExtensions``, ``'|'``).``')$/'``, ``$_FILES``[``'img_upload'``][``'name'``], ``$fileExt``);`

`18``        ``$newPath` `= ``'imgs/'``.``$_POST``[``'img_name'``].``'.'``.``$fileExt``[0];`

`19` 

`20``        ``//error scenario 3`

`21``        ``if` `(``file_exists``(``$newPath``)) {`

`22``            ``$error` `= ``"Error: A file with that name already exists"``;`

`23` 

`24``        ``//error scenario 4`

`25``        ``} ``else` `if` `(!in_array(``substr``(``$fileExt``[0], 1), ``$allowedExtensions``)) {`

`26``            ``$error` `= ``'Error: Invalid file format - please upload a picture file'``;`

`27` 

`28``        ``//error scenario 5`

`29``        ``} ``else` `if` `(!``copy``(``$_FILES``[``'img_upload'``][``'tmp_name'``], ``$newPath``)) {`

`30``            ``$error` `= ``'Error: Could not save file to server'``;`

`31` 

`32``        ``//...all OK!`

`33``        ``} ``else` `{`

`34``            ``$_SESSION``[``'newPath'``] = ``$newPath``;`

`35``            ``$_SESSION``[``'fileExt'``] = ``$fileExt``;`

`36``        ``}`

`37``    ``}`

`38``}`

There are a couple of things to note here.

#### $error & $_SESSION['newPath']

Firstly, note that I’m using a variable, $error, to log whether we  hit any of the hurdles. If no error occurs and the image is saved, we  set a session variable, `$_SESSION['new_path']`, to store the  path to the saved image. This will be helpful in the next step where we  need to display the image and, therefore, need to know its `SRC`.

I’m using a session variable rather than a simple variable, so when  the time comes for our PHP script to crop the image, we don’t have to  pass it a variable informing the script which image to use — the script  will already know the context, because it will remember this session  variable. Whilst this article doesn’t concern itself deeply with  security, this is a simple precaution. Doing this means that the user  can affect only the image he uploaded, rather than, potentially, someone  else’s previously-saved image — the user is locked into manipulating  only the image referenced in `$error` and has no ability to enforce the PHP script to affect another image.

#### The $_FILES superglobal

Note that even though the form was sent via POST, we access the file upload not via the `$_POST` superglobal (i.e. variables in PHP which are available in all scopes throughout a script), but via the special `$_FILES` superglobal. PHP automatically assigns file fields to that, provided the form was sent with the required `enctype='multipart/form-data'` attribute. Unlike the `$_POST` and `$_GET` superglobals, the `$_FILES`  superglobal goes a little “deeper” and is actually a multi-dimensional  array. Through this, you can access not only the file itself but also a  variety of meta data related to it. You’ll see how we can use this  information shortly. We use this meta data in the third stage of  validation above, namely checking that the file was a valid image file.  Let’s look at this code in a little more detail.

#### Confirming the upload is an image

It’s sensible that we don’t allow the user to proceed if the uploaded  file is not an image. So we need to look out for this. First, we create  an array of allowed file extensions:

`1``$allowedExtensions` `= ``array``(``'jpg'``, ``'jpeg'``, ``'gif'``, ``'png'``);`

We then check whether or not the extension of the uploaded file is in  that array. To do this, we of course need to extract the file  extension. Surprisingly, the superglobal doesn’t provide this directly,  so instead we’ll extract it with a regular expression.

Regular expressions are typically considered one of the hardest parts  of programming to master. This is definitely true, yet they are often  extremely valuable. If you want to read up more on regular expressions,  take a look at Smashing Magazine’s articles [Crucial Concepts Behind Advanced Regular Expressions](http://www.smashingmagazine.com/2009/05/06/introduction-to-advanced-regular-expressions/) or the excellent [Regular-Expressions.info](http://www.regular-expressions.info/).  The concept is essentiall matching patterns within strings. We know  that our extension is the final part of the final name, preceded by a  dot, so that forms the basis of our pattern:

`1``preg_match(``'/\.('``.implode(``$allowedExtensions``, ``'|'``).``')$/'``, ``$_FILES``[``'img_upload'``][``'name'``], ``$fileExt``);`

`preg_match()` is the preferred function in PHP to match  via REGEXP. It takes three arguments: the pattern, the string to look  in, and an array to save matches to. So if a match is found — and of  course it should be — our file extension will live in `$fileExt[0]`, i.e. the first and only key of the array of matches.

Patterns are expressed as strings, and inside forward slashes  (usually, but not always), so please ignore these parts. Our actual  pattern starts with the dot. It has a backslash before it as it needs  escaping, because otherwise it would be read as a special character  (unescaped dots denote wildcard characters in the regular expression  syntax). This is no different to having to escape quotes when using them  inside strings, e.g.

`1``"...and then he said \"hello, there\""``;`

The next part says: match any ONE of our allowed extensions. Since  these live in our array, we convert them into a string via the `implode()`  function, separated by the pipe character. Finally, the dollar  character forces the expression to match the end of the string —  required in our case, since a file extension is always at the end of a  filename. So by the time the PHP engine has evaluated this pattern, it  looks as though we had specified this (which is much more readable):

`1``'/\.(jpg|jpeg|gif|png)$/'`

#### Saving the file

All uploaded files are assigned a temporary home by the server until  such time as the session expires or they are moved. So saving the file  means moving the file from its temporary location to a permanent home.  This is done via the `copy()` function, which needs to know  two rather obvious things: what’s the path to the temporary file, and  what’s the path to where we want to put it.

The answer to the first question is read from the `tmp_name` part of the `$_FILES`  superglobal. The answer to the second is the full path, including new  filename, to where you want it to live. So it is formed of the name of  the directory we set up to store images (*/imgs*), plus the new file name (i.e. the value entered into the `img_name` field) and the extension. Let’s assign it to its own variable, `$newPath` and then save the file:

`1``$newPath` `= ``'imgs/'``.``$_POST``[``'img_name'``].``'.'``.``$fileExt``;`

`2``...`

`3``copy``(``$_FILES``[``'img_upload'``][``'tmp_name'``],``$newPath``);`

### Reporting Back and Moving On

What happens next depends entirely on whether an error occurred, and we can find it out by looking up whether `$error`  is set. If it is, we need to communicate this error back to the user.  If it’s not set, it’s time to move on and show the image and let the  user manipulate it. Add the following above your form:

`1```if` `(isset(``$error``)) ``echo` `'`

`'``.``$error``.``'`

`'``; ?>``

If there’s an error, we’d want to show the form again. But the form  is currently set to show regardless of the situation. This needs to  change, so that it shows only if no image has been uploaded yet, i.e. if  the form hasn’t been submitted yet, or if it has but there was an  error. We can check whether an uploaded image has been saved by  interrogating the `$_SESSION['newPath']` variable. Wrap your form HTML in the following two lines of code:

`1```if` `(!isset(``$_SESSION``[``'newPath'``]) || isset(``$_GET``[``'true'``])) { ?>``

`2` 

`3```else` `echo` `'![Article image]('</code><code class=)

.``$_SESSION``[``'newPath'``].``'" />'``; ?>``

Now the form appears only if an uploaded image isn’t registered — i.e. `$_SESSION['newPath']` isn’t set — or if `new=true`  is found in the URL. (This latter part provides us with a means of  letting the user start over with a new image upload should they wish so;  we’ll add a link for this in a moment). Otherwise, the uploaded image  displays (we know where it lives because we saved its path in `$_SESSION['newPath']`).

This is a good time to take stock of where we are, so try it out.  Upload an image, and verify that that it displays. Assuming it does,  it’s time for our JavaScript to provide some interactivity for image  manipulation.

### Adding Interactivity

First, let’s extend the line we just added so that we a) give the  image an ID to reference it later on; b) call the JavaScript itself  (along with jQuery); and c) we provide a “start again” link, so the user  can start over with a new upload (if necessary). Here is the code  snippet:

`1```else` `{ ?>``

`2``    ```"uploaded_image"` `src=``""` `/>``

`3``    ``[`"index.php?new=true"``>start over with ``new` `image`](http://www.blogger.com/%3C/code)`

`4` 

`5``    ``
<code class="string">"<a href="http://www.google.com/jsapi">http://www.google.com/jsapi</a>"</code><code class="plain">>
`

`6``    ``
google.load(</code><code class="string">"jquery"</code><code class="plain">, </code><code class="string">"1.5"</code><code class="plain">);
`

`7``    ``
<code class="string">"js.js"</code><code class="plain">>
`

`8```

Note that I defined an ID for the image, not a class, because it’s a  unique element, and not one of the many (this sounds obvious, but many  people fail to observe this distinction when assigning IDs and classes).  Note also, in the image’s `SRC`, I’m appending a random string. This is done to force the browser not to cache the image once we’ve cropped it (since the `SRC` doesn’t change).

Open *js.js* and let’s add the obligatory document ready  handler (DRH), required any time you’re using freestanding jQuery (i.e.  not inside a custom function) to reference or manipulate the DOM. Put  the following JavaScript inside this DRH:

`1``$(``function``() {`

`2``    ``// all our JS code will go here`

`3``});`

We’re providing the functionality to a user to crop the image, and it  of course means allowing him to drag a box area on the image, denoting  the part he wishes to keep. Therefore, the first step is to listen for a  `mousedown` event on the image, the first of three events  involved in a drag action (mouse down, mouse move and then, when the box  is drawn, mouse up).

`1``var` `dragInProgress = ``false``;`

`2` 

`3``$(``"#uploaded_image"``).mousedown(``function``(evt) {`

`4``    ``dragInProgress = ``true``;`

`5``});`

And in similar fashion, let’s listen to the final mouseup event.

`1``$(window).mouseup(``function``() {`

`2``    ``dragInProgress = ``false``;`

`3``});`

Note that our `mouseup` event runs on `window`,  not the image itself, since it’s possible that the user could release  the mouse button anywhere on the page, not necessarily on the image.

Note also that the `mousedown` event handler is prepped to  receive the event object. This object holds data about the event, and  jQuery always passes it to your event handler, whether or not it’s set  up to receive it. That object will be crucial later on in ascertaining  where the mouse was when the event fired. The `mouseup` event  doesn’t need this, because all we care about if is that the drag action  is over and it doesn’t really matter where the mouse is.

We’re tracking whether or not the mouse button is currently depressed in a variable, .  Why? Because, in a drag action, the middle event of the three (see  above) only applies if the first happened. That is, in a drag action,  you move the mouse *whilst* the mouse is down. If it’s not, our `mousemove` event handler should exit. And here it is:

`1``$(``"#uploaded_image"``).mousemove(``function``(evt) {`

`2``    ``if` `(!dragInProgress) ``return``;`

`3``});`

So now our three event handlers are set up. As you can see, the `mousemove` event handler exits if it discovers that the mouse button is not currently down, as we decided above it should be.

Now let’s extend these event handlers.

This is a good time to explain how our JavaScript will be simulating the drag action being done by the user. **The trick is to create a `DIV` on `mousedown`, and position it at the mouse cursor**. Then, as the mouse moves, i.e. the user is drawing his box, that element should resize consistently to mimic that.

Let’s add, position and style our `DIV`. Before we add it, though, let’s remove any previous such `DIV`,  i.e. from a previous drag attempt. This ensures there’s only ever one  drag box, not several. Also, we want to log the mouse coordinates at the  time of mouse down, as we’ll need to reference these later when it  comes to drawing and resizing our`DIV`. Extend the `mousedown` event handler to become:

`1``$(``"#uploaded_image"``).mousedown(``function``(evt) {`

`2``    ``dragInProgress = ``true``;`

`3``    ``$(``"#drag_box"``).remove();`

`4``    ``$(``"`

`"``).appendTo(``"body"``).attr(``"id"``, ``"drag_box"``).css({left: evt.clientX, top: evt.clientY});`

`5``    ``mouseDown_left = evt.clientX;`

`6``    ``mouseDown_top = evt.clientY;`

`7``});`

Notice that we don’t prefix the three variables there with the `'var'` keyword. That would make them accessible only within the `mousedown` handler, but we need to reference them later in our `mousemove`  handler. Ideally, we’d avoid global variables (using a namespace would  be better) but for the purpose of keeping the code in this tutorial  concise, they’ll do for now.

Notice that we obtain the coordinates of where the event took place —  i.e. where the mouse was when the mouse button was depressed — by  reading the `clientX` and `clientY` properties of the event object, and it’s those we use to position our `DIV`.

Let’s style the `DIV` by adding the following CSS to your stylesheet.

`1``#drag_box { ``position``: ``absolute``; ``border``: ``solid` `1px` `#333``; ``background``: ``#fff``; opacity: .``5``; filter: alpha(opacity=``50``); ``z-index``: ``10``; }`

Now, if you upload an image and then click it, the DIV will be  inserted at your mouse position. You won’t see it yet, as it’s got width  and height zero; only when we start dragging should it become visible,  but if you use Firebug or Dragonfly to inspect it, you will see it in  the DOM.

So far, so good. Our drag box functionality is almost complete. Now  we just need to make it respond to the user’s mouse movement. What’s  involved here is very much what we did in the `mousedown` event handler when we referenced the mouse coordinates.

The key to this part is working out what properties should be updated, and with what values. We’ll need to change the box’s `left`, `top`, `width` and `height`.

Sounds pretty obvious. However, it’s not as simple as it sounds.  Imagine that the box was created at coordinates 40×40 and then the user  drags the mouse to coordinates 30×30. By updating the box’s left and top  properties to 30 and 30, the position of the top left corner of the box  would be correct, but the position of its bottom right corner would not  be where the `mousedown` event happened. The bottom corner would be 10 pixels north west of where it should be!

To get around this, we need to compare the `mousedown` coordinates with the current mouse coordinates. That’s why in our `mousedown` handler, we logged the mouse coordinates at the time of mouse down. The box’s new CSS values will be as follows:

- `left`: the lower of the two `clientX` coordinates

- `width`: the difference between the two `clientX` coordinates

- `top`: the lower of the two `clientY` coordinates

- `height`: the difference between the two `clientY` coordinates

So let’s extend the `mousemove` event handler to become:

`1``$(``"#uploaded_image"``).mousemove(``function``(evt) {`

`2``    ``if` `(!dragInProgress) ``return``;`

`3``    ``var` `newLeft = mouseDown_left < evt.clientX ? mouseDown_left : evt.clientX;`

`4``    ``var` `newWidth = Math.abs(mouseDown_left - evt.clientX);`

`5``    ``var` `newTop = mouseDown_top < evt.clientY ? mouseDown_top : evt.clientY;`

`6``    ``var` `newHeight = Math.abs(mouseDown_top - evt.clientY);`

`7``    ``$(``'#drag_box'``).css({left: newLeft, top: newTop, width: newWidth, height: newHeight});`

`8``});`

Notice also that, to establish the new width and height, we didn't  have to do any comparison. Although we don't know, for example, which is  lower out of the mousedown left and the current mouse left, we can  subtract either from the other and counter any negative result by  forcing the resultant number to be positive via `Math.abs()`, i.e.

`1``result = 50 – 20; ``//30`

`2``result = Math.abs(20 – 50); ``//30 (-30 made positive)`

One final, small but important thing. When Firefox and Internet  Explorer detect drag attempts on images they assume the user is trying  to drag out the image onto their desktop, or into Photoshop, or  wherever. This has the potential to interfere with our creation. The  solution is to stop the event from doing its default action. The easiest  way is to return false. What's interesting, though, is that Firefox  interprets drag attempts as beginning on mouse down, whilst IE  interprets them as beginning on mouse move. So we need to append the  following, simple line to the ends of both of these functions:

`1``return` `false``;`

Try your application out now. You should have full drag box functionality.

### Saving the Cropped Image

And so to the last part, saving the modified image. The plan here is  simple: we need to grab the coordinates and dimensions of the drag box,  and pass them to our PHP script which will use them to crop the image  and save a new version.

#### Grabbing the drag box data

It makes sense to grab the drag box's coordinates and dimensions in our `mouseup` handler, since it denotes the end of the drag action. We *could* do that with the following:

`1``var` `db = $(``"#drag_box"``);`

`2``var` `db_data = {left: db.offset().left, top: db.offset().top, width: db.width(), height: db.height()};`

There's a problem, though, and it has to do with the drag box's  coordinates. The coordinates we grab above are relative to the body, not  the uploaded image. So to correct this, we need to subtract the  position, relative to the body, of the image itself, from them. So let's  add this instead:

`1``var` `db = $(``"#drag_box"``);`

`2``if` `(db.width() == 0 || db.height() == 0 || db.length == 0) ``return``;`

`3``var` `img_pos = $(``'#uploaded_image'``).offset();`

`4``var` `db_data = {`

`5``    ``left: db.offset().left – img_pos.left,`

`6``    ``top: db.offset().top - img_pos.top,`

`7``    ``width: db.width(),`

`8``    ``height: db.height()`

`9``};`

What's happening there? We're first referencing the drag box in a local shortcut variable, `db`, and then store the four pieces of data we need to know about it, its `left`, `top`, `width` and `height`, in an object `db_data`.  The object isn't essential: we could use separate variables, but this  approach groups the data together under one roof and might be considered  tidier.

Note the condition on the second line, which guards against simple,  dragless clicks to the image being interpreted as crop attempts. In  these cases, we return, i.e. do nothing.

Note also that we get the left and top coordinates via jQuery's `offset()`  method. This returns the dimensions of an object relative to the  document, rather than relative to any parent or ancestor with relative  positioning, which is what `position()` or `css('top/right/bottom/left')`  would return. However, since we appended our drag box directly to the  body, all of these three techniques would work the same in our case.  Equally, we get the width and height via the `width()` and `height()` methods, rather than via `css('width/height')`,  as the former omits 'px' from the returned values. Since our PHP script  will be using these coordinates in a mathematical fashion, this is the  more suitable option.

For more information on the distinction between all these methods, see my previous article on SmashingMag, [Commonly Confused Bits of jQuery](http://www.smashingmagazine.com/2010/08/04/commonly-confused-bits-of-jquery/).

Let's now throw out a confirm dialogue box to check that the user  wishes to proceed in cropping the image using the drag box they've  drawn. If so, time to pass the data to our PHP script. Add a bit more to  your `mouseup` handler:

`1``if` `(confirm(``"Crop the image using this drag box?"``)) {`

`2``    ``location.href = ``"index.php?crop_attempt=true&crop_l="``+db_data.left+``"&crop_t="``+`

`3``db_data.top+``"&crop_w="``+db_data.width+``"&crop_h="``+db_data.height;`

`4``} ``else` `{`

`5``    ``db.remove();`

`6``}`

So if the user clicks 'OK' on the dialogue box that pops up, we  redirect to the same page we're on, but passing on the four pieces of  data we need to give to our PHP script. We also pass it a flag `crop_attempt`,  which our PHP script can detect, so it knows what action we'd like it  to do. If the user clicks 'Cancel', we remove the drag box (since it's  clearly unsuitable). Onto the PHP...

#### PHP: saving the modified file

Remember we said that our *image_manipulation.php* had two  tasks — one to first save the uploaded image and another to save the  cropped version of the image? It's time to extend the script to handle  the latter request. Append the following to *image_manipulation.php*:

`1``/* -----------------`

`2``| CROP saved image`

`3``----------------- */`

`4` 

`5``if` `(isset(``$_GET``[``"crop_attempt"``])) {`

`6``    ``//cropping code here`

`7``}`

So just like before, we condition-off the code area and make sure a  flag is present before executing the code. As for the code itself, we  need to go back into the land of GD. We need to create two image  handles. Into one, we import the uploaded image; the second one will be  where we paste the cropped portion of the uploaded image into, so we can  essentially think of these two as source and destination. We copy from  the source onto the destination canvas via the GD function `imagecopy()`. This needs to know 8 pieces of information:

- `destination`, the destination image handle

- `source`, the source image handle

- `destination X`, the left position to paste TO on the destination image handle

- `destination Y`, the top position “ “ “ “

- `source X`, the left position to grab FROM on the source image handle

- `source Y`, the top position “ “ “ “

- `source W`, the width (counting from source X) of the portion to be copied over from the source image handle

- `source H`, the height (counting from source Y) “ “ “ “

**Fortunately, we already have the data necessary to pass to the final 6 arguments** in the form of the JavaScript data we collected and passed back to the page in our `mouseup` event handler a few moments ago.

Let's create our first handle. As I said, we'll import the uploaded  image into it. That means we need to know its file extension, and that's  why we saved it as a session variable earlier.

`01``switch``(``$_SESSION``[``"fileExt"``][1]) {`

`02``    ``case` `"jpg"``: ``case` `"jpeg"``:`

`03``        ``var` `source_img = imagecreatefromjpeg(``$_SESSION``[``"newPath"``]);`

`04``        ``break``;`

`05``    ``case` `"gif"``:`

`06``        ``var` `source_img = imagecreatefromgif(``$_SESSION``[``"newPath"``]);`

`07``        ``break``;`

`08``    ``case` `"png"``:`

`09``        ``var` `source_img = imagecreatefrompng(``$_SESSION``[``"newPath"``]);`

`10``        ``break``;`

`11``}`

As you can see, the file type of the image determines which function  we use to open it into an image handle. Now let's extend this switch  statement to create the second image handle, the destination canvas.  Just as the function for opening an existing image depends on image  type, so too does the function used to create a blank image. Hence,  let's extend our switch statement:

`01``switch``(``$_SESSION``[``"fileExt"``][1]) {`

`02``    ``case` `"jpg"``: ``case` `"jpeg"``:`

`03``        ``$source_img` `= imagecreatefromjpeg(``$_SESSION``[``"newPath"``]);`

`04``        ``$dest_ing` `= imagecreatetruecolor(``$_GET``[``"crop_w"``], ``$_GET``[``"crop_h"``]);`

`05``        ``break``;`

`06``    ``case` `"gif"``:`

`07``        ``$source_img` `= imagecreatefromgif(``$_SESSION``[``"newPath"``]);`

`08``        ``$dest_ing` `= imagecreate(``$_GET``[``"crop_w"``], ``$_GET``[``"crop_h"``]);`

`09``        ``break``;`

`10``    ``case` `"png"``:`

`11``        ``$source_img` `= imagecreatefrompng(``$_SESSION``[``"newPath"``]);`

`12``        ``$dest_ing` `= imagecreate(``$_GET``[``"crop_w"``], ``$_GET``[``"crop_h"``]);`

`13``        ``break``;`

`14``}`

You'll notice that the difference between opening a blank image and  opening one from an existing or uploaded file is that, for the former,  you must specify the dimensions. In our case, that's the width and  height of the drag box, which we passed into the page via the `$_GET['crop_w']` and `$_GET['crop_h']` vars respectively.

So now we have our two canvases, it's time to do the copying. The  following is one function call, but since it takes 8 arguments, I'm  breaking it onto several lines to make it readable. Add it after your  switch statement:

`01``imagecopy(`

`02``    ``$dest_img``,`

`03``    ``$source_img``,`

`04``    ``0,`

`05``    ``0,`

`06``    ``$_GET``[``"crop_l"``],`

`07``    ``$_GET``[``"crop_t"``],`

`08``    ``$_GET``[``"crop_w"``],`

`09``    ``$_GET``[``"crop_h"``]`

`10``);`

The final part is to save the cropped image. For this tutorial, we'll  overwrite the original file, but you might like to extend this  application, so the user has the option of saving the cropped image as a  separate file, rather than losing the original.

Saving the image is easy. We just call a particular function based on  (yes, you guessed it) the image's type. We pass in two arguments: the  image handle we're saving, and the file name we want to save it as.  So  let's do that:

`1``switch``(``$_SESSION``[``"fileExt"``][1]) {`

`2``    ``case` `"jpg"``: ``case` `"jpeg"``:`

`3``        ``imagejpeg(``$dest_img``, ``$_SESSION``[``"newPath"``]); ``break``;`

`4``    ``case` `"gif"``:`

`5``        ``imagegif(``$dest_img``, ``$_SESSION``[``"newPath"``]); ``break``;`

`6``    ``case` `"png"``:`

`7``        ``imagepng(``$dest_img``, ``$_SESSION``[``"newPath"``]); ``break``;`

`8``}`

It's always good to clean up after ourselves - in PHP terms that  means freeing up memory, so let's destroy our image handlers now that we  don't need them anymore.

`1``imagedestroy(``$dest_img``);`

`2``imagedestroy(``$source_img``);`

Lastly, we want to redirect to the index page. You might wonder why  we'd do this, since we're on it already (and have been the whole time).  The trick is that by redirecting, we can lose the arguments we passed in  the URL. We don't want these hanging around because, if the user  refreshes the page, he'll invoke the PHP crop script again (since it  will detect the arguments). The arguments have done their job, so now  they have to go, so we redirect to the index page without these  arguments. Add the following line to force the redirect:

`1``header(``"Location: index.php"``); ``//bye bye arguments`

### Final Touches

So that's it. We now have a fully-working facility to first upload  then crop an image, and save it to the server. Don't forget you can [download the source files](http://coding.smashingmagazine.com/wp-content/uploads/2011/04/manipulation_img_crop.zip) (*updated*) for your reference.

There's plenty of ways you could extend this simple application.  Explore GD (and perhaps other image libraries for PHP); you can do  wonders with images, resizing them, distorting them, changing them to  greyscale and much more. Another thing to think about would be security;  this tutorial does not aim to cover that here, but if you were working  in a user control panel environment, you'd want to make sure the  facility was secure and that the user could not edit other user's files.

With this in mind, you might make the saved file's path more complex, e.g. if the user named it `pic.jpg`, you might actually name it on the server `34iweshfjdshkj4r_pic.jpg`. You could then hide this image path, e.g. by specifying the `SRC` attribute as '`getPic.php`' instead of referencing the image directly inside an image's `SRC`  attribute. That PHP script would then open and display the saved file  (by reading its path in the session variable), and the user would never  be aware of its path.

The possibilities are endless, but hopefully this tutorial has given you a starting point.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
