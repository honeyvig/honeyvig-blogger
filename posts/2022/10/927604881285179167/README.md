# How to Add Date Picker in Magento 2 Custom Form

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-12T06:02:00.000-07:00
- **Last updated:** 2025-10-25T06:04:08.812-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2022/10/how-to-add-date-picker-in-magento-2.html](https://honeyvig.blogspot.com/2022/10/how-to-add-date-picker-in-magento-2.html)
- **Blogger post ID:** `927604881285179167`

---

Date
 pickers are mainly needed when it is required to pick a not-yet-known
date in context for a specific event or schedule some plan. It doesn’t
only reduce typing errors but also standardize the format. It also helps
 to improve the user experience by allowing users to simply selection
rather than inputting using the keyboard.

Today, I have come up with the simple custom code to add date picker in [Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=927604881285179167) [custom form](https://www.google.com/search?ved=1t:260882&q=custom+form&bbid=9165069509664255576&bpid=927604881285179167).

There
 may be a requirement of date picker in the frontend or the backend
form. Usually [jQuery](https://www.google.com/search?ved=1t:260882&q=jQuery&bbid=9165069509664255576&bpid=927604881285179167) is used for the same. But here, we have used
Magento 2 library to add date picker both in admin and frontend custom
form.

## Code to Add Date Picker in Magento 2 Custom Form

```text
<div class="field ">     <label class="field-label">         <span><?php echo __(' [Date Picker](https://www.google.com/search?ved=1t:260882&q=Date+Picker&bbid=9165069509664255576&bpid=927604881285179167)')?></span>     </label>     <div class="field-control ">         <input class="control-text" name="[datepicker](https://www.google.com/search?ved=1t:260882&q=datepicker&bbid=9165069509664255576&bpid=927604881285179167)" id="datepicker" type="text">     </div> </div>
```

Now run the following code:

```text
<script type="text/javascript">     require(["jquery", "[mage/calendar](https://www.google.com/search?ved=1t:260882&q=Magento+2+mage/calendar&bbid=9165069509664255576&bpid=927604881285179167)"], function ($) {         $('#datepicker').datepicker({                 prevText: '<zurück', prevStatus: '',                 prevJumpText: '<<', prevJumpStatus: '',                 nextText: 'Vor>', nextStatus: '',                 nextJumpText: '>>', nextJumpStatus: '',                 monthNames: ['January', 'February', 'March', 'April', 'May', 'June',                     'July', 'August', 'September', 'October', 'November', 'December'],                 monthNamesShort: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',                     'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],                 dayNames: ['Sunday ', 'Monday', 'Tuesday ', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],                 dayNamesShort: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],                 dayNamesMin: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],                 showMonthAfterYear: false,                 [dateFormat](https://www.google.com/search?ved=1t:260882&q=dateFormat&bbid=9165069509664255576&bpid=927604881285179167): 'd/m/yy'             }         );     }); </script>
```

Happy Coding!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
