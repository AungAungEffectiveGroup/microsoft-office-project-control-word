# MS Word Updated Resource Files ကို Markdown အဖြစ် ထိန်းသိမ်းခြင်း Report

**Project:** `Microsoft Office to Control Projects with Word`  
**Repository:** `AungAungEffectiveGroup/microsoft-office-project-control-word`  
**Prepared for:** Topic-by-topic eBook, resource, template, and GitHub workflow  
**Report status:** Working recommendation  
**Author:** Manus AI

MS Word ကို visual authoring နှင့် `.docx`/`.dotx` source အဖြစ်သုံးပြီး၊ GitHub တွင် version control လုပ်မည့် chapter, source map, guide နှင့် pending resource များကို GitHub-Flavored Markdown (`.md`) အဖြစ် သီးခြားထိန်းသိမ်းခြင်းသည် ဒီ project အတွက် အကောင်းဆုံး workflow ဖြစ်သည်။ Word ၏ `Save As` menu မှ `.md` ကို အထွေထွေ document format အဖြစ် တိုက်ရိုက်သိမ်းနိုင်သည့် standard workflow မရှိသဖြင့် `.docx` ကို Pandoc ဖြင့် `.md` သို့ convert လုပ်ပြီး Markdown ကို လူကပြန်စစ်သင့်သည်။[1] [2]

## 1. Recommended file policy

ဒီ project တွင် file format နှစ်မျိုးကို တာဝန်ခွဲသုံးရမည်။

| File format | အဓိကအသုံးပြုရန် | သိမ်းရမည့်နေရာ |
|---|---|---|
| `.docx` | Word ထဲတွင် ဖြည့်ခြင်း၊ table/layout စစ်ခြင်း၊ review copy | `templates/`, `pending/templates/`, သို့မဟုတ် controlled working folder |
| `.dotx` | Reusable Word template master | `templates/` နှင့် လိုအပ်လျှင် `pending/templates/` |
| `.md` | Chapter, source map, guide, pending checklist, GitHub diff | `chapters/`, `sources/`, `references/`, `pending/` |
| `.pptx` | A4 book-page layout နှင့် visual page production | `templates/` သို့မဟုတ် output area |
| `.pdf` | Controlled distribution output | Topic release/output area |

`.docx` ကို `.md` ဟု file extension ပြောင်းခြင်းကို မလုပ်ရပါ။ `.docx` သည် Office Open XML package ဖြစ်ပြီး `.md` သည် plain-text markup ဖြစ်သောကြောင့် file extension တစ်ခုတည်းပြောင်းခြင်းဖြင့် format conversion မဖြစ်ပါ။

## 2. Word နှင့် Markdown တို့၏ တာဝန်ခွဲခြားမှု

MS Word သည် table layout, page breaks, styles, comments, Track Changes, headers/footers, `Accessibility Checker` နှင့် `.dotx` template behavior များကို စစ်ရန် သင့်တော်သည်။ Word ထဲက `Padauk` နှင့် `Century Gothic` font settings များသည် `.docx`/`.dotx` artifact ထဲမှာ အရေးကြီးသော်လည်း Markdown file ထဲတွင် font setting မပါဝင်ပါ။

Markdown သည် plain-text ဖြစ်သောကြောင့် GitHub diff, version history, link review, heading hierarchy, source map နှင့် reusable guide များအတွက် သင့်တော်သည်။ Markdown ထဲတွင် formatting ကို `#`, `##`, `-`, tables, backtick code, hyperlinks စသည့် syntax ဖြင့် ထိန်းရသည်။

ဒီ project အတွက် အဓိက source of truth ကို အောက်ပါအတိုင်း ခွဲခြားထားရန် အကြံပြုသည်။

- Visual Word template behavior — `.dotx`
- Word document completion test — `.docx`
- Chapter and resource content — `.md`
- A4 visual book pages — `.pptx`
- Final distribution — `.pdf`

## 3. Recommended conversion workflow

