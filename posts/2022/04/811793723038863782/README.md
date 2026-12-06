# C# Detect if Debugger is Attached

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-04-20T03:07:00.002-07:00
- **Last updated:** 2022-04-20T03:07:45.953-07:00
- **Labels:** c-sharp, debugging
- **Original article:** [https://honeyvig.blogspot.com/2022/04/c-detect-if-debugger-is-attached.html](https://honeyvig.blogspot.com/2022/04/c-detect-if-debugger-is-attached.html)
- **Blogger post ID:** `811793723038863782`

---

This method is used to detect if a running process has a **debugger** attached to it. It involves using **CheckRemoteDebuggerPresent**, imported from **kernel32.dll** via PInvoke.

It’s a neat way to add a little bit of protection to your program, but don’t expect too much since .NET is far from being safe.

- tested on Visual Studio's Debugger & OllyDbg

## How to…

First, include the following lines in your program:

```text
`

`
```

```text
`

```text
[DllImport("kernel32.dll", SetLastError = true, ExactSpelling = true)]
static extern bool CheckRemoteDebuggerPresent(IntPtr hProcess, ref bool isDebuggerPresent);

```

`
```

Now, this method is pretty simple to use since it takes only 2 arguments:

- **IntPtr hProcess** = the target process’ handle

- **ref bool isDebuggerPresent** = pointer that indicates the result

Since it’s pretty straightforward, I guess there’s no need for
additional details - in any case you can find the complete source code
below:

```text
`

`
```

```text
`

```text
using System;
using System.Diagnostics;
using System.Runtime.InteropServices;

public class DetectDebugger
{
    [DllImport("kernel32.dll", SetLastError = true, ExactSpelling = true)]
    static extern bool CheckRemoteDebuggerPresent(IntPtr hProcess, ref bool isDebuggerPresent);

    public static void Main()
    {
        bool isDebuggerPresent = false;
        CheckRemoteDebuggerPresent(Process.GetCurrentProcess().Handle, ref isDebuggerPresent);

        Console.WriteLine("Debugger Attached: " + isDebuggerPresent);
        Console.ReadLine();
    }
}

```

`
```

## Debugger.IsAttached ?

In order to avoid any confusion about **Debugger.IsAttached** and **CheckRemoteDebuggerPresent** - sorry I didn’t mention this earlier in the article:

- **IsDebuggerPresent** = works for any running process and detects native debuggers too.

- **Debugger.IsAttached** = works only for the current process and detects only managed debuggers. As an example, OllyDbg **won’t** be detected by this

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
