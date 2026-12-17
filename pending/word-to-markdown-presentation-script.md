# Presentation Script — Word Updated Resource Files to Markdown

**Presentation title:** `From MS Word to GitHub Markdown`  
**Subtitle:** Updated Resource Files, Pandoc conversion, and Git workflow  
**Audience:** Microsoft Office project-control document writers and GitHub contributors  
**Recommended length:** 10 slides  
**Visual base:** A4 external PowerPoint template; white page, dark navy headings, muted-gold rule/accent, `Padauk` Myanmar text, `Century Gothic` English/UI text  
**Primary source:** [Word-to-Markdown Updated Resource Report](word-to-markdown-updated-resource-report.md)

## Presentation-wide delivery rules

- Slide text ကို paragraph အရှည်ကြီး မထည့်ဘဲ တစ် slide တွင် အဓိက idea တစ်ခုသာ ထားပါ။
- On-slide technical terms, UI labels, commands, file names, status values နှင့် shortcuts ကို English အတိုင်းထားပါ။
- Speaker script တွင် မြန်မာလို ရှင်းပြပြီး command များကို code style ဖြင့် ဖတ်ပါ။
- Each slide footer တွင် source/report reference သို့မဟုတ် `Microsoft Office to Control Projects with Word` book label ထည့်ပါ။
- `Padauk` ကို Myanmar runs တွင်၊ `Century Gothic` ကို English/UI/technical runs တွင် သတ်မှတ်ပါ။
- Slide တိုင်း၏ topic/header ကို TOC သို့မဟုတ် section target သို့ hyperlink ချိတ်ရန် page-production stage တွင် သတ်မှတ်ပါ။

---

## Slide 1 — Word file ကနေ GitHub Markdown အထိ

**Slide purpose:** Presentation ရဲ့ အဓိက workflow ကို ချက်ချင်းပြရန်။

**On-slide text:**

```text
MS Word → Markdown → Git diff → Git commit → GitHub
```

`Word = visual document`  
`Markdown = version-controlled resource`

**Speaker script:**

ဒီ presentation မှာ MS Word နဲ့ ဖြည့်ထားတဲ့ Updated Resource Files တွေကို GitHub မှာ version-control လုပ်နိုင်တဲ့ Markdown အဖြစ် ဘယ်လိုပြောင်းမလဲဆိုတာ ပြပါမယ်။ Word ကို `.docx` နဲ့ `.dotx` document structure, table, review နဲ့ layout အတွက် သုံးမယ်။ Markdown ကို chapter, source map, pending guide နဲ့ GitHub diff အတွက် သုံးမယ်။

**Visual direction:**

Large two-stage arrow. Left side Word document icon/label, right side GitHub/Markdown label. Gold arrow separates the roles.

**Footer/source:** `Word-to-Markdown Updated Resource Report`

---

## Slide 2 — File format တစ်ခုချင်းစီရဲ့ တာဝန်

**Slide purpose:** `.docx`, `.dotx`, `.md`, `.pptx`, `.pdf` ကို မရောရန်။

**On-slide table:**

| Format | အသုံးပြုရန် |
|---|---|
| `.dotx` | Reusable Word template master |
| `.docx` | Working document and test document |
| `.md` | Chapter, source map, guide, pending resource |
| `.pptx` | A4 visual book pages |
| `.pdf` | Controlled distribution |

**Speaker script:**

ဒီ format တွေက တစ်ခုကို တစ်ခုအစားထိုးဖို့ မဟုတ်ပါ။ `.dotx` က template master ဖြစ်ပါတယ်။ `.docx` က project-specific working document ဖြစ်ပါတယ်။ `.md` က GitHub မှာဖတ်ရ၊ diff စစ်ရ၊ source link ထိန်းရတဲ့ documentation file ဖြစ်ပါတယ်။ `.pptx` က A4 book page production အတွက် ဖြစ်ပြီး `.pdf` က final distribution အတွက် ဖြစ်ပါတယ်။

**Visual direction:**

Five horizontal file cards. Highlight `.md` in muted gold because this presentation focuses on Markdown output.

**Footer/source:** `pending/pending-update-files.md`

---

## Slide 3 — Word မှာ `.md` ကို တိုက်ရိုက် Save မလုပ်ပါ

**Slide purpose:** User မကြာခဏဖြစ်တဲ့ format misconception ကို ရှင်းရန်။

**On-slide text:**

```text
Do not rename:
file.docx → file.md

Use conversion:
file.docx → Pandoc → file.md
```

**Speaker script:**

`.docx` file extension ကို `.md` လို့ပဲ ပြောင်းတာနဲ့ Markdown မဖြစ်ပါဘူး။ `.docx` ထဲမှာ Office Open XML package ပါပြီး `.md` က plain-text markup ဖြစ်ပါတယ်။ Word ရဲ့ `Save As` menu မှာ Markdown ကို အထွေထွေ standard workflow အဖြစ် မသုံးနိုင်သေးလို့ conversion tool သုံးရပါမယ်။

