from knowledge_graph.skill_graph import build_skill_graph


def generate_learning_path(skill_gaps, recommendations):
    """
    Generate an ordered learning path based on:
    1. Skill gaps
    2. Skill prerequisites
    3. Recommended learning resources
    """

    graph = build_skill_graph()

    # Get skills where the learner has a gap
    missing_skills = [
        skill
        for skill, data in skill_gaps.items()
        if data["gap"] > 0
    ]

    # Largest gaps first
    missing_skills.sort(
        key=lambda skill: skill_gaps[skill]["gap"],
        reverse=True
    )

    ordered_skills = []

    for skill in missing_skills:

        # Find prerequisites of this skill
        prerequisites = list(
            graph.predecessors(skill)
        )

        # Add prerequisites first
        for prerequisite in prerequisites:

            if (
                prerequisite in missing_skills
                and prerequisite not in ordered_skills
            ):
                ordered_skills.append(prerequisite)

        # Add current skill
        if skill not in ordered_skills:
            ordered_skills.append(skill)

    roadmap = []

    step = 1

    for skill in ordered_skills:

        matching_resources = [
            recommendation
            for recommendation in recommendations
            if skill in recommendation["matched_skills"]
        ]

        if not matching_resources:
            continue

        # Highest-ranked recommendation
        best_resource = matching_resources[0]

        resource = best_resource["resource"]

        roadmap.append({
            "step": step,
            "skill": skill,
            "resource": resource["title"],
            "type": resource["type"],
            "duration_hours": resource["duration_hours"],
            "reason": best_resource["reason"]
        })

        step += 1

    return roadmap