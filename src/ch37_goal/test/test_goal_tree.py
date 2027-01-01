from ch37_goal.goal_main import (
    GOAL_RANKS,
    GoalUnit,
    create_dirt_goals_md,
    get_goal_order_violations,
    get_goalunit_from_csv,
    goalunit_shop,
)
from ch99_glossary.ch_keyword import Ch37Keywords as kw
from json import dumps as json_dumps, loads as json_loads
from pytest import raises


def test_GOAL_RANKS_Exists():
    # ESTABLISH / WHEN / THEN
    assert GOAL_RANKS == {"BigGoal": 0, "EmotionGoal": 1, "DirtGoal": 2}
    assert set(GOAL_RANKS.values()) == {0, 1, 2}


def test_get_goal_order_violations_ReturnsObj_Scenario00_RepeatedTypesInOrder():
    # ESTABLISH
    dirt2 = {"goal_type": "DirtGoal"}
    dirt1 = {"goal_type": "DirtGoal", "subgoals": {"dirt2": dirt2}}
    emotion2 = {"goal_type": "EmotionGoal", "subgoals": {"dirt1": dirt1}}
    emotion1 = {"goal_type": "EmotionGoal", "subgoals": {"emotion2": emotion2}}
    big2 = {"goal_type": "BigGoal", "subgoals": {"emotion1": emotion1}}
    big1 = {"goal_type": "BigGoal", "subgoals": {"big2": big2}}

    # WHEN
    violations = get_goal_order_violations({"big1": big1})

    # THEN
    assert violations == []


def test_get_goal_order_violations_ReturnsObj_Scenario01_OneBadBranch():
    # ESTABLISH
    bad_emotion = {"goal_type": "EmotionGoal"}
    dirt = {"goal_type": "DirtGoal", "subgoals": {"bad_emotion": bad_emotion}}
    good_emotion = {"goal_type": "EmotionGoal"}
    big_subgoals = {"good_emotion": good_emotion, "dirt": dirt}
    big = {"goal_type": "BigGoal", "subgoals": big_subgoals}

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


def test_GoalUnit_Exists():
    # ESTABLISH / WHEN
    x_goalunit = GoalUnit()
    # THEN
    assert x_goalunit
    assert not x_goalunit.label
    assert not x_goalunit.knot
    assert not x_goalunit.goal_type
    assert not x_goalunit.goal_weight
    assert not x_goalunit.calc_relative_weight
    assert not x_goalunit.subgoals
    assert set(x_goalunit.__dict__.keys()) == {
        "label",
        kw.knot,
        "goal_type",
        "goal_weight",
        "calc_relative_weight",
        "subgoals",
    }


def test_goalunit_shop_ReturnsObj_Scenario00_NoChildrenGiven():
    # ESTABLISH / WHEN
    goal_unit = goalunit_shop("big1", "BigGoal", ":")

    # THEN
    assert isinstance(goal_unit, GoalUnit)
    assert goal_unit.label == "big1"
    assert goal_unit.goal_type == "BigGoal"
    assert goal_unit.goal_weight == 1
    assert goal_unit.knot == ":"
    assert goal_unit.subgoals == {}


def test_goalunit_shop_ReturnsObj_Scenario01_ChildrenGiven():
    # ESTABLISH
    emotion_unit = goalunit_shop("emotion1", "EmotionGoal", ":")
    subgoals = {"emotion1": emotion_unit}

    # WHEN
    big_unit = goalunit_shop("big1", "BigGoal", ":", subgoals)

    # THEN
    assert big_unit.subgoals == subgoals
    assert big_unit.subgoals["emotion1"] is emotion_unit


def test_goalunit_shop_ReturnsObj_Scenario02_ChildrenNotSharedBetweenUnits():
    # ESTABLISH / WHEN
    unit1 = goalunit_shop("big1", "BigGoal", ":")
    unit2 = goalunit_shop("big2", "BigGoal", ":")
    unit1.subgoals["emotion1"] = goalunit_shop("emotion1", "EmotionGoal", ":")

    # THEN
    assert unit2.subgoals == {}