```text
MS Word `.docx`/`.dotx`
        ↓
Review content, headings, tables, comments, and tracked changes
        ↓
Create a clean `.docx` working copy
        ↓
Convert `.docx` to GitHub-Flavored Markdown with Pandoc
        ↓
Review headings, tables, links, source IDs, and Myanmar text
        ↓
Save `.md` under the correct repository folder
        ↓
git diff → git add → git commit → git push
```

Word template master ကို တိုက်ရိုက် Markdown သို့ convert လုပ်ရန် မလိုပါ။ Template ၏ structure နှင့် instructions ကို Markdown guide အဖြစ် သီးခြားရေးနိုင်သော်လည်း template file ကို `.dotx` အဖြစ် ဆက်လက်ထိန်းပါ။

## 4. Word file ကို Markdown သို့ convert လုပ်ခြင်း

Pandoc သည် input/output format များစွာကို support ပြုလုပ်ပြီး `docx` input နှင့် `gfm` output ကို သတ်မှတ်နိုင်သည်။ `--output` ဖြင့် output file နေရာသတ်မှတ်နိုင်ပြီး `--wrap=none` ဖြင့် paragraph wrapping ကို ထိန်းနိုင်သည်။[2]

Git Bash တွင် Pandoc ရှိ/မရှိ စစ်ပါ။

```bash
pandoc --version
```

ဥပမာ Topic 03 register guide ကို convert လုပ်ရန်—

```bash
pandoc \
  "pending/templates/Topic 03 - Project Brief Registers Template v1.1.docx" \
  --from=docx \
  --to=gfm \
  --wrap=none \
  --output="pending/topic-03-register-template-guide.md"
```

Chapter document ကို convert လုပ်ရန်—

```bash
pandoc \
  "Topic 03 Project Brief.docx" \
  --from=docx \
  --to=gfm \
  --wrap=none \
  --output="chapters/topic-03-clear-project-brief-from-raw-information.md"
```

Pandoc မရှိသေးသော Windows စက်တွင် administrator policy ခွင့်ပြုပါက—

```bash
winget install JohnMacFarlane.Pandoc
```

Install ပြီးနောက် Git Bash ကို ပြန်ဖွင့်ပြီး `pandoc --version` ဖြင့် ပြန်စစ်ပါ။

## 5. Word မှ Markdown သို့ ပြောင်းရာတွင် လူကပြန်စစ်ရမည့်အချက်များ

Conversion command အောင်မြင်ခြင်းတစ်ခုတည်းကို content quality အဖြစ် မယူဆရပါ။ `.docx` ထဲမှ page layout နှင့် Word-specific behavior အားလုံးသည် Markdown ထဲသို့ အတိအကျ မဝင်နိုင်ပါ။ အောက်ပါအရာများကို conversion ပြီးတိုင်း ပြန်စစ်ရမည်။

### Headings

Word ၏ `Heading 1`, `Heading 2`, `Heading 3` သည် Markdown တွင် `#`, `##`, `###` အဖြစ် ပြောင်းသွားမည်။ Heading level မကျော်သွားစေရန် စစ်ပါ။

```markdown
# Topic 03
## Source Register
### Source ID ဖြည့်နည်း
```

### Tables

Word table ကို Markdown pipe table အဖြစ် ပြောင်းရာတွင် column width နှင့် cell formatting များ မကျန်နိုင်ပါ။ Column headings, row order, source ID, status, owner နှင့် due date များကို ပြန်စစ်ပါ။

```markdown
| Source ID | Source type | Status |
|---|---|---|
| `SRC-01` | Sponsor email | `To confirm` |
```

### Links

Word hyperlink သည် Markdown တွင် အောက်ပါပုံစံဖြစ်ရမည်။

```markdown
[Microsoft source](https://support.microsoft.com/en-us/word/use-the-navigation-pane-in-word)
```

Local repository link များသည် file location နှင့်ကိုက်ညီရမည်။

```markdown
[Topic 03 pending guide](topic-03-pending.md)
```

### Font information

Markdown file သည် `Padauk` သို့မဟုတ် `Century Gothic` font setting ကို မသယ်ဆောင်နိုင်ပါ။ Font requirement ကို Word template နှင့် A4 PowerPoint/PDF production file တွင်သာ စစ်ရမည်။ Markdown သည် content, heading, link, table နှင့် source version control အတွက် အသုံးပြုရမည်။

