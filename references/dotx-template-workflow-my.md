# Word `.dotx` Project Template Workflow — Myanmar Reference

ဒီ Reference က `Project Brief`, `Report`, `Meeting Minutes`, `Requirements`, `Action Register`, `Handover` စတဲ့ Project Document တွေအတွက် ပြန်လည်အသုံးပြုနိုင်တဲ့ Word `.dotx` Template ဖန်တီးနည်းကို အဆင့်လိုက် ရှင်းပြထားတာပါ။ `.dotx` က စာရွက်တစ်စောင်ရဲ့ final content မဟုတ်ဘဲ နောက်ထပ် `.docx` Document အသစ်တွေကို တစ်ပုံစံတည်း စတင်နိုင်အောင် ပြင်ဆင်ထားတဲ့ controlled starting structure ဖြစ်ပါတယ်။

## ၁။ `.dotx` နဲ့ `.docx` ကို အရင်ခွဲသိပါ

- `.docx` — Project content ရေးသားပြီး review, approval, issue လုပ်မယ့် working document ဖြစ်ပါတယ်။
- `.dotx` — Structure, Styles, standard sections, placeholders, fields, reusable content စတာတွေကို သိမ်းထားတဲ့ reusable template ဖြစ်ပါတယ်။
- `.dotm` — VBA macros ပါတဲ့ macro-enabled template ဖြစ်ပါတယ်။ Macro မလိုရင် `.dotm` မသုံးပါနဲ့။

Template ကို ဖွင့်ပြီး content တိုက်ရိုက်ပြင်တာထက် Template ကနေ Document အသစ်ဖန်တီးပြီး အဲဒီ `.docx` ထဲမှာ Project information ထည့်ရေးရပါမယ်။

## ၂။ Template မတည်ဆောက်မီ ဆုံးဖြတ်ရမယ့်အချက်များ

Template မတည်ဆောက်ခင် အောက်ပါအချက်တွေကို ရေးမှတ်ထားပါ။

1. Document family — `Project Brief`, `Report`, `Meeting Minutes`, `Requirements`, `Handover` စသည်။
2. Template name — ဥပမာ `Project_Brief_Template_v1.0`။
3. Template owner — Template structure ကို ထိန်းသိမ်းမယ့်သူ။
4. Intended users — ဘယ် Project team က အသုံးပြုမလဲ။
5. Approved storage — OneDrive/SharePoint `Master` location သို့မဟုတ် သတ်မှတ်ထားတဲ့ template library။
6. Status vocabulary — `Draft`, `For Review`, `Approved`, `For Information`, `Superseded`။
7. Document control fields — `Document ID`, `Revision`, `Owner`, `Reviewer`, `Approver`, `Issue date`။
8. Style system — `Title`, `Heading 1`, `Heading 2`, `Heading 3`, `Normal`, `Caption`, `List Paragraph`။

## ၃။ Working source document ဖန်တီးပါ

1. Word ကိုဖွင့်ပြီး `Blank document` သို့မဟုတ် ကောင်းမွန်စွာဖွဲ့စည်းထားတဲ့ existing document တစ်ခုကိုဖွင့်ပါ။
2. လက်ရှိ Project record ကို မထိခိုက်စေရန် `File > Save As` ကနေ working copy တစ်ခုဖန်တီးပါ။
3. ဥပမာ file name ကို `Topic02_Project_Brief_Template_Working.docx` လို့သတ်မှတ်ပါ။
4. Working source ထဲက Project-specific client name, dates, confidential figures, real decisions, comments, tracked changes နဲ့ evidence တွေကို ဖယ်ရှားပါ။
5. ပြန်သုံးမယ့် structure, labels, styles, approved boilerplate နဲ့ placeholder guidance တွေကိုပဲ ထားပါ။

## ၄။ Document Control block ထည့်ပါ

Document ရဲ့ အစပိုင်းမှာ Table တစ်ခုထည့်ပြီး အောက်ပါ field တွေကို တစ်သမတ်တည်း သုံးပါ။

| Field | ရည်ရွယ်ချက် |
|---|---|
| `Document title` | Document ရဲ့ အဓိကအမည် |
| `Document ID` | Unique identifier |
| `Status` | `Draft`, `For Review`, `Approved` စသည် |
| `Revision` | Template သို့မဟုတ် Document revision |
| `Owner` | Content ကို တာဝန်ယူသူ |
| `Reviewer` | Review လုပ်သူ |
| `Approver` | အတည်ပြုသူ |
| `Issue date` | ထုတ်ပေးတဲ့နေ့ |
| `Confidentiality` | Access/control လိုအပ်ချက် |

`Status`, `Stage`, `Document Status` လို့ နာမည်မတူအောင် မသုံးပါနဲ့။ Project team အားလုံးအတွက် controlled vocabulary တစ်ခု သတ်မှတ်ပြီး အဲဒါကိုပဲ ထပ်ခါတလဲလဲ သုံးပါ။