def test_goalunit_shop_ReturnsObj_Scenario03_goal_weight():
    # ESTABLISH / WHEN
    goal_unit = goalunit_shop("big1", "BigGoal", ":", goal_weight=3)

    # THEN
    assert isinstance(goal_unit, GoalUnit)
    assert goal_unit.label == "big1"
    assert goal_unit.goal_type == "BigGoal"
    assert goal_unit.goal_weight == 3
    assert goal_unit.knot == ":"
    assert goal_unit.subgoals == {}


def test_GoalUnit_get_dict_ReturnsObj_Scenario00_NoSubgoals():
    # ESTABLISH
    goal_unit = goalunit_shop("big1", "BigGoal", ":")

    # WHEN
    goal_dict = goal_unit.get_dict()

    # THEN
    assert goal_dict == {"goal_type": "BigGoal", "knot": ":"}


def test_GoalUnit_get_dict_ReturnsObj_Scenario01_NestedSubgoals():
    # ESTABLISH
    dirt_unit = goalunit_shop("dirt1", "DirtGoal", ":", goal_weight=3)
    emotion_unit = goalunit_shop(
        "emotion1", "EmotionGoal", "/", {"dirt1": dirt_unit}, goal_weight=2
    )
    big_unit = goalunit_shop("big1", "BigGoal", ":", {"emotion1": emotion_unit})

    # WHEN
    goal_dict = big_unit.get_dict()

    # THEN
    assert goal_dict == {
        "goal_type": "BigGoal",
        "knot": ":",
        "subgoals": {
            "emotion1": {
                "goal_type": "EmotionGoal",
                "knot": "/",
                "goal_weight": 2,
                "subgoals": {
                    "dirt1": {
                        "goal_type": "DirtGoal",
                        "knot": ":",
                        "goal_weight": 3,
                    }
                },
            }
        },
    }


def test_GoalUnit_get_dict_ReturnsObj_Scenario02_JsonSerializable():
    # ESTABLISH
    emotion_unit = goalunit_shop("emotion1", "EmotionGoal", ":", goal_weight=2.5)
    big_unit = goalunit_shop("big1", "BigGoal", ":", {"emotion1": emotion_unit})

    # WHEN
    goal_dict = big_unit.get_dict()

    # THEN
    assert json_loads(json_dumps(goal_dict)) == goal_dict


def test_GoalUnit_get_dict_ReturnsObj_Scenario03_RoundTripsThroughFromGoalDict():
    # ESTABLISH
    emotion_dict = {"goal_type": "EmotionGoal", "knot": "/"}
    x_dict = {
        "goal_type": "BigGoal",
        "knot": ":",
        "subgoals": {"emotion1": emotion_dict},
    }

    # WHEN
    goal_dict = GoalUnit.from_goal_dict("big1", x_dict).get_dict()

    # THEN
    assert goal_dict == x_dict


def test_GoalUnit_set_goal_SetsAttr_Scenario00_DirectSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")

    # WHEN
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")

    # THEN
    emotion_unit = big_unit.subgoals["emotion1"]
    assert emotion_unit.label == "emotion1"
    assert emotion_unit.goal_type == "EmotionGoal"
    assert emotion_unit.knot == ":"
    assert emotion_unit.subgoals == {}


def test_GoalUnit_set_goal_SetsAttr_Scenario01_NestedSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")

    # WHEN
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")

    # THEN
    dirt_unit = big_unit.subgoals["emotion1"].subgoals["dirt1"]
    assert dirt_unit.label == "dirt1"
    assert dirt_unit.goal_type == "DirtGoal"
    assert big_unit.subgoals["emotion1"].goal_type == "EmotionGoal"


def test_GoalUnit_set_goal_SetsAttr_Scenario02_MultipleSubgoalsOnSameParent():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    labels = ["emotion1", "emotion2", "emotion3"]

    # WHEN
    for label in labels:
        big_unit.set_goal(f":big1:{label}:", "EmotionGoal")

    # THEN
    assert list(big_unit.subgoals.keys()) == labels


def test_GoalUnit_set_goal_SetsAttr_Scenario03_UsesCustomKnot():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", "/")

    # WHEN
    big_unit.set_goal("/big1/emotion1/", "EmotionGoal")

    # THEN
    assert big_unit.subgoals["emotion1"].knot == "/"


