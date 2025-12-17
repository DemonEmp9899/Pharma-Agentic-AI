from pydantic import BaseModel
from typing import Dict, Any

class AgentResponse(BaseModel):
    intent: Dict[str, Any]
    agent_results: Dict[str, Any]
