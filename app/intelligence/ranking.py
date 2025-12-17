def rank_opportunities(reports: list) -> list:
    """
    Sorts multiple opportunity reports by total score.
    """

    return sorted(
        reports,
        key=lambda r: r["opportunity_score"],
        reverse=True
    )
