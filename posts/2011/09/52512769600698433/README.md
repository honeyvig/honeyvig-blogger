# Silverlight TextBox Watermark

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-09-30T21:06:00.000-07:00
- **Last updated:** 2011-09-30T21:06:36.594-07:00
- **Labels:** .NET, silverlight
- **Original article:** [https://honeyvig.blogspot.com/2011/09/silverlight-textbox-watermark.html](https://honeyvig.blogspot.com/2011/09/silverlight-textbox-watermark.html)
- **Blogger post ID:** `52512769600698433`

---

The Silverlight TextBox does have a Watermark property, but Microsoft says “Do not use in a Silverlight 4 application” [HERE.](http://msdn.microsoft.com/en-us/library/system.windows.controls.textbox.watermark%28VS.95%29.aspx)    So I looked into making one myself and it didn’t take much to do it.

I just wanted the text box below to show the text “Search” in a grayed out way.

[![image](http://blog.digitaltools.com/image.axd?picture=image_thumb_6.png)](http://blog.digitaltools.com/image.axd?picture=image_6.png)

To do this it is just setting the forground color.

```text
"tbxSearch" Width="120" Text="Search" Foreground="#5A000000"
```

```text
VerticalAlignment="Center" GotFocus="tbxSearch_GotFocus" />
```

I also wanted to reset the text to the normal color and to clear the  text box when the user gave it focus.  Simple enough. If you notice  above, the GotFocus event is wired up to the following method:

```text
private void tbxSearch_GotFocus(object sender, RoutedEventArgs e)
```

```text
{
```

```text
if (((SolidColorBrush)tbxSearch.Foreground).Color != Colors.Black)
```

```text
{
```

```text
tbxSearch.Text = "";
```

```text
((SolidColorBrush)tbxSearch.Foreground).Color = Colors.Black;
```

```text
}
```

```text
}
```

So that is it except that this should be made into a user control.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
