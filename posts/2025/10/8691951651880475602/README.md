# How to Print Log in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T00:28:00.000-07:00
- **Last updated:** 2025-10-27T00:29:00.083-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-print-log-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-print-log-in-magento-2.html)
- **Blogger post ID:** `8691951651880475602`

---

Logs in [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=8691951651880475602) consist of system information records for the
analysis in the future. One of the most common examples of such events
is the [error log](https://www.google.com/search?ved=1t:260882&q=error+log+definition&bbid=9165069509664255576&bpid=8691951651880475602).

Developers know the pain of errors and the process to deliver a
working solution. [Debugging](https://www.google.com/search?ved=1t:260882&q=debugging+techniques&bbid=9165069509664255576&bpid=8691951651880475602) can be made easier for them by [custom logs](https://www.google.com/search?ved=1t:260882&q=custom+logs+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602).
It helps to spot an error and the reason for it, easily. Logs contribute
 to the visibility into [Magento 2 system processes](https://www.google.com/search?ved=1t:260882&q=Magento+2+system+processes+explained&bbid=9165069509664255576&bpid=8691951651880475602).

Now if you want to learn how to [print log in Magento 2](https://www.google.com/search?ved=1t:260882&q=how+to+print+log+in+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602), you’re at the
 right place! I have come up with 3 different methods to print log in
Magento 2.

- Using [Helper Data](https://www.google.com/search?ved=1t:260882&q=Helper+Data+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602)

- Using [Logger Interface](https://www.google.com/search?ved=1t:260882&q=Logger+Interface+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602)

- Using [Object Manager](https://www.google.com/search?ved=1t:260882&q=Object+Manager+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602)

Follow any of the below methods to create your own custom log files and get to solve the errors

Note:

- Make sure that the [debug mode](https://www.google.com/search?ved=1t:260882&q=debug+mode+programming&bbid=9165069509664255576&bpid=8691951651880475602) is enabled in the backend. Go to **[Stores](https://www.google.com/search?ved=1t:260882&q=Magento+2+Stores+Configuration&bbid=9165069509664255576&bpid=8691951651880475602) -> [Configuration](https://www.google.com/search?ved=1t:260882&q=Magento+2+Stores+Configuration&bbid=9165069509664255576&bpid=8691951651880475602) -> [Advanced](https://www.google.com/search?ved=1t:260882&q=Magento+2+Stores+Configuration+Advanced&bbid=9165069509664255576&bpid=8691951651880475602) -> [Developer](https://www.google.com/search?ved=1t:260882&q=Magento+2+Stores+Configuration+Advanced+Developer&bbid=9165069509664255576&bpid=8691951651880475602) -> [Debug](https://www.google.com/search?ved=1t:260882&q=Magento+2+Stores+Configuration+Advanced+Developer+Debug&bbid=9165069509664255576&bpid=8691951651880475602)** and set “**Yes**” to **[Log to File](https://www.google.com/search?ved=1t:260882&q=Magento+2+Log+to+File+setting&bbid=9165069509664255576&bpid=8691951651880475602)**.

- Make sure your [Magento store](https://www.google.com/search?ved=1t:260882&q=Magento+store&bbid=9165069509664255576&bpid=8691951651880475602) is in [developer mode](https://www.google.com/search?ved=1t:260882&q=Magento+2+developer+mode&bbid=9165069509664255576&bpid=8691951651880475602).

- For [production mode](https://www.google.com/search?ved=1t:260882&q=Magento+2+production+mode&bbid=9165069509664255576&bpid=8691951651880475602), you have to run the below command in shell:

```text
`bin/magento config:set dev/debug/debug_logging 1`
```

## Methods to Print Log in Magento 2

### Method: 1 Using Helper Data

create file [Vendor][Module]HelperData.php

```text
<?php
namespace [Vendor]\[Module]\Helper;
use [Zend\Log\Writer\Stream](https://www.google.com/search?ved=1t:260882&q=Zend%5CLog%5CWriter%5CStream+class&bbid=9165069509664255576&bpid=8691951651880475602);
use [Zend\Log\Logger](https://www.google.com/search?ved=1t:260882&q=Zend%5CLog%5CLogger+class&bbid=9165069509664255576&bpid=8691951651880475602);
class Data extends [AbstractHelper](https://www.google.com/search?ved=1t:260882&q=AbstractHelper+class+php&bbid=9165069509664255576&bpid=8691951651880475602)
{

    public function printLog($log)
    {
       $writer = new Stream(BP . '/var/log/fileName.log');
       $logger = new Logger();

       $logger->addWriter($writer);
       $logger->info($log);
    }
}
```

Simply call Helper class method where you want to print the log :

create file [Vendor]\[Module]\[Path]\[fileName.php]

```text
<?php
namespace [Vendor]\[Module]\[Path];
use [Vendor]\[Module]\Helper\Data;
protected $helper;
class FileName
{
    public function __construct(Data $helperName)
    {
        $this->helper = $helperName;
    }
    $this->helper->printLog('msg for print');
```

### Method 2:  Using Logger Interface

To enable the log in custom extension, go to app\code\[Vendor]\[Module]\[Path]\[fileName.php] and add below code.

```text
<?php
namespace [Vendor]\[Module]\[Path];
use [Psr\Log\LoggerInterface](https://www.google.com/search?ved=1t:260882&q=Psr%5CLog%5CLoggerInterface+class&bbid=9165069509664255576&bpid=8691951651880475602);
class FileName
{
    protected $logger;
    public function __construct(LoggerInterface $logger;)
    {
        $this->logger = $logger;
    }
    $this->logger->debug('msg to print'); // print [var\log\debug.log](https://www.google.com/search?ved=1t:260882&q=var%5Clog%5Cdebug.log+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602)
    $this->logger->info('msg to print');  // print [var\log\system.log](https://www.google.com/search?ved=1t:260882&q=var%5Clog%5Csystem.log+Magento+2&bbid=9165069509664255576&bpid=8691951651880475602)
}
```

### Method 3: Using Object Manager

To print the message in var\log\system.log:

```text
`\Magento\Framework\App\ObjectManager::getInstance()->get('Psr\Log\LoggerInterface')->info('msg to print');`
```

Carry on your development process smoothly and if anytime you need to
 log variables or custom messages, you’ll be having the easy method!

Happy Debugging!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