### Comments and Track Changes

Word conversion မလုပ်မီ `Track Changes` ကို review လုပ်ပြီး Accept/Reject ဆုံးဖြတ်ပါ။ မလိုအပ်သော comment များကို ဖယ်ရှားပါ။ Reviewer-only comment ကို final Markdown file ထဲ မထည့်ပါနှင့်။

### Page layout

Word page break, header, footer, margin, page number နှင့် section orientation တို့သည် Markdown file ထဲတွင် page layout အဖြစ် မတည်မြဲပါ။ ထိုအချက်များကို A4 PowerPoint production stage သို့မဟုတ် Word/PDF release stage တွင် ပြန်တည်ဆောက်ရမည်။

## 6. ဒီ repository အတွက် Folder Mapping

Updated resource file တစ်ခုကို ဘယ်မှာထားမလဲဆိုတာ file ရဲ့ ရည်ရွယ်ချက်ပေါ်မူတည်ရမည်။

| Resource အမျိုးအစား | Repository path | ဥပမာ |
|---|---|---|
| Chapter | `chapters/` | `chapters/topic-03-clear-project-brief-from-raw-information.md` |
| Official source map | `sources/` | `sources/topic-03-source-map.md` |
| Worked example | `references/` | `references/topic-03-brief-intake-example.md` |
| Pending guide | `pending/` | `pending/topic-03-pending.md` |
| Master pending tracker | `pending/` | `pending/pending-update-files.md` |
| Word template | `templates/` | `templates/Topic 03 - Project Brief Registers Template v1.1.dotx` |
| Pending Word template copy | `pending/templates/` | `pending/templates/Topic 03 - Project Brief Registers Template v1.1.docx` |
| Reusable Skill | `skills/` | `skills/word-dotx-project-template-v0.1.skill` |
| Shortcut list | `Appendices/` | `Appendices/Keyboard Shortcut Lists.md` |

`pending/` ထဲက Markdown files များသည် အလုပ်မပြီးသေးသော guide/checklist များဖြစ်သည်။ Chapter ပြီးသွားသောအခါ final content ကို `chapters/`, `sources/`, `references/` ထဲတွင် ထားပြီး `pending/` checklist ကို `[x]` ပြောင်း၍ completion commit မှတ်ပါ။

## 7. Git Bash update workflow

Repository ကို ပထမအကြိမ် clone လုပ်ရန်—

```bash
cd /c/Users/<YourUserName>/Documents
git clone https://github.com/AungAungEffectiveGroup/microsoft-office-project-control-word.git
cd microsoft-office-project-control-word
git switch main
```

နေ့စဉ် update မစခင် remote changes ဆွဲရန်—

```bash
git pull --ff-only origin main
```

Markdown file ပြောင်းပြီးနောက် status နှင့် diff စစ်ရန်—

```bash
git status --short
git diff -- pending/
git diff --check
```

Pending files အားလုံး stage လုပ်ရန်—

```bash
git add pending/
```

Stage ပြီးသား diff ကို စစ်ရန်—

```bash
git diff --cached --stat
git diff --cached --check
git diff --cached -- pending/
```

Commit နှင့် push လုပ်ရန်—

```bash
git commit -m "docs: update Word to Markdown resource workflow"
git push origin main
git status
```

Git ၏ official command reference တွင် `clone`, `add`, `status`, `diff`, `commit`, `pull` နှင့် `push` တို့ကို project lifecycle အတွက် သီးခြား command များအဖြစ် စုစည်းထားသည်။[3]

## 8. Topic 03 အတွက် လက်တွေ့အသုံးပြုမည့် workflow

Topic 03 မှာ Word template ကို data ဖြည့်ရန်သုံးပြီး Markdown files ကို documentation အဖြစ် ထိန်းမည်။

