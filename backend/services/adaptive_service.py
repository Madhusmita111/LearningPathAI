def calculate_new_proficiency(
    current_proficiency,
    assessment_score
):
    """
    Update learner proficiency based on assessment performance.

    assessment_score should be between 0 and 1.
    """

    # Assessment has a strong influence,
    # while preserving previous learning history.
    new_proficiency = (
        0.4 * current_proficiency +
        0.6 * assessment_score
    )

    return round(
        min(new_proficiency, 1.0),
        2
    )


def should_skip_skill(proficiency):
    """
    Decide whether a learner has demonstrated
    sufficient mastery to skip a learning module.
    """

    return proficiency >= 0.85