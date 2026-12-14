from ch05_rope.rope import default_knot_if_None
from ch37_goal._ref.ch37_semantic_types import KnotTerm, RopeTerm
from dataclasses import dataclass


@dataclass
class DirtUnit:
    dirt_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None


def dirtunit_shop(dirt_rope: RopeTerm, knot: KnotTerm = None) -> DirtUnit:
    knot = default_knot_if_None(knot)
    return DirtUnit(dirt_rope, knot)


@dataclass
class EmotionUnit:
    emotion_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None
    dirtunits: dict[str,] = None


def emotionunit_shop(emotion_rope: RopeTerm, knot: KnotTerm = None) -> EmotionUnit:
    knot = default_knot_if_None(knot)
    return EmotionUnit(emotion_rope, knot, dirtunits={})


@dataclass
class GoalUnit:
    goal_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None
    emotionunits: dict[str,] = None


def goalunit_shop(goal_rope: RopeTerm, knot: KnotTerm = None) -> GoalUnit:
    knot = default_knot_if_None()
    return GoalUnit(goal_rope=goal_rope, knot=knot, emotionunits={})
