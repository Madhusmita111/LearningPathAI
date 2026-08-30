def calculate_skill_gaps(current_skills, required_skills):
    """
    Calculate the difference between required proficiency
    and learner's current proficiency.
    """

    gaps = {}

    for skill, required_level in required_skills.items():
        current_level = current_skills.get(skill, 0)

        gap = max(required_level - current_level, 0)

        gaps[skill] = {
            "current": current_level,
            "required": required_level,
            "gap": round(gap, 2)
        }

    return gaps