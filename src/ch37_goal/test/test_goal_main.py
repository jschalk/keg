from ch05_rope.rope import create_rope, default_knot_if_None
from ch37_goal.goal_main import (
    BigGoal,
    DirtGoal,
    EmotionGoal,
    biggoal_shop,
    dirtgoal_shop,
    emotiongoal_shop,
)
from ch99_glossary.ch_keyword import Ch37Keywords as kw, ExampleStrs as exx


def test_DirtGoal_Exists():
    # ESTABLISH / WHEN
    dirtgoal = DirtGoal()
    # THEN
    assert not dirtgoal.dirt_rope
    assert not dirtgoal.knot
    assert not dirtgoal.desc
    assert set(dirtgoal.__dict__.keys()) == {"dirt_rope", kw.knot, "desc"}


def test_dirtgoal_shop_ReturnsOb_Scenario0_knotIsNone():
    # ESTABLISH
    clean_rope = create_rope(exx.a23, exx.clean)

    # WHEN
    dirtgoal = dirtgoal_shop(clean_rope)
    # THEN
    assert dirtgoal.dirt_rope == clean_rope
    assert dirtgoal.knot == default_knot_if_None()
    assert not dirtgoal.desc


def test_dirtgoal_shop_ReturnsOb_Scenario1_With_knot():
    # ESTABLISH
    clean_rope = create_rope(exx.a23_dash, exx.clean, exx.dash)

    # WHEN
    clean_dirtgoal = dirtgoal_shop(clean_rope, exx.dash)
    # THEN
    assert clean_dirtgoal.dirt_rope == clean_rope
    assert clean_dirtgoal.knot == exx.dash
    assert not clean_dirtgoal.desc


def test_EmotionGoal_Exists():
    # ESTABLISH / WHEN
    emotiongoal = EmotionGoal()
    # THEN
    assert not emotiongoal.emotion_rope
    assert not emotiongoal.knot
    assert not emotiongoal.desc
    assert not emotiongoal.dirtgoals
    assert set(emotiongoal.__dict__.keys()) == {
        "emotion_rope",
        kw.knot,
        "desc",
        "dirtgoals",
    }


def test_emotiongoal_shop_ReturnsOb_Scenario0_knotIsNone():
    # ESTABLISH
    clean_rope = create_rope(exx.a23, exx.clean)

    # WHEN
    clean_emotiongoal = emotiongoal_shop(clean_rope)
    # THEN
    assert clean_emotiongoal.emotion_rope == clean_rope
    assert clean_emotiongoal.knot == default_knot_if_None()
    assert clean_emotiongoal.desc is None
    assert clean_emotiongoal.dirtgoals == {}


def test_BigGoal_Exists():
    # ESTABLISH / WHEN
    biggoal = BigGoal()
    # THEN
    assert not biggoal.goal_rope
    assert not biggoal.knot
    assert not biggoal.desc
    assert not biggoal.emotiongoals
    assert set(biggoal.__dict__.keys()) == {
        "goal_rope",
        kw.knot,
        "desc",
        "emotiongoals",
    }


def test_biggoal_shop_ReturnsOb_Scenario0_knotIsNone():
    # ESTABLISH
    clean_rope = create_rope(exx.a23, exx.clean)

    # WHEN
    clean_biggoal = biggoal_shop(clean_rope)
    # THEN
    assert clean_biggoal.goal_rope == clean_rope
    assert clean_biggoal.knot == default_knot_if_None()
    assert clean_biggoal.desc is None
    assert clean_biggoal.emotiongoals == {}
