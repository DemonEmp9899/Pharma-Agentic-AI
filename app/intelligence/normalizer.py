def normalize_agent_results(agent_results: dict) -> dict:
    """
    Converts raw agent outputs into normalized numeric signals
    for scoring and comparison.
    """

    return {
        "market_demand_score": agent_results.get("market", {}).get("demand_score", 65),
        "competition_score": agent_results.get("patent", {}).get("competition_score", 60),
        "clinical_maturity_score": agent_results.get("clinical", {}).get("readiness_score", 70),
        "strategic_fit_score": agent_results.get("strategy", {}).get("fit_score", 75),
        "raw": agent_results
    }
