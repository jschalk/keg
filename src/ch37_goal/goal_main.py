from dataclasses import dataclass


@dataclass
class EmotionUnit:
    desc: str = None
    outcome_goals: dict[str,] = None


@dataclass
class GoalUnit:
    desc: str = None
    outcome_goals: dict[str,] = None
