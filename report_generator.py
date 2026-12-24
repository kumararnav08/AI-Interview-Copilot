
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from xml.sax.saxutils import escape


def generate_pdf(row, filename="Interview_Report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(
        "AI Interview Copilot",
        styles["Title"]
    ))

    story.append(Paragraph(
        "Candidate Performance Report",
        styles["Heading2"]
    ))

    story.append(Spacer(1, 20))

    fields = [
        ("Interview ID", row[0]),
        ("Role", row[1]),
        ("Date", row[13]),
        ("Overall Score", f"{row[4]}/100"),
        ("Relevance", f"{row[5]}/100"),
        ("Accuracy", f"{row[6]}/100"),
        ("Clarity", f"{row[7]}/100"),
        ("Completeness", f"{row[8]}/100")
    ]

    for label, value in fields:
        story.append(Paragraph(
            f"<b>{label}:</b> {escape(str(value))}",
            styles["Normal"]
        ))
        story.append(Spacer(1, 8))

    sections = [
        ("Interview Question", row[2]),
        ("Candidate Answer", row[3]),
        ("Strengths", row[9]),
        ("Areas to Improve", row[10]),
        ("Suggestions", row[11]),
        ("Improved Answer", row[12])
    ]

    for heading, content in sections:
        story.append(Spacer(1, 15))
        story.append(Paragraph(heading, styles["Heading2"]))
        story.append(Paragraph(
            escape(str(content)).replace("\n", "<br/>"),
            styles["BodyText"]
        ))

    doc.build(story)

    return filename
