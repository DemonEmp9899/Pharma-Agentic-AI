import os

# Web search
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
USE_WEB_SEARCH = TAVILY_API_KEY is not None

# OpenRouter LLM
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
USE_LLM = OPENROUTER_API_KEY is not None
