# Topic 03 Source Map — Create a clear project brief from raw information

## Source-use rule

ဒီ chapter သည် raw project information ကို Word document အဖြစ် စုစည်းရေးသားခြင်းကို သင်ကြားသည်။ Microsoft Support pages များသည် Word ၏ document creation, headings, navigation, TOC, styles, accessibility နှင့် shortcuts လုပ်ငန်းစဉ်များအတွက် source ဖြစ်သည်။ `Fact`, `Assumption`, `Risk`, `Issue`, `Decision` နှင့် project approval status များကို ဒီစာအုပ်၏ project-control teaching framework အဖြစ် သတ်မှတ်ထားပြီး Microsoft feature တစ်ခုက အလိုအလျောက် ဆုံးဖြတ်ပေးသည်ဟု မရေးရ။

## Official source map

| ID | Official source | Chapter use | Extracted procedure or fact | Planned chapter section |
|---|---|---|---|---|
| `MS-01` | [Create a document in Word](https://support.microsoft.com/en-us/word/training/create-a-document-in-word) | New document နှင့် template မှ document စတင်ခြင်း | Word for Windows desktop တွင် `File > New > Blank document` သို့မဟုတ် template မှ document စနိုင်သည်။ Text, tables နှင့် အခြား content ထည့်နိုင်သည်။ Web/iPhone steps ကွာနိုင်သည်။ | Word procedure; template dependency |
| `MS-02` | [Add a heading in a Word document](https://support.microsoft.com/en-us/word/add-a-heading-in-a-word-document) | Structure နှင့် heading hierarchy | `Home > Styles` မှ built-in heading style သုံးခြင်း။ | Mapping; document structure |
| `MS-03` | [Use the Navigation pane in Word](https://support.microsoft.com/en-us/word/use-the-navigation-pane-in-word) | Structure စစ်ခြင်း၊ section ပြောင်းရွှေ့ခြင်း | `Ctrl + F` သို့မဟုတ် `View > Navigation Pane` ဖြင့် headings ကြည့်နိုင်သည်။ Heading အလိုက် သွားနိုင်ပြီး section များကို drag လုပ်၍ ပြောင်းရွှေ့နိုင်သည်။ Heading များကို table, text box, header/footer ထဲတွင်ထားလျှင် Navigation pane တွင် မပေါ်နိုင်သည်။ | Word procedure; quality check |
| `MS-04` | [Insert a table of contents](https://support.microsoft.com/en-us/word/training/insert-a-table-of-contents) | Future TOC readiness | Automatic TOC သည် heading styles ပေါ်တွင် အခြေခံသည်။ `References > Table of Contents` မှ ထည့်နိုင်ပြီး ပြောင်းလဲမှုများအတွက် `Update Field` သုံးနိုင်သည်။ | Word procedure; quality check |
| `MS-05` | [Customize or create new styles in Word](https://support.microsoft.com/en-us/word/customize-or-create-new-styles) | Repeatable formatting | Built-in style ကို modify လုပ်နိုင်သည်။ `Home` tab ရှိ Styles gallery မှ `Modify` သို့မဟုတ် `Update [Style Name] to Match Selection` သုံးနိုင်သည်။ Style အသစ်ကို `Create a Style` ဖြင့် ဖန်တီးနိုင်သည်။ | Word procedure; Topic 02 dependency |
| `MS-06` | [Make your Word documents accessible to people with disabilities](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities) | Accessibility နှင့် final quality check | Built-in `Title`, `Subtitle`, heading styles နှင့် logical order သုံးရန်။ Table တွင် column headers သုံးရန်။ `Review > Check Accessibility` ဖြင့် Accessibility pane ဖွင့်၍ စစ်နိုင်သည်။ | Quality checklist |
| `MS-07` | [Keyboard shortcuts in Word](https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word) | Topic-specific shortcut quick reference | Word shortcut များကို target environment နှင့်အတူ စစ်ဆေးရန်။ Ribbon command များအတွက် `Alt` သည် version-dependent `Key Tips` ကို ပြသည်။ | Keyboard shortcut section |
| `MS-08` | [Create a template](https://support.microsoft.com/en-us/word/create-a-template) | Topic 02 `.dotx` dependency | Existing document ကို Word template အဖြစ် save/edit/reuse လုပ်သည့် workflow ကို Topic 02 skill မှ ပြန်သုံးမည်။ | Dependency note |

## Claims that must remain project-control guidance

အောက်ပါအချက်များသည် chapter ၏ project-control teaching framework ဖြစ်ပြီး Microsoft Support က Word button/function အဖြစ် တိုက်ရိုက်အတည်ပြုထားသည်ဟု မရေးရ။

- `Fact`, `Request`, `Assumption`, `Risk`, `Issue`, `Decision`, `Action`, `Open question` အမျိုးအစားခွဲခြားခြင်း။
- `Draft`, `For Review`, `Approved`, `For Information`, `Superseded` status vocabulary။
- Source ID, owner, due date နှင့် mapped section ဖြင့် intake register တည်ဆောက်ခြင်း။
- Approval authority နှင့် project decision တာဝန်များ။
- Raw source နှစ်ခု၏ conflicting date ကို `Decision required` အဖြစ် ထားခြင်း။

## Platform notes

- Chapter procedure သည် Word for Windows desktop ကို အဓိက target ထားသည်။
- Microsoft source pages များတွင် Word for Mac နှင့် Word for the web အတွက် behavior ကွာခြားနိုင်ကြောင်း ဖော်ပြထားသည်။
- `Ctrl + F` သည် Word for Windows တွင် Navigation pane ဖွင့်ရန် အသုံးပြုနိုင်သော်လည်း platform/version အလိုက် shortcut behavior ကို reader ၏ visible `Key Tips` နှင့် official shortcut page မှ ပြန်စစ်ရမည်။

## Citation placement plan

- New document နှင့် template မှ start လုပ်သည့် procedure အနီးတွင် `MS-01` link ထည့်မည်။
- Heading styles နှင့် Navigation pane အပိုင်းတွင် `MS-02`, `MS-03` link ထည့်မည်။
- TOC readiness နှင့် update field အပိုင်းတွင် `MS-04` link ထည့်မည်။
- Styles ပြန်အသုံးပြုခြင်း အပိုင်းတွင် `MS-05` link ထည့်မည်။
- Accessibility checklist တွင် `MS-06` link ထည့်မည်။
- Shortcut quick reference တွင် `MS-07` link ထည့်မည်။
- Topic 02 `.dotx` dependency မှာ `MS-08` link ထည့်မည်။
