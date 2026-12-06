# C# Get Desktop Screenshot

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-04-21T22:15:00.003-07:00
- **Last updated:** 2022-04-21T22:15:30.526-07:00
- **Labels:** c-sharp, screenshot
- **Original article:** [https://honeyvig.blogspot.com/2022/04/c-get-desktop-screenshot.html](https://honeyvig.blogspot.com/2022/04/c-get-desktop-screenshot.html)
- **Blogger post ID:** `3580295689121158181`

---

I found this feature while looking inside **Graphics**
class and since it was so simple to use, I decided to post it here. It
basically allows you to take print screens programmatically and save
them as local images or forward them through the network, etc.

As I said, it doesn’t require more than 15 lines of code - this function: **Graphics.CopyFromScreen** does all the ‘hard work’ so we only need to put this into a **Bitmap** and save/display it.

## To the code!

There are 3 steps that you need to follow:

- create a **Bitmap** that’s exactly the screen’s size

- using that Bitmap, create a **Graphics** object (**Graphics.FromImage**)

- use **CopyFromScreen()** and save the **Bitmap**

The code looks like this:

```text
`

`
```

```text
`
```text
private void takeScreenShot()
{
    Bitmap bmp = new Bitmap(Screen.PrimaryScreen.Bounds.Width, Screen.PrimaryScreen.Bounds.Height);
    using (Graphics g = Graphics.FromImage(bmp))
    {
        g.CopyFromScreen(0, 0, 0, 0, Screen.PrimaryScreen.Bounds.Size);
        bmp.Save("screenshot.png");  // saves the image
    }
}

```
`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
