
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.units import mm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from xml.sax.saxutils import escape
from datetime import datetime


NAVY = colors.HexColor("#172554")
BLUE = colors.HexColor("#2563EB")
LIGHT_BLUE = colors.HexColor("#EFF6FF")
GREEN = colors.HexColor("#15803D")
LIGHT_GREEN = colors.HexColor("#DCFCE7")
RED = colors.HexColor("#B91C1C")
LIGHT_RED = colors.HexColor("#FEE2E2")
GREY = colors.HexColor("#64748B")
LIGHT_GREY = colors.HexColor("#F1F5F9")
DARK = colors.HexColor("#1E293B")


def generate_report(
    filename,
    candidate_name,
    email,
    phone,
    domain,
    score,
    matched_skills,
    missing_skills,
    recommendation
):

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=23,
        leading=29,
        textColor=colors.white,
        alignment=TA_LEFT,
        spaceAfter=5
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#DBEAFE"),
        leading=15
    )

    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=18,
        textColor=NAVY,
        spaceBefore=8,
        spaceAfter=9
    )

    normal_style = ParagraphStyle(
        "ReportNormal",
        parent=styles["Normal"],
        fontSize=9.5,
        leading=15,
        textColor=DARK
    )

    small_style = ParagraphStyle(
        "SmallText",
        parent=styles["Normal"],
        fontSize=8,
        leading=12,
        textColor=GREY
    )

    label_style = ParagraphStyle(
        "Label",
        parent=styles["Normal"],
        fontSize=8,
        leading=11,
        textColor=GREY
    )

    value_style = ParagraphStyle(
        "Value",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=14,
        textColor=DARK
    )

    content = []

    safe_name = escape(str(candidate_name))
    safe_email = escape(str(email))
    safe_phone = escape(str(phone))
    safe_domain = escape(str(domain))
    safe_recommendation = escape(str(recommendation))

    score = max(0, min(100, int(score)))

    matched_skills = list(matched_skills or [])
    missing_skills = list(missing_skills or [])

    # HEADER

    header_data = [[
        Paragraph("AI RESUME SCREENING", subtitle_style),
        Paragraph(
            "CANDIDATE ASSESSMENT REPORT",
            ParagraphStyle(
                "HeaderRight",
                parent=subtitle_style,
                alignment=2
            )
        )
    ], [
        Paragraph("Recruitment Intelligence Platform", title_style),
        ""
    ]]

    header_table = Table(
        header_data,
        colWidths=[110 * mm, 65 * mm],
        rowHeights=[9 * mm, 20 * mm]
    )

    header_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("SPAN", (0, 1), (1, 1)),
        ("LEFTPADDING", (0, 0), (-1, -1), 13),
        ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    content.append(header_table)
    content.append(Spacer(1, 9 * mm))

    content.append(Paragraph(
        "Candidate Evaluation",
        section_style
    ))

    content.append(Paragraph(
        "This report summarizes the candidate's resume analysis "
        "and its relevance to the supplied job description.",
        normal_style
    ))

    content.append(Spacer(1, 5 * mm))

    # SCORE CARD

    score_color = GREEN if score >= 70 else BLUE

    score_data = [[
        Paragraph(
            f'<font size="30" color="{score_color.hexval()}">'
            f'<b>{score}%</b></font>',
            ParagraphStyle(
                "Score",
                parent=normal_style,
                alignment=TA_CENTER,
                leading=35
            )
        ),
        Paragraph(
            "<b>Overall Resume Match</b><br/>"
            "<font color='#64748B' size='9'>"
            "Combined semantic and skill-based assessment"
            "</font>",
            normal_style
        )
    ]]

    score_table = Table(
        score_data,
        colWidths=[45 * mm, 130 * mm],
        rowHeights=[25 * mm]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
        ("BOX", (0, 0), (-1, -1), 0.8, BLUE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10)
    ]))

    content.append(score_table)
    content.append(Spacer(1, 7 * mm))

    # CANDIDATE INFORMATION

    content.append(Paragraph(
        "01  Candidate Information",
        section_style
    ))

    candidate_data = [
        [
            Paragraph("<b>Candidate Name</b>", label_style),
            Paragraph("<b>Email Address</b>", label_style)
        ],
        [
            Paragraph(safe_name, value_style),
            Paragraph(safe_email, value_style)
        ],
        [
            Paragraph("<b>Phone Number</b>", label_style),
            Paragraph("<b>Detected Domain</b>", label_style)
        ],
        [
            Paragraph(safe_phone, value_style),
            Paragraph(safe_domain, value_style)
        ]
    ]

    candidate_table = Table(
        candidate_data,
        colWidths=[87.5 * mm, 87.5 * mm]
    )

    candidate_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREY),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.white),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))

    content.append(candidate_table)
    content.append(Spacer(1, 5 * mm))

    # SKILL ANALYSIS

    content.append(Paragraph(
        "02  Skill Analysis",
        section_style
    ))

    matched_text = (
        ", ".join(escape(str(skill)) for skill in matched_skills)
        if matched_skills else "No matching skills identified."
    )

    missing_text = (
        ", ".join(escape(str(skill)) for skill in missing_skills)
        if missing_skills else "No missing skills identified."
    )

    skill_data = [
        [
            Paragraph("<b>Matched Skills</b>", normal_style),
            Paragraph("<b>Missing Skills</b>", normal_style)
        ],
        [
            Paragraph(matched_text, normal_style),
            Paragraph(missing_text, normal_style)
        ]
    ]

    skill_table = Table(
        skill_data,
        colWidths=[87.5 * mm, 87.5 * mm]
    )

    skill_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT_GREEN),
        ("BACKGROUND", (1, 0), (1, -1), LIGHT_RED),
        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10)
    ]))

    content.append(skill_table)
    content.append(Spacer(1, 6 * mm))

    # RECOMMENDATION

    content.append(Paragraph(
        "03  Screening Recommendation",
        section_style
    ))

    recommendation_data = [[
        Paragraph(
            f"<b>{safe_recommendation}</b><br/>"
            "<font size='9'>"
            "Based on the calculated resume matching score."
            "</font>",
            normal_style
        )
    ]]

    recommendation_table = Table(
        recommendation_data,
        colWidths=[175 * mm]
    )

    recommendation_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
        ("BOX", (0, 0), (-1, -1), 0.8, BLUE),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12)
    ]))

    content.append(recommendation_table)
    content.append(Spacer(1, 8 * mm))

    # DISCLAIMER

    content.append(HRFlowable(
        width="100%",
        thickness=0.7,
        color=colors.HexColor("#CBD5E1")
    ))

    content.append(Spacer(1, 3 * mm))

    content.append(Paragraph(
        "<b>Important Note:</b> This score is an automated similarity "
        "and skill-matching estimate. It is not a hiring probability "
        "or a substitute for human evaluation.",
        small_style
    ))

    content.append(Spacer(1, 4 * mm))

    content.append(Paragraph(
        f"Report generated on: {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
        small_style
    ))

    def add_footer(canvas, document):
        canvas.saveState()

        canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
        canvas.line(
            18 * mm,
            14 * mm,
            A4[0] - 18 * mm,
            14 * mm
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(GREY)

        canvas.drawString(
            18 * mm,
            9 * mm,
            "AI Resume Screening System"
        )

        canvas.drawRightString(
            A4[0] - 18 * mm,
            9 * mm,
            f"Page {document.page}"
        )

        canvas.restoreState()

    doc.build(
        content,
        onFirstPage=add_footer,
        onLaterPages=add_footer
    )
