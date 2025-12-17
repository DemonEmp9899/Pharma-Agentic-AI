from langgraph.graph import StateGraph, END
from app.graph.state import AgentState, InputState
from app.graph.nodes import (
    intent_node,
    web_node,
    clinical_node,
    patent_node,
    market_node
)

def build_graph():
    graph = StateGraph(AgentState, input=InputState)

    graph.add_node("intent", intent_node)
    graph.add_node("web", web_node)
    graph.add_node("clinical", clinical_node)
    graph.add_node("patent", patent_node)
    graph.add_node("market", market_node)

    graph.set_entry_point("intent")

    graph.add_edge("intent", "web")
    graph.add_edge("intent", "clinical")
    graph.add_edge("intent", "patent")
    graph.add_edge("intent", "market")

    graph.add_edge("web", END)
    graph.add_edge("clinical", END)
    graph.add_edge("patent", END)
    graph.add_edge("market", END)

    return graph.compile()
