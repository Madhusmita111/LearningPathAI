def calculate_recommendation_score(
    skill_match,
    goal_relevance,
    difficulty_fit,
    time_fit,
    quality_score
):
    """
    Calculate weighted recommendation score.
    """

    score = (
        0.35 * skill_match +
        0.25 * goal_relevance +
        0.15 * difficulty_fit +
        0.10 * time_fit +
        0.15 * quality_score
    )

    return round(score, 3)


def rank_resources(resources):
    """
    Sort resources based on recommendation score.
    """

    return sorted(
        resources,
        key=lambda x: x["recommendation_score"],
        reverse=True
    )