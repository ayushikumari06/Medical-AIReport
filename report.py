from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from datetime import datetime

def generate_report(data):
    doc = SimpleDocTemplate("report.pdf", pagesize=letter)

    styles = getSampleStyleSheet()
    content = []

    # Title
    content.append(Paragraph("Medical AI Report", styles['Title']))
    content.append(Spacer(1, 20))

    # Date
    content.append(Paragraph(
        f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        styles['Normal']
    ))
    content.append(Spacer(1, 15))

    # Disease
    content.append(Paragraph("<b>Predicted Disease:</b>", styles['Heading2']))
    content.append(Paragraph(str(data.get("result", "N/A")), styles['Normal']))
    content.append(Spacer(1, 15))

    # OCR Text
    content.append(Paragraph("<b>Prescription Text:</b>", styles['Heading2']))
    
    text = data.get("text", "No text extracted")
    text = text.replace("\n", "<br/>")

    content.append(Paragraph(text, styles['Normal']))
    content.append(Spacer(1, 15))

    # Precautions
    content.append(Paragraph("<b>Precautions:</b>", styles['Heading2']))
    content.append(Paragraph(
        "Take rest, drink water, consult a doctor if needed.",
        styles['Normal']
    ))
    content.append(Spacer(1, 15))

    # Disclaimer
    content.append(Paragraph("<b>Disclaimer:</b>", styles['Heading3']))
    content.append(Paragraph(
        "This is AI-generated and not a substitute for a doctor.",
        styles['Normal']
    ))

    doc.build(content) 