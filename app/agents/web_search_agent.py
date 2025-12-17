from tavily import TavilyClient
from app.core.config import TAVILY_API_KEY, USE_WEB_SEARCH

def search_web(query: str, max_results: int = 5) -> list:
    if not USE_WEB_SEARCH:
        return []

    client = TavilyClient(api_key=TAVILY_API_KEY)

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=max_results
    )

    return [
        {
            "title": r.get("title"),
            "content": r.get("content"),
            "source": r.get("url")
        }
        for r in response.get("results", [])
    ]
