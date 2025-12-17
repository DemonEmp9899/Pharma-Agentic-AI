from app.llm.openai_client import chat
from app.core.config import USE_LLM

def extract_intent(query: str) -> dict:
    if USE_LLM:
        prompt = f"""
Extract structured intent from the query below.

Query:
{query}

Return JSON with:
- therapy_area
- region
- focus
"""
        response = chat(prompt)
        try:
            import json
            return json.loads(response)
        except Exception:
            pass  # fallback below

    # Fallback heuristic
    return {
        "therapy_area": "Respiratory" if "respiratory" in query.lower() else "General",
        "region": "India" if "india" in query.lower() else "Global",
        "focus": "Low competition"
    }
