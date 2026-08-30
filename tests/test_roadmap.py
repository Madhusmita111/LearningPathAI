from recommendation.recommender import get_recommendations
from recommendation.path_generator import generate_learning_path


def test_learning_path():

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

    roadmap = generate_learning_path(
        result["skill_gaps"],
        result["recommendations"]
    )

    assert len(roadmap) > 0

    assert "step" in roadmap[0]
    assert "skill" in roadmap[0]
    assert "resource" in roadmap[0]