## ၅။ Common section order သတ်မှတ်ပါ

Project Document မျိုးစုံမှာ အောက်ပါ common section order ကို အခြေခံနိုင်ပါတယ်။ Document အမျိုးအစားအလိုက် section တချို့ကို ထည့်/ဖယ်နိုင်ပေမယ့် အဓိကခေါင်းစဉ်နာမည်နဲ့ အစီအစဉ်ကို တစ်သမတ်တည်း ထားပါ။

```text
Document Control
1. Purpose
2. Scope
3. Inputs and references
4. Deliverables
5. Roles and responsibilities
6. Assumptions and constraints
7. Risks and issues
8. Decisions and actions
9. Approval
Appendix A — Supporting evidence
```

ဒီ Structure ကို rigid form တစ်ခုအဖြစ် မသုံးဘဲ repeatable foundation အဖြစ် သုံးပါ။ ဥပမာ `Meeting Minutes` မှာ `Agenda`, `Attendees`, `Decisions`, `Actions` ကို ထည့်နိုင်ပြီး `Project Brief` မှာ `Scope`, `Deliverables`, `Constraints` ကို ဦးစားပေးနိုင်ပါတယ်။

## ၆။ Styles နဲ့ Heading hierarchy ပြင်ဆင်ပါ

1. `Home` tab ထဲက `Styles` gallery ကို စစ်ပါ။
2. `Title`, `Heading 1`, `Heading 2`, `Heading 3`, `Normal`, `List Paragraph`, `Caption` စတဲ့ Built-in Styles ကို အသုံးပြုပါ။
3. Myanmar text ကို `Padauk`၊ English/UI/technical terms ကို `Century Gothic` သတ်မှတ်ပါ။ Mixed paragraph တွေမှာ text run အလိုက် font စစ်ပါ။
4. Heading တစ်ခုကို Bold နဲ့ Font size ကြီးအောင်လုပ်ရုံနဲ့ Heading hierarchy မဖြစ်ပါဘူး။ Built-in `Heading Styles` သတ်မှတ်မှ `Navigation Pane`, `Table of Contents`, Accessibility နဲ့ document structure အလုပ်လုပ်နိုင်ပါတယ်။
5. Existing style ကို ပြင်မယ်ဆိုရင် `Home > Styles` မှာ Style ကို right-click လုပ်ပြီး `Modify` ကိုရွေးပါ။
6. Formatted text ကနေ style အသစ်လုပ်မယ်ဆိုရင် text ကို select လုပ်ပြီး `Styles > Create a Style` ကို အသုံးပြုပါ။
7. `View > Navigation Pane` မှာ headings တွေ အဆင့်မှန်မှန်ပေါ်မပေါ် စစ်ပါ။

## ၇။ Reusable content ထည့်ပါ

Standard warning, approval statement, document-control table, issue note, scope wording, confidentiality note စတာတွေကို အမြဲပြန်သုံးရမယ်ဆိုရင် `Quick Parts` သုံးနိုင်ပါတယ်။

1. ပြန်သုံးမယ့် စာသား/ပုံ/Table ကို select လုပ်ပါ။
2. `Insert > Quick Parts > Save Selection to Quick Part Gallery` ကိုရွေးပါ။
3. Building Block name, category, description သတ်မှတ်ပါ။
4. ပြန်ထည့်လိုတဲ့နေရာမှာ `Insert > Quick Parts` ကနေ ရွေးပါ။
5. Content ပြောင်းလဲသွားရင် `Building Blocks Organizer` ကနေ စစ်ပြီး update/replace လုပ်ပါ။

Quick Part ထဲမှာ အမြဲပြောင်းလဲနေတဲ့ Project data တွေကို မထည့်ပါနဲ့။ အဲဒီလိုထည့်ထားရင် Template အသစ်တွေမှာ အဟောင်း data ကျန်နိုင်ပါတယ်။

## ၈။ `.dotx` အဖြစ် Save လုပ်ပါ — Word for Windows

1. `File > Save As` ကိုရွေးပါ။
2. Word က cloud/recent view ဖွင့်ထားရင် `This PC` ကိုရွေးပါ။
3. File name ကို `Project_Brief_Template_v1.0` လို controlled name ပေးပါ။
4. `Save as type` ထဲမှာ `Word Template (*.dotx)` ကိုရွေးပါ။
5. `Save` ကိုနှိပ်ပါ။
6. Approved template location သို့မဟုတ် `Custom Office Templates` folder ထဲမှာ မှန်ကန်စွာ သိမ်းထားတာ စစ်ပါ။
7. VBA macro တကယ်ပါမှ `Word Macro-Enabled Template (*.dotm)` ကိုရွေးပြီး Macro owner, security review နဲ့ change control ကို မှတ်တမ်းတင်ပါ။

