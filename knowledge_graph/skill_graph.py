import json
import networkx as nx

from knowledge_graph.prerequisites import PREREQUISITES


def build_skill_graph():

    graph = nx.DiGraph()

    # Load all skills
    with open(
        "data/skills.json",
        "r",
        encoding="utf-8"
    ) as file:

        skills = json.load(file)

    # Add every skill as a node
    for skill in skills:
        graph.add_node(skill["id"])

    # Add prerequisite relationships
    for skill, prerequisites in PREREQUISITES.items():

        for prerequisite in prerequisites:

            graph.add_edge(
                prerequisite,
                skill
            )

    return graph