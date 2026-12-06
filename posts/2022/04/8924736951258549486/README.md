# C# Disable RichTextBox's Smooth Scrolling

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-04-17T01:28:00.001-07:00
- **Last updated:** 2022-04-17T01:28:23.487-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2022/04/c-disable-richtextboxs-smooth-scrolling.html](https://honeyvig.blogspot.com/2022/04/c-disable-richtextboxs-smooth-scrolling.html)
- **Blogger post ID:** `8924736951258549486`

---

In this article I’ll show you how to disable **RichTextBox**’s **Smooth Scrolling** - aka make RichTextBox scroll **line by line**. I know this is a problem for many developers, it was a problem for me too, so that’s why I decided to post this code snippet.

## Removing Smooth Scrolling

Well, there’s no easy way to fix it and since there’s no other
option, you’ll have to make a custom RichTextBox and override the **WndProc()** function.

Basically you need to handle all the vertical scrolling: this means check if user scrolls (**WM_MOUSEWHEEL**), if so, use **SendMessage()** to send **WM_VSCROLL** to the control.

Before starting, you’ll need to include this namespace:

```text
`

`
```

```text
`

```text
using System.Runtime.InteropServices;

```

`
```

The following line sends a message to the RichTextBox which will tell it to scroll up or down:

```text
`

`
```

```text
`

```text
SendMessage(this.Handle, WM_VSCROLL, (IntPtr)wParam, IntPtr.Zero);

//wParam (3rd parameter) can be 0 or 1
// 0 to scroll up
// 1 to scroll down

```

`
```

Now, you must create your own control, which inherits from **RichTextBox** and that handles the **WM_MOUSEWHEEL** messages separately - it will send a **WM_VSCOLL** each time we scroll.

It should look like this one (thanks to Mark for improvements):

```text
`

`
```

```text
`
```text
class editedRichTextBox : RichTextBox
{
    [DllImport("user32.dll", CharSet = CharSet.Auto)]
    private static extern int SendMessage(IntPtr hWnd, int wMsg, IntPtr wParam, IntPtr lParam);

    //this message is sent to the control when we scroll using the mouse
    private const int WM_MOUSEWHEEL = 0x20A;

    //and this one issues the control to perform scrolling
    private const int WM_VSCROLL = 0x115;

    protected override void WndProc(ref Message m)
    {
        if (m.Msg == WM_MOUSEWHEEL)
        {
            int scrollLines = SystemInformation.MouseWheelScrollLines;
            for (int i = 0; i < scrollLines; i++)
            {
                if ((int)m.WParam > 0) // when wParam is greater than 0
                    SendMessage(this.Handle, WM_VSCROLL, (IntPtr)0, IntPtr.Zero); // scroll up
                else
                    SendMessage(this.Handle, WM_VSCROLL, (IntPtr)1, IntPtr.Zero); // else scroll down
            }
            return;
        }
        base.WndProc(ref m);
    }
}

```
`
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
