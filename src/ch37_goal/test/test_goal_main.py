from ch05_rope.rope import create_rope, default_knot_if_None
from ch37_goal.goal_main import (
    DirtUnit,
    EmotionUnit,
    GoalUnit,
    dirtunit_shop,
    emotionunit_shop,
    goalunit_shop,
)
from ch99_glossary.ch_keyword import Ch37Keywords as kw, ExampleStrs as exx


def test_DirtUnit_Exists():
    # ESTABLISH / WHEN
    dirtunit = DirtUnit()
    # THEN
    assert not dirtunit.dirt_rope
    assert not dirtunit.knot
    assert not dirtunit.desc
    assert set(dirtunit.__dict__.keys()) == {"dirt_rope", kw.knot, "desc"}


def test_dirtunit_shop_ReturnsOb_Scenario0_knotIsNone():
    # ESTABLISH
    clean_rope = create_rope(exx.a23, exx.clean)

    # WHEN
    dirtunit = dirtunit_shop(clean_rope)
    # THEN
    assert dirtunit.dirt_rope == clean_rope
    assert dirtunit.knot == default_knot_if_None()
    assert not dirtunit.desc


def test_dirtunit_shop_ReturnsOb_Scenario1_With_knot():
    # ESTABLISH
    clean_rope = create_rope(exx.a23_dash, exx.clean, exx.dash)

    # WHEN
    clean_dirtunit = dirtunit_shop(clean_rope, exx.dash)
    # THEN
    assert clean_dirtunit.dirt_rope == clean_rope
    assert clean_dirtunit.knot == exx.dash
    assert not clean_dirtunit.desc


def test_EmotionUnit_Exists():
    # ESTABLISH / WHEN
    emotionunit = EmotionUnit()
    # THEN
    assert not emotionunit.emotion_rope
    assert not emotionunit.knot
    assert not emotionunit.desc
    assert not emotionunit.dirtunits
    assert set(emotionunit.__dict__.keys()) == {
        "emotion_rope",
        kw.knot,
        "desc",
        "dirtunits",
    }


def test_emotionunit_shop_ReturnsOb_Scenario0_knotIsNone():
    # ESTABLISH
    clean_rope = create_rope(exx.a23, exx.clean)

    # WHEN
    clean_emotionunit = emotionunit_shop(clean_rope)
    # THEN
    assert clean_emotionunit.emotion_rope == clean_rope
    assert clean_emotionunit.knot == default_knot_if_None()
    assert clean_emotionunit.desc is None
    assert clean_emotionunit.dirtunits == {}


def test_GoalUnit_Exists():
    # ESTABLISH / WHEN
    goalunit = GoalUnit()
    # THEN
    assert not goalunit.goal_rope
    assert not goalunit.knot
    assert not goalunit.desc
    assert not goalunit.emotionunits
    assert set(goalunit.__dict__.keys()) == {
        "goal_rope",
        kw.knot,
        "desc",
        "emotionunits",
    }


def test_goalunit_shop_ReturnsOb_Scenario0_knotIsNone():
    # ESTABLISH
    clean_rope = create_rope(exx.a23, exx.clean)

    # WHEN
    clean_goalunit = goalunit_shop(clean_rope)
    # THEN
    assert clean_goalunit.goal_rope == clean_rope
    assert clean_goalunit.knot == default_knot_if_None()
    assert clean_goalunit.desc is None
    assert clean_goalunit.emotionunits == {}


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
