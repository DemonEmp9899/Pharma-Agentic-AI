from app.agents.web_search_agent import search_web
from app.llm.openai_client import chat
from app.core.config import USE_LLM

def run_web_intelligence(intent: dict) -> dict:
    query = (
        f"{intent.get('therapy_area')} drug repurposing "
        f"{intent.get('region')} low competition"
    )

    results = search_web(query)

    if not results:
        return {
            "summary": "No live web data available.",
            "sources": []
        }

    combined_text = "\n\n".join(r["content"] for r in results[:3])

    if USE_LLM:
        prompt = f"""
Using the information below, summarize the latest scientific and market
signals relevant to drug repurposing.

Data:
{combined_text}
"""
        summary = chat(prompt)
    else:
        summary = combined_text[:500]

    return {
        "summary": summary,
        "sources": [r["source"] for r in results]
    }
