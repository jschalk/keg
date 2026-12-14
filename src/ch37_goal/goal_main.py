from dataclasses import dataclass


@dataclass
class DirtUnit:
    desc: str = None


@dataclass
class EmotionUnit:
    desc: str = None
    dirtunits: dict[str,] = None


@dataclass
class GoalUnit:
    desc: str = None
    emotionunits: dict[str,] = None
