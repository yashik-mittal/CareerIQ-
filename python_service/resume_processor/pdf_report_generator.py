
from io import BytesIO
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)

from reportlab.lib import colors
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER
from xml.sax.saxutils import escape


# --------------------------------------------------
# COLORS
# --------------------------------------------------

NAVY = colors.HexColor("#172554")
BLUE = colors.HexColor("#2563EB")
CYAN = colors.HexColor("#0891B2")
LIGHT_BLUE = colors.HexColor("#EFF6FF")
LIGHT_GREY = colors.HexColor("#F3F4F6")
DARK_GREY = colors.HexColor("#374151")
GREEN = colors.HexColor("#059669")
ORANGE = colors.HexColor("#D97706")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def safe_text(value):
    if value is None or value == "":
        return "Not available"

    if isinstance(value, list):
        return ", ".join(str(item) for item in value)

    return str(value)


def make_paragraph(value, style):
    return Paragraph(escape(safe_text(value)), style)


def create_section_heading(title, styles):
    return [
        Spacer(1, 12),
        Paragraph(escape(title), styles["SectionHeading"]),
        HRFlowable(
            width="100%",
            thickness=1,
            color=CYAN,
            spaceAfter=8
        )
    ]


def create_data_table(data, widths=None):
    table = Table(data, colWidths=widths, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GREY),
        ("TEXTCOLOR", (0, 1), (-1, -1), DARK_GREY),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.lightgrey),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))

    return table


# --------------------------------------------------
# MAIN PDF GENERATOR
# --------------------------------------------------

