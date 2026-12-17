# Topic 03 Worked Example — Project Brief intake and mapping

## Example identity

- Example project: `Community Health Reporting Dashboard Project`
- Example document: `Project Brief`
- Example document ID: `CHRD-PB-001`
- Example revision: `0.1`
- Example status: `For Review`
- Example owner: `Project Manager`
- Example reviewer: `Operations Lead`
- Example approver: `Programme Sponsor`
- Example note: ဒီ project နဲ့ လူအမည်များသည် fictional ဖြစ်ပြီး Topic 03 workflow ကို သရုပ်ပြရန်သာ အသုံးပြုထားသည်။

## Raw source pack

| Source ID | Source type | Source owner | Date received | Raw statement | Initial status |
|---|---|---|---|---|---|
| `SRC-01` | Sponsor email | Programme Sponsor | 2026-01-08 | “Q3 အတွင်း community health reporting ကို dashboard တစ်ခုနဲ့ စတင်အသုံးပြုချင်သည်။” | To confirm |
| `SRC-02` | Kick-off meeting note | Project Manager | 2026-01-10 | “Operations, Data Team, Field Team သုံးဖွဲ့ ပါဝင်မည်။” | Confirmed for review |
| `SRC-03A` | Planning spreadsheet | Data Team | 2026-01-11 | Dashboard pilot date — 2026-07-15 | Conflicts with `SRC-03B` |
| `SRC-03B` | Planning spreadsheet | Operations Lead | 2026-01-11 | Dashboard pilot date — 2026-08-01 | Conflicts with `SRC-03A` |
| `SRC-04` | Stakeholder chat | Operations Lead | 2026-01-12 | “Monthly summary, regional filter နဲ့ exportable report လိုသည်။” | Request; acceptance criteria missing |
| `SRC-05` | Previous project report | Data Team | 2026-01-13 | Previous project တွင် data-access approval ကြန့်ကြာခဲ့သည်။ | Historical evidence; current risk to confirm |
| `SRC-06` | Email attachment | Field Team | 2026-01-14 | Field reporting form များသည် region အလိုက် မတူညီသေးပါ။ | Current issue |
| `SRC-07` | Sponsor follow-up email | Programme Sponsor | 2026-01-15 | Pilot အတွက် region နှစ်ခုကို ဦးစားပေးစမ်းသပ်မည်။ | Proposed decision; approval recorded later |

## Classification and mapping register

| Source ID | Information class | Interpreted statement | Status label | Mapped Project Brief section | Follow-up owner | Due date |
|---|---|---|---|---|---|---|
| `SRC-01` | Request / target | Q3 အတွင်း reporting dashboard pilot စတင်လိုသည်။ | To confirm | Purpose; Deliverables | Programme Sponsor | 2026-01-20 |
| `SRC-02` | Fact / role input | Operations, Data Team, Field Team တို့ ပါဝင်မည်။ | Confirmed for review | Roles and responsibilities | Project Manager | 2026-01-22 |
| `SRC-03A` + `SRC-03B` | Contradiction | Pilot date သည် 2026-07-15 နှင့် 2026-08-01 ဟု မတူညီနေသည်။ | Decision required | Decisions and actions | Programme Sponsor | 2026-01-25 |
| `SRC-04` | Request | Monthly summary, regional filter, exportable report လိုအပ်သည်။ | Open; acceptance criteria needed | Deliverables | Operations Lead | 2026-01-24 |
| `SRC-05` | Historical risk evidence | Data-access approval delay ဖြစ်နိုင်သည်။ | Risk to confirm | Risks and issues | Data Team Lead | 2026-01-23 |
| `SRC-06` | Issue / constraint | Field reporting form များ၏ structure မတူညီသေးသည်။ | Open issue | Risks and issues; Constraints | Field Team Lead | 2026-01-23 |
| `SRC-07` | Proposed decision | Pilot ကို region နှစ်ခုတွင် စတင်ရန် အဆိုပြုထားသည်။ | Proposed; approval needed | Scope; Decisions and actions | Programme Sponsor | 2026-01-25 |

## Brief-ready content after analysis

### Purpose

Community health reporting ကို region နှစ်ခုတွင် pilot dashboard ဖြင့် စမ်းသပ်ပြီး monthly reporting ကို ပိုမိုတစ်ပြေးညီဖြစ်စေရန်။ Q3 start target သည် sponsor request ဖြစ်ပြီး `For Review` အဆင့်တွင် အတည်ပြုရန် လိုအပ်သည်။

### Scope

**In scope**

- Pilot region နှစ်ခုအတွက် reporting data စုစည်းခြင်း
- Monthly summary dashboard
- Region filter
- Exportable report
- Operations, Data Team နှင့် Field Team တို့၏ review workflow

**Out of scope until confirmed**

- Region အားလုံးအတွက် rollout
- Historical data အားလုံးကို migration လုပ်ခြင်း
- New reporting form တစ်ခုတည်းသို့ အဖွဲ့အားလုံးကို ချက်ချင်းပြောင်းခြင်း

