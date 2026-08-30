from recommendation.recommender import get_recommendations


def test_recommendation():

    current_skills = {
        "python": 0.7,
        "sql": 0.3,
        "statistics": 0.2,
        "machine_learning": 0.1
    }

    result = get_recommendations(
        current_skills=current_skills,
        career_id="data_scientist",
        learner_level="Intermediate",
        weekly_hours=8
    )

    assert "skill_gaps" in result
    assert "recommendations" in result

    assert len(result["recommendations"]) > 0