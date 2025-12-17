from app.graph.execution_graph import build_graph

graph = build_graph()

def run_master_agent(user_query: str) -> dict:
    final_state = graph.invoke({"user_query": user_query})

    return {
        "intent": final_state["intent"],
        "agent_results": final_state["results"]
    }
