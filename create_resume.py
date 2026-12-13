#!/usr/bin/env python3
"""Generate a clean DOCX resume from a JSON source file.

This script formats supplied facts; it does not invent resume content.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Flowable, HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer,
)

ROOT = Path(__file__).resolve().parent
GENERAL_LATEST = ROOT / "resumes" / "general" / "latest" / "latest_resume.docx"
GENERAL_PDF = ROOT / "resumes" / "general" / "latest" / "latest_resume.pdf"
COMPANY_DIR = ROOT / "resumes" / "company-wise"
DEFAULT_SOURCE = ROOT / "resumes" / "general" / "resume-data.json"
TNR_DIR = Path("/System/Library/Fonts/Supplemental")
TNR_REGULAR = TNR_DIR / "Times New Roman.ttf"
TNR_BOLD = TNR_DIR / "Times New Roman Bold.ttf"


def register_tnr() -> None:
    if not TNR_REGULAR.is_file() or not TNR_BOLD.is_file():
        raise SystemExit("Times New Roman fonts were not found in the system font directory.")
    pdfmetrics.registerFont(TTFont("TimesNewRoman", str(TNR_REGULAR)))
    pdfmetrics.registerFont(TTFont("TimesNewRoman-Bold", str(TNR_BOLD)))
    pdfmetrics.registerFontFamily(
        "TimesNewRoman", normal="TimesNewRoman", bold="TimesNewRoman-Bold",
        italic="TimesNewRoman", boldItalic="TimesNewRoman-Bold",
    )


class JobHeader(Flowable):
    """Single-column title/date line with dates aligned to the right margin."""

    def __init__(self, title: str, dates: str, width: float, current_role: bool = False):
        super().__init__()
        self.title = title
        self.dates = dates
        self.width = width
        self.font_size = 11 if current_role else 10.5
        self.height = 15

    def draw(self) -> None:
        self.canv.setFillColor(colors.black)
        self.canv.setFont("TimesNewRoman-Bold", self.font_size)
        self.canv.drawString(0, 2, self.title)
        if self.dates:
            self.canv.setFillColor(colors.HexColor("#404040"))
            self.canv.setFont("TimesNewRoman", 9.5)
            self.canv.drawRightString(self.width, 2, self.dates)


def clean_name(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._ -]+", "", value).strip().replace(" ", "_")
    return value or "Company"


def init_source(path: Path) -> None:
    if path.exists():
        raise SystemExit(f"Source already exists: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    blank = {
        "name": "Lukmaan",
        "headline": "",
        "contact_line": "",
        "location": "",
        "summary": "",
        "skills": [],
        "experience": [],
        "certifications": [],
        "education": [],
        "projects": [],
    }
    path.write_text(json.dumps(blank, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Created blank resume source: {path}")
    print("Fill it from verified source material before generating a resume.")


def add_section_heading(doc: Document, title: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(title.upper())
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(12.5)
    run.font.color.rgb = RGBColor(23, 54, 93)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "3")
    bottom.set(qn("w:color"), "B7B7B7")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_bullet(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Mm(5)
    p.paragraph_format.first_line_indent = Mm(-3.5)
    p.paragraph_format.space_after = Pt(1.4)
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.keep_together = True
    r = p.add_run("•  " + str(text))
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)


def add_resume_content(doc: Document, data: dict[str, Any]) -> None:
    name = str(data.get("name", "")).strip()
    if not name:
        raise SystemExit("Resume source needs a verified 'name'.")

    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(14)
    section.bottom_margin = Mm(14)
    section.left_margin = Mm(16)
    section.right_margin = Mm(16)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(2.5)
    normal.paragraph_format.line_spacing = 1.08

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(name)
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(21)
    r.font.color.rgb = RGBColor(0, 0, 0)

    for value, size, color in (
        (data.get("headline", ""), 10.5, RGBColor(0, 0, 0)),
        (data.get("contact_line", ""), 9.25, RGBColor(64, 64, 64)),
        (data.get("location", ""), 9.5, RGBColor(64, 64, 64)),
    ):
        if value:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(str(value))
            r.font.name = "Times New Roman"
            r.font.size = Pt(size)
            r.font.color.rgb = color

    summary = str(data.get("summary", "")).strip()
    if summary:
        add_section_heading(doc, "Professional Summary")
        doc.add_paragraph(summary)

    experiences = data.get("experience", [])
    if experiences:
        add_section_heading(doc, "Professional Experience")
        for item in experiences:
            title = str(item.get("title", "")).strip()
            company = str(item.get("company", "")).strip()
            dates = str(item.get("dates", "")).strip()
            current_role = "present" in dates.casefold()
            job_size = 11 if current_role else 10.5
            p = doc.add_paragraph()
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.tab_stops.add_tab_stop(Mm(178), WD_TAB_ALIGNMENT.RIGHT)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(title)
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(job_size)
            if dates:
                r = p.add_run("\t" + dates)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(64, 64, 64)
            company_p = doc.add_paragraph()
            company_p.paragraph_format.keep_with_next = True
            company_p.paragraph_format.space_after = Pt(1)
            r = company_p.add_run(company)
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(job_size)
            if item.get("location"):
                r = company_p.add_run(" | " + str(item["location"]))
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(64, 64, 64)
            for bullet in item.get("bullets", []):
                add_bullet(doc, str(bullet))

    skills = data.get("skills", [])
    if skills:
        add_section_heading(doc, "Technical Skills")
        for group in skills:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(1.5)
            if isinstance(group, dict):
                r = p.add_run(str(group.get("category", "")) + ": ")
                r.bold = True
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                p.add_run(str(group.get("items", "")))
            else:
                p.add_run(str(group))

    certifications = data.get("certifications", [])
    if certifications:
        add_section_heading(doc, "Certifications")
        for item in certifications:
            if isinstance(item, str):
                add_bullet(doc, item)
            else:
                name = str(item.get("name", "")).strip()
                issuer = str(item.get("issuer", "")).strip()
                date = str(item.get("date", "")).strip()
                add_bullet(doc, " | ".join(x for x in (name, issuer, date) if x))

    education = data.get("education", [])
    if education:
        add_section_heading(doc, "Education")
        for item in education:
            if isinstance(item, str):
                p = doc.add_paragraph(item)
            else:
                parts = [str(item.get(k, "")).strip() for k in ("degree", "institution", "dates")]
                p = doc.add_paragraph(" | ".join(x for x in parts if x))
            p.paragraph_format.space_after = Pt(1.5)

    projects = data.get("projects", [])
    if projects:
        add_section_heading(doc, "Selected Projects")
        for item in projects:
            title = str(item.get("title", "")).strip()
            description = str(item.get("description", "")).strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            if title:
                p.add_run(title).bold = True
            if description:
                p.add_run(" — " + description if title else description)


def add_pdf_content(output: Path, data: dict[str, Any]) -> None:
    """Create a text-based, ATS-readable PDF with the same sections as the DOCX."""
    register_tnr()
    doc = SimpleDocTemplate(
        str(output), pagesize=A4,
        rightMargin=16 * 72 / 25.4, leftMargin=16 * 72 / 25.4,
        topMargin=14 * 72 / 25.4, bottomMargin=14 * 72 / 25.4,
        title=f"{data.get('name', 'Resume')} - Resume",
    )
    styles = getSampleStyleSheet()
    ink = colors.HexColor("#000000")
    navy = colors.HexColor("#17365D")
    grey = colors.HexColor("#404040")
    available_width = A4[0] - 2 * (16 * 72 / 25.4)
    styles.add(ParagraphStyle(
        name="ResumeName", parent=styles["Normal"], fontName="TimesNewRoman-Bold",
        fontSize=21, leading=23, alignment=1, textColor=ink, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="ResumeHeadline", parent=styles["Normal"], fontName="TimesNewRoman",
        fontSize=10.5, leading=12, alignment=1, textColor=ink, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="ResumeContact", parent=styles["Normal"], fontName="TimesNewRoman",
        fontSize=9.25, leading=10.5, alignment=1, textColor=grey, spaceAfter=1,
    ))
    styles.add(ParagraphStyle(
        name="ResumeSection", parent=styles["Normal"], fontName="TimesNewRoman-Bold",
        fontSize=12.5, leading=14, textColor=navy, spaceBefore=6, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="ResumeBody", parent=styles["Normal"], fontName="TimesNewRoman",
        fontSize=10, leading=10.8, textColor=ink, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="ResumeJob", parent=styles["Normal"], fontName="TimesNewRoman-Bold",
        fontSize=10.75, leading=12, textColor=ink, spaceBefore=3, spaceAfter=1,
    ))
    styles.add(ParagraphStyle(
        name="ResumeCompany", parent=styles["Normal"], fontName="TimesNewRoman-Bold",
        fontSize=10.5, leading=12, textColor=ink, spaceAfter=1,
    ))
    styles.add(ParagraphStyle(
        name="ResumeMeta", parent=styles["Normal"], fontName="TimesNewRoman",
        fontSize=9.5, leading=10.5, textColor=grey, spaceAfter=1,
    ))
    styles.add(ParagraphStyle(
        name="ResumeBullet", parent=styles["ResumeBody"], leftIndent=14,
        firstLineIndent=-8, bulletIndent=0, spaceAfter=1.5, keepTogether=True,
    ))

    def esc(value: Any) -> str:
        from xml.sax.saxutils import escape
        return escape(str(value or "")).replace("\n", "<br/>")

    story = [
        Paragraph(esc(data.get("name")), styles["ResumeName"]),
        Paragraph(esc(data.get("headline")), styles["ResumeHeadline"]),
        Paragraph(esc(data.get("contact_line")), styles["ResumeContact"]),
        Paragraph(esc(data.get("location")), styles["ResumeContact"]),
    ]

    def heading(text: str) -> None:
        story.extend([Spacer(1, 2), Paragraph(esc(text.upper()), styles["ResumeSection"]),
                      HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#D8E2DE"),
                                 spaceAfter=3)])

    summary = str(data.get("summary", "")).strip()
    if summary:
        heading("Professional Summary")
        story.append(Paragraph(esc(summary), styles["ResumeBody"]))
    if data.get("experience"):
        heading("Professional Experience")
        for item in data["experience"]:
            current_role = "present" in str(item.get("dates", "")).casefold()
            block = [JobHeader(
                str(item.get("title", "")), str(item.get("dates", "")), available_width,
                current_role,
            )]
            company = esc(item.get("company", ""))
            if item.get("location"):
                block.append(Paragraph(
                    company + " <font name='TimesNewRoman' size='9.5' color='#404040'> | "
                    + esc(item["location"]) + "</font>",
                    ParagraphStyle(
                        f"ResumeCompany{'Current' if current_role else 'Previous'}",
                        parent=styles["ResumeCompany"],
                        fontSize=11 if current_role else 10.5,
                    ),
                ))
            else:
                block.append(Paragraph(
                    company,
                    ParagraphStyle(
                        f"ResumeCompany{'Current' if current_role else 'Previous'}",
                        parent=styles["ResumeCompany"],
                        fontSize=11 if current_role else 10.5,
                    ),
                ))
            for bullet in item.get("bullets", []):
                block.append(Paragraph("• " + esc(bullet), styles["ResumeBullet"]))
            story.append(KeepTogether(block))
    if data.get("skills"):
        heading("Technical Skills")
        for group in data["skills"]:
            if isinstance(group, dict):
                story.append(Paragraph(
                    f"<b>{esc(group.get('category'))}:</b> {esc(group.get('items'))}",
                    styles["ResumeBody"],
                ))
            else:
                story.append(Paragraph(esc(group), styles["ResumeBody"]))
    if data.get("certifications"):
        heading("Certifications")
        for item in data["certifications"]:
            name = item if isinstance(item, str) else item.get("name", "")
            story.append(Paragraph("• " + esc(name), styles["ResumeBullet"]))
    if data.get("education"):
        heading("Education")
        for item in data["education"]:
            if isinstance(item, str):
                line = item
            else:
                line = " | ".join(str(item.get(key, "")).strip()
                                  for key in ("degree", "institution", "dates")
                                  if str(item.get(key, "")).strip())
            story.append(Paragraph(esc(line), styles["ResumeBody"]))
    doc.build(story)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_SOURCE, help="JSON resume source")
    parser.add_argument("--variant", choices=("general", "company"), default="general")
    parser.add_argument("--company", help="Company name for a company-specific version")
    parser.add_argument("--output", type=Path, help="Optional explicit DOCX output path")
    parser.add_argument("--pdf-output", type=Path, help="Optional explicit PDF output path")
    parser.add_argument("--no-pdf", action="store_true", help="Generate only the DOCX")
    parser.add_argument("--init", action="store_true", help="Create a blank general resume JSON source")
    args = parser.parse_args()

    if args.init:
        init_source(args.input)
        return
    if args.variant == "company" and not args.company:
        parser.error("--company is required when --variant company is used")
    if not args.input.is_file():
        raise SystemExit(f"Resume source not found: {args.input}. Create it with --init first.")
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {args.input}: {exc}") from exc
    if not isinstance(data, dict):
        raise SystemExit("Resume source must be a JSON object.")

    if args.output:
        output = args.output
    elif args.variant == "company":
        output = COMPANY_DIR / f"{clean_name(args.company or '')}_resume.docx"
    else:
        output = GENERAL_LATEST
    output.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    add_resume_content(doc, data)
    doc.save(output)
    print(f"Created {args.variant} resume: {output}")
    if not args.no_pdf:
        pdf_output = args.pdf_output or output.with_suffix(".pdf")
        pdf_output.parent.mkdir(parents=True, exist_ok=True)
        add_pdf_content(pdf_output, data)
        print(f"Created PDF resume: {pdf_output}")


if __name__ == "__main__":
    main()
