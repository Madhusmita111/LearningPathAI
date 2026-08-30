from backend.services.adaptive_service import (
    calculate_new_proficiency,
    should_skip_skill
)


def test_proficiency_update():

    new_score = calculate_new_proficiency(
        current_proficiency=0.3,
        assessment_score=1.0
    )

    assert new_score == 0.72


def test_skill_skip():

    assert should_skip_skill(0.90) is True
    assert should_skip_skill(0.60) is False