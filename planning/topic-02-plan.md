# Topic 02 Plan — Set up a repeatable project document structure

## Topic identity

- Book: `Microsoft Office to Control Projects with Word`
- Topic number: `02`
- Topic title: `Set up a repeatable project document structure`
- Proposed stable chapter ID: `topic-02-repeatable-project-document-structure`
- Production status: `Planned — source research complete, chapter drafting not started`
- Chapter order: Immediately after Topic 01

Reusable template skill:

- `word-dotx-project-template` — use the packaged skill for the detailed `.dotx` creation, testing, governance, and sharing workflow.
- Packaged skill: [word-dotx-project-template.skill](../../dotx_skill_output/word-dotx-project-template-v0.1/word-dotx-project-template.skill)
- Myanmar workflow reference: [DOTX template workflow](../../word_dotx_project_skill_parent/word-dotx-project-template/references/dotx-template-workflow-my.md)

## Topic purpose

ဒီ Topic မှာ Project team က report, brief, meeting minutes, requirements, action register နဲ့ handover documents တွေကို တစ်ကြိမ်ပြီးတစ်ကြိမ် အစမှ ပြန်မတည်ဆောက်ဘဲ ပြန်လည်အသုံးပြုနိုင်တဲ့ Word document structure တစ်ခု ဘယ်လိုတည်ဆောက်မလဲဆိုတာ ရှင်းပြမယ်။ Structure ဆိုတာ cover page လှပအောင်လုပ်ခြင်းသာ မဟုတ်ဘဲ file purpose, owner, status, headings, styles, standard sections, review fields, output rules နဲ့ template governance တို့ကို တစ်ခုတည်းသော repeatable pattern အဖြစ် သတ်မှတ်ခြင်းဖြစ်ကြောင်း အဓိကထားရေးမယ်။

## Proposed chapter sections

1. **Repeatable structure ဆိုတာဘာလဲ** — document တစ်စောင်ချင်းစီကို မတူညီတဲ့ layout နဲ့ရေးရင် ဖြစ်လာနိုင်တဲ့ search, review, approval နဲ့ handover ပြဿနာများ။
2. **Project document family ကို အရင်ခွဲခြားခြင်း** — `Project Brief`, `Report`, `Meeting Minutes`, `Requirements`, `Action Register`, `Handover` တို့အတွက် common core နဲ့ document-specific sections ခွဲခြားခြင်း။
3. **Document control block** — `Document title`, `Document ID`, `Status`, `Revision`, `Owner`, `Reviewer`, `Approver`, `Issue date`, `Confidentiality` စတဲ့ field များကို သတ်မှတ်ခြင်း။
4. **Heading hierarchy and styles** — `Title`, `Heading 1`, `Heading 2`, `Heading 3`, `Normal`, `List`, `Caption`, `Table Text` စတဲ့ style system တစ်ခုထားခြင်း။
5. **Standard section order** — `Purpose`, `Scope`, `Inputs`, `Deliverables`, `Responsibilities`, `Assumptions`, `Constraints`, `Risks`, `Decisions`, `Approval`, `Appendices` စတဲ့ repeatable order။
6. **Word template ဖန်တီးခြင်း** — existing document သို့မဟုတ် blank document ကနေ `.dotx` template အဖြစ် save, update, reuse လုပ်ခြင်း။ Macro မလိုလျှင် `.dotx` ကိုဦးစားပေးပြီး macro ပါမှ `.dotm` သုံးခြင်း။
7. **Reusable content** — standard warning, approval statement, document-control table, footer text, issue note စတာတွေကို `Quick Parts`/`AutoText`/Building Blocks နဲ့ ပြန်သုံးနိုင်အောင် စီမံခြင်း။
8. **Template governance** — `Template Owner`, change request, template version, approved template location, `For Review`/`Approved` status နဲ့ obsolete template ကို `Superseded` သတ်မှတ်ခြင်း။
9. **Practical build example** — Project Brief template တစ်ခုကို blank page ကနေ structure ချပြီး `.dotx` အဖြစ် သိမ်းခြင်း။
10. **Quality checklist** — structure, styles, fields, status, links, accessibility, template file type, test document နဲ့ clean-start test။
11. **Keyboard shortcut quick reference** — Topic-specific shortcuts အကျဉ်းချုပ်နှင့် [Keyboard Shortcut Lists Appendix](../Appendices/Keyboard%20Shortcut%20Lists.md) link။

