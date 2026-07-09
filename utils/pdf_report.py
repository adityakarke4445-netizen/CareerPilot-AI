from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
    filename,
    resume_details,
    ats_score,
    resume_rating,
    missing_skills,
    suggestions,
    recommended_roles
):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("<b>CareerPilot AI Report</b>", styles["Title"]))

    elements.append(Paragraph(f"<b>Name:</b> {resume_details['name']}", styles["BodyText"]))
    elements.append(Paragraph(f"<b>Email:</b> {resume_details['email']}", styles["BodyText"]))
    elements.append(Paragraph(f"<b>ATS Score:</b> {ats_score}%", styles["BodyText"]))
    elements.append(Paragraph(f"<b>Resume Rating:</b> {resume_rating}", styles["BodyText"]))

    elements.append(Paragraph("<br/><b>Missing Skills</b>", styles["Heading2"]))

    for skill in missing_skills:
        elements.append(Paragraph(f"• {skill}", styles["BodyText"]))

    elements.append(Paragraph("<br/><b>AI Suggestions</b>", styles["Heading2"]))

    for suggestion in suggestions:
        elements.append(Paragraph(f"• {suggestion}", styles["BodyText"]))

    elements.append(Paragraph("<br/><b>Recommended Roles</b>", styles["Heading2"]))

    for role in recommended_roles:
        elements.append(Paragraph(f"• {role}", styles["BodyText"]))

    doc.build(elements)