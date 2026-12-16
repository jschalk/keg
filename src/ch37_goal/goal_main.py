from ch00_py.file_toolbox import open_file
from ch05_rope.rope import (
    create_rope_from_labels,
    default_knot_if_None,
    get_all_rope_labels,
)
from ch37_goal._ref.ch37_semantic_types import KnotTerm, LabelTerm, RopeTerm
from csv import DictReader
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
        for child_label, child in node.get("subgoals", {}).items():
            stack.append((child_label, child, rank, path))
    return violations


# TODO replace with get_all_rope_labels, create_rope_from_labels
def get_labels_from_rope(rope: str, knot: str) -> list:
    if not (rope.startswith(knot) and rope.endswith(knot)) or len(rope) <= 2 * len(
        knot
    ):
        raise ValueError(f"rope '{rope}' must have knot on both ends '{knot}'")
    return rope[len(knot) : -len(knot)].split(knot)


# TODO replace with get_all_rope_labels, create_rope_from_labels
def get_rope_from_labels(labels: list, knot: str) -> str:
    return knot + knot.join(labels) + knot


@dataclass
class GoalUnit:
    label: LabelTerm = None
    knot: KnotTerm = None
    goal_type: str = None
    goal_weight: int = None
    calc_relative_weight: float = None
    subgoals: dict = None

    def set_goal(self, goal_rope: str, goal_type: str, goal_weight: float = None):
        labels = get_labels_from_rope(goal_rope, self.knot)
        if labels[0] != self.label or len(labels) < 2:
            raise ValueError(f"goal_rope '{goal_rope}' is not under '{self.label}'")
        parent_unit = self
        for label in labels[1:-1]:
            parent_unit = parent_unit.subgoals[label]
        new_label = labels[-1]
        parent_unit.subgoals[new_label] = goalunit_shop(
            new_label, goal_type, self.knot, goal_weight=goal_weight
        )

    def del_goal(self, goal_rope: str):
        labels = get_labels_from_rope(goal_rope, self.knot)
        if labels[0] != self.label or len(labels) < 2:
            raise ValueError(f"goal_rope '{goal_rope}' is not under '{self.label}'")
        parent_unit = self
        for label in labels[1:-1]:
            parent_unit = parent_unit.subgoals[label]
        del parent_unit.subgoals[labels[-1]]

    def set_relative_weight(self):
        total_weight = sum(subgoal.goal_weight for subgoal in self.subgoals.values())
        for subgoal in self.subgoals.values():
            subgoal.calc_relative_weight = subgoal.goal_weight / total_weight
            subgoal.set_relative_weight()

    def goal_type_is_ordered(self) -> bool:
        rank = GOAL_RANKS[self.goal_type]
        for subgoal in self.subgoals.values():
            if GOAL_RANKS[subgoal.goal_type] < rank:
                return False
            if not subgoal.goal_type_is_ordered():
                return False
        return True

    def get_dirt_dict(self) -> dict:
        if not self.goal_type_is_ordered():
            raise ValueError(f"goal '{self.label}' has subgoals out of goal_type order")
        dirt_dict = {}
        root_rope = get_rope_from_labels([self.label], self.knot)
        self._add_dirt_goals(dirt_dict, root_rope, None, None, None)
        return dirt_dict

    def _add_dirt_goals(
        self,
        dirt_dict: dict,
        rope: str,
        parent_rope: str,
        emotion_rope: str,
        biggoal_rope: str,
    ):
        if self.goal_type == "EmotionGoal":
            emotion_rope = rope
        if self.goal_type == "BigGoal":
            biggoal_rope = rope
        if self.goal_type == "DirtGoal":
            dirt_dict[rope] = {
                "relative_weight": self.calc_relative_weight,
                "parent_rope": parent_rope,
                "emotion_rope": emotion_rope,
                "biggoal_rope": biggoal_rope,
            }
        for label, subgoal in self.subgoals.items():
            subgoal._add_dirt_goals(
                dirt_dict,
                f"{rope}{label}{self.knot}",
                rope,
                emotion_rope,
                biggoal_rope,
            )

    def get_dirt_goals_md(self) -> str:
        dirt_dict = self.get_dirt_dict()
        ranked_dirts = sorted(
            dirt_dict.items(),
            key=lambda dirt_item: dirt_item[1]["relative_weight"] or 0,
            reverse=True,
        )
        lines = []
        for dirt_rope, dirt_info in ranked_dirts:
            big_count = 0
            if dirt_info["biggoal_rope"] is not None:
                big_count = len(
                    get_labels_from_rope(dirt_info["biggoal_rope"], self.knot)
                )
            emotion_count = 0
            if dirt_info["emotion_rope"] is not None:
                emotion_count = len(
                    get_labels_from_rope(dirt_info["emotion_rope"], self.knot)
                )
            styled_labels = []
            for index, label in enumerate(get_labels_from_rope(dirt_rope, self.knot)):
                if index < big_count:
                    styled_labels.append(f"**{label}**")
                elif index < emotion_count:
                    styled_labels.append(f"*{label}*")
                else:
                    styled_labels.append(label)
            lines.append(
                "- " + get_rope_from_labels(list(reversed(styled_labels)), self.knot)
            )
        return "\n".join(lines)

    @classmethod
    def from_goal_dict(cls, label: str, goal_dict: dict):
        subgoals = {
            child_label: cls.from_goal_dict(child_label, child_dict)
            for child_label, child_dict in goal_dict.get("subgoals", {}).items()
        }
        return goalunit_shop(label, goal_dict["goal_type"], goal_dict["knot"], subgoals)

    def get_dict(self) -> dict:
        goal_dict = {"goal_type": self.goal_type, "knot": self.knot}
        if self.goal_weight != 1:
            goal_dict["goal_weight"] = self.goal_weight
        if self.subgoals:
            goal_dict["subgoals"] = {
                label: subgoal.get_dict() for label, subgoal in self.subgoals.items()
            }
        return goal_dict


