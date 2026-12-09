# POSH-Pulse AI — Local Committee Finder & Tracker

**A district-level audit of Local Committees under the POSH Act, 2013 — all 33 districts of Telangana.**

Hudha Sultana · AICW Fellowship 2.0 · Final Submission · December 2026

**Live prototype:** https://site-3dd71066f5b041bbb63ba4b2ea733a4f.freebuff.page

---

## Download the files

GitHub cannot show PowerPoint, Word or video files in the browser. It says so on the file page. That message is normal, and the file is intact. Use one of these links to download a file straight away:

| File | Download |
|---|---|
| Deck, 13 slides (.pptx, 6.5 MB) | [Download](https://github.com/Hudhakhan/POSH--Pulse-AI/raw/main/03_Presentation/POSH_Pulse_AI_Project_PPT.pptx) |
| Demo video, 4:52 (.mp4, 13 MB) | [Download](https://github.com/Hudhakhan/POSH--Pulse-AI/raw/main/04_Implementation_Video/POSH_Pulse_Implementation_Video.mp4) |
| Project report (.docx, 8.3 MB) | [Download](https://github.com/Hudhakhan/POSH--Pulse-AI/raw/main/01_Project_Report/POSH_Pulse_Project_Report.docx) |
| Project synopsis (.docx, 1.2 MB) | [Download](https://github.com/Hudhakhan/POSH--Pulse-AI/raw/main/02_Project_Synopsis/POSH_Pulse_Project_Synopsis.docx) |

Every file in one ZIP: use the green **Code** button at the top of the repository, then **Download ZIP**. That ZIP is about 30 MB and holds the whole folder as submitted.

To open the prototype without a server, download `06_Source_Code/prototype/index.html` and `worker.js` into one folder, then open `index.html` in a browser.

---

## What this project is

Every district in India must have a Local Committee for women who face sexual harassment at work and
have no Internal Committee of their own — the woman in a shop with six staff, the domestic worker, the
farm labourer. Telangana has 33 districts, so there should be 33 working committees.

This project does not ask officials whether the committees work. It reads the government's own
published records, counts what is there, tests whether the published office numbers actually reach a
committee, and publishes the result district by district.

| Finding | Figure |
|---|---|
| Districts with a published committee | **33 of 33** |
| People named across those committees | **177** |
| Committees constituted more than three years before 14 Nov 2026, no reconstitution published | **31 of 33** |
| Districts listing only 4 members, where the Act requires 5 | **6** |
| Chairpersons who also hold a government post | **12** |
| Committees publishing their own office phone or email | **0 of 33** |
| Published office numbers tested by telephone, 1 Dec 2026 | **33 calls, 32 districts** |
| Of those: wrong number or wrong office / could not confirm / no answer / confirmed | **22 / 6 / 4 / 1** |

The last row is the point. The state publishes a committee for every district and, on this evidence,
no reliable way to reach it: 22 of 33 published numbers are wrong numbers or belong to an office that
does not deal with the committee. The page therefore puts the routes that *do* work — Helpline 181,
the District Legal Services Authority, the Collector's office, the WCD&SC desk, and a 30-day RTI
request — above the district list.

---

## Repository map

| Folder | What is inside |
|---|---|
| `01_Project_Report/` | The full detailed project report (20 sections, Word) |
| `02_Project_Synopsis/` | The project synopsis (Word) |
| `03_Presentation/` | The project presentation, filled into the official Cohort-2 AICW deck (PowerPoint) |
| `04_Implementation_Video/` | The recorded demonstration video, plus the recording script, shot list and demo script |
| `05_Screenshots/` | Eleven screenshots of the live prototype, numbered, with `README.md` captions |
| `06_Source_Code/` | The prototype (`index.html`, `worker.js`), the build scripts and the automated tests |
| `07_Data/` | The open dataset: 33 districts, 177 members, 33 constitution dates, the comparison workbook |
| `08_Evidence/` | Contact test log, office contact register, calling script, email template, verification table, sources |

Open the prototype by double-clicking `06_Source_Code/prototype/index.html`. It needs no server, no
installation and no internet connection.

---

## The six required deliverables

| Required | Where it is |
|---|---|
| Project PPT | `03_Presentation/POSH_Pulse_AI_Project_PPT.pptx` |
| Detailed Project Report | `01_Project_Report/POSH_Pulse_Project_Report.docx` |
| Project Synopsis | `02_Project_Synopsis/POSH_Pulse_Project_Synopsis.docx` |
| Project Implementation Video | `04_Implementation_Video/POSH_Pulse_Implementation_Video.mp4` — 4 min 52 s, recorded on the live prototype (12.8 MB compressed copy; the full-quality original is 190 MB) |
| Project Snapshots / Screenshots | `05_Screenshots/` — 11 numbered PNGs |
| Source code, including AI-generated code | `06_Source_Code/` — prototype, build scripts, tests |

---

## The prototype

One static page, three languages (English, Telugu, Hindi), no server, no database, no analytics.

- **Directory** — every district card carries the office address, constitution date, file number,
  chairperson, member count, the Collectorate landline, the government email, and **that district's own
  telephone result** from 1 December 2026.
- **Compliance view** — all 33 districts in one sortable table, coloured by how many published checks
  each one fails.
- **Grounded assistant** — a rule-based engine, not a generative model. It matches a district and an
  intent, renders the answer from the verified row, prints the source, and refuses when the record has
  no answer. In a safety context, a confident wrong address is worse than no answer.
- **Start-here panel** — the five routes that work when the phone does not, above the list.
- **Contact log** — kept in the reader's own browser; nothing is sent anywhere.

**Privacy by design:** no personal mobile numbers, no personal email addresses, no complaint intake,
no survivor interviews, no question logging. The published member list carries a mobile for 172 people
and 156 personal-domain emails; this repository records the *type* of contact, never the value.

---

## Data and sources

Every figure comes from a government publication or from the project's own fieldwork. Nothing is
estimated and nothing is taken from a press report. Full list with dates in `08_Evidence/SOURCES.md`.

- Women Development and Child Welfare Department, Telangana — *LCC list of 33 districts* (177 members)
- Telangana Women Safety Wing, SAHAS portal — constitution dates and file numbers for all 33
- G.O. Ms. No. 1, 22 February 2016 — requirement to constitute Local Committees
- Lok Sabha Unstarred Questions 2324 and 2490, 13 February 2026 — SHe-Box figures
- Mission Shakti guidelines, Ministry of Women and Child Development
- POSH Act, 2013, sections 5, 6, 7 and 9

Three figures that circulate in draft material are **not** used because they could not be traced to a
checkable government source: ₹9,288.45 crore, ₹3,581.11 crore and 38.55%.

---

## Honest limits

- Meetings, per-district complaint counts and individual appointment dates are not published anywhere,
  so the project marks them **not assessed** rather than guessing.
- One district, Rajanna Sircilla, was never called, and the record says so.
- Only one office in 33 confirmed its committee.
- The radius of this claim is one state, in full — 33 districts — not the country.

---

## Tools used

Python (pdfplumber, openpyxl, python-docx, python-pptx), a plain HTML/CSS/JavaScript page, Excel,
NotebookLM and a free-tier assistant for **drafting and checking only**. No generative model writes any
answer a reader sees.

---

## Licence and reuse

Data: Government of Telangana publications, reused with attribution. Text, code and analysis:
Hudha Sultana, 2026. The method is documented so another state can repeat it.
