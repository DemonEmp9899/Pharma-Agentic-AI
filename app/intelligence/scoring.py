def compute_opportunity_score(normalized: dict) -> dict:
    """
    Computes weighted portfolio score for a drug repurposing opportunity.
    Returns both total score and explainable breakdown.
    """

    # --- Market Attractiveness (30%) ---
    market_score = min(100, normalized.get("market_demand_score", 60))

    # --- Competition & Patent (25%) ---
    competition_score = min(100, normalized.get("competition_score", 65))

    # --- Clinical Readiness (25%) ---
    clinical_score = min(100, normalized.get("clinical_maturity_score", 70))

    # --- Strategic Fit (20%) ---
    strategy_score = min(100, normalized.get("strategic_fit_score", 75))

    total_score = round(
        (0.30 * market_score) +
        (0.25 * competition_score) +
        (0.25 * clinical_score) +
        (0.20 * strategy_score),
        1
    )

    return {
        "total": total_score,
        "breakdown": {
            "market_attractiveness": market_score,
            "competition_patent": competition_score,
            "clinical_readiness": clinical_score,
            "strategic_fit": strategy_score
        }
    }