## Proposed repeatable template skeleton

```text
Document Control
  - Document title
  - Document ID
  - Status
  - Revision
  - Owner / Reviewer / Approver
  - Issue date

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

ဒီ skeleton ကို Document အမျိုးအစားတိုင်းမှာ မပြောင်းမလဲကူးယူမယ့် rigid form အဖြစ် မသတ်မှတ်ဘဲ common structure အဖြစ် သုံးမယ်။ Document ရဲ့ရည်ရွယ်ချက်နဲ့ audience အလိုက် section တချို့ကို ထည့်/ဖယ်နိုင်ပေမယ့် heading names, status vocabulary, control fields နဲ့ approval evidence ကို မတူညီအောင် မရေးဘဲ controlled vocabulary သုံးမယ်။

## Official sources to use

1. **Create a template** — https://support.microsoft.com/en-us/word/create-a-template
   - Save an existing document as a Word Template.
   - Windows `File > Save As > Word Template` workflow.
   - `.dotx` versus macro-enabled `.dotm` decision.
   - Edit a template and use it to create a new document.
2. **Customize or create new styles in Word** — https://support.microsoft.com/en-us/word/customize-or-create-new-styles
   - Modify built-in styles.
   - Create a new style from formatted text.
   - Make a style available to future documents based on the template.
3. **Use Quick Parts and AutoText in Word and Outlook** — https://support.microsoft.com/en-us/word/use-quick-parts-and-autotext-in-word-and-outlook
   - Reuse standard text, graphics, document properties, and fields.
   - Create, insert, update, rename, and delete Building Blocks.
4. **Add a heading in a Word document** — https://support.microsoft.com/en-us/word/add-a-heading-in-a-word-document
   - Use built-in heading styles and maintain document hierarchy.
5. **Insert a header or footer** — https://support.microsoft.com/en-us/word/training/insert-a-header-or-footer
   - Reserved for structure decisions that connect to Topic 07; cite only the parts needed for the reusable template shell.
6. **Use versioning with Word** — https://support.microsoft.com/en-us/word/use-versioning-with-word
   - Apply the existing project-control rule for template version and approved master location.
7. **Make your Word documents accessible** — https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities
   - Built-in title and heading styles, meaningful hyperlinks, table structure, and Accessibility Checker.
8. **Keyboard shortcuts in Word** — https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word
   - Source for Topic 02 quick reference and the shared Appendix.

## Drafting decisions

- Write in natural Myanmar prose; preserve English file types, UI labels, commands, template names, status values, and keyboard shortcuts.
- Explain the difference between a reusable **template** (`.dotx`) and a working **document** (`.docx`). A template is a starting structure; it is not automatically an Approved project record.
- Explain that styles control structure and navigation, while direct formatting alone does not create a reliable hierarchy.
- Use a Project Brief example so the reader can see the relationship among document control, headings, repeated sections, review, and issue status.
- Do not duplicate the complete shortcut catalog in the chapter. Keep only a short quick-reference table and link to the Appendix.
- Do not pull Topic 07 header/footer procedures or Topic 18 full template-team governance into this chapter; mention the dependency and keep Topic 02 focused on the repeatable structure foundation.

## Quality and acceptance checks

- The chapter clearly distinguishes `template`, `document structure`, `styles`, `Quick Parts`, and `version control`.
- Every procedure uses exact English UI labels and states whether it applies to Word for Windows, Mac, or web.
- The sample structure can be reused for at least three document types without changing the control vocabulary.
- The `.dotx`/`.dotm` distinction is accurate and no macro is implied when none is needed.
- The chapter links to the shared Keyboard Shortcut Appendix.
- Official Microsoft URLs remain clickable and are listed in the Topic 02 source map.
- The chapter includes a test step: create a new document from the template and verify that styles, fields, sections, and status controls behave as intended.
- The final chapter will be added topic by topic, then the Skill package and GitHub repository will be updated with a new commit.
- The reusable `word-dotx-project-template` skill is packaged separately so future Word project-template tasks can reuse the same process without copying Topic 02 prose.