### Deliverables

| Deliverable | Owner | Acceptance condition | Status | Source |
|---|---|---|---|---|
| Pilot dashboard | Data Team | Approved pilot data ဖြင့် monthly summary ပြနိုင်ရမည် | Proposed | `SRC-01`, `SRC-04` |
| Regional filter | Data Team | Pilot region နှစ်ခုကို သီးခြားကြည့်နိုင်ရမည် | Proposed | `SRC-04`, `SRC-07` |
| Exportable report | Data Team | Agreed format ဖြင့် export လုပ်ပြီး review team ထံ ပို့နိုင်ရမည် | Open | `SRC-04` |
| Data-access approval record | Operations + Data Team | Access owner နှင့် approval status မှတ်တမ်းရှိရမည် | Open | `SRC-05` |

### Roles and responsibilities

| Role | Responsibility | Evidence |
|---|---|---|
| Programme Sponsor | Scope, pilot date, priority region နှင့် approval ဆုံးဖြတ်ခြင်း | `SRC-01`, `SRC-07` |
| Project Manager | Brief, action register, review coordination | `SRC-02` |
| Data Team | Dashboard, data mapping, access request | `SRC-02`, `SRC-04`, `SRC-05` |
| Operations Lead | Reporting needs နှင့် acceptance criteria သတ်မှတ်ခြင်း | `SRC-04` |
| Field Team Lead | Field form differences ဖြေရှင်းရန် input ပေးခြင်း | `SRC-06` |

### Assumptions and constraints

- Pilot region နှစ်ခုသည် sponsor approval ရပြီးနောက် သတ်မှတ်မည်။
- Field reporting form များသည် လက်ရှိတွင် တစ်ပုံစံတည်း မဟုတ်သေးပါ။
- Data-access approval သည် pilot schedule ကို သက်ရောက်နိုင်သည်။
- Dashboard acceptance criteria ကို Operations Lead နှင့် Data Team တို့က အတည်ပြုရန် လိုအပ်သည်။

### Risks and issues

| ID | Type | Description | Owner | Response / next action | Status |
|---|---|---|---|---|---|
| `R-01` | Risk | Data-access approval ကြန့်ကြာလျှင် pilot date နောက်ကျနိုင်သည်။ | Data Team Lead | Access owner, required fields, approval date သတ်မှတ်ရန် | To confirm |
| `I-01` | Issue | Field reporting form များသည် region အလိုက် မတူညီသေးပါ။ | Field Team Lead | Common minimum fields စာရင်းပြုစုရန် | Open |
| `R-02` | Risk | Export format မသတ်မှတ်လျှင် report အသုံးပြုသူများ မတူညီသော output ရနိုင်သည်။ | Operations Lead | Required export format နှင့် sample output အတည်ပြုရန် | Open |

### Decisions and actions

| ID | Decision/action | Owner | Due date | Status |
|---|---|---|---|---|
| `D-01` | Pilot date ကို 2026-07-15 သို့မဟုတ် 2026-08-01 အနက် တစ်ခုရွေးရန် | Programme Sponsor | 2026-01-25 | Decision required |
| `D-02` | Pilot region နှစ်ခုကို အတည်ပြုရန် | Programme Sponsor | 2026-01-25 | Proposed |
| `A-01` | Dashboard acceptance criteria ရေးရန် | Operations Lead | 2026-01-24 | Open |
| `A-02` | Data-access approval workflow နှင့် owner သတ်မှတ်ရန် | Data Team Lead | 2026-01-23 | Open |
| `A-03` | Field forms မှ common minimum fields ထုတ်ရန် | Field Team Lead | 2026-01-23 | Open |

## Mapping lessons for the chapter

1. `SRC-01` ကို approved start date အဖြစ် မရေးဘဲ sponsor `Request / target` အဖြစ်ထားသည်။
2. `SRC-03A` နှင့် `SRC-03B` ကို average date တစ်ခုအဖြစ် မပေါင်းဘဲ contradiction အဖြစ် ထိန်းသိမ်းသည်။
3. `SRC-04` မှ feature list ကို deliverable အဖြစ် ထည့်သော်လည်း acceptance criteria မရှိသေး၍ `Open` ဟု သတ်မှတ်သည်။
4. `SRC-05` ကို လက်ရှိ issue အဖြစ် မရေးဘဲ previous evidence မှ current risk အဖြစ် သီးခြားစစ်ဆေးရန်ထားသည်။
5. `SRC-06` သည် လက်ရှိဖြစ်နေသော issue ဖြစ်၍ `Risks and issues` ထဲသို့ ထည့်သည်။
6. Main brief သည် decision အတွက် လိုအပ်သော အကြောင်းအရာကို ထည့်ပြီး raw statements အပြည့်အစုံကို Appendix A တွင် traceable evidence အဖြစ် ထားနိုင်သည်။
7. Document status သည် `For Review` ဖြစ်နေသဖြင့် `Approved` ဟု မဖော်ပြရသေးပါ။
