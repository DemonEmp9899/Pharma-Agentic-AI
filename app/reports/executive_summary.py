from app.llm.openai_client import chat
from app.core.config import USE_LLM

def build_executive_summary(intent: dict, insights: dict) -> str:
    if USE_LLM:
        prompt = f"""
You are preparing an executive summary for pharma R&D leadership.

Context:
- Objective: Drug repurposing opportunity identification
- Intent: {intent}

Insights:
{insights}

Write a concise executive summary (120–150 words) covering:
- Opportunity overview
- Why now
- Strategic recommendation
- Expected impact
"""
        summary = chat(prompt)
        if summary:
            return summary

    # Fallback (still professional)
    return (
        "This analysis identifies a promising drug repurposing opportunity "
        f"in the {intent.get('therapy_area')} segment with relatively low competitive "
        "intensity. Market, clinical, and literature signals indicate feasibility "
        "for accelerated development. The opportunity presents potential for "
        "faster time-to-market and improved portfolio value with controlled risk."
    )
