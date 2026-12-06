# How to Add WYSIWYG Editor in Magento 2 Admin Form

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-10-27T06:09:00.000-07:00
- **Last updated:** 2025-10-27T06:09:25.455-07:00
- **Labels:** Magento, PHP, UI
- **Original article:** [https://honeyvig.blogspot.com/2025/10/how-to-add-wysiwyg-editor-in-magento-2.html](https://honeyvig.blogspot.com/2025/10/how-to-add-wysiwyg-editor-in-magento-2.html)
- **Blogger post ID:** `4455021027361871462`

---

[WYSIWYG](https://www.google.com/search?ved=1t:260882&q=define+WYSIWYG&bbid=9165069509664255576&bpid=4455021027361871462) is an [HTML editor](https://www.google.com/search?ved=1t:260882&q=HTML+editor&bbid=9165069509664255576&bpid=4455021027361871462) to easily play with the content editing. WYSIWYG allows adding and formatting the content providing “*[What You See Is What You Get](https://www.google.com/search?ved=1t:260882&q=What+You+See+Is+What+You+Get+definition&bbid=9165069509664255576&bpid=4455021027361871462)* ”
 view. One can see the end result that’ll be displayed in the editing
phase. Save yourself from the hassle of [HTML programming](https://www.google.com/search?ved=1t:260882&q=HTML+programming+tutorial&bbid=9165069509664255576&bpid=4455021027361871462) for enhancing
the appearance of frontend!

[Magento 2](https://www.google.com/search?ved=1t:260882&q=Magento+2&bbid=9165069509664255576&bpid=4455021027361871462), designed to be as user-friendly as possible, has WYSIWYG as the default editor. ? But sometimes, you need to ***[add WYSIWYG editor in Magento 2 Admin Form](https://www.google.com/search?ved=1t:260882&q=add+WYSIWYG+editor+Magento+2+Admin+Form&bbid=9165069509664255576&bpid=4455021027361871462)*** to collect data.

Adding WYSIWYG editor in [Magento 2 backend](https://www.google.com/search?ved=1t:260882&q=Magento+2+backend&bbid=9165069509664255576&bpid=4455021027361871462) eases the task of [website development](https://www.google.com/search?ved=1t:260882&q=website+development+tutorial&bbid=9165069509664255576&bpid=4455021027361871462). What more luxury does a developer wish for?

So, here’s the code for you, ready to be implemented in the admin backend!

## Code to Add WYSIWYG Editor in Magento 2 Admin Form

Add the following code in your [block file](https://www.google.com/search?ved=1t:260882&q=Magento+block+file&bbid=9165069509664255576&bpid=4455021027361871462):

```text
protected $wysiwygConfig;  public function __construct(     \Magento\Backend\Block\Template\Context $context,     \Magento\Cms\Model\Wysiwyg\Config $wysiwygConfig,     array $data = [] ) {     $this->wysiwygConfig = $wysiwygConfig;     parent::__construct($context, $data); }   Add field code   $fieldset->addField(     'content',     'editor',     [         'name' => 'content',         'label' => __('Body'),         'title' => __('Body'),         'rows' => '5',         'cols' => '30',         'wysiwyg' => true,         'config' => $this->wysiwygConfig->getConfig(),         'required' => true     ] );​​​​​​​
```

Follow the above method and the content editing is as easy as ABC!

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
