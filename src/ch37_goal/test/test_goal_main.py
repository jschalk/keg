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


# My notes on Self-Determination Theory
# What are your units?
#  Get rid of Sugar addiction
#  Get rid of Internet addiction
#  Be a good Dad
#
# What are your outcome units? Usually this is a feeling
#  Sugar Outcome unit #1 feel heathy
#  Sugar Outcome unit #2 feel skinny
#  Sugar Outcome unit #3 feel confident,
#  Sugar Outcome unit #4 feel confident: have better coping under stress
#
# Outcome units need to be converted to specific & measurable metrics
#  Sugar process unit #1 drink 32oz of H2O
#  Prepare tea three occasions a day
#  Have sugar for before exercise
#  Prepare meal-layouts for next day
#
# When making outcome units define metrics:
# how am I going to avoid sugar this day? - Hard, harder to run away from something than to run towards it
# how am I going to drink 64 oz of H2O every 24 hrs: easier - going toward something
#
# When a process unit is accomplished give yourself a star.
#
# How to break down a big daunting unit: use Self-determination Theory.
# often used in Sports psychology
#
# Self Determination Theory:
#   Autonomy over unit  It's under my control
#   Competence          I can do it
#   Relatedness         I am part of something
#
# FEEL EMPOWERED
#
# Bad Outcomes:
# Often we do all the process units and still get a bad outcome. Focus on the process units and enjoy the work
#
# Motivation
# To have motivation you need to already have process units you are acheiving. Process units must be under your control
#
# Sub Outcome Units
# Sub units of root Outcome Good that are not under control
#
