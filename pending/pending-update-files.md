# Pending Update Files — Microsoft Office to Control Projects with Word

**Repository:** `AungAungEffectiveGroup/microsoft-office-project-control-word`  
**Purpose:** နောက်တစ်ကြိမ် ဆက်လက်လုပ်ဆောင်ရမည့် chapter, template, source, PowerPoint, Skill နှင့် GitHub update များကို Topic အလိုက် မပျောက်အောင် ထိန်းရန်။

## ဒီ folder ကို ဘယ်လိုသုံးမလဲ

1. အရင်ဆုံး သက်ဆိုင်ရာ `pending/topic-XX-*.md` file ကိုဖတ်ပါ။
2. Guide ထဲက `လုပ်ရမည့်အချက်`, `သုံးရမည့် template/source`, `ဖြည့်ရမည့်အချက်` ကို checklist အဖြစ် အသုံးပြုပါ။
3. အလုပ်ပြီးတိုင်း checkbox ကို `[x]` ပြောင်းပြီး file path, source link, revision နဲ့ commit ကို မှတ်ပါ။
4. Chapter အပြည့်မပြီးသေးလျှင် `pending` ထဲမှာ ထားပါ။ Acceptance check ပြီးပြီး GitHub push အောင်မြင်မှသာ `Completed` ဟု ပြောင်းပါ။
5. Template ကို မူရင်း master file အဖြစ် မပြင်ဘဲ new `.docx` ဖြင့် ဖြည့်ပါ။ Template ပြင်ရလျှင် revision အသစ်ဖန်တီးပါ။

## Pending status overview

| Topic | Title | လက်ရှိအခြေအနေ | နောက်တစ်ဆင့် | Main pending file |
|---|---|---|---|---|
| `01` | `Project control: what Word is responsible for` | Completed; maintenance check only | Reference links နှင့် reusable Skill ကိုသာ ပြန်စစ်ရန် | [Topic 01 status](topic-01-status.md) |
| `02` | `Set up a repeatable project document structure` | Plan complete; chapter draft pending | Official source map ပြီးနောက် Myanmar chapter ရေးရန် | [Topic 02 pending guide](topic-02-pending.md) |
| `03` | `Create a clear project brief from raw information` | Chapter draft, source map, worked example နှင့် register template ပြီး; review/layout pending | Chapter review, template integration, A4 page production, Skill update | [Topic 03 pending guide](topic-03-pending.md) |
| `04–29` | Remaining Word project-control topics | Not started | Topic title အတိုင်း plan → sources → chapter → page/PDF → Skill update | [Future Topics index](topic-04-to-29-pending-index.md) |

## Shared files to use

- A4 external PowerPoint template: `templates/Microsoft Office to Control Projects with Word - A4 External Template.pptx`
- Keyboard shortcuts: `Appendices/Keyboard Shortcut Lists.md`
- Myanmar eBook Skill: `skills/dk-big-idea-myanmar-ebook.skill`
- DOTX workflow Skill: `skills/word-dotx-project-template-v0.1.skill`
- DOTX Myanmar workflow: `references/dotx-template-workflow-my.md`
- Topic 03 register template v1.1: `templates/Topic 03 - Project Brief Registers Template v1.1.dotx`
- Topic 03 working template v1.1: `templates/Topic 03 - Project Brief Registers Template v1.1.docx`

## Common completion gate for every Topic

- [ ] Topic title and order match the master list.
- [ ] Official Microsoft sources are recorded in `sources/`.
- [ ] Myanmar chapter uses natural explanatory prose.
- [ ] Technical terms, UI labels, commands, file names, and shortcuts remain English.
- [ ] Chapter contains purpose, Word responsibility, procedure, worked example, quality checklist, shortcut quick reference, and official sources.
- [ ] `Padauk` is used for Myanmar text and `Century Gothic` for English/UI text in page artifacts.
- [ ] `Appendices/Keyboard Shortcut Lists.md` link is present when shortcuts are discussed.
- [ ] TOC/header hyperlink and PDF bookmark work is recorded when PowerPoint/PDF pages are produced.
- [ ] Reusable Skill/package update is recorded when the workflow is generalizable.
- [ ] `manifests/changelog.md` is updated.
- [ ] GitHub commit and push succeed; repository status is clean.

## Do not mark completed when

- A source map exists but the chapter has not been reviewed.
- A `.dotx` file exists but a new `.docx` test document has not been created.
- A chapter draft exists but the A4 page layout has not been checked.
- A document is labelled `Approved` without an identified approver and approval evidence.
