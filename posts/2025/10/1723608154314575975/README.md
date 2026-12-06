# How to Create Popup in Magento 2

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-25T06:08:00.000-07:00
- **Last updated:** 2025-10-25T06:08:21.755-07:00
- **Labels:** giyhub, Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-create-popup-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-create-popup-in-magento-2.html)
- **Blogger post ID:** `1723608154314575975`

---

Magento 2 makes many things easier as compared to Magento 1,
specifically when it comes to popups. Magento 2 Popup is a good-to-go
strategy to attract visitors’ attention and engage them thoroughly to
explore the website with more curiosity. Popup offers an instant call to
 action and is thus frequently used. Today we’ll learn to create a
popup in Magento 2.

Usually, the developers would go through
the long process of creating the popup manually and then face difficulty
 in making it work with different themes. This is because they are
unaware of the default modal widget facility available in Magento 2. The
 use of the modal widget is a shortcut for creating popups! Get the task
 done with a few lines of code and escape the tedious task, prone to
errors, for creating popups.

## Code to create popup in Magento 2

```text
div class="callfor-popup">    <h2>Simple Modal</h2> </div> <script>    require(        [            'jquery',            'Magento_Ui/js/modal/modal'        ],        function (            $,            modal        ) {            var modaloption = {                type: 'popup',                modalClass: 'modal-popup',                responsive: true,                innerScroll: true,                clickableOverlay: true,                title: 'Simple Modal'            };            var callforoption = modal(modaloption, $('.callfor-popup'));            $('.callfor-popup').modal('openModal');        }    ); </script>
```

Implement the above code and the popup is ready to use!

A time saver and easy to use with all Magento themes, the modal widget is the perfect choice to create a popup in Magento 2!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
