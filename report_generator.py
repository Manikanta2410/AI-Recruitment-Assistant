
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_report(results, suggestions):

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setTitle("Candidate Recruitment Report")

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "AI Recruitment Assistant Report")

    y -= 40

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(50, y, "Candidate Match Results")

    y -= 30

    pdf.setFont("Helvetica", 11)
    pdf.drawString(
        50, y,
        f"Job Match Score: {results['match_score']}%"
    )

    y -= 35

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Matched Skills")

    y -= 20

    pdf.setFont("Helvetica", 10)

    for skill in results["matched_skills"]:
        pdf.drawString(60, y, f"- {skill}")
        y -= 18

    y -= 15

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Missing Skills")

    y -= 20

    pdf.setFont("Helvetica", 10)

    for skill in results["missing_skills"]:
        pdf.drawString(60, y, f"- {skill}")
        y -= 18

    y -= 15

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Improvement Suggestions")

    y -= 20

    pdf.setFont("Helvetica", 10)

    for suggestion in suggestions:
        if y < 60:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)

        pdf.drawString(60, y, f"- {suggestion[:90]}")
        y -= 25

    pdf.save()

    buffer.seek(0)

    return buffer.getvalue()
