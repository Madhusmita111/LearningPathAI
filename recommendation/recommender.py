import json
from recommendation.skill_gap import calculate_skill_gaps
from recommendation.ranking import calculate_recommendation_score


def load_json(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_recommendations(
    current_skills,
    career_id,
    learner_level="Intermediate",
    weekly_hours=8,
    top_k=5
):

    careers = load_json("data/careers.json")
    resources = load_json("data/resources.json")

    career = next(
        (c for c in careers if c["id"] == career_id),
        None
    )

    if career is None:
        raise ValueError(f"Career '{career_id}' not found")

    required_skills = career["skills"]

    skill_gaps = calculate_skill_gaps(
        current_skills,
        required_skills
    )

    recommendations = []

    for resource in resources:

        matched_skills = []

        total_gap = 0

        for skill in resource["skills"]:

            if skill in skill_gaps:

                gap = skill_gaps[skill]["gap"]

                if gap > 0:
                    matched_skills.append(skill)
                    total_gap += gap

        if not matched_skills:
            continue

        skill_match = min(total_gap, 1.0)

        # Basic MVP scoring
        goal_relevance = 0.8

        difficulty_fit = (
            1.0
            if resource["difficulty"] == learner_level
            else 0.7
        )

        # Estimate whether resource fits weekly availability
        duration = resource["duration_hours"]

        if duration <= weekly_hours * 2:
            time_fit = 1.0
        else:
            time_fit = 0.6

        quality_score = resource.get(
            "quality_score",
            0.8
        )

        score = calculate_recommendation_score(
            skill_match,
            goal_relevance,
            difficulty_fit,
            time_fit,
            quality_score
        )

        recommendations.append({

            "resource": resource,

            "matched_skills": matched_skills,

            "recommendation_score": score,

            "reason": (
                f"This resource addresses your "
                f"{', '.join(matched_skills)} skill gap."
            )
        })

    recommendations.sort(
        key=lambda x: x["recommendation_score"],
        reverse=True
    )

    return {
        "career": career["name"],
        "skill_gaps": skill_gaps,
        "recommendations": recommendations[:top_k]
    }