#!/usr/bin/env python3
"""Build the POSH-Pulse AI submission deck (14 slides, 16:9)."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

NAVY   = RGBColor(0x14, 0x22, 0x3A)
NAVY2  = RGBColor(0x1E, 0x30, 0x4D)
CREAM  = RGBColor(0xF8, 0xF5, 0xEE)
INK    = RGBColor(0x1B, 0x24, 0x33)
GREY   = RGBColor(0x5B, 0x64, 0x72)
GOLD   = RGBColor(0xB8, 0x86, 0x2F)
AMBER  = RGBColor(0xC2, 0x6B, 0x18)
GREEN  = RGBColor(0x2F, 0x6F, 0x63)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
RULE   = RGBColor(0xD8, 0xD1, 0xC2)

SERIF = "Georgia"
SANS  = "Calibri"

W = Inches(13.333)
H = Inches(7.5)

prs = Presentation()
prs.slide_width = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]


def tb(slide, x, y, w, h, text, size=18, color=INK, bold=False, font=SANS,
       align=PP_ALIGN.LEFT, spacing=1.0, anchor=MSO_ANCHOR.TOP, italic=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.name = font
        r.font.color.rgb = color
    return box


def bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def rule(slide, x, y, w, color=RULE, thick=0.02):
    ln = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(thick))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()
    ln.shadow.inherit = False
    return ln


def band(slide, color=NAVY, h=0.16):
    b = slide.shapes.add_shape(1, 0, 0, W, Inches(h))
    b.fill.solid()
    b.fill.fore_color.rgb = color
    b.line.fill.background()
    b.shadow.inherit = False


def new_slide(title, kicker=None, dark=False, number=None):
    s = prs.slides.add_slide(BLANK)
    bg(s, CREAM)
    band(s, NAVY)
    y = 0.62
    if kicker:
        tb(s, 0.85, y, 11.5, 0.3, kicker.upper(), size=11, color=GOLD, bold=True)
        y += 0.4
    tb(s, 0.85, y, 11.6, 0.9, title, size=30, color=NAVY, bold=True, font=SERIF,
       anchor=MSO_ANCHOR.TOP)
    rule(s, 0.85, y + 0.86, 1.4, GOLD, 0.035)
    if number is not None:
        tb(s, 11.9, 6.85, 0.9, 0.3, str(number).zfill(2), size=11, color=GREY, align=PP_ALIGN.RIGHT)
    tb(s, 0.85, 6.85, 8.0, 0.3, "POSH-Pulse AI  ·  Local Committee Finder & Tracker", size=9, color=GREY)
    return s


def stat(slide, x, y, big, label, color=NAVY, w=2.6, bigsize=46):
    tb(slide, x, y, w, 0.9, big, size=bigsize, color=color, bold=True, font=SERIF)
    tb(slide, x, y + 0.78, w, 1.0, label, size=12, color=GREY, spacing=1.15)


def card(slide, x, y, w, h, heading, body, accent=NAVY, hsize=13, bsize=11.5):
    box = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = RULE
    box.line.width = Pt(0.75)
    box.shadow.inherit = False
    strip = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(0.055), Inches(h))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()
    strip.shadow.inherit = False
    tb(slide, x + 0.24, y + 0.18, w - 0.45, 0.4, heading, size=hsize, color=accent, bold=True)
    tb(slide, x + 0.24, y + 0.62, w - 0.45, h - 0.8, body, size=bsize, color=INK, spacing=1.22)


def bullets(slide, x, y, w, items, size=15, gap=0.52, color=INK, dot=GOLD):
    for i, it in enumerate(items):
        yy = y + i * gap
        d = slide.shapes.add_shape(9, Inches(x), Inches(yy + 0.09), Inches(0.09), Inches(0.09))
        d.fill.solid()
        d.fill.fore_color.rgb = dot
        d.line.fill.background()
        d.shadow.inherit = False
        tb(slide, x + 0.26, yy, w - 0.26, gap, it, size=size, color=color, spacing=1.18)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- 1 title
s = prs.slides.add_slide(BLANK)
bg(s, NAVY)
band(s, GOLD, 0.12)
tb(s, 1.0, 1.35, 10.5, 0.4, "AICW FELLOWSHIP 2.0  ·  PROJECT SUBMISSION  ·  2026", size=12, color=GOLD, bold=True)
tb(s, 1.0, 1.95, 11.4, 1.9, "POSH-Pulse AI", size=60, color=WHITE, bold=True, font=SERIF)
tb(s, 1.0, 3.05, 11.4, 0.9, "Local Committee Finder & Tracker", size=34, color=RGBColor(0xDD, 0xD6, 0xC6), font=SERIF, italic=True)
rule(s, 1.02, 4.1, 2.0, GOLD, 0.03)
tb(s, 1.0, 4.35, 9.6, 1.0,
   "Telangana has a committee for every one of its 33 districts.\nThis is the first public record of what that committee actually is.",
   size=17, color=RGBColor(0xE7, 0xE2, 0xD7), spacing=1.35)
tb(s, 1.0, 5.85, 6.0, 1.0, "Hudha Sultana", size=16, color=WHITE, bold=True)
tb(s, 1.0, 6.18, 8.0, 0.4, "Public accountability data  ·  SDG 5 and SDG 16", size=12, color=RGBColor(0xB9, 0xC2, 0xCF))
notes(s, "Open with the one sentence: every district has a committee on paper, and no woman can find hers. "
         "Say nothing about technology for the first minute.")

# ---------------------------------------------------------------- 2 problem
s = new_slide("India has the law. It does not have a findable institution.", "The problem", number=2)
tb(s, 0.85, 2.15, 6.5, 3.6,
   "Under the POSH Act 2013, every district must have a Local Committee. It is the only legal "
   "route for a woman who works in a shop with six staff, a home, a construction site or a "
   "small tailoring unit — anyone whose workplace has no Internal Committee to walk into.\n\n"
   "The committee exists on paper in all 33 districts of Telangana. The woman cannot get to it.",
   size=15, spacing=1.3)
card(s, 7.9, 2.15, 4.6, 1.35, "Two government documents", "One lists 177 members and offices. The other lists constitution dates and file numbers. Neither publishes a committee phone number or email.", NAVY)
card(s, 7.9, 3.65, 4.6, 1.35, "No way to ask", "Both print individuals' personal mobile numbers, which this project will not republish. A directory a woman cannot use is not a directory.", AMBER)
card(s, 7.9, 5.15, 4.6, 1.35, "And it is ageing", "31 of 33 committees were constituted more than three years ago, past the term Section 7(2) allows, with no reconstitution published.", GREEN)
notes(s, "The law is fine. The last mile is missing. Keep the beneficiary concrete: one woman, one shop, six staff.")

# ---------------------------------------------------------------- 3 who
s = new_slide("Who this is for", "The user, not the data", number=3)
tb(s, 0.85, 2.2, 5.4, 3.4,
   "A woman in the unorganised sector — domestic work, a small shop, a construction site, "
   "a tailoring unit, home-based piece work. Her workplace has fewer than ten employees, so "
   "there is no Internal Committee to complain to.\n\n"
   "Her legal forum is the district Local Committee. Today she would have to open two "
   "government PDFs, match district names that are spelled differently in each, and still "
   "not know which office to walk into.", size=15, spacing=1.3)
stat(s, 7.0, 2.3, "14%", "of women who experienced violence ever sought any help (NFHS-5, 2019–21)", w=2.8)
stat(s, 10.0, 2.3, "95%", "of those who did seek help turned to family or friends, not an institution", color=AMBER, w=3.0)
rule(s, 7.0, 4.55, 5.6, RULE)
tb(s, 7.0, 4.8, 5.6, 1.6,
   "A forum that cannot be located guarantees that outcome. The project does not "
   "try to change minds about reporting. It removes the reason a woman gives up before "
   "she reaches the body the law already gave her.", size=14, color=INK, spacing=1.3, italic=True)
notes(s, "Do not claim the project reduces harassment. It removes one obstacle: not knowing where to go.")

# ---------------------------------------------------------------- 4 law
s = new_slide("What the law asks for, and what the record shows", "The yardstick", number=4)
items = [
    ("Section 6", "The District Collector is the District Officer and must constitute a Local Committee in every district."),
    ("Section 7", "A chairperson plus at least five members; the chairperson should be an independent person, not a government officer."),
    ("Section 7(2)", "A chairperson's or member's term is capped at three years, measured from appointment."),
    ("Section 6(2)", "A nodal officer must forward a complaint to the committee within seven days."),
]
for i, (h, b) in enumerate(items):
    card(s, 0.85 + i * 3.05, 2.2, 2.85, 1.95, h, b, NAVY, hsize=13, bsize=11)
tb(s, 0.85, 4.5, 11.6, 0.4, "Measured against that yardstick, on the two published records, as at 14 November 2026:", size=14, color=GREY)
stat(s, 0.85, 5.0, "31", "committees past the three-year term, no reconstitution published", w=3.0)
stat(s, 3.95, 5.0, "6", "districts list only 4 members, one short of the five required", w=3.0, color=AMBER)
stat(s, 7.05, 5.0, "12", "chairpersons also hold a government post", w=2.8, color=GREEN)
stat(s, 10.0, 5.0, "0", "committees publish their own office phone or email", w=3.0, color=RGBColor(0x9B, 0x2C, 0x2C))
notes(s, "Quote the section numbers. The audit is only as strong as the yardstick it is measured against.")

# ---------------------------------------------------------------- 5 built
s = new_slide("What was built", "Four deliverables from one pipeline", number=5)
parts = [
    ("1. The dataset", "33 districts, 177 named people, 33 constitution dates and file numbers, joined from two government sources with a documented alias map for six spelling differences."),
    ("2. The public directory", "One page, no login: search any district in English, Telugu or Hindi, open its card, read the office, date, chairperson, member count and every gap."),
    ("3. The grounded assistant", "A rule-based engine that answers only from those rows, names its source, and refuses when the record has no answer. No generated facts."),
    ("4. The audit report", "Every figure traced to a document, a page and a date checked. What is published, what is missing, and what is out of date."),
]
for i, (h, b) in enumerate(parts):
    card(s, 0.85 + (i % 2) * 5.95, 2.15 + (i // 2) * 2.15, 5.6, 1.9, h, b, NAVY if i % 3 else GOLD, hsize=15, bsize=12)
tb(s, 0.85, 6.5, 11.6, 0.4, "Live: site-3dd71066f5b041bbb63ba4b2ea733a4f.freebuff.page  ·  open data, no analytics, nothing collected", size=11, color=GREY)
notes(s, "Four things, each checkable by someone who does not trust me.")

# ---------------------------------------------------------------- 6 findings
s = new_slide("What the records show", "Findings", number=6)
tb(s, 0.85, 2.1, 5.6, 1.4,
   "Every district appears on paper. The published record is where the failure starts — "
   "not in the absence of a committee, but in what the state prints about it.", size=15, spacing=1.3)
bullets(s, 0.85, 3.4, 5.7, [
    "All 33 districts have a published committee with named people.",
    "31 of 33 are past the three-year term, with no reconstitution published.",
    "6 districts list four members where the Act requires five.",
    "12 of 33 chairpersons also hold a government post.",
    "0 of 33 publish an office telephone number or an office email.",
], size=13, gap=0.55)
card(s, 7.0, 2.1, 5.5, 1.7, "Nationally, the same shape", "Local Committee details are uploaded for 777 districts, but a District Officer is named in 646 and a nodal officer in 624 — the official who actually receives the complaint (Lok Sabha USQ 2324, 13 Feb 2026).", NAVY, hsize=13, bsize=11.5)
card(s, 7.0, 4.0, 5.5, 1.5, "And almost nobody uses it", "300 complaints nationally since August 2024. Telangana: 2 received, 0 disposed (USQ 2490). That is not a sign nothing happens; it is a sign nothing is recorded.", AMBER, hsize=13, bsize=11.5)
card(s, 7.0, 5.65, 5.5, 1.15, "The mechanism", "Sexual harassment appears once in 119 pages of Mission Shakti guidelines, and 'Local Committee' never appears — no mandate, no indicator, no reporting field.", GREEN, hsize=13, bsize=10.5)
notes(s, "The newest finding explains the others: the committee is absent from the scheme that funds the department responsible for it.")

# ---------------------------------------------------------------- 7 calls
s = new_slide("Then we tested the number instead of trusting it", "The contact record · 1 December 2026", number=7)
tb(s, 0.85, 2.15, 4.6, 2.2,
   "33 calls. 32 districts. One call per published office route, logged with its date "
   "and outcome. Rajanna Sircilla was never dialled, and the record says so.", size=14, spacing=1.3)
rows = [("22", "wrong number, or an office that said the committee is not theirs", RGBColor(0x9B, 0x2C, 0x2C), 4.4),
        ("6", "an office that could not confirm the committee", AMBER, 1.4),
        ("4", "rang, no answer", GREY, 1.0),
        ("1", "confirmed the committee (Bhadradri Kothagudem, second call)", GREEN, 0.5)]
y = 2.2
for big, label, col, barw in rows:
    tb(s, 5.8, y, 0.8, 0.5, big, size=26, color=col, bold=True, font=SERIF)
    bar = s.shapes.add_shape(1, Inches(6.6), Inches(y + 0.12), Inches(barw), Inches(0.26))
    bar.fill.solid(); bar.fill.fore_color.rgb = col; bar.line.fill.background(); bar.shadow.inherit = False
    tb(s, 6.6, y + 0.44, 5.9, 0.5, label, size=11.5, color=GREY)
    y += 1.12
rule(s, 0.85, 6.35, 11.6, RULE)
tb(s, 0.85, 6.5, 11.6, 0.8,
   "So the page stops pretending the telephone is the route: each card carries its own result, and the routes that work — 181, the District Legal Services Authority, the Collector's office, the WCD&SC desk, a 30-day RTI — sit above the list.",
   size=12.5, color=INK, spacing=1.2)
notes(s, "This is the slide to be proudest of. Say plainly: most numbers fail, and we publish that rather than hiding it. "
         "A reviewer trusts a project that reports its own bad news.")

# ---------------------------------------------------------------- 8 page
s = new_slide("The page a woman actually uses", "Prototype", number=8)
def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


BOXW, BOXH = 3.9, 3.15
for i, (f, cap) in enumerate([
        ("01_home.png", "One search box, four audit counts, three languages"),
        ("02_district_card.png", "Every district card carries its own call result"),
        ("03_compliance_dashboard.png", "All 33 districts, sortable, with the office and email column")]):
    path = os.path.join("submission/05_Screenshots", f)
    if os.path.exists(path):
        iw, ih = png_size(path)
        ar = iw / ih
        if ar >= BOXW / BOXH:
            pw, ph = BOXW, BOXW / ar
        else:
            ph, pw = BOXH, BOXH * ar
        px = 0.85 + i * 4.1 + (BOXW - pw) / 2
        py = 2.15 + (BOXH - ph) / 2
        s.shapes.add_picture(path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))
    tb(s, 0.85 + i * 4.1, 5.5, 3.9, 0.9, cap, size=11.5, color=GREY, spacing=1.2)
tb(s, 0.85, 6.45, 11.6, 0.4, "Static page, no server, no database, no tracking. Works on a phone, prints, and loads in one file.", size=11.5, color=INK)
notes(s, "If a live demo fails, these three screenshots carry the whole claim.")

# ---------------------------------------------------------------- 9 assistant
s = new_slide("The assistant answers only what the record contains", "AI design", number=9)
tb(s, 0.85, 2.15, 5.5, 2.6,
   "Not a chatbot. A matching engine: it identifies the district and the intent, then renders "
   "the answer from the verified row and prints the source line under it.\n\n"
   "With 33 records, retrieval beats generation. A confident wrong address in a safety "
   "context is worse than no answer at all.", size=14, spacing=1.3)
card(s, 6.8, 2.1, 5.7, 1.35, "\u201cWhere is the Khammam Local Committee?\u201d", "Office, constitution date, file number, chairperson, member count, the Collectorate line, and what is not published — with its source.", NAVY, hsize=11.5, bsize=11)
card(s, 6.8, 3.6, 5.7, 1.0, "\u201cఖమ్మం లోకల్ కమిటీ ఎక్కడ ఉంది?\u201d", "The same answer in Telugu, with the Telugu source label.", GREEN, hsize=11.5, bsize=11)
card(s, 6.8, 4.75, 5.7, 1.0, "\u201cWhich district has the best committee?\u201d", "\u201cI do not have a verified answer for that… so I will not guess.\u201d", AMBER, hsize=11.5, bsize=11)
card(s, 6.8, 5.9, 5.7, 0.95, "\u201cI am being harassed at work\u201d", "Routes to the District Officer, Helpline 181 and DLSA. It takes no complaint and asks for no details.", NAVY, hsize=11.5, bsize=10.5)
notes(s, "Explain the refusal as a feature, not a limitation. Then show the harassment routing: the tool never becomes custodian of a complaint.")

# ---------------------------------------------------------------- 10 privacy
s = new_slide("Privacy and ethics, as design decisions", "Guardrails", number=10)
bullets(s, 0.85, 2.2, 5.7, [
    "No personal mobile numbers and no personal email addresses published anywhere.",
    "The 177 members are named in a role context only — never with a personal contact.",
    "No complaints taken, no case details asked, no survivor interviewed.",
    "No analytics, no question logging, no server: the page never sends what you type.",
    "Contact tests are kept in the reader's own browser, not on a server.",
], size=13.5, gap=0.72)
card(s, 7.0, 2.2, 5.5, 2.1, "Why this matters for the audit", "A report about protecting women must not expose 177 private individuals to harassment. The published member list carries a mobile for 172 people and 156 personal-domain emails; this project records the type of contact, never the value.", GREEN, hsize=13, bsize=11.5)
card(s, 7.0, 4.5, 5.5, 2.35, "Where the line sits", "General information, not legal advice. No claim that a number answered when it did not. No figure without a source and a date. Where the record is silent the page says \u201cnot published\u201d rather than filling the gap.", NAVY, hsize=13, bsize=11.5)
notes(s, "Say the privacy rule out loud: 177 people did not consent to being in a student project.")

# ---------------------------------------------------------------- 11 testing
s = new_slide("What was tested, and what broke", "Evidence of work", number=11)
stat(s, 0.85, 2.2, "83", "scripted checks passing across three automated suites (30 + 9 + 44)", w=3.4)
stat(s, 4.4, 2.2, "33", "contact attempts logged, each with date and outcome", w=3.0, color=AMBER)
stat(s, 7.5, 2.2, "3", "languages: English, Telugu, Hindi — including Telugu-script district names", w=3.0, color=GREEN)
stat(s, 10.6, 2.2, "14", "screenshot and document evidence files in this submission", w=2.4, color=GREY)
rule(s, 0.85, 4.5, 11.6, RULE)
tb(s, 0.85, 4.7, 5.5, 0.4, "Fixed after testing", size=14, color=NAVY, bold=True)
bullets(s, 0.85, 5.15, 5.5, [
    "Adilabad's published number turned out to be a fax line — corrected.",
    "Five districts contradicted the state portal — district sites used.",
    "The assistant said \u201cnot tested\u201d after calls were made — rewording fixed.",
], size=11.5, gap=0.55)
tb(s, 6.9, 4.7, 5.6, 0.4, "Known limits, stated not hidden", size=14, color=NAVY, bold=True)
bullets(s, 6.9, 5.15, 5.5, [
    "Meetings, per-district complaint counts and appointment dates are not published.",
    "One district (Rajanna Sircilla) was never called.",
    "Only one office in 33 confirmed its committee.",
], size=11.5, gap=0.55, dot=AMBER)
notes(s, "Read the failure list before the success numbers. That is what an evaluator is listening for.")

# ---------------------------------------------------------------- 12 proof
s = new_slide("What this proves", "Contribution", number=12)
card(s, 0.85, 2.15, 3.7, 3.4, "For a woman", "One question instead of two PDFs: a named office, a chairperson, a date, and an honest status — in her language, on a phone.", NAVY, hsize=15, bsize=12)
card(s, 4.75, 2.15, 3.7, 3.4, "For the record", "The first published-record audit of all 33 Telangana Local Committees, with a repeatable method any state can copy.", GOLD, hsize=15, bsize=12)
card(s, 8.65, 2.15, 3.8, 3.4, "For administrators", "A dated register of which committees are past tenure, which are under-composed, and which route actually reached an office.", GREEN, hsize=15, bsize=12)
tb(s, 0.85, 5.85, 11.6, 0.9,
   "Three fixes that follow, and cost almost nothing: put the Local Committee inside the mandate of the District Hub that already has staff in every district; make it a standing item for the district committee the Collector already chairs; add one field for it to the Mission Shakti reporting format.",
   size=13, color=INK, spacing=1.25, italic=True)
notes(s, "End with the asks, not with the technology.")

# ---------------------------------------------------------------- 13 next
s = new_slide("Next, and what would make it stronger", "Roadmap", number=13)
tb(s, 0.85, 2.15, 5.5, 0.4, "Immediately after submission", size=14, color=NAVY, bold=True)
bullets(s, 0.85, 2.6, 5.5, [
    "Call the WCD&SC desk (District Welfare Officer) rather than the Collectorate board, and re-test all 33.",
    "Ask five testers — including one Telugu-first reader — to use the page and record where they hesitate.",
    "Publish the 30-day RTI template that asks each district for its committee's last meeting date.",
], size=12, gap=0.72)
tb(s, 6.9, 2.15, 5.6, 0.4, "What would scale", size=14, color=NAVY, bold=True)
bullets(s, 6.9, 2.6, 5.5, [
    "The same audit run for a second state, proving the method travels.",
    "An office-line register updated each quarter, with the date of every check.",
    "A single reporting field in the district monitoring format, which is the cheapest fix of all.",
], size=12, gap=0.72)
rule(s, 0.85, 5.5, 11.6, RULE)
tb(s, 0.85, 5.75, 11.6, 1.0,
   "The honest summary: the state publishes a committee for every district and no reliable way to reach it. "
   "This project makes that visible, district by district, and gives a woman the routes that do work.",
   size=13.5, color=NAVY, spacing=1.25, bold=False, italic=True)
notes(s, "Do not promise features. Promise the telephone round and the tester round.")

# ---------------------------------------------------------------- 14 thanks
s = prs.slides.add_slide(BLANK)
bg(s, NAVY)
band(s, GOLD, 0.12)
tb(s, 1.0, 2.0, 11.0, 0.4, "THANK YOU", size=13, color=GOLD, bold=True)
tb(s, 1.0, 2.5, 11.0, 1.2, "POSH-Pulse AI", size=44, color=WHITE, bold=True, font=SERIF)
tb(s, 1.0, 3.55, 10.5, 1.2,
   "Local Committee Finder & Tracker  ·  33 districts of Telangana  ·  177 named members  ·  one honest call record",
   size=15, color=RGBColor(0xDD, 0xD6, 0xC6), spacing=1.3)
rule(s, 1.02, 4.75, 2.0, GOLD, 0.03)
tb(s, 1.0, 5.0, 11.0, 1.4,
   "Live page:  site-3dd71066f5b041bbb63ba4b2ea733a4f.freebuff.page\n"
   "Repository:  github.com/Hudhakhan/POSH--Pulse-AI\n"
   "Hudha Sultana  ·  AICW Fellowship 2.0  ·  2026",
   size=12.5, color=RGBColor(0xC9, 0xD1, 0xDC), spacing=1.6)
notes(s, "Leave this slide up during questions. The links are the evidence.")

out = "submission/03_Presentation/POSH_Pulse_AI_Project_PPT.pptx"
os.makedirs(os.path.dirname(out), exist_ok=True)
prs.save(out)
print("saved", out, os.path.getsize(out), "bytes,", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