`.docx` ကို `.dotx` လို့နာမည်ပြောင်းရုံနဲ့ Template မဖြစ်ပါဘူး။ Word ရဲ့ `Save as type` မှာ `Word Template (*.dotx)` ကို ရွေးပြီး Save လုပ်ရပါမယ်။

## ၉။ Template ကနေ `.docx` အသစ်ဖန်တီးပါ

1. `File > New > Personal` သို့မဟုတ် Word version အလိုက် `File > New > Custom` ကိုရွေးပါ။
2. Project template ကိုရွေးပါ။
3. Word က Template ကို တိုက်ရိုက်ပြင်ဖို့ မဖွင့်ဘဲ Document အသစ်ဖန်တီးပေးတာ စစ်ပါ။
4. Document Control fields ထဲမှာ sample data ထည့်ပါ။
5. Common sections အနည်းဆုံး သုံးခုမှာ sample content ထည့်ပါ။
6. Styles, `Navigation Pane`, TOC readiness, tables, fields, Quick Parts, page breaks နဲ့ header/footer behavior ကို စစ်ပါ။
7. Test file ကို `Template_Test_Project_Brief.docx` လို့ သီးခြား Save လုပ်ပါ။
8. Test ပြီးရင် အဲဒီဖိုင်ကို project evidence အဖြစ် မလိုအပ်ပါက ဖယ်ရှားပါ။

## ၁၀။ Template release checklist

- File type က အမှန်တကယ် `.dotx` ဖြစ်ပါသလား။ Macro ပါမှသာ `.dotm` ဖြစ်ပါသလား။
- Project-specific confidential content မကျန်တော့ဘူးလား။
- Comments, `Track Changes`, hidden text, old client names, old dates မကျန်ဘူးလား။
- `Document Control` labels နဲ့ status vocabulary တစ်သမတ်တည်း ဖြစ်ပါသလား။
- `Heading Styles` တွေက `Navigation Pane` ထဲမှာ အဆင့်မှန်ပါသလား။
- `Table of Contents` အတွက် headings တွေ အသုံးပြုနိုင်ပါသလား။
- `Padauk` နဲ့ `Century Gothic` font rules မှန်ပါသလား။
- Quick Parts/Building Blocks တွေ insert လုပ်လို့ရပါသလား။
- Template ကနေ အသစ်ဖန်တီးတဲ့ `.docx` ကို ပုံမှန် Save လုပ်လို့ရပါသလား။
- `Accessibility Checker` မှာ အရေးကြီးတဲ့ issue မကျန်ပါသလား။
- Template owner, approved location, revision, status နဲ့ change-control path သတ်မှတ်ထားပါသလား။

## ၁၁။ Governance နှင့် Share permission

Template Master ကို OneDrive သို့မဟုတ် SharePoint မှာ ထားရင် Microsoft-native Word collaboration နဲ့ version history ကို ပိုမိုကောင်းမွန်စွာ ထိန်းချုပ်နိုင်ပါတယ်။ Google Drive မှာ `.docx` ကို store/share/edit လုပ်နိုင်ပေမယ့် Microsoft က Google Drive storage ပေါ်ရှိ Word documents အတွက် native co-authoring ကို support မလုပ်ပါဘူး။

- Template owner — `Editor`
- Template reviewers — `Commenter` သို့မဟုတ် controlled `Editor`
- Released template users — လိုအပ်သလောက် `Viewer` သို့မဟုတ် controlled `Editor`
- Released status — `Approved`
- ပြင်ဆင်နေတဲ့ version — `For Review`
- အသုံးမပြုတော့တဲ့ version — `Superseded`

Template revision နဲ့ Project Document revision ကို သီးခြားထားပါ။ `Project_Brief_Template_v1.0` ကနေ ဖန်တီးထားတဲ့ Project Document ရဲ့ content ပြောင်းတာနဲ့ Template revision `v1.1` ဖြစ်သွားတာ မဟုတ်ပါဘူး။

## Official sources

- [Create a template](https://support.microsoft.com/en-us/word/create-a-template)
- [Customize or create new styles in Word](https://support.microsoft.com/en-us/word/customize-or-create-new-styles)
- [Use Quick Parts and AutoText in Word and Outlook](https://support.microsoft.com/en-us/word/use-quick-parts-and-autotext-in-word-and-outlook)
- [Add a heading in a Word document](https://support.microsoft.com/en-us/word/add-a-heading-in-a-word-document)
- [Make your Word documents accessible](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities)
- [Keyboard shortcuts in Word](https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word)
- [Document collaboration and co-authoring](https://support.microsoft.com/en-us/sharepoint/get-started-with-sharepoint/document-collaboration-and-co-authoring)
