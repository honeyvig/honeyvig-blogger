# How to create a custom cron job on GoDaddy Server

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2011-03-29T21:46:00.001-07:00
- **Last updated:** 2011-03-29T21:46:57.907-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2011/03/how-to-create-custom-cron-job-on.html](https://honeyvig.blogspot.com/2011/03/how-to-create-custom-cron-job-on.html)
- **Blogger post ID:** `3240767642076172376`

---

Cron is a standard Linux feature that allows you to schedule tasks, called "Cron Jobs," to run unattended at a specified frequency. You can quickly set up a Custom Cron Job schedule using the Cron Manager Feature in the Hosting Control Center. A Custom Cron Job differs from a Basic Cron Job in that you have more control over the frequency at which the task runs.

#### To Create a Cron Job

- Log in to your [Account Manager](http://mya.godaddy.com/default.aspx?prog_id=GoDaddy).

- From the **Products** section, click **Web Hosting**.

- Next to the hosting account you want to use, click **Launch**.

- In the **Content** section of the Hosting Control Center, click the **Cron Manager** icon. This action displays the Cron Manager screen.

- Click **edit** next to the **Email Address** heading in the left navigation area.

- Enter the email address to which you would like to have all information sent regarding this Cron Job.

- Click **Save**.

- Click **Create Cron Job**.

- Click **Custom**.

- Enter the required information in each field to schedule the task to run repeatedly at specific intervals.

Cron Job Title
Enter a name for this Cron Job. Ideally, this title relates to this task, so you can identify it easily.
Command
The Command field is the script or executable that runs at a specified frequency. Click **Browse** to locate a file in your hosting account. The full file name of your selection is placed into this editable field. Click the question mark icon for additional assistance in selecting a command.

NOTE: Our sample scripts use the variable $HOME. We recommend using $HOME to represent the actual server path, although either can be used.
Minutes
Enter the time that you want the Cron Job to run. For example, you can set your job to run at 15 minutes after each hour by selecting "x:15." You can run tasks twice per hour by selecting the **Run twice an hour** setting. This setting automatically sets tasks to run 30 minutes apart.
Hours
Enter the time of day that you want the Cron Job to run. For example, you can set your job to run each day at 1:00 p.m. by selecting "13:xx."
Day of the Month
Enter the day of the month that you want the Cron Job to run. For example, you can set your job to run on the 15th of each month by selecting "15."
Month
Enter the month that you want the Cron Job to run. For example, you can set your job to run each February by selecting "February."
Day of the Week
Enter the day of the week that you want the Cron Job to run. For example, you can set your job to run each Thursday by selecting "Thursday."

- Click **Save**.

Your Cron Job is saved, enabled, and runs at the next scheduled interval.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
