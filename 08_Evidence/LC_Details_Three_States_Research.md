# Local Committee details: Maharashtra, Karnataka, Delhi
### Deep search findings, 16 November 2026

Purpose: establish whether district-level Local Committee (LC/LCC) records under the POSH Act, 2013 can be compiled for Mumbai, Bengaluru and Delhi from official sources, and which fields each state actually publishes.

Comparison baseline — Telangana (already compiled, 33/33 districts):
office address · date constituted · file/order number · chairperson · member count · office contact (not published anywhere)

---

## 1. Maharashtra

### 1.1 What exists (official)

| Document | URL | Coverage | Fields |
|---|---|---|---|
| LCC Chairperson and Secretary list | https://womenchild.maharashtra.gov.in/sites/default/files/inline-files/LCCs_CHAIRPERSION_AND_SECREATARY_0.pdf | 36 districts (Mumbai City and Mumbai Suburban are separate rows) | District, chairperson name + mobile + email, secretary name + mobile + email |
| District Officer list | https://womenchild.maharashtra.gov.in/sites/default/files/inline-files/District_Collector_Name_0.pdf | 36 districts, grouped by 6 revenue divisions | District, officer name, designation, mobile, email |

Both are linked from https://womenchild.maharashtra.gov.in/en/nodal-officer-posh-act-dno-divisional-contact-no (page last updated 16 June 2025).

Measured on the extracted text:
- LCC file: 5,151 characters, 68 mobile numbers, 72 email addresses, **zero dates, zero addresses, zero order/file numbers**.
- District Officer file: 3,863 characters, 35 mobile numbers, 37 emails, **zero dates, zero order numbers**.

### 1.2 What exists in policy, not in data

- WCD circular dated 24 November 2023, no. रिटपी 2018/प्र.क्र.8/का-15: https://gr.maharashtra.gov.in/Site/Upload/Government%20Resolutions/Marathi/202311241802433330.pdf — directs District Officers to constitute LCCs and to **upload the committee and nodal officer details** on the department or state website (per Supreme Court direction). It cites GRs of 19.06.2014, 11.09.2014 and a circular of 19.06.2023. It does not itself list members.
- Mumbai City collector notice, 7 August 2024, "Regarding inviting applications from the social sector for Local Committee Chairman and Members at district level": https://mumbaicity.gov.in/en/document-category/notification/page/8 — the linked file (cdn.s3waas.gov.in .../2024080793.pdf) returns HTTP 404; the notice is visible, the document is dead.
- Maharashtra State Policy for Women lists "Details of LC members extensively publicised" as a monitoring indicator — i.e. not yet done.

### 1.3 Verdict for Mumbai
Name + role per district only. No office address, no constitution date, no order number, no member count, no office line. Contacts are personal mobiles and personal email (Gmail/Yahoo), which the project's privacy rule forbids publishing. **1.5 of 6 fields.**

---

## 2. Karnataka

### 2.1 The significant find — a 30-district official table

Karnataka State Commission for Women (KSCW) publishes:

