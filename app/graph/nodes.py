from app.graph.state import AgentState, InputState
from app.utils.intent_extractor import extract_intent
from app.agents.web_agent import run_web_intelligence
from app.agents.clinical_agent import run_clinical_intelligence
from app.agents.patent_agent import run_patent_intelligence
from app.agents.market_agent import run_market_intelligence


def intent_node(state: InputState) -> AgentState:
    intent = extract_intent(state["user_query"])
    return {
        "intent": intent,
        "results": {}
    }


def web_node(state: AgentState) -> dict:
    return {
        "results": {
            "web_intelligence": run_web_intelligence(state["intent"])
        }
    }


def clinical_node(state: AgentState) -> dict:
    return {
        "results": {
            "clinical_trials": run_clinical_intelligence(state["intent"])
        }
    }


def patent_node(state: AgentState) -> dict:
    return {
        "results": {
            "patents": run_patent_intelligence(state["intent"])
        }
    }


def market_node(state: AgentState) -> dict:
    return {
        "results": {
            "market": run_market_intelligence(state["intent"])
        }
    }
