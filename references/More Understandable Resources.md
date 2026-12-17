# More Understandable Resources — Permission & Access

ဒီ Resource က Word Document ကို လူအများနဲ့ မျှဝေတဲ့အခါ `Viewer`, `Commenter`, `Editor`, `Co-authoring`, `Version history` ဆိုတဲ့ စကားလုံးတွေကို မသိသေးတဲ့သူတွေအတွက် ရေးထားတာပါ။ Platform တစ်ခုကို ရွေးတဲ့အခါ “ဖိုင်ကို share လို့ရသလား” ဆိုတာတစ်ခုတည်းမကြည့်ဘဲ ဘယ်သူက ဖတ်နိုင်မလဲ၊ ဘယ်သူက Comment ထည့်နိုင်မလဲ၊ ဘယ်သူက ပြင်နိုင်မလဲ၊ ပြန်ရှာနိုင်တဲ့ version history ရှိမရှိကိုပါ ကြည့်ရပါမယ်။

## အရင်ဆုံး ဒီစကားလုံးတွေကို ခွဲသိပါ

**Viewer** ဆိုတာ ဖိုင်ကို ဖတ်နိုင်ပေမယ့် ပြင်ဆင်လို့မရတဲ့ Permission ဖြစ်ပါတယ်။ **Commenter** ဆိုတာ ဖိုင်ကို ပြင်ဆင်မယ့်အစား Comment သို့မဟုတ် Suggestion ထည့်နိုင်တဲ့ Permission ဖြစ်ပါတယ်။ **Editor** ဆိုတာ ဖိုင်ရဲ့အကြောင်းအရာကို ပြင်နိုင်တဲ့ Permission ဖြစ်ပါတယ်။ Editor Permission ပေးမယ်ဆိုရင် Final document မဖြစ်သေးတဲ့ Draft နဲ့ Review document တွေမှာပဲ သုံးသင့်ပါတယ်။

**Co-authoring** ဆိုတာ လူအများက Document တစ်ခုတည်းကို တစ်ချိန်တည်းမှာ ပြင်ဆင်နိုင်ပြီး အခြားသူတွေရဲ့ ပြင်ဆင်မှုကိုလည်း အချိန်နှင့်တပြေးညီ မြင်နိုင်တဲ့ လုပ်ဆောင်ချက်ပါ။ **Version history** ဆိုတာ အရင်သိမ်းခဲ့တဲ့ version တွေကို ပြန်ကြည့်နိုင်တဲ့ မှတ်တမ်းပါ။ Co-authoring ရှိတာနဲ့ Version history ရှိတာဟာ တူညီတဲ့အရာ မဟုတ်ပါဘူး။

## Platform တစ်ခုချင်းစီ ဘာလုပ်ပေးနိုင်သလဲ

| Storage / Platform | Permission | Word native co-authoring | Version control | သင့်တော်တဲ့အသုံးပြုပုံ |
|---|---|---|---|---|
| OneDrive | Viewer, Commenter, Editor အမျိုးအစားနဲ့ Share လုပ်နိုင် | Microsoft Word နဲ့ တိုက်ရိုက် support | Word/Microsoft 365 versioning အသုံးပြုနိုင် | ကိုယ်ပိုင် Project Document နဲ့ small team |
| SharePoint | Site, Library, folder, file အဆင့် permission များ | Microsoft Word နဲ့ တိုက်ရိုက် support | Library versioning နဲ့ team control | Organization, department, Project document library |
| Microsoft Teams | Teams ထဲက file တွေက SharePoint မှာ သိမ်းထားတာဖြစ်လို့ SharePoint access model သုံး | Microsoft 365 co-authoring support | SharePoint library ပေါ်မူတည် | Team conversation နဲ့ document ကို တွဲစီမံခြင်း |
| Google Drive | Viewer, Commenter, Editor, Restricted, link sharing | Google Drive ရဲ့ Office editing နည်းလမ်းများ ရှိပေမယ့် Microsoft Word native co-authoring အဖြစ် မယူဆရ | Google Drive ရဲ့ file activity/version behavior သုံး | Google ecosystem ထဲမှာ Office file ကို share, comment, sync လုပ်ခြင်း |
| Local computer / USB | ဖိုင်ပိုင်ရှင်ကပဲ အဓိကထိန်းချုပ် | Shared live co-authoring မရှိ | Manual file copies, backup, naming လိုအပ် | Draft ရေးခြင်း၊ Offline work၊ Temporary copy |

