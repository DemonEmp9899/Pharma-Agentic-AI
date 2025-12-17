from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
import os

BASE_DIR = "app/static/reports"

def generate_pdf(intent: dict, report: dict) -> str:
    filename = f"pharma_report_{int(datetime.now().timestamp())}.pdf"
    filepath = os.path.join(BASE_DIR, filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "InnovPharma AI – Drug Repurposing Report")

    c.setFont("Helvetica", 10)
    c.drawString(50, height - 80, f"Generated on: {datetime.now().strftime('%d %b %Y, %H:%M')}")

    y = height - 120

    # ✅ Executive Summary
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Executive Summary")
    y -= 20

    c.setFont("Helvetica", 10)
    summary_text = (
        f"{intent.get('therapy_area', 'Target')} drug repurposing in "
        f"{intent.get('region', 'the selected region')} shows high opportunity due to "
        f"low competitive intensity, multiple patents nearing expiry, and "
        f"manageable clinical trial activity. This opportunity aligns well with "
        f"portfolio innovation and accelerated go-to-market strategies."
    )

    text = c.beginText(60, y)
    for line in summary_text.split(". "):
        text.textLine(line.strip())
    c.drawText(text)

    y = text.getY() - 20

    # Intent Summary
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Intent Summary")
    y -= 20
    c.setFont("Helvetica", 10)
    for k, v in intent.items():
        c.drawString(60, y, f"{k.capitalize()}: {v}")
        y -= 15

    y -= 10

    # Opportunity Score
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Opportunity Score")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(60, y, str(report["opportunity_score"]))

    y -= 20

    # Key Insights
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Key Insights")
    y -= 20
    c.setFont("Helvetica", 10)
    for insight in report["analysis"]["insights"]:
        c.drawString(60, y, f"- {insight}")
        y -= 15

    y -= 10

    # Recommendation
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Recommendation")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(60, y, report["analysis"]["recommendation"])

    c.save()
    return filename
