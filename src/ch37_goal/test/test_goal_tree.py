from ch37_goal.goal_main import GOAL_RANKS, get_goal_order_violations
from pytest import raises


def test_GOAL_RANKS_Exists():
    # ESTABLISH / WHEN / THEN
    assert GOAL_RANKS == {"BigGoal": 0, "EmotionGoal": 1, "DirtGoal": 2}
    assert set(GOAL_RANKS.values()) == {0, 1, 2}


def test_get_goal_order_violations_ReturnsObj_Scenario00_RepeatedTypesInOrder():
    # ESTABLISH
    dirt2 = {"goal_type": "DirtGoal"}
    dirt1 = {"goal_type": "DirtGoal", "children": {"dirt2": dirt2}}
    emotion2 = {"goal_type": "EmotionGoal", "children": {"dirt1": dirt1}}
    emotion1 = {"goal_type": "EmotionGoal", "children": {"emotion2": emotion2}}
    big2 = {"goal_type": "BigGoal", "children": {"emotion1": emotion1}}
    big1 = {"goal_type": "BigGoal", "children": {"big2": big2}}

    # WHEN
    violations = get_goal_order_violations({"big1": big1})

    # THEN
    assert violations == []


def test_get_goal_order_violations_ReturnsObj_Scenario01_OneBadBranch():
    # ESTABLISH
    bad_emotion = {"goal_type": "EmotionGoal"}
    dirt = {"goal_type": "DirtGoal", "children": {"bad_emotion": bad_emotion}}
    good_emotion = {"goal_type": "EmotionGoal"}
    big_children = {"good_emotion": good_emotion, "dirt": dirt}
    big = {"goal_type": "BigGoal", "children": big_children}

    # WHEN
    violations = get_goal_order_violations({"big": big})

    # THEN
    assert violations == [["big", "dirt", "bad_emotion"]]


def test_get_goal_order_violations_ReturnsObj_Scenario02_UnknownGoalType():
    # ESTABLISH
    goals_dict = {"sky": {"goal_type": "SkyGoal"}}

    # WHEN / THEN
    with raises(KeyError):
        get_goal_order_violations(goals_dict)
