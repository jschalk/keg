from dataclasses import dataclass

# _EmotionGoal_Exists():
#     emotiongoal = EmotionGoal()


@dataclass
class TannGoal:
    desc: str = None
    outcome_goals: dict[str,] = None
