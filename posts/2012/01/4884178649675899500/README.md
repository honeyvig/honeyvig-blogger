# Untitled post

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-01-24T07:54:00.000-08:00
- **Last updated:** 2014-10-05T05:04:58.772-07:00
- **Labels:** azure, cloud, how-to, sql azure, sync, windows azure
- **Original article:** [https://honeyvig.blogspot.com/2012/01/in-this-article-i-will-show-you-how-to.html](https://honeyvig.blogspot.com/2012/01/in-this-article-i-will-show-you-how-to.html)
- **Blogger post ID:** `4884178649675899500`

---

In this article, I will show you how to synchronize the databases between on-premise SQL server and SQL Azure. FYI, **no code involved** in this demonstration.

### Register for SQL Azure Data Sync Service

- **Navigate** to https://datasync.azure.com/

- Read the Terms Of Use.

- **Check** the "I have read and I accept the Terms Of Use" **checkbox**, if you accept the Terms Of Use.

- Click **Next**.

[![Terms of Use](https://lh4.googleusercontent.com/-yAwQgnjRjIg/Tex2RcNamjI/AAAAAAAABQI/GtoW7sG80m4/s576/01.jpg)](http://itknowledgesharing.files.wordpress.com/2011/06/011.jpg)

- **Fill** out the "User Registration" **form**.

"Registration Code" can be applied from https://datasync.azure.com/

- Click **Submit**.

![User Registration](https://lh4.googleusercontent.com/-Ow_Hp66lHJk/Tex2SDw3w3I/AAAAAAAABQQ/jpGDiyZRPvc/s576/02.jpg)

### Create an Agent for your SQL Server Database

- Once your SQL Azure Data Sync account is ready, return to the SQL Azure Data Sync UI.

- Navigate to **Agents** tab.

- Click **Generate Agent Key**.

- Enter the Agent’s name and click **Generate**.

- Then, highlight the Agent key and copy it to the clipboard.

![Generate Agent Key](https://lh5.googleusercontent.com/-Hyd07_RpWME/Tex2SMzU8sI/AAAAAAAABQY/4Dm8vXRuAnU/s576/03.jpg)

- Install the **AgentServiceSetup.msi** by clicking the download link.

- Install the service accordingly to the instruction.

- Once the installation completed, launch the Agent Configuration Tool  from Start | All Programs | Microsoft SQL Azure Data Sync CTP | SQL  Azure Data Sync Agent CTP2.

###

Configure AgentConfigData.xml

- Check the "**Encrypt Password**" checkbox.

![Ecrypt Password](https://lh4.googleusercontent.com/-we1Itz6vHNY/Tex2R6qselI/AAAAAAAABQM/3y7qkN1LjSk/s576/04.jpg)

- Click "**Edit Agent Key**" and paste the agent key from your clipboard into the Agent Key space.

![Agent Key](https://lh3.googleusercontent.com/-llyc_5QtHMw/Tex2SN9S9lI/AAAAAAAABQU/YUbjs8bT5UY/05.jpg)

- Click "**Ping Sync Service**" to confirm that the Sync Service is running and your proxies can successfully connect to the service.

- "**Successfully pinged service**" alert will pop up if the connection successfully established.

### Add SQL Server Databases to the Agent

- Click "**Add Member**" from the toolbar.

- Add the SQL Server details.

- Click "**Test Connection**".

- If the connection succeeds, click **Save** and **close** the dialog.

![SQL Server Configuration](https://lh3.googleusercontent.com/-Cw1mXbFptFI/Tex2SZPpV8I/AAAAAAAABQc/R7t4Zkdlq-s/06.jpg)

###

Run SQL Azure Data Sync Agent Service

- Open run.exe.

- Search for **services.msc**.

- Click on the program called "**Services**".

- Look for SQL Azure Data Sync Agent CTP2.

- Right click on it and **Start** the service.

- Click **Apply** then click **OK**.

- Close the Services window and return to the SQL Azure Data Sync web UI.

![Services](https://lh4.googleusercontent.com/-8cDK-Ajnogw/Tex2S9sU7RI/AAAAAAAABQo/vGmsd-uITRo/s576/07.jpg)

### Register the SQL Server Databases

- Navigate back to https://datasync.azure.com/

- Go to "**Databases**" tab.

- Click "**Add**".

- **Register** your database accordingly for your on-premise SQL Server and SQL Azure server.

![Add Databases](https://lh5.googleusercontent.com/-CkOmJ7ozgR4/Tex2SkM6tuI/AAAAAAAABQg/VaYVQOn2Cmc/s576/08.jpg)

* *For the first time synchronization, please create a SQL Azure database.*

### Create a Sync Group

- Navigate to https://datasync.azure.com/

- Go to "**Sync Groups**" tab.

- Click "**New Sync Group**".

- Click on the "**Registered Databases**" dropdown list.

- **Add** both on-premise SQL Server and SQL Azure server databases into the "Member List".

- **Type** your preferable "Sync Group Name" and click **Next**.

![New Sync Group](https://lh4.googleusercontent.com/-m62BYOH495o/Tex2S9i0J-I/AAAAAAAABQk/wU1OYzKME3I/s576/09.jpg)

- **Select** the **tables** from each server that you want to synchronize.

- Check the "**Enabled**" checkbox and set your preferable schedule time for the synchronization.

- Click "**Create Sync Group**".

![Add tables](https://lh6.googleusercontent.com/-uDikkPjZw68/Tex2TKf5mEI/AAAAAAAABQs/tteD6TZIx8c/s576/10.jpg)

- Well, that all for the demonstration. You may view the Synchronization logs from the "**Sync Logs**" tab.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