1. `pending/templates/Topic 03 - Project Brief Registers Template v1.1.dotx` မှ new `.docx` ဖန်တီးပါ။
2. Sample rows များကို ဖယ်ရှားပြီး project source information ဖြည့်ပါ။
3. Source Register နှင့် Classification Register ကို review လုပ်ပါ။
4. Project Brief sections များကို Word တွင် ဆက်တည်ဆောက်ပါ။
5. Final content ကို clean `.docx` အဖြစ် သိမ်းပါ။
6. Chapter/source/guide အဖြစ်လိုအပ်သော content ကို `.md` သို့ convert သို့မဟုတ် Markdown editor ဖြင့် ပြန်ရေးပါ။
7. `chapters/`, `sources/`, `references/`, `pending/` path မှန်မမှန် စစ်ပါ။
8. Local links နှင့် official URLs စစ်ပါ။
9. `git diff` ဖြင့် content review လုပ်ပါ။
10. Commit message ထဲတွင် Topic နှင့် change purpose ကို ဖော်ပြပါ။

ဒီ workflow ထဲတွင် `.dotx` သည် reusable Word starting structure ဖြစ်ပြီး `.docx` သည် project-specific working document ဖြစ်သည်။ `.md` သည် GitHub-readable chapter/resource version ဖြစ်သည်။ ဖိုင်သုံးမျိုးကို တစ်ခုတည်းအဖြစ် မသတ်မှတ်ရပါ။

## 9. Quality checklist

### Content check

- [ ] Word document ထဲက အရေးကြီးသော paragraph များ Markdown ထဲတွင် ပါရှိသည်။
- [ ] `SRC-01`, `SRC-02` စသည့် Source IDs မပျောက်ပါ။
- [ ] `Fact`, `Request`, `Assumption`, `Risk`, `Issue`, `Decision`, `Action` ခွဲခြားမှု မပြောင်းပါ။
- [ ] `To confirm`, `Open`, `Proposed`, `Approved`, `Superseded` status များ မှန်ကန်သည်။
- [ ] Owner နှင့် due date များ မပျောက်ပါ။

### Markdown structure check

- [ ] Heading hierarchy မှန်သည်။
- [ ] Markdown tables တွင် header separator ရှိသည်။
- [ ] Local links များသည် လက်ရှိ repository path နှင့်ကိုက်ညီသည်။
- [ ] Official Microsoft links များ clickable ဖြစ်သည်။
- [ ] Code blocks နှင့် UI labels များကို backticks ဖြင့် ထိန်းထားသည်။
- [ ] Unnecessary Word layout artifacts မပါရှိပါ။

### Git check

- [ ] `git status --short` တွင် မလိုအပ်သော generated files မရှိပါ။
- [ ] `git diff --check` အောင်မြင်သည်။
- [ ] `git diff --cached` ကို review လုပ်ပြီးမှ commit လုပ်သည်။
- [ ] Commit message တွင် Topic/area နှင့် action ရှင်းသည်။
- [ ] `git push origin main` အောင်မြင်သည်။
- [ ] Push ပြီး `git status` သည် clean ဖြစ်သည်။

## 10. Final recommendation

ဒီ project အတွက် Word ကို Markdown အစားထိုးရန် မသုံးရပါ။ Word သည် structured visual document, table, `.dotx` template နှင့် controlled print/PDF အတွက် အဓိကဖြစ်သည်။ Markdown သည် GitHub chapter, source map, pending guide နှင့် diff/version history အတွက် အဓိကဖြစ်သည်။

အကောင်းဆုံး rule တစ်ခုမှာ—**Word ဖြင့် ဖြည့်ပါ၊ Markdown ဖြင့် version-control လုပ်ပါ၊ PowerPoint/PDF ဖြင့် စာအုပ်အဖြစ် ထုတ်ပါ**—ဖြစ်သည်။

## References

[1]: https://learn.microsoft.com/en-us/answers/questions/6091215/what-is-the-best-way-to-convert-md-files-to-word-i "Microsoft Learn Q&A: Word and Markdown file format guidance"
[2]: https://pandoc.org/MANUAL.html "Pandoc User’s Guide: input/output formats and command options"
[3]: https://git-scm.com/docs "Git Reference: clone, add, status, diff, commit, pull, and push"