def test_GoalUnit_set_goal_SetsAttr_Scenario04_ReplacesExistingSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:goal1:", "EmotionGoal")

    # WHEN
    big_unit.set_goal(":big1:goal1:", "DirtGoal")

    # THEN
    assert big_unit.subgoals["goal1"].goal_type == "DirtGoal"
    assert len(big_unit.subgoals) == 1


def test_GoalUnit_set_goal_Raises_Scenario05_MissingIntermediateSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")

    # WHEN / THEN
    with raises(KeyError):
        big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")


def test_GoalUnit_set_goal_Raises_Scenario06_RopeNotUnderThisGoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    bad_ropes = [":big2:emotion1:", ":big1:", ":emotion1:"]

    # WHEN / THEN
    for bad_rope in bad_ropes:
        with raises(ValueError):
            big_unit.set_goal(bad_rope, ":EmotionGoal:")


def test_GoalUnit_set_goal_SetsAttr_Scenario07_GoalWeightGiven():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")

    # WHEN
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal", goal_weight=5)

    # THEN
    assert big_unit.subgoals["emotion1"].goal_weight == 5


def test_GoalUnit_set_goal_SetsAttr_Scenario08_GoalWeightDefaultsToOne():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")

    # WHEN
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")

    # THEN
    assert big_unit.subgoals["emotion1"].goal_weight == 1


def test_GoalUnit_set_goal_SetsAttr_Scenario09_GoalWeightOnNestedSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal", goal_weight=2)

    # WHEN
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal", goal_weight=3)

    # THEN
    assert big_unit.goal_weight == 1
    assert big_unit.subgoals["emotion1"].goal_weight == 2
    assert big_unit.subgoals["emotion1"].subgoals["dirt1"].goal_weight == 3


def test_GoalUnit_del_goal_SetsAttr_Scenario00_DirectSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")

    # WHEN
    big_unit.del_goal(":big1:emotion1:")

    # THEN
    assert big_unit.subgoals == {}


def test_GoalUnit_del_goal_SetsAttr_Scenario01_DeletesItsSubgoals():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion1:dirt2:", "DirtGoal")

    # WHEN
    big_unit.del_goal(":big1:emotion1:")

    # THEN
    assert "emotion1" not in big_unit.subgoals
    assert big_unit.get_dict() == {"goal_type": "BigGoal", "knot": ":"}


def test_GoalUnit_del_goal_SetsAttr_Scenario02_KeepsAncestors():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")

    # WHEN
    big_unit.del_goal(":big1:emotion1:dirt1:")

    # THEN
    emotion_unit = big_unit.subgoals["emotion1"]
    assert emotion_unit.goal_type == "EmotionGoal"
    assert emotion_unit.subgoals == {}


def test_GoalUnit_del_goal_SetsAttr_Scenario03_KeepsSiblings():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")

    # WHEN
    big_unit.del_goal(":big1:emotion1:")

    # THEN
    assert list(big_unit.subgoals.keys()) == ["emotion2"]


def test_GoalUnit_del_goal_Raises_Scenario04_GoalDoesNotExist():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    missing_ropes = [":big1:emotion2:", ":big1:emotion1:dirt1:", ":big1:x:dirt1:"]

    # WHEN / THEN
    for missing_rope in missing_ropes:
        with raises(KeyError):
            big_unit.del_goal(missing_rope)


