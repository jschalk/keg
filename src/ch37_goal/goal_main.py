from ch37_goal._ref.ch37_semantic_types import KnotTerm, RopeTerm
from dataclasses import dataclass


@dataclass
class DirtUnit:
    dirt_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None


@dataclass
class EmotionUnit:
    emotion_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None
    dirtunits: dict[str,] = None


@dataclass
class GoalUnit:
    goal_rope: RopeTerm = None
    knot: KnotTerm = None
    desc: str = None
    emotionunits: dict[str,] = None