def generate_dashboard_pdf_report(analysis_data, output_path=None):

    """
    Generates a professional PDF report from the
    Career Intelligence Platform API response.

    Returns PDF bytes when output_path is not supplied.
    Saves the PDF when output_path is supplied.
    """

    if not isinstance(analysis_data, dict):
        raise ValueError("Analysis data must be a dictionary.")

    if output_path:
        pdf = SimpleDocTemplate(
            output_path,
            rightMargin=45,
            leftMargin=45,
            topMargin=45,
            bottomMargin=45
        )
    else:
        pdf_buffer = BytesIO()
        pdf = SimpleDocTemplate(
            pdf_buffer,
            rightMargin=45,
            leftMargin=45,
            topMargin=45,
            bottomMargin=45
        )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontSize=21,
        leading=27,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=8
    ))

    styles.add(ParagraphStyle(
        name="ReportSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=DARK_GREY,
        alignment=TA_CENTER,
        spaceAfter=15
    ))

    styles.add(ParagraphStyle(
        name="SectionHeading",
        parent=styles["Heading2"],
        fontSize=13,
        leading=17,
        textColor=NAVY,
        spaceBefore=8,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="SmallText",
        parent=styles["Normal"],
        fontSize=8,
        leading=12,
        textColor=DARK_GREY
    ))

    story = []

    # --------------------------------------------------
    # EXTRACT API DATA
    # --------------------------------------------------

    filename = analysis_data.get("filename", "Resume")
    total_skills = analysis_data.get("total_skills", 0)

    extracted_skills = analysis_data.get(
        "extracted_skills", []
    )

    categorized_skills = analysis_data.get(
        "categorized_skills", {}
    )

    skill_statistics = analysis_data.get(
        "skill_statistics", {}
    )

    skill_strength = analysis_data.get(
        "skill_strength", {}
    )

    career_recommendations = analysis_data.get(
        "career_recommendations", []
    )

    best_match = analysis_data.get("best_match", {})

    learning_recommendations = analysis_data.get(
        "learning_recommendations", []
    )

    roadmap_summary = analysis_data.get(
        "roadmap_summary", {}
    )

    # --------------------------------------------------
    # TITLE
    # --------------------------------------------------

    story.append(
        Paragraph(
            "CAREER INTELLIGENCE PLATFORM",
            styles["ReportTitle"]
        )
    )

    story.append(
        Paragraph(
            "AI-Powered Resume Analysis Report",
            styles["ReportSubtitle"]
        )
    )

    story.append(HRFlowable(
        width="100%",
        thickness=2,
        color=BLUE,
        spaceAfter=15
    ))

    story.append(Paragraph(
        f"<b>Resume:</b> {escape(str(filename))}",
        styles["Normal"]
    ))

    story.append(Paragraph(
        f"<b>Report Generated:</b> "
        f"{datetime.now().strftime('%d %B %Y, %I:%M %p')}",
        styles["Normal"]
    ))

    # --------------------------------------------------
    # OVERVIEW
    # --------------------------------------------------

    story.extend(create_section_heading(
        "1. Resume Overview", styles
    ))

    overview_data = [
        ["Metric", "Result"],
        ["Total Skills Identified", str(total_skills)],
        [
            "Overall Skill Strength",
            f"{skill_strength.get('overall_strength', 0)}%"
        ],
        [
            "Strongest Skill Category",
            safe_text(skill_statistics.get("strongest_category"))
        ],
        [
            "Best Career Match",
            safe_text(best_match.get("job_role"))
        ],
        [
            "Career Match Percentage",
            f"{best_match.get('match_percentage', 0)}%"
        ]
    ]

    story.append(create_data_table(
        overview_data,
        [3 * inch, 3.5 * inch]
    ))

    # --------------------------------------------------
    # EXTRACTED SKILLS
    # --------------------------------------------------

    story.extend(create_section_heading(
        "2. Extracted Resume Skills", styles
    ))

    story.append(Paragraph(
        escape(", ".join(extracted_skills) if extracted_skills else
               "No skills identified."),
        styles["Normal"]
    ))

    # --------------------------------------------------
    # SKILL CATEGORY DISTRIBUTION
    # --------------------------------------------------

    story.extend(create_section_heading(
        "3. Skill Category Distribution", styles
    ))

    category_counts = skill_statistics.get(
        "category_counts", {}
    )

    category_percentages = skill_statistics.get(
        "category_percentages", {}
    )

    category_data = [
        ["Category", "Skills", "Percentage"]
    ]

    for category, skills in categorized_skills.items():

        category_data.append([
            escape(str(category)),
            escape(", ".join(skills)),
            f"{category_percentages.get(category, 0)}%"
        ])

    if len(category_data) == 1:
        category_data.append([
            "Not available", "-", "-"
        ])

    story.append(create_data_table(
        category_data,
        [1.6 * inch, 3.5 * inch, 1.4 * inch]
    ))

    # --------------------------------------------------
    # SKILL STRENGTH
    # --------------------------------------------------

    story.extend(create_section_heading(
        "4. Skill Strength Analysis", styles
    ))

    strength_data = [
        ["Skill Level", "Skills"]
    ]

    for level, key in [
        ("Strong", "strong_skills"),
        ("Developing", "developing_skills"),
        ("Basic", "basic_skills")
    ]:

        skills = skill_strength.get(key, [])

        strength_data.append([
            level,
            escape(", ".join(skills) if skills else "None")
        ])

    story.append(create_data_table(
        strength_data,
        [1.5 * inch, 5 * inch]
    ))

    # --------------------------------------------------
    # CAREER RECOMMENDATIONS
    # --------------------------------------------------

    story.extend(create_section_heading(
        "5. Career Recommendations", styles
    ))

    career_data = [
        ["Career Role", "Match", "Matched Skills", "Missing Skills"]
    ]

    for career in career_recommendations:

        career_data.append([
            escape(str(career.get("job_role", "Unknown"))),
            f"{career.get('match_percentage', 0)}%",
            escape(", ".join(career.get("matched_skills", []))),
            escape(", ".join(career.get("missing_skills", [])))
        ])

    if len(career_data) == 1:
        career_data.append([
            "Not available", "-", "-", "-"
        ])

    story.append(create_data_table(
        career_data,
        [1.35 * inch, 0.65 * inch, 2.1 * inch, 2.4 * inch]
    ))

    # --------------------------------------------------
    # BEST MATCH
    # --------------------------------------------------

    story.extend(create_section_heading(
        "6. Best Career Match", styles
    ))

    story.append(Paragraph(
        f"<b>Recommended Role:</b> "
        f"{escape(str(best_match.get('job_role', 'Not available')))}",
        styles["Normal"]
    ))

    story.append(Spacer(1, 5))

    story.append(Paragraph(
        f"<b>Match Percentage:</b> "
        f"{best_match.get('match_percentage', 0)}%",
        styles["Normal"]
    ))

    # --------------------------------------------------
    # LEARNING ROADMAP
    # --------------------------------------------------

    story.extend(create_section_heading(
        "7. Personalized Learning Roadmap", styles
    ))

    story.append(Paragraph(
        f"<b>Target Role:</b> "
        f"{escape(str(roadmap_summary.get('target_role', 'Not available')))}",
        styles["Normal"]
    ))

    story.append(Paragraph(
        f"<b>Total Skills to Learn:</b> "
        f"{roadmap_summary.get('total_skills_to_learn', 0)}",
        styles["Normal"]
    ))

    story.append(Paragraph(
        f"<b>High Priority:</b> "
        f"{roadmap_summary.get('high_priority_skills', 0)}"
        f" &nbsp;&nbsp; <b>Medium Priority:</b> "
        f"{roadmap_summary.get('medium_priority_skills', 0)}",
        styles["Normal"]
    ))

    story.append(Spacer(1, 10))

    roadmap_data = [
        ["Skill", "Priority", "Topics", "Duration"]
    ]

    for item in learning_recommendations:

        roadmap_data.append([
            escape(str(item.get("skill", "Unknown")).title()),
            escape(str(item.get("priority", "Normal"))),
            escape(str(item.get("topics", "Not available"))),
            escape(str(item.get("duration", "Not available")))
        ])

    if len(roadmap_data) == 1:
        roadmap_data.append([
            "No recommendations", "-", "-", "-"
        ])

    story.append(create_data_table(
        roadmap_data,
        [1.15 * inch, 0.85 * inch, 3.2 * inch, 1.3 * inch]
    ))

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    story.append(Spacer(1, 25))

    story.append(HRFlowable(
        width="100%",
        thickness=1,
        color=colors.lightgrey
    ))

    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Generated by Career Intelligence Platform. "
        "This report is based on automated resume analysis "
        "and should be reviewed alongside your actual experience.",
        styles["SmallText"]
    ))

    # --------------------------------------------------
    # BUILD PDF
    # --------------------------------------------------

    pdf.build(story)

    if output_path:
        return output_path

    pdf_buffer.seek(0)
    return pdf_buffer.getvalue()
