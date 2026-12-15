from ch05_rope.rope import default_knot_if_None
from ch37_goal._ref.ch37_semantic_types import KnotTerm, RopeTerm
from dataclasses import dataclass


@dataclass
class DirtGoal:
    dirt_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None


def dirtgoal_shop(dirt_rope: RopeTerm, knot: KnotTerm = None) -> DirtGoal:
    knot = default_knot_if_None(knot)
    return DirtGoal(dirt_rope, knot)


@dataclass
class EmotionGoal:
    emotion_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None
    dirtgoals: dict[str,] = None


def emotiongoal_shop(emotion_rope: RopeTerm, knot: KnotTerm = None) -> EmotionGoal:
    knot = default_knot_if_None(knot)
    return EmotionGoal(emotion_rope, knot, dirtgoals={})


@dataclass
class BigGoal:
    goal_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None
    emotiongoals: dict[str,] = None


def biggoal_shop(goal_rope: RopeTerm, knot: KnotTerm = None) -> BigGoal:
    knot = default_knot_if_None()
    return BigGoal(goal_rope=goal_rope, knot=knot, emotiongoals={})


GOAL_RANKS = {"BigGoal": 0, "EmotionGoal": 1, "DirtGoal": 2}


def get_goal_order_violations(goals_dict: dict) -> list[list[str]]:
    """Return the label path to each node that is out of order."""
    violations = []
    stack = [(label, node, 0, []) for label, node in goals_dict.items()]
    while stack:
        label, node, parent_rank, parent_path = stack.pop()
        rank = GOAL_RANKS[node["goal_type"]]
        path = parent_path + [label]
        if rank < parent_rank:
            violations.append(path)
        for child_label, child in node.get("children", {}).items():
            stack.append((child_label, child, rank, path))
    return violations
