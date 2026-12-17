# Topic 02 — Pending update guide

**Title:** `Set up a repeatable project document structure`  
**Stable ID:** `topic-02-repeatable-project-document-structure`  
**Status:** Production plan complete; Myanmar chapter drafting pending.

## Read first

- Plan: `planning/topic-02-plan.md`
- DOTX Skill: `skills/word-dotx-project-template-v0.1.skill`
- Myanmar DOTX workflow: `references/dotx-template-workflow-my.md`
- Keyboard shortcuts: `Appendices/Keyboard Shortcut Lists.md`
- A4 template: `templates/Microsoft Office to Control Projects with Word - A4 External Template.pptx`

## လုပ်ရမည့်အချက်

- [ ] Official Microsoft source map ကို `sources/topic-02-source-map.md` အဖြစ် ဖန်တီးပါ။
- [ ] Myanmar chapter ကို `chapters/topic-02-repeatable-project-document-structure.md` အဖြစ် ရေးပါ။
- [ ] `Document Control`, styles, heading hierarchy, common section order, `.dotx`/`.dotm`, `Quick Parts`, governance နှင့် clean-start test ကို chapter ထဲ ထည့်ပါ။
- [ ] `Project Brief`, `Report`, `Meeting Minutes`, `Requirements`, `Action Register`, `Handover` တို့၏ common core နှင့် document-specific sections ကို ခွဲပြပါ။
- [ ] Project Brief template ကို blank document မှ `.dotx` အဖြစ် ဖန်တီးပြီး new `.docx` test document ထုတ်သည့် worked example ထည့်ပါ။
- [ ] Topic-specific keyboard shortcuts အကျဉ်းချုပ်နှင့် shared Appendix link ထည့်ပါ။
- [ ] `manifests/changelog.md` update လုပ်ပြီး source/chapter/template quality checks ပြီးမှ commit/push လုပ်ပါ။

## သုံးရမည့် template နှင့် files

Topic 02 အတွက် `word-dotx-project-template` Skill ကို အခြေခံ template workflow အဖြစ်သုံးပါ။ Actual Word template မတည်ဆောက်ရသေးလျှင် `Project_Brief_Template_v1.0.dotx` ကို ဒီ pending stage မှာ design target အဖြစ် သတ်မှတ်ပြီး test file ကို `Template_Test_Project_Brief.docx` ဟု သိမ်းပါ။

အသုံးပြုရမည့် common skeleton သည်—

```text
Document Control
Purpose
Scope
Inputs and references
Deliverables
Roles and responsibilities
Assumptions and constraints
Risks and issues
Decisions and actions
Approval
Appendix A — Supporting evidence
```

## ဖြည့်ရမည့်အချက် guide

| Area | ဖြည့်ရမည့်အချက် |
|---|---|
| Document Control | Title, ID, Status, Revision, Owner, Reviewer, Approver, Issue date |
| Styles | `Title`, `Heading 1`, `Heading 2`, `Heading 3`, `Normal`, `List Paragraph`, `Caption`, table text |
| Section order | Common sections နှင့် document-specific sections ခွဲခြားထားခြင်း |
| Template | `.dotx` အဖြစ် save လုပ်ခြင်း၊ macro မရှိလျှင် `.dotm` မသုံးခြင်း |
| Reusable content | `Quick Parts`, `AutoText`, Building Blocks သုံးသင့်သည့် standard wording/table |
| Governance | Template Owner, Master location, `For Review`, `Approved`, `Superseded`, change request |
| Testing | Template မှ new `.docx` ဖန်တီးပြီး headings, fields, tables, page breaks, accessibility စစ်ခြင်း |

## Acceptance gate

Chapter သည် template creation instruction တစ်ခုတည်း မဖြစ်ရပါ။ Project team က document family, control fields, style hierarchy, section order, governance နှင့် test document ကို ပြန်အသုံးပြုနိုင်ကြောင်း worked example ဖြင့် ပြရမည်။
