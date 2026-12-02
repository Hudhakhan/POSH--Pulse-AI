#!/usr/bin/env python3
"""Markdown -> styled DOCX for the POSH-Pulse submission.

Handles: # ## ### headings, paragraphs, - bullets, 1. numbered lists, | tables |,
> blockquotes, **bold**, *italic*, `code`, [text](url) links, --- rules.
"""
import re
import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x14, 0x22, 0x3A)
GOLD = RGBColor(0x8A, 0x64, 0x1E)
GREY = RGBColor(0x5B, 0x64, 0x72)
INK = RGBColor(0x1B, 0x24, 0x33)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def add_hyperlink(paragraph, url, text, color="1F4E79", underline=True):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    c = OxmlElement("w:color")
    c.set(qn("w:val"), color)
    rPr.append(c)
    if underline:
        u = OxmlElement("w:u")
        u.set(qn("w:val"), "single")
        rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    new_run.append(t)
    hl.append(new_run)
    paragraph._p.append(hl)


TOKEN = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`|\[[^\]]+?\]\([^)]+?\))")


def rich(paragraph, text, base_size=10.5, color=INK, bold=False):
    for chunk in TOKEN.split(text):
        if not chunk:
            continue
        if chunk.startswith("**") and chunk.endswith("**"):
            r = paragraph.add_run(chunk[2:-2])
            r.bold = True
            r.font.size = Pt(base_size)
            r.font.color.rgb = color
        elif chunk.startswith("`") and chunk.endswith("`"):
            r = paragraph.add_run(chunk[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(base_size - 0.5)
            r.font.color.rgb = RGBColor(0x2B, 0x3A, 0x53)
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            r = paragraph.add_run(chunk[1:-1])
            r.italic = True
            r.font.size = Pt(base_size)
            r.font.color.rgb = color
        elif chunk.startswith("["):
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", chunk)
            if m:
                add_hyperlink(paragraph, m.group(2), m.group(1))
            else:
                paragraph.add_run(chunk)
        else:
            r = paragraph.add_run(chunk)
            r.bold = bold
            r.font.size = Pt(base_size)
            r.font.color.rgb = color


def setup(doc):
    sec = doc.sections[0]
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.2)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15


def footer(doc, text):
    p = doc.sections[0].footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.size = Pt(8)
    r.font.color.rgb = GREY


def cover(doc, title, subtitle, author, extra_lines):
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(title)
    r.font.size = Pt(30)
    r.font.bold = True
    r.font.name = "Georgia"
    r.font.color.rgb = NAVY
    p = doc.add_paragraph()
    r = p.add_run(subtitle)
    r.font.size = Pt(14)
    r.italic = True
    r.font.name = "Georgia"
    r.font.color.rgb = GREY
    doc.add_paragraph()
    line = doc.add_paragraph()
    r = line.add_run("─" * 30)
    r.font.color.rgb = GOLD
    doc.add_paragraph()
    p = doc.add_paragraph()
    r = p.add_run(author)
    r.font.size = Pt(13)
    r.bold = True
    r.font.color.rgb = INK
    for ln in extra_lines:
        p = doc.add_paragraph()
        r = p.add_run(ln)
        r.font.size = Pt(10.5)
        r.font.color.rgb = GREY
    doc.add_page_break()


def convert(md_path, out_path):
    lines = open(md_path, encoding="utf-8").read().split("\n")
    doc = Document()
    setup(doc)

    # document header block: "# AI Project Report" + **Name:** ...
    body = []
    i = 0
    while i < len(lines):
        body.append(lines[i])
        i += 1

    title = "POSH-Pulse AI: Local Committee Finder & Tracker"
    cover(doc,
          "POSH-Pulse AI",
          "Local Committee Finder & Tracker — a district-level audit of POSH Act Local Committees in Telangana",
          "Hudha Sultana",
          ["AICW Fellowship 2.0  ·  Final Project Submission  ·  December 2026",
           "Institution: ______________________________",
           "Department: ______________________________",
           "Live prototype: site-3dd71066f5b041bbb63ba4b2ea733a4f.freebuff.page",
           "Repository: github.com/Hudhakhan/POSH--Pulse-AI"])

    footer(doc, "POSH-Pulse AI  ·  Local Committee Finder & Tracker  ·  Hudha Sultana  ·  AICW Fellowship 2.0")

    n = len(body)
    i = 0
    while i < n:
        raw = body[i]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", body[i + 1].strip()):
            rows = []
            while i < n and body[i].strip().startswith("|"):
                rows.append([c.strip() for c in body[i].strip().strip("|").split("|")])
                i += 1
            header = rows[0]
            data = [r for r in rows[2:]] if len(rows) > 1 else []
            table = doc.add_table(rows=1, cols=len(header))
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            hdr = table.rows[0].cells
            for j, h in enumerate(header):
                hdr[j].text = ""
                p = hdr[j].paragraphs[0]
                rich(p, h, base_size=9, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True)
                shade(hdr[j], "14223A")
            for r in data:
                cells = table.add_row().cells
                for j, c in enumerate(r[: len(header)]):
                    cells[j].text = ""
                    p = cells[j].paragraphs[0]
                    rich(p, c, base_size=9)
            doc.add_paragraph()
            continue

        if stripped == "---":
            p = doc.add_paragraph()
            r = p.add_run("─" * 34)
            r.font.color.rgb = RGBColor(0xC8, 0xC1, 0xB2)
            i += 1
            continue

        if stripped.startswith("# "):
            doc.add_heading(stripped[2:].strip(), level=1)
            i += 1
            continue
        if stripped.startswith("## "):
            doc.add_heading(stripped[3:].strip(), level=2)
            i += 1
            continue
        if stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=3)
            i += 1
            continue

        if stripped.startswith(">"):
            text = stripped.lstrip(">").strip()
            if not text:
                i += 1
                continue
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.space_before = Pt(2)
            rich(p, text, base_size=9.5, color=GREY)
            i += 1
            continue

        if re.match(r"^(\d+)\.\s", stripped):
            text = re.sub(r"^(\d+)\.\s", "", stripped)
            p = doc.add_paragraph(style="List Number")
            rich(p, text)
            i += 1
            continue

        if stripped.startswith("- "):
            text = stripped[2:].strip()
            p = doc.add_paragraph(style="List Bullet")
            rich(p, text)
            i += 1
            continue

        if stripped.startswith("☐") or stripped.startswith("☑"):
            p = doc.add_paragraph()
            rich(p, stripped, base_size=11)
            i += 1
            continue

        p = doc.add_paragraph()
        rich(p, stripped)
        i += 1

    # heading colours
    for h in doc.paragraphs:
        if h.style.name.startswith("Heading"):
            for r in h.runs:
                r.font.color.rgb = NAVY
                r.font.name = "Georgia"
            if h.style.name == "Heading 1":
                h.paragraph_format.space_before = Pt(18)
                h.paragraph_format.space_after = Pt(8)
            elif h.style.name == "Heading 2":
                h.paragraph_format.space_before = Pt(14)
                h.paragraph_format.space_after = Pt(6)

    doc.save(out_path)
    print("wrote", out_path, len(doc.paragraphs), "paragraphs", len(doc.tables), "tables")


if __name__ == "__main__":
    convert(sys.argv[1], sys.argv[2])