def test_GoalUnit_del_goal_Raises_Scenario05_RopeNotUnderThisGoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    bad_ropes = [":big2:emotion1:", ":big1:", ":emotion1:"]

    # WHEN / THEN
    for bad_rope in bad_ropes:
        with raises(ValueError):
            big_unit.del_goal(bad_rope)


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario00_NoSubgoals():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")

    # WHEN
    big_unit.set_relative_weight()

    # THEN
    assert big_unit.calc_relative_weight is None


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario01_SingleSubgoal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal", goal_weight=5)

    # WHEN
    big_unit.set_relative_weight()

    # THEN
    assert big_unit.subgoals["emotion1"].calc_relative_weight == 1


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario02_SiblingsShareTotal():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal", goal_weight=1)
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal", goal_weight=3)

    # WHEN
    big_unit.set_relative_weight()

    # THEN
    assert big_unit.subgoals["emotion1"].calc_relative_weight == 0.25
    assert big_unit.subgoals["emotion2"].calc_relative_weight == 0.75


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario03_DefaultWeightsEqualShares():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    for label in ["emotion1", "emotion2", "emotion3", "emotion4"]:
        big_unit.set_goal(f":big1:{label}:", "EmotionGoal")

    # WHEN
    big_unit.set_relative_weight()

    # THEN
    for emotion_unit in big_unit.subgoals.values():
        assert emotion_unit.calc_relative_weight == 0.25


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario04_NestedSubgoals():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal", goal_weight=1)
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal", goal_weight=1)
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal", goal_weight=2)
    big_unit.set_goal(":big1:emotion1:dirt2:", "DirtGoal", goal_weight=6)

    # WHEN
    big_unit.set_relative_weight()

    # THEN
    emotion1_unit = big_unit.subgoals["emotion1"]
    assert emotion1_unit.calc_relative_weight == 0.5
    assert emotion1_unit.subgoals["dirt1"].calc_relative_weight == 0.25
    assert emotion1_unit.subgoals["dirt2"].calc_relative_weight == 0.75
    assert big_unit.subgoals["emotion2"].calc_relative_weight == 0.5


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario05_RecalculatesAfterChange():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal")
    big_unit.set_relative_weight()
    big_unit.del_goal(":big1:emotion2:")

    # WHEN
    big_unit.set_relative_weight()

    # THEN
    assert big_unit.subgoals["emotion1"].calc_relative_weight == 1


def test_GoalUnit_set_relative_weight_SetsAttr_Scenario06_CalledOnSubgoalOnly():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal", goal_weight=1)
    big_unit.set_goal(":big1:emotion1:dirt2:", "DirtGoal", goal_weight=3)
    emotion_unit = big_unit.subgoals["emotion1"]

    # WHEN
    emotion_unit.set_relative_weight()

    # THEN
    assert emotion_unit.calc_relative_weight is None
    assert emotion_unit.subgoals["dirt1"].calc_relative_weight == 0.25
    assert emotion_unit.subgoals["dirt2"].calc_relative_weight == 0.75


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario00_NoSubgoals():
    # ESTABLISH
    for goal_type in ["BigGoal", "EmotionGoal", "DirtGoal"]:
        goal_unit = goalunit_shop("goal1", goal_type, ":")

        # WHEN / THEN
        assert goal_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario01_FullOrderedBranch():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")

    # WHEN / THEN
    assert big_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario02_RepeatedTypes():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:big2:", "BigGoal")
    big_unit.set_goal(":big1:big2:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:dirt1:dirt2:", "DirtGoal")

    # WHEN / THEN
    assert big_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario03_SkippedLayerAllowed():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:dirt1:", "DirtGoal")

    # WHEN / THEN
    assert big_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario04_DirectSubgoalOutOfOrder():
    # ESTABLISH
    emotion_unit = goalunit_shop("emotion1", "EmotionGoal", ":")
    emotion_unit.set_goal(":emotion1:big1:", "BigGoal")

    # WHEN / THEN
    assert not emotion_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario05_DeepSubgoalOutOfOrder():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:emotion2:", "EmotionGoal")

    # WHEN / THEN
    assert not big_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario06_OneBadBranchAmongGood():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion2:dirt2:", "DirtGoal")
    big_unit.set_goal(":big1:emotion2:dirt2:big2:", "BigGoal")

    # WHEN / THEN
    assert not big_unit.goal_type_is_ordered()


def test_GoalUnit_goal_type_is_ordered_ReturnsObj_Scenario07_SubgoalCheckedOnItsOwn():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:big2:", "BigGoal")

    # WHEN / THEN
    assert not big_unit.goal_type_is_ordered()
    assert (
        big_unit.subgoals["emotion1"]
        .subgoals["dirt1"]
        .subgoals["big2"]
        .goal_type_is_ordered()
    )


