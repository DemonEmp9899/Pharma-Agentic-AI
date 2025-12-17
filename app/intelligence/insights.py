def generate_insights(score_obj: dict, normalized: dict) -> list[str]:
    score = score_obj["total"]

    insights = []

    if score >= 70:
        insights.append("High opportunity identified with strong commercial potential.")
    elif score >= 50:
        insights.append("Moderate opportunity with selective strategic value.")
    else:
        insights.append("Low opportunity based on current signals.")

    if normalized.get("market", {}).get("competition", 100) < 40:
        insights.append("Low competitive density in target market.")

    if normalized.get("patent", {}).get("expiry_window", 0) > 5:
        insights.append("Patent timelines align well with repurposing strategy.")

    if normalized.get("clinical", {}).get("existing_trials"):
        insights.append("Existing clinical data reduces early-stage risk.")

    return insights
