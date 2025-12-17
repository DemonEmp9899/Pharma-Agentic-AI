def build_dashboard_data(report: dict) -> dict:
    score = report["opportunity_score"]
    normalized = report["normalized_data"]

    return {
        "kpis": {
            "opportunity_score": score,
            "market_competition": normalized["market_competition"],
            "active_trials": normalized["active_trials"],
            "patent_expiry_count": normalized["patent_expiry_count"]
        },
        "charts": {
            "competition_vs_opportunity": {
                "competition": normalized["market_competition"],
                "score": score
            },
            "clinical_activity": {
                "active_trials": normalized["active_trials"]
            }
        }
    }