Microsoft ရဲ့ official guidance အရ Word Document ကို OneDrive သို့မဟုတ် SharePoint မှာ သိမ်းထားတဲ့အခါ Word native co-authoring ကို အသုံးပြုနိုင်ပါတယ်။ Microsoft က Google Drive ထဲမှာ သိမ်းထားတဲ့ Document တွေအတွက် native co-authoring ကို support မလုပ်ဘူးလို့လည်း တိတိကျကျ ဖော်ပြထားပါတယ်။ [1] [2]

Google Drive ရဲ့ official guidance အရ Google Drive ထဲကို `.docx` ဖိုင်တင်ပြီး ဖိုင်ကို Google Docs, Sheets, Slides ရဲ့ web environment ကနေ edit, comment, collaborate လုပ်နိုင်ပါတယ်။ Drive for desktop ကို သုံးရင် Office file ကို computer ထဲမှာ ဖွင့်ပြီး Google Drive နဲ့ sync လုပ်နိုင်ပါတယ်။ ဒီလုပ်ဆောင်ချက်တွေက Google Drive ရဲ့ sharing and sync workflow ဖြစ်ပြီး Microsoft Word ရဲ့ OneDrive/SharePoint versioning workflow နဲ့ အဓိပ္ပာယ်တူတယ်လို့ မရေးသင့်ပါဘူး။ [3]

## Project control အတွက် ဘယ်ဟာကို ရွေးမလဲ

Project team အားလုံးက Microsoft 365 သုံးနေပြီး Word ရဲ့ `Track Changes`, `Comments`, `AutoSave`, `Version history`, `Co-authoring` နဲ့ `Share` ကို တစ်ခုတည်းသော workflow အဖြစ် သုံးချင်တယ်ဆိုရင် OneDrive သို့မဟုတ် SharePoint ကို ဦးစားပေးပါ။ Organization အဆင့် Document Library, inherited permissions, department access နဲ့ Project folder control လိုအပ်ရင် SharePoint က ပိုသင့်တော်ပါတယ်။ ကိုယ်ပိုင်စာရွက်စာတမ်း သို့မဟုတ် small team တစ်ခုအတွက်ဆို OneDrive က ပိုရိုးရှင်းပါတယ်။

Project team က Google Workspace ကို အဓိကသုံးပြီး `.docx` ဖိုင်တွေကို Google Drive မှာပဲ သိမ်းချင်တယ်ဆိုရင် Google Drive ကို သုံးနိုင်ပါတယ်။ ဒါပေမယ့် “Google Drive မှာ share လုပ်ထားတာကြောင့် Word native co-authoring နဲ့ versioning အားလုံးတူတူရမယ်” လို့ မယူဆပါနဲ့။ Final Word file ကို ဘယ် Application နဲ့ ပြင်မလဲ၊ change review ကို ဘယ်မှာ လုပ်မလဲ၊ approved copy ကို ဘယ်လိုသတ်မှတ်မလဲဆိုတာ အရင်ဆုံးရေးသားသတ်မှတ်ထားပါ။

အရေးကြီးတဲ့ Project Document တွေအတွက် Platform နှစ်ခုကို တစ်ပြိုင်တည်း Master အဖြစ် မထားသင့်ပါဘူး။ ဥပမာ Master Word file ကို SharePoint မှာထားပြီး Google Drive ကို review copy အဖြစ် သုံးမယ်ဆိုရင် ဘယ်ဖိုင်က Master လဲ၊ ဘယ်ဖိုင်က For Review လဲ၊ Approved PDF ကို ဘယ်နေရာမှာ ထားမလဲဆိုတာကို Document Control အပိုင်းမှာ ရေးထားပါ။

