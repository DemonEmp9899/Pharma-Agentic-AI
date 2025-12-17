from typing import TypedDict, Dict, Any
from typing_extensions import Annotated
from langgraph.graph import StateGraph

def merge_dicts(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
    return {**a, **b}

class InputState(TypedDict):
    user_query: str

class AgentState(TypedDict):
    intent: Dict[str, Any]
    results: Annotated[Dict[str, Any], merge_dicts]