**"Local Grievance Redressal Committees at District Offices"** (file named 30-DISTRICTS-...-LOCAL-COMPLAINTS-COMMITTEE-DETAILS.pdf)
- Live URL (blocked from this network, confirmed to exist): https://kscw.karnataka.gov.in/storage/pdf-files/30-DISTRICTS-IN-KARNATAKA-LOCAL-COMPLAINTS-COMMITTEE-DETAILS.pdf
- Read via Internet Archive snapshot of 26 Feb 2024: http://web.archive.org/web/20240226020506/https://kscw.karnataka.gov.in/storage/pdf-files/30-DISTRICTS-IN-KARNATAKA-LOCAL-COMPLAINTS-COMMITTEE-DETAILS.pdf
- Linked from the KSCW home page menu (https://kscw.karnataka.gov.in/english) under Contact Us.

Structure, measured: 6 pages, 10,197 characters, **30 numbered district rows**, columns:
district / office name · order number (ಆದೇಶ ಸಂಖ್ಯೆ) · date (ದಿನಾಂಕ) · committee type (local/internal) · chairperson · members (typically 5–15 names) · telephone · email

Important limits:
- Dates run **2010 to 2016** (26 date strings; examples 09-11-2015, 16-12-2014, 18-07-2016, 10-08-2016, 02-04-2016). That predates the Supreme Court's 31.01.2025 reconstitution deadline, so the committees listed may since have been reconstituted.
- The text is set in a **legacy non-Unicode Kannada font**: characters extract as mojibake, so the table cannot be parsed automatically without OCR or manual reading.
- Only 5 email addresses and a handful of landlines appear in the whole file; many rows have no contact at all.
- The page label says "Local **Grievance Redressal** Committees at District Offices", while the filename says Local Complaints Committee. Whether every row is a statutory POSH Local Committee, or an older district grievance committee, needs a Kannada reader to confirm.
- Bengaluru is present: a "District Office, Bengaluru district" row, order no. JAG(4)Misc/CR/243/2015-16, dated 18-07-2016; a separate Bengaluru Rural row (District and Sessions Judge office). Chair/member cells for the Bengaluru row are not reliably legible in extraction, and no phone or email appears for it.

### 2.2 Other Karnataka sources checked

| Source | Result |
|---|---|
| Dept of Prosecutions, "Local Committee" page (https://dop.karnataka.gov.in/info-3/Local+Committee/en) | Links one PDF, "Committee members and the POSH Act 2013" (LOCAL COMITTE.pdf). The host refused connections repeatedly; the copy on the Bengaluru Urban site is a 15-page scan with no text layer. Contents unverified. |
| Bengaluru Urban "SHe-Box Nodal Officers" (https://bengaluruurban.nic.in/en/she-box-nodal-officers/, updated 08.05.2025) | States an LCC exists; publishes only a **nodal officer contact PDF**, not members. |
| Bengaluru Rural (bangalorerural.nic.in), Mysuru, Udupi, Dharwad, Shivamogga | Nodal-officer tables or a 20.12.2024 LCC notice; none publish a full member list with office address and constitution date. |
| KSCW District Nodal Officer spreadsheet (She-BoxListofDNOs.xlsx) | Link verified on site; file not retrievable from this network. District nodal officers, not LCC members. |
| Karnataka e-Gazette (erajyapatra.karnataka.gov.in) | No POSH LCC constitution notification located. |

### 2.3 Verdict for Bengaluru
A real district table exists (order number, date, chairperson, members, some phones/emails) but it is **10 years old, in a legacy font, partly blank, and of uncertain statutory identity**. **3–4 of 6 fields, dated 2016 and requiring manual transcription.** Usable as historical evidence, not as a current directory.

---

## 3. Delhi

No state-wide list. Delhi is district by district; 11 districts.

| District | Record found | Fields |
|---|---|---|
| New Delhi | https://dmnewdelhi.delhi.gov.in/local-complaints-committee/ (updated 15.04.2026) | 3 names with roles: chairperson, member, member convenor. No date, no order number, no office, no contact |
| South | https://dmsouth.delhi.gov.in/document-category/posh-act/ — "Constitution of Local Committee order", listed 12.05.2026; "Name, Designation and Contact details of the Chairperson/Members, LCC", listed 24.08.2026 | Order (scan) carries F.No. 091728633/LCC/SDM(HQ)/2026/669-645, continues a 12.08.2025 order; 6 members named with designations; contact PDF gives mobile numbers |
| South-East | Notification 03.05.2024 (invitation for applications, no names); separate "Committee Constituted for IC/LC South East" 27.06.2023 | No verified member list |
| South-West | Sexual Harassment Cell page: nodal officer order dated 03.02.2026 + FAQ | No LCC member list |
| Central, East, North, North-East, North-West, Shahdara, West | No LCC constitution order or member list located on district sites | — |

The WCD Delhi link labelled "constitution of IC of DWCD" (wcd.delhi.gov.in) is an **Internal Committee** document, not a district LCC list.

### 3.1 Verdict for Delhi
**South district is the only complete-ish record** (dated order + order number + 6 members), but the contact details are personal mobiles. New Delhi has 3 names only. The other nine districts publish nothing usable. **2–4 of 6 fields for 1–2 districts.**

---

## 4. Field matrix against Telangana

| Field | Telangana (33/33) | Mumbai (36 districts) | Bengaluru (30 districts, 2016) | Delhi South (1 of 11) |
|---|---|---|---|---|
| Office address | Yes | No | No | No |
| Date constituted | Yes | No | Yes (order dates 2010–2016) | Yes (order 12.05.2026) |
| Order/file number | Yes | No | Yes | Yes |
| Chairperson | Yes | Yes | Yes | Yes |
| Full member list | Yes (count) | No | Yes (names) | Yes (6 names) |
| Office contact | No (not published) | Personal mobiles only | Some landlines | Personal mobiles |

---

## 5. Practical conclusions

1. **Karnataka is the one real upgrade available.** It is also the one that cannot be used safely as-is: the only district table is a 2016-era legacy-font document, and the current Bengaluru Urban page publishes nothing but a nodal officer's contact.
2. **Maharashtra gives names, not offices.** Publishing it would add 36 rows of "chairperson: name, secretary: name" with no address, date or order, and would require breaking the no-personal-mobile rule or dropping the contacts entirely.
3. **Delhi is one district deep.** South has a proper order; eight districts have nothing public.
4. **None of the three can match Telangana's five published fields for every district**, so mixing them into the 33-row table would create a visibly incomplete column.
5. **The finding is itself evidence.** Within one Act, Telangana publishes office, date, file number and chairperson for all 33 districts; Maharashtra publishes two names per district; Karnataka's only district table is a decade old; Delhi publishes a few districts only. That contrast belongs in the report's "beyond Telangana" paragraph.

## 6. Not verified / caveats

- Karnataka's 2023-dated or newer LCC constitution orders were not located; the Supreme Court compliance affidavits (May 2025) record most states as having constituted committees, so newer orders probably exist but are not published where I could reach them.
- The Karnataka KSCW PDF was read from a February 2024 archive snapshot; the live file may differ in date or coverage.
- The Dept of Prosecutions PDF and the KSCW DNO spreadsheet could not be downloaded from this network.
- South Delhi's order date reads 12.05.2026 in the listing; the scan's own date is hard to read and one OCR pass suggested 2-05-2026. Treat as "May 2026" until a human reads the scan.
- Delhi's eight districts may hold orders that are simply not online; absence of a public record is not proof that no committee exists.