def goalunit_shop(
    label: str,
    goal_type: str,
    knot: KnotTerm,
    subgoals: dict = None,
    goal_weight: float = None,
) -> GoalUnit:
    if subgoals is None:
        subgoals = {}
    if goal_weight is None:
        goal_weight = 1
    return GoalUnit(
        label=label,
        goal_type=goal_type,
        knot=knot,
        subgoals=subgoals,
        goal_weight=goal_weight,
    )


def get_goalunit_from_csv(file_path: str) -> GoalUnit:
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        rows = [_get_clean_row(row) for row in DictReader(csv_file)]
    for row in rows:
        row["labels"] = get_labels_from_rope(row["goal_rope"], row["knot"])
    goal_ropes = [row["goal_rope"] for row in rows]
    if len(goal_ropes) != len(set(goal_ropes)):
        raise ValueError("csv contains duplicate goal_rope values")
    rows.sort(key=lambda row: len(row["labels"]))
    root_rows = [row for row in rows if len(row["labels"]) == 1]
    if len(root_rows) != 1:
        raise ValueError(
            f"csv must contain exactly one root goal, found {len(root_rows)}"
        )
    root_row = root_rows[0]
    goal_unit = goalunit_shop(
        root_row["labels"][0],
        root_row["goal_type"],
        root_row["knot"],
        goal_weight=_get_goal_weight(root_row),
    )
    for row in rows:
        if row is root_row:
            continue
        if row["knot"] != root_row["knot"]:
            raise ValueError(
                f"knot '{row['knot']}' differs from root knot '{root_row['knot']}'"
            )
        goal_unit.set_goal(row["goal_rope"], row["goal_type"], _get_goal_weight(row))
    return goal_unit


def _get_clean_row(row: dict) -> dict:
    return {key.strip().lower(): value.strip() for key, value in row.items()}


def _get_goal_weight(row: dict):
    if row["goal_weight"] == "":
        return None
    return float(row["goal_weight"])


def create_dirt_goals_md(csv_file_path: str, md_dst_path: str):
    goal_unit = get_goalunit_from_csv(csv_file_path)
    goal_unit.set_relative_weight()
    dirt_goals_md = goal_unit.get_dirt_goals_md()
    if dirt_goals_md != "":
        dirt_goals_md += "\n"
    with open(md_dst_path, "w", encoding="utf-8") as md_file:
        md_file.write(dirt_goals_md)
