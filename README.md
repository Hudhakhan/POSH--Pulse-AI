# POSH-Pulse AI — Local Committee Finder & Tracker

A district-level audit of **Local Committees** under the Sexual Harassment of Women at Workplace
(Prevention, Prohibition and Redressal) Act, 2013 — the **POSH Act** — in **Telangana**.

**Prepared by:** Hudha Sultana · AICW Fellowship · November 2026

---

## What this project does

Every district in India must have a Local Committee for women who face sexual harassment at work and
have no Internal Committee of their own — the woman in a shop with six staff, the domestic worker, the
farm labourer. Telangana has 33 districts, so there should be 33 working committees.

This project does not ask officials whether the committees work. It reads the government's own
published records, counts what is there, and compares it against what the Act requires:

- all 33 districts have a published committee, with 177 people named
- **31 of the 33** committees were constituted more than three years before 14 November 2026, past the
  three-year term in Section 7(2), with no reconstitution published
- **6 districts** list only 4 members, where the Act requires a chairperson plus at least five
- **12 of 33** chairpersons hold a government post, against the independent-chairperson expectation
- **0 of 33** publish a committee office phone number or a government email address

The same record, read nationally: Local Committee details are uploaded for **777 districts** on the
SHe-Box portal, but a District Officer is named in only **646** and a Nodal Officer — the official who
receives a complaint under Section 6(2) — in only **624** (Lok Sabha Unstarred Question 2324,
13 February 2026). Three hundred complaints had been filed nationally since August 2024; Telangana
recorded 2, with 0 disposed.

## What is in this repository

| File | What it is |
|---|---|
| `POSH_Pulse_Project_Synopsis.docx` | Project synopsis — problem, objectives, methodology, timeline, references |
| `POSH_Pulse_Report.docx` | Full project report, 20 sections |
| `data/Telangana_LC_Finder_Dataset.csv` | The 33-district dataset — one row per district: office address, date constituted, file number, chairperson, members listed, office phone and email as published |
| `data/Telangana_LC_Members_Public.csv` | The 177 named members — district, name, role, organisation, committee office address |
| `data/Telangana_LC_Constitution_Dates.csv` | Constitution date and file number for each of the 33 committees |
| `data/Comparison_TSheBox_vs_WCDW.xlsx` | The department's list set against the SHe-Box portal export |
| `resources/SOURCES.md` | Every source used, with its date and link |

## Sources

- Women Development and Child Welfare Department, Telangana — *LCC list of 33 districts* (177 members)
- Telangana Women Safety Wing, SAHAS portal — *Details of Members of Local Committee* (constitution dates)
- G.O. Ms. No. 1, dated 22 February 2016, Women, Children, Disabled and Senior Citizens Department
- Lok Sabha Unstarred Question 2324 and 2490, 13 February 2026 — SHe-Box figures
- Mission Shakti guidelines, Ministry of Women and Child Development
- PIB Release ID 2247562, 1 April 2026
- POSH Act, 2013, sections 5, 6, 7 and 9 (India Code)

## A note on privacy

The published member list carries a mobile number for most members, and 156 of the 177 email
addresses are on personal domains. Those columns are **deliberately left out of this repository**.
A report about protecting women must not expose 177 private individuals to harassment. The member
dataset therefore carries names, roles, organisations and committee office addresses only, with the
*type* of email published (personal domain, official domain, none) recorded instead of the address.

## Tools used

Python, Microsoft Excel, Power BI Desktop (free), NotebookLM, and a rule-based retrieval engine with a
Telugu alias map. No generative model writes any answer, so no fact in the tool is invented.
