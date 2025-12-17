from app.intelligence.normalizer import normalize_agent_results
from app.intelligence.scoring import compute_opportunity_score
from app.intelligence.insights import generate_insights
from app.reports.executive_summary import build_executive_summary


def build_report(agent_results: dict, intent: dict) -> dict:
    """
    Builds a leadership-ready report object that can be
    rendered as PDF or dashboard output.
    """

    # Step 1: Normalize raw agent outputs
    normalized = normalize_agent_results(agent_results)

    # Step 2: Compute opportunity score (structured)
    score_obj = compute_opportunity_score(normalized)


    # Step 3: Generate structured insights
    insights = generate_insights(score_obj, normalized)

    # Step 4: Generate executive summary
    executive_summary = build_executive_summary(
        intent=intent,
        insights={
            "score": score_obj,
            "insights": insights,
            "normalized_data": normalized
        }
    )

    # Step 5: Assemble final report
    return {
        "title": "Drug Repurposing Opportunity Assessment",
        "executive_summary": executive_summary,
        "opportunity_score": score_obj["total"],          # ✅ number
        "score_breakdown": score_obj["breakdown"],        # ✅ REQUIRED
        "key_insights": insights,
        "normalized_data": normalized
    }