## Beginner အတွက် လက်တွေ့ Permission နမူနာ

### နမူနာ ၁ — Project Brief ကို Client ဆီပို့ခြင်း

Project Brief က Draft ဖြစ်နေသေးရင် Client ကို `Commenter` သို့မဟုတ် Review link ပေးပါ။ Client ကို `Editor` ပေးမယ်ဆိုရင် သူ့ပြင်ဆင်မှုတွေက Master document ထဲကို တိုက်ရိုက်ဝင်လာနိုင်တာကြောင့် Project team ရဲ့ Review rule နဲ့ ကိုက်ညီမှုရှိမရှိ စစ်ပါ။ Final approval မရသေးခင် `Approved` လို့ မသတ်မှတ်ပါနဲ့။

### နမူနာ ၂ — Meeting Minutes ကို အဖွဲ့လိုက်ပြင်ခြင်း

Meeting Minutes ကို အစည်းအဝေးပြီးတဲ့နောက် team members တွေက တစ်ချိန်တည်း ပြင်ဆင်ဖို့လိုရင် OneDrive သို့မဟုတ် SharePoint ထဲက `.docx` ဖိုင်ကို အသုံးပြုပါ။ ပြင်ဆင်ချက်ကို အထောက်အထားနဲ့ ပြန်စစ်ချင်ရင် Word ထဲမှာ `Track Changes` ဖွင့်ထားပါ။ Google Drive သုံးမယ်ဆိုရင် Google Drive permission ကို သီးခြားစစ်ပြီး Word file ကို ဘယ်လို edit လုပ်မလဲဆိုတာ team rule ထဲမှာ ရေးပါ။

### နမူနာ ၃ — Handover Document ကို ဖတ်ရန်ပေးခြင်း

Handover Document က Approved ဖြစ်ပြီးသားဆိုရင် လူအများကို `Viewer` Permission ပေးပါ။ ပြင်ဆင်ခွင့် မလိုတဲ့ Final PDF ကို share လုပ်တာက Master Word file ကို Editor Permission ပေးတာထက် ပိုလုံခြုံပါတယ်။ Word source file ကိုတော့ Document Controller သို့မဟုတ် သတ်မှတ်ထားတဲ့ Owner တွေထံမှာပဲ ထားပါ။

## မျှဝေမီ စစ်ရမယ့် မေးခွန်း ၇ ခု

1. ဒီဖိုင်က Draft လား၊ For Review လား၊ Approved လား။
2. လက်ရှိ Master file က ဘယ်နေရာမှာရှိသလဲ။
3. လက်ခံသူက ဖတ်ရုံလား၊ Comment ထည့်ရုံလား၊ ပြင်ဆင်ခွင့်လိုသလား။
4. `Editor` Permission ပေးလိုက်ရင် သူက အခြားသူတွေကို ပြန် Share လုပ်နိုင်မလား။
5. Review ပြီးတဲ့နောက် Change နဲ့ Comment တွေကို ဘယ်သူက close လုပ်မလဲ။
6. Previous version ကို ပြန်ယူဖို့ လိုလာရင် ဘယ် Platform ရဲ့ version history ကို သုံးမလဲ။
7. Final Word file နဲ့ Approved PDF ကို ဘယ်နေရာမှာ သိမ်းမလဲ။

## Official resources

[1]: https://support.microsoft.com/en-us/sharepoint/get-started-with-sharepoint/document-collaboration-and-co-authoring "Microsoft: Document collaboration and co-authoring"
[2]: https://support.microsoft.com/en-us/word/manage-access-to-your-word-documents "Microsoft: Manage access to your Word documents"
[3]: https://support.google.com/drive/answer/9406611?hl=en "Google Drive: Work with Microsoft Office files"
[4]: https://support.google.com/drive/answer/7166529?hl=en&co=GENIE.Platform%3DDesktop "Google Drive: Share and manage access to files and folders"
[5]: https://support.microsoft.com/en-us/word/use-versioning-with-word "Microsoft: Use versioning with Word"
