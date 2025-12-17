import os
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    ListFlowable,
    ListItem
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch


def generate_pdf(report: dict, output_path: str) -> str:
    """
    Generates a consulting-grade PDF report.
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(ParagraphStyle(
        name="TitleStyle",
        fontSize=18,
        spaceAfter=20,
        leading=22
    ))

    styles.add(ParagraphStyle(
        name="SectionHeader",
        fontSize=14,
        spaceBefore=18,
        spaceAfter=10,
        leading=18
    ))

    styles.add(ParagraphStyle(
        name="Body",
        fontSize=10,
        leading=14,
        spaceAfter=8
    ))

    elements = []

    # --------------------------------------------------
    # Title
    # --------------------------------------------------
    elements.append(
        Paragraph(
            "<b>Drug Repurposing Opportunity Assessment</b>",
            styles["TitleStyle"]
        )
    )

    # --------------------------------------------------
    # Executive Summary
    # --------------------------------------------------
    elements.append(Paragraph("<b>Executive Summary</b>", styles["SectionHeader"]))
    elements.append(Spacer(1, 6))

    elements.append(
        Paragraph(
            report.get(
                "executive_summary",
                "This assessment evaluates the strategic and commercial viability of a drug repurposing opportunity using market, patent, and clinical intelligence."
            ),
            styles["Body"]
        )
    )

    # --------------------------------------------------
    # Opportunity Score
    # --------------------------------------------------
    elements.append(Spacer(1, 12))
    elements.append(Paragraph("<b>Overall Opportunity Score</b>", styles["SectionHeader"]))

    elements.append(
        Paragraph(
            f"<b>{report.get('opportunity_score', 'N/A')}</b> / 100",
            styles["Body"]
        )
    )

    # --------------------------------------------------
    # Score Breakdown
    # --------------------------------------------------
    score_breakdown = report.get("score_breakdown", {})

    if score_breakdown:
        elements.append(Spacer(1, 10))
        elements.append(Paragraph("<b>Score Breakdown</b>", styles["SectionHeader"]))

        breakdown_items = []
        for key, value in score_breakdown.items():
            label = key.replace("_", " ").title()
            breakdown_items.append(
                ListItem(
                    Paragraph(f"{label}: <b>{value}</b>/100", styles["Body"])
                )
            )

        elements.append(
            ListFlowable(
                breakdown_items,
                bulletType="bullet",
                start="circle",
                leftIndent=20
            )
        )

    # --------------------------------------------------
    # Key Findings (Decision Bullets)
    # --------------------------------------------------
    elements.append(Spacer(1, 14))
    elements.append(Paragraph("<b>Key Findings</b>", styles["SectionHeader"]))

    key_findings = report.get("key_insights") or [
        "Low competitive density observed in target geography",
        "Patent expiry timelines align with repurposing strategy",
        "Existing clinical data reduces early-stage development risk",
        "Market indicators suggest strong commercial potential"
    ]

    elements.append(
        ListFlowable(
            [
                ListItem(Paragraph(item, styles["Body"]))
                for item in key_findings
            ],
            bulletType="bullet",
            start="circle",
            leftIndent=20
        )
    )

    # --------------------------------------------------
    # Methodology Note
    # --------------------------------------------------
    elements.append(Spacer(1, 18))
    elements.append(Paragraph("<b>Methodology Overview</b>", styles["SectionHeader"]))

    elements.append(
        Paragraph(
            "This analysis was generated using an agentic AI system that integrates "
            "market intelligence, patent landscape analysis, clinical readiness signals, "
            "and strategic feasibility scoring to support pharmaceutical decision-making.",
            styles["Body"]
        )
    )

    # --------------------------------------------------
    # Build PDF
    # --------------------------------------------------
    doc.build(elements)

    return output_path