**Visual direction:**

Show a red cross over direct rename and a clean gold arrow through `Pandoc`.

**Footer/source:** `Microsoft Learn Q&A [1]`; `Pandoc User’s Guide [2]`

---

## Slide 4 — Recommended conversion workflow

**Slide purpose:** End-to-end process ကို မှတ်မိလွယ်အောင် ပြရန်။

**On-slide flow:**

```text
Edit in Word
   ↓
Clean `.docx`
   ↓
Convert with Pandoc
   ↓
Review Markdown
   ↓
Git diff
   ↓
Commit and push
```

**Speaker script:**

ပထမဆုံး Word မှာ content, tables, headings, comments နဲ့ tracked changes ကို စစ်ပါ။ Clean `.docx` တစ်ခု သိမ်းပြီးမှ Markdown သို့ ပြောင်းပါ။ Conversion ပြီးတာနဲ့ GitHub ကို တန်းမတင်သေးဘဲ headings, tables, links, source IDs, owner နဲ့ due dates ကို ပြန်စစ်ပါ။ ပြီးမှ `git diff`, `git add`, `git commit`, `git push` အဆင့်တွေကို လုပ်ပါ။

**Visual direction:**

Six-step process line with one muted-gold accent per stage. Keep labels short.

**Footer/source:** `Word-to-Markdown Updated Resource Report`

---

## Slide 5 — Pandoc command ကို သုံးခြင်း

**Slide purpose:** Repeatable conversion command ကို ပြရန်။

**On-slide code:**

```bash
pandoc \
  "input.docx" \
  --from=docx \
  --to=gfm \
  --wrap=none \
  --output="output.md"
```

**Speaker script:**

ဒီ command မှာ `--from=docx` က Word input ဖြစ်ကြောင်း၊ `--to=gfm` က GitHub-Flavored Markdown output ဖြစ်ကြောင်း သတ်မှတ်ပါတယ်။ `--wrap=none` က paragraph တွေကို မလိုအပ်ဘဲ line အများကြီး မခွဲစေရန် သုံးတာပါ။ `--output` နောက်မှာ final Markdown file path ထည့်ရပါမယ်။

**Visual direction:**

Code block ကို slide ရဲ့ အဓိက visual အဖြစ်ထားပါ။ Command parameters ကို gold underline ဖြင့် ခွဲပြပါ။

**Footer/source:** `Pandoc User’s Guide [2]`

---

## Slide 6 — Topic 03 register files ကို ဘယ်လိုသုံးမလဲ

**Slide purpose:** Current project ရဲ့ actual example နဲ့ ချိတ်ရန်။

**On-slide flow:**

```text
Topic 03 `.dotx`
   ↓
new `.docx`
   ↓
Source Register
   ↓
Classification Register
   ↓
Project Brief `.md`
```

**Speaker script:**

Topic 03 မှာ `.dotx` ကို master အဖြစ်ထားပြီး Word မှာ new `.docx` ဖန်တီးရပါမယ်။ Sample rows တွေကို ဖယ်ရှားပြီး real project data ဖြည့်ပါ။ Source Register မှာ raw statement ကို မူရင်းအတိုင်း ထည့်ပါ။ Classification Register မှာ `Fact`, `Request`, `Risk`, `Issue`, `Decision required` စသည့် class တွေခွဲပြီး Project Brief section, owner, due date နဲ့ mapping လုပ်ပါ။

**Visual direction:**

Two table thumbnails labelled `Source Register` and `Classification Register`, followed by a `Project Brief` page.

**Footer/source:** `pending/templates/Topic 03 - Project Brief Registers Template v1.1.dotx`

---

## Slide 7 — Markdown ပြောင်းပြီးနောက် စစ်ရမည့်အချက်များ

**Slide purpose:** Conversion output ကို မျက်စိမှိတ်လက်မခံရန်။

**On-slide checklist:**

- Headings: `#`, `##`, `###`
- Tables: headers and rows
- Links: local and official URLs
- Source IDs: `SRC-01`, `SRC-02`
- Status: `To confirm`, `Open`, `Approved`
- Owner and due date
- Myanmar text and missing content

**Speaker script:**

Conversion command အောင်မြင်တာက content quality အောင်မြင်တာ မဟုတ်ပါ။ Heading level မှန်မမှန် စစ်ရပါမယ်။ Word table က Markdown table ပြောင်းတဲ့အခါ column heading မပျောက်ရပါ။ Source ID, status, owner, due date မပျောက်ရပါ။ Official source links နဲ့ local repository links တွေလည်း ပြန်စစ်ရပါမယ်။

**Visual direction:**

Checklist with six rows. Use a small before/after table example on the right.

**Footer/source:** `Word-to-Markdown Updated Resource Report`

---

## Slide 8 — Git Bash နဲ့ diff စစ်ခြင်း

**Slide purpose:** GitHub မတင်ခင် local quality gate ပြရန်။

**On-slide code:**

```bash
git pull --ff-only origin main
git status --short
git diff -- pending/
git diff --check
git add pending/
git diff --cached --stat
```

**Speaker script:**

အလုပ်မစခင် remote changes ကို `git pull --ff-only origin main` နဲ့ ဆွဲပါ။ ပြီးရင် `git status --short` နဲ့ ဘာတွေပြောင်းလဲသလဲ စစ်ပါ။ `git diff -- pending/` နဲ့ pending files ထဲက content ပြောင်းလဲမှုတွေကို ဖတ်ပါ။ `git diff --check` က whitespace ပြဿနာတွေ စစ်ပေးပါတယ်။ Stage မလုပ်ခင်နဲ့ stage လုပ်ပြီးနောက် နှစ်ကြိမ်စစ်တာက accidental file upload ကို ကာကွယ်ပေးပါတယ်။

**Visual direction:**

Terminal-style code panel on the left, green `Review before commit` label on the right.

**Footer/source:** `Git Reference [3]`

---

## Slide 9 — Commit message နဲ့ folder discipline

**Slide purpose:** Repository ကို နောက်ပိုင်းရှာရလွယ်အောင် ထိန်းရန်။

**On-slide text:**

```bash
git commit -m "docs: update Word to Markdown resource workflow"
git push origin main
```

```text
chapters/    → chapters
sources/     → official source maps
references/  → worked examples
pending/     → unfinished guides
templates/   → Word/PPTX masters
```

**Speaker script:**

Commit message မှာ ဘယ် area ကို ဘာလုပ်လိုက်သလဲ ရှင်းရပါမယ်။ `docs:` က documentation update ဖြစ်ကြောင်း ပြပါတယ်။ Folder တစ်ခုချင်းစီမှာ တာဝန်တစ်ခုစီ ရှိပါတယ်။ Pending guide ကို chapter folder ထဲ မရောပါနဲ့။ `.dotx` master ကို `templates/` ထဲထားပြီး pending အလုပ်အတွက် copy ကို `pending/templates/` ထဲထားနိုင်ပါတယ်။

**Visual direction:**

Repository tree with folder labels. Highlight `pending/` and `templates/` connection.

**Footer/source:** `pending/pending-update-files.md`

---

## Slide 10 — မှတ်ထားရမည့် Rule

**Slide purpose:** Workflow ကို တစ်ကြောင်းတည်းနဲ့ အဆုံးသတ်ရန်။

**On-slide text:**

```text
Word ဖြင့် ဖြည့်ပါ
Markdown ဖြင့် version-control လုပ်ပါ
PowerPoint/PDF ဖြင့် စာအုပ်အဖြစ် ထုတ်ပါ
```

**Speaker script:**

ဒီ workflow ရဲ့ အဓိက rule က Word ကို Markdown နဲ့ အစားထိုးဖို့ မဟုတ်ပါဘူး။ Word က visual document, tables, review နဲ့ template behavior အတွက် ဖြစ်ပါတယ်။ Markdown က GitHub chapter, source map, pending guide နဲ့ diff/version history အတွက် ဖြစ်ပါတယ်။ A4 PowerPoint/PDF က final book page နဲ့ distribution အတွက် ဖြစ်ပါတယ်။ ဒီတာဝန်ခွဲခြားမှုကို တစ်သမတ်တည်းထားနိုင်ရင် Updated Resource Files တွေကို ပြန်ရှာရလွယ်၊ review လုပ်ရလွယ်၊ version ပြန်လိုက်ရလွယ်ပါမယ်။

**Visual direction:**

Three-part horizontal statement with Word, Markdown/GitHub, and PowerPoint/PDF labels. Use the project’s muted-gold accent rule.

**Footer/source:** `Word-to-Markdown Updated Resource Report`

---

## Speaker-notes source list

- [Microsoft Learn Q&A — Word and Markdown file format guidance](https://learn.microsoft.com/en-us/answers/questions/6091215/what-is-the-best-way-to-convert-md-files-to-word-i)
- [Pandoc User’s Guide](https://pandoc.org/MANUAL.html)
- [Git Reference](https://git-scm.com/docs)
- [Project Word-to-Markdown report](word-to-markdown-updated-resource-report.md)
- [Topic 03 pending guide](topic-03-pending.md)

## Production checklist for the actual deck

- [ ] Use the A4 external PowerPoint template from `templates/`.
- [ ] Keep this 10-slide order unless the user requests a different structure.
- [ ] Add TOC and slide-header hyperlinks using stable slide IDs.
- [ ] Use `Padauk` for Myanmar runs and `Century Gothic` for English/UI runs.
- [ ] Keep code blocks readable; do not shrink them below practical reading size.
- [ ] Add source links in slide footers or final source slide.
- [ ] Export PDF only when explicitly requested, then verify bookmarks and links.