def test_GoalUnit_goal_type_is_ordered_Raises_Scenario08_UnknownGoalType():
    # ESTABLISH
    sky_unit = goalunit_shop("sky1", "SkyGoal", ":")

    # WHEN / THEN
    with raises(KeyError):
        sky_unit.goal_type_is_ordered()


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario00_NoDirtGoals():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")

    # WHEN
    dirt_dict = big_unit.get_dirt_dict()

    # THEN
    assert dirt_dict == {}


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario01_FullBranch():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_dict = big_unit.get_dirt_dict()

    # THEN
    assert dirt_dict == {
        ":big1:emotion1:dirt1:": {
            "relative_weight": 1,
            "parent_rope": ":big1:emotion1:",
            "emotion_rope": ":big1:emotion1:",
            "biggoal_rope": ":big1:",
        }
    }


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario02_MultipleDirtGoalsWithWeights():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal", goal_weight=1)
    big_unit.set_goal(":big1:emotion1:dirt2:", "DirtGoal", goal_weight=3)
    big_unit.set_goal(":big1:emotion2:dirt3:", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_dict = big_unit.get_dirt_dict()

    # THEN
    assert list(dirt_dict.keys()) == [
        ":big1:emotion1:dirt1:",
        ":big1:emotion1:dirt2:",
        ":big1:emotion2:dirt3:",
    ]
    assert dirt_dict[":big1:emotion1:dirt1:"]["relative_weight"] == 0.25
    assert dirt_dict[":big1:emotion1:dirt2:"]["relative_weight"] == 0.75
    assert dirt_dict[":big1:emotion2:dirt3:"]["relative_weight"] == 1
    assert dirt_dict[":big1:emotion2:dirt3:"]["emotion_rope"] == ":big1:emotion2:"


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario03_WeightNoneBeforeCalc():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:dirt1:", "DirtGoal")

    # WHEN
    dirt_dict = big_unit.get_dirt_dict()

    # THEN
    assert dirt_dict[":big1:dirt1:"]["relative_weight"] is None


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario04_NearestAncestorsUsed():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:big2:", "BigGoal")
    big_unit.set_goal(":big1:big2:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:dirt1:dirt2:", "DirtGoal")

    # WHEN
    dirt_dict = big_unit.get_dirt_dict()

    # THEN
    dirt1_rope = ":big1:big2:emotion1:emotion2:dirt1:"
    dirt2_rope = f"{dirt1_rope}dirt2:"
    assert dirt_dict[dirt1_rope]["parent_rope"] == ":big1:big2:emotion1:emotion2:"
    assert dirt_dict[dirt1_rope]["emotion_rope"] == ":big1:big2:emotion1:emotion2:"
    assert dirt_dict[dirt1_rope]["biggoal_rope"] == ":big1:big2:"
    assert dirt_dict[dirt2_rope]["parent_rope"] == dirt1_rope
    assert dirt_dict[dirt2_rope]["emotion_rope"] == ":big1:big2:emotion1:emotion2:"
    assert dirt_dict[dirt2_rope]["biggoal_rope"] == ":big1:big2:"


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario05_NoEmotionOrBigAncestor():
    # ESTABLISH
    emotion_unit = goalunit_shop("emotion1", "EmotionGoal", ":")
    emotion_unit.set_goal(":emotion1:dirt1:", "DirtGoal")
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:dirt2:", "DirtGoal")

    # WHEN
    emotion_dirt_dict = emotion_unit.get_dirt_dict()
    big_dirt_dict = big_unit.get_dirt_dict()

    # THEN
    assert emotion_dirt_dict[":emotion1:dirt1:"]["biggoal_rope"] is None
    assert emotion_dirt_dict[":emotion1:dirt1:"]["emotion_rope"] == ":emotion1:"
    assert big_dirt_dict[":big1:dirt2:"]["emotion_rope"] is None
    assert big_dirt_dict[":big1:dirt2:"]["biggoal_rope"] == ":big1:"


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario06_CalledOnDirtGoalItself():
    # ESTABLISH
    dirt_unit = goalunit_shop("dirt1", "DirtGoal", ":")

    # WHEN
    dirt_dict = dirt_unit.get_dirt_dict()

    # THEN
    assert dirt_dict == {
        ":dirt1:": {
            "relative_weight": None,
            "parent_rope": None,
            "emotion_rope": None,
            "biggoal_rope": None,
        }
    }


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario07_CustomKnot():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", "/")
    big_unit.set_goal("/big1/emotion1/", "EmotionGoal")
    big_unit.set_goal("/big1/emotion1/dirt1/", "DirtGoal")

    # WHEN
    dirt_dict = big_unit.get_dirt_dict()

    # THEN
    assert list(dirt_dict.keys()) == ["/big1/emotion1/dirt1/"]
    assert dirt_dict["/big1/emotion1/dirt1/"]["parent_rope"] == "/big1/emotion1/"


def test_GoalUnit_get_dirt_dict_Raises_Scenario08_GoalTypesOutOfOrder():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:emotion2:", "EmotionGoal")

    # WHEN / THEN
    with raises(ValueError):
        big_unit.get_dirt_dict()


def test_GoalUnit_get_dirt_dict_Raises_Scenario09_OutOfOrderUnderOnlyOneBranch():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion2:big2:", "BigGoal")

    # WHEN / THEN
    with raises(ValueError):
        big_unit.get_dirt_dict()


def test_GoalUnit_get_dirt_dict_ReturnsObj_Scenario10_OutOfOrderAboveCalledUnit():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:dirt1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:dirt1:emotion1:dirt2:", "DirtGoal")
    emotion_unit = big_unit.subgoals["dirt1"].subgoals["emotion1"]

    # WHEN
    dirt_dict = emotion_unit.get_dirt_dict()

    # THEN
    assert list(dirt_dict.keys()) == [":emotion1:dirt2:"]


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario00_NoDirtGoals():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == ""


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario01_SingleDirtGoalStyled():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == "- :dirt1:*emotion1*:**big1**:"


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario02_OrderedLargestWeightFirst():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal", goal_weight=1)
    big_unit.set_goal(":big1:emotion1:dirt2:", "DirtGoal", goal_weight=3)
    big_unit.set_goal(":big1:emotion2:dirt3:", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == (
        "- :dirt3:*emotion2*:**big1**:\n"
        "- :dirt2:*emotion1*:**big1**:\n"
        "- :dirt1:*emotion1*:**big1**:"
    )


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario03_RepeatedTypesStyledByLayer():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:big2:", "BigGoal")
    big_unit.set_goal(":big1:big2:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:", "EmotionGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:big2:emotion1:emotion2:dirt1:dirt2:", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == (
        "- :dirt1:*emotion2*:*emotion1*:**big2**:**big1**:\n"
        "- :dirt2:dirt1:*emotion2*:*emotion1*:**big2**:**big1**:"
    )


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario04_EqualAndMissingWeightsKeepTreeOrder():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:dirt2:", "DirtGoal")

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == "- :dirt1:**big1**:\n- :dirt2:**big1**:"


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario05_SkippedEmotionLayer():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:dirt1:", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == "- :dirt1:**big1**:"


def test_GoalUnit_get_dirt_goals_md_ReturnsObj_Scenario06_CustomKnot():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", "/")
    big_unit.set_goal("/big1/emotion1/", "EmotionGoal")
    big_unit.set_goal("/big1/emotion1/dirt1/", "DirtGoal")
    big_unit.set_relative_weight()

    # WHEN
    dirt_goals_md = big_unit.get_dirt_goals_md()

    # THEN
    assert dirt_goals_md == "- /dirt1/*emotion1*/**big1**/"


def test_GoalUnit_get_dirt_goals_md_Raises_Scenario07_GoalTypesOutOfOrder():
    # ESTABLISH
    big_unit = goalunit_shop("big1", "BigGoal", ":")
    big_unit.set_goal(":big1:emotion1:", "EmotionGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:", "DirtGoal")
    big_unit.set_goal(":big1:emotion1:dirt1:emotion2:", "EmotionGoal")

    # WHEN / THEN
    with raises(ValueError):
        big_unit.get_dirt_goals_md()


CSV_HEADER = "goal_type,goal_weight,knot,goal_rope\n"


def test_get_goalunit_from_csv_ReturnsObj_Scenario00_RootOnly(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(CSV_HEADER + "BigGoal,,:,:big1:\n")

    # WHEN
    goal_unit = get_goalunit_from_csv(csv_path)

    # THEN
    assert goal_unit.label == "big1"
    assert goal_unit.goal_type == "BigGoal"
    assert goal_unit.knot == ":"
    assert goal_unit.goal_weight == 1
    assert goal_unit.subgoals == {}


def test_get_goalunit_from_csv_ReturnsObj_Scenario01_NestedSubgoalsWithWeights(
    tmp_path,
):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(
        CSV_HEADER
        + "BigGoal,,:,:big1:\n"
        + "EmotionGoal,2,:,:big1:emotion1:\n"
        + "DirtGoal,3,:,:big1:emotion1:dirt1:\n"
        + "EmotionGoal,,:,:big1:emotion2:\n"
    )

    # WHEN
    goal_unit = get_goalunit_from_csv(csv_path)

    # THEN
    emotion1_unit = goal_unit.subgoals["emotion1"]
    assert list(goal_unit.subgoals.keys()) == ["emotion1", "emotion2"]
    assert emotion1_unit.goal_type == "EmotionGoal"
    assert emotion1_unit.goal_weight == 2
    assert emotion1_unit.subgoals["dirt1"].goal_type == "DirtGoal"
    assert emotion1_unit.subgoals["dirt1"].goal_weight == 3
    assert goal_unit.subgoals["emotion2"].goal_weight == 1


def test_get_goalunit_from_csv_ReturnsObj_Scenario02_ChildRowsBeforeParentRows(
    tmp_path,
):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(
        CSV_HEADER
        + "DirtGoal,,:,:big1:emotion1:dirt1:\n"
        + "EmotionGoal,,:,:big1:emotion1:\n"
        + "BigGoal,,:,:big1:\n"
    )

    # WHEN
    goal_unit = get_goalunit_from_csv(csv_path)

    # THEN
    assert goal_unit.label == "big1"
    assert goal_unit.subgoals["emotion1"].subgoals["dirt1"].goal_type == "DirtGoal"


def test_get_goalunit_from_csv_ReturnsObj_Scenario03_CustomKnot(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(
        CSV_HEADER + "BigGoal,,/,/big1/\n" + "EmotionGoal,,/,/big1/emotion1/\n"
    )

    # WHEN
    goal_unit = get_goalunit_from_csv(csv_path)

    # THEN
    assert goal_unit.knot == "/"
    assert goal_unit.subgoals["emotion1"].knot == "/"


def test_get_goalunit_from_csv_ReturnsObj_Scenario04_RoundTripsThroughGetDict(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(
        CSV_HEADER + "BigGoal,,:,:big1:\n" + "EmotionGoal,2,:,:big1:emotion1:\n"
    )

    # WHEN
    goal_dict = get_goalunit_from_csv(csv_path).get_dict()

    # THEN
    assert goal_dict == {
        "goal_type": "BigGoal",
        "knot": ":",
        "subgoals": {
            "emotion1": {"goal_type": "EmotionGoal", "knot": ":", "goal_weight": 2}
        },
    }


def test_get_goalunit_from_csv_Raises_Scenario05_NoRoot(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    empty_csv_path = tmp_path / "empty.csv"
    csv_path.write_text(CSV_HEADER + "EmotionGoal,,:,big1:emotion1\n")
    empty_csv_path.write_text(CSV_HEADER)

    # WHEN / THEN
    for bad_path in [csv_path, empty_csv_path]:
        with raises(ValueError):
            get_goalunit_from_csv(bad_path)


def test_get_goalunit_from_csv_Raises_Scenario06_MultipleRoots(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(CSV_HEADER + "BigGoal,,:,big1\n" + "BigGoal,,:,big2\n")

    # WHEN / THEN
    with raises(ValueError):
        get_goalunit_from_csv(csv_path)


def test_get_goalunit_from_csv_Raises_Scenario07_KnotDiffersFromRoot(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(
        CSV_HEADER + "BigGoal,,:,big1\n" + "EmotionGoal,,/,big1/emotion1\n"
    )

    # WHEN / THEN
    with raises(ValueError):
        get_goalunit_from_csv(csv_path)


def test_get_goalunit_from_csv_Raises_Scenario08_MissingParentRow(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    csv_path.write_text(
        CSV_HEADER + "BigGoal,,:,:big1:\n" + "DirtGoal,,:,:big1:emotion1:dirt1:\n"
    )

    # WHEN / THEN
    with raises(KeyError):
        get_goalunit_from_csv(csv_path)


def test_create_dirt_goals_md_CreatesFile_Scenario00_DirtGoalsOrderedByWeight(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    md_path = tmp_path / "dirt_goals.md"
    csv_path.write_text(
        CSV_HEADER
        + "BigGoal,,:,:big1:\n"
        + "EmotionGoal,,:,:big1:emotion1:\n"
        + "EmotionGoal,,:,:big1:emotion2:\n"
        + "DirtGoal,1,:,:big1:emotion1:dirt1:\n"
        + "DirtGoal,3,:,:big1:emotion1:dirt2:\n"
        + "DirtGoal,,:,:big1:emotion2:dirt3:\n"
    )

    # WHEN
    create_dirt_goals_md(csv_path, md_path)

    # THEN
    assert md_path.read_text(encoding="utf-8") == (
        "- :dirt3:*emotion2*:**big1**:\n"
        "- :dirt2:*emotion1*:**big1**:\n"
        "- :dirt1:*emotion1*:**big1**:\n"
    )


def test_create_dirt_goals_md_CreatesFile_Scenario01_NoDirtGoalsWritesEmptyFile(
    tmp_path,
):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    md_path = tmp_path / "dirt_goals.md"
    csv_path.write_text(
        CSV_HEADER + "BigGoal,,:,:big1:\n" + "EmotionGoal,,:,:big1:emotion1:\n"
    )

    # WHEN
    create_dirt_goals_md(csv_path, md_path)

    # THEN
    assert md_path.read_text(encoding="utf-8") == ""


def test_create_dirt_goals_md_CreatesFile_Scenario02_OverwritesExistingFile(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    md_path = tmp_path / "dirt_goals.md"
    csv_path.write_text(
        CSV_HEADER + "BigGoal,,:,:big1:\n" + "DirtGoal,,:,:big1:dirt1:\n"
    )
    md_path.write_text("old content")

    # WHEN
    create_dirt_goals_md(csv_path, md_path)

    # THEN
    assert md_path.read_text(encoding="utf-8") == "- :dirt1:**big1**:\n"


def test_create_dirt_goals_md_CreatesFile_Scenario03_CustomKnot(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    md_path = tmp_path / "dirt_goals.md"
    csv_path.write_text(
        CSV_HEADER
        + "BigGoal,,/,/big1/\n"
        + "EmotionGoal,,/,/big1/emotion1/\n"
        + "DirtGoal,,/,/big1/emotion1/dirt1/\n"
    )

    # WHEN
    create_dirt_goals_md(csv_path, md_path)

    # THEN
    assert md_path.read_text(encoding="utf-8") == "- /dirt1/*emotion1*/**big1**/\n"


def test_create_dirt_goals_md_Raises_Scenario04_GoalTypesOutOfOrderWritesNoFile(
    tmp_path,
):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    md_path = tmp_path / "dirt_goals.md"
    csv_path.write_text(
        CSV_HEADER
        + "BigGoal,,:,:big1:\n"
        + "EmotionGoal,,:,:big1:emotion1:\n"
        + "DirtGoal,,:,:big1:emotion1:dirt1:\n"
        + "EmotionGoal,,:,:big1:emotion1:dirt1:emotion2:\n"
    )

    # WHEN / THEN
    with raises(ValueError):
        create_dirt_goals_md(csv_path, md_path)
    assert not md_path.exists()


def test_create_dirt_goals_md_Raises_Scenario05_InvalidCsvWritesNoFile(tmp_path):
    # ESTABLISH
    csv_path = tmp_path / "goals.csv"
    md_path = tmp_path / "dirt_goals.md"
    csv_path.write_text(CSV_HEADER + "BigGoal,,:,big1\n" + "BigGoal,,:,big2\n")

    # WHEN / THEN
    with raises(ValueError):
        create_dirt_goals_md(csv_path, md_path)
    assert not md_path.exists()
