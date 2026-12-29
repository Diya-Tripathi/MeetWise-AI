from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch


def generate_pdf(title, summary, action_items,
                 decisions, deadlines,
                 filename="meeting_minutes.pdf",
                 issues=None, risks=None):

    """Generate a PDF report of meeting minutes."""

    document = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Heading1"],
        textColor=colors.HexColor("#17365D"),
        spaceAfter=15
    )

    story = []

    story.append(Paragraph("MEETING MINUTES", heading_style))
    story.append(Paragraph(f"<b>Meeting Title:</b> {title}", styles["Normal"]))
    story.append(Spacer(1, 20))

    # 1. Meeting Summary
    story.append(Paragraph("1. Meeting Summary", styles["Heading2"]))
    story.append(Paragraph(summary, styles["Normal"]))
    story.append(Spacer(1, 15))

    # 2. Action Items
    story.append(Paragraph("2. Action Items", styles["Heading2"]))

    action_data = [["Responsible Person", "Assigned Task"]]

    for item in action_items:
        action_data.append([
            item.get("person", "Not specified"),
            item.get("task", "Not specified")
        ])

    if len(action_data) == 1:
        action_data.append(["None", "No action items found"])

    action_table = Table(action_data, colWidths=[2*inch, 4*inch])

    action_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(action_table)
    story.append(Spacer(1, 15))

    # 3. Key Decisions
    story.append(Paragraph("3. Key Decisions", styles["Heading2"]))

    if decisions:
        for decision in decisions:
            story.append(Paragraph(f"• {decision}", styles["Normal"]))
    else:
        story.append(Paragraph("No decisions recorded.", styles["Normal"]))

    story.append(Spacer(1, 15))

    # 4. Important Dates
    story.append(Paragraph("4. Important Dates", styles["Heading2"]))

    if deadlines:
        for deadline in deadlines:
            date = deadline.get("date", "Date unavailable")
            context = deadline.get("sentence", "")
            story.append(
                Paragraph(f"• {date}: {context}", styles["Normal"])
            )
    else:
        story.append(Paragraph("No dates detected.", styles["Normal"]))

    story.append(Spacer(1, 15))

    # 5. Unresolved Issues
    story.append(Paragraph("5. Unresolved Issues", styles["Heading2"]))

    if issues:
        for issue in issues:
            story.append(Paragraph(f"• {issue}", styles["Normal"]))
    else:
        story.append(Paragraph("No unresolved issues detected.", styles["Normal"]))

    story.append(Spacer(1, 15))

    # 6. Risk Analysis
    story.append(Paragraph("6. Risk Analysis", styles["Heading2"]))

    if risks:
        for risk in risks:
            story.append(Paragraph(f"• {risk}", styles["Normal"]))
    else:
        story.append(Paragraph("No risks detected.", styles["Normal"]))

    document.build(story)

    return filename