# Fix Ubuntu’s “switch to greeter” login bug

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2020-07-02T11:16:00.001-07:00
- **Last updated:** 2023-07-13T11:17:43.589-07:00
- **Labels:** issue in ubuntu, linux ubuntu, login, ubuntu login bug, ubuntu login loop bug
- **Original article:** [https://honeyvig.blogspot.com/2020/07/fix-ubuntus-switch-to-greeter-login-bug.html](https://honeyvig.blogspot.com/2020/07/fix-ubuntus-switch-to-greeter-login-bug.html)
- **Blogger post ID:** `1532925891010028911`

---

One day I switched  to guest and returned back to the user account, The password box has the label information like '**switch to greeter'**. When I looked at this I was shell shocked.

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg3vdRoQsQFTlZ1B_ZKVU0DXmSHQTiwnGtST-5hiXE5pcxt8ckgCa1nO7RNPSsqjs2iSByGVC0pbWP3AAgWARlaLrH347kpkNWS-1RIwhZKnXyAoEj3Br1QD3PbwT113gD5CUPeWzsc_Yw/s640/LightDM_1.2.1_on_Ubuntu_12.04.jpg)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg3vdRoQsQFTlZ1B_ZKVU0DXmSHQTiwnGtST-5hiXE5pcxt8ckgCa1nO7RNPSsqjs2iSByGVC0pbWP3AAgWARlaLrH347kpkNWS-1RIwhZKnXyAoEj3Br1QD3PbwT113gD5CUPeWzsc_Yw/s1600/LightDM_1.2.1_on_Ubuntu_12.04.jpg)

After deep analysis I found that was OS issue. The issue related detail information given in this link     [https://ubuntuforums.org/showthread.php?t=2363654](https://ubuntuforums.org/showthread.php?t=2363654) . This link helped me back to normal. 

**Solution :**

**
**

 LightDM  is the root cause of this issue. So we have to **restart / reinstall** the LightDM through the command line.  Before go to solution, the small introduction  of lightdm given below,

####
What is LightDM?

LightDM is the display manager running in Ubuntu up to version 16.04
LTS. While it has been replaced by GDM in later Ubuntu releases, LightDM
 is still used by default in the latest release of several Ubuntu
flavors.  LightDM starts the X servers, user sessions and greeter (login
 screen). The default greeter in Ubuntu up to version 16.04 LTS is Unity
 Greeter.

Type the below commands to fix the issue.

```text
1
2
```

```text
sudo apt install --reinstall lightdm
sudo service lightdm restart

```

**Note** : After the second command execute, all opened apps and processes will be shut down. Better save your work before it

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
