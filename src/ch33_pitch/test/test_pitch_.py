from ch33_pitch.pitch import PitchUnit, pitchunit_shop
from ch33_pitch.promiseidea_main import promiseunit_shop
from ch99_glossary.ch_keyword import Ch33Keywords as kw, ExampleStrs as exx


def test_PitchUnit_Exists():
    # ESTABLISH / WHEN
    x_pitchunit = PitchUnit()

    # THEN
    assert not x_pitchunit.pitcher_name
    assert not x_pitchunit.client_name
    assert not x_pitchunit.gift_promiseunit
    assert not x_pitchunit.request_promiseunit
    assert not x_pitchunit.offer_promiseunit
    assert not x_pitchunit.pitch_id
    assert not x_pitchunit.pitch_active
    assert set(x_pitchunit.__dict__.keys()) == {
        kw.pitcher_name,
        "pitch_active",
        kw.pitch_id,
        "client_name",
        "gift_promiseunit",
        "request_promiseunit",
        "offer_promiseunit",
    }


def test_pitchunit_shop_ReturnsObj_Scenario0():
    # ESTABLISH / WHEN
    sue_pitchunit = pitchunit_shop(exx.sue, exx.bob)

    # THEN
    assert sue_pitchunit.pitcher_name == exx.sue
    assert not sue_pitchunit.client_name
    assert sue_pitchunit.gift_promiseunit == promiseunit_shop(exx.sue, 0)
    assert sue_pitchunit.request_promiseunit == promiseunit_shop(exx.bob, 1)
    assert sue_pitchunit.offer_promiseunit == promiseunit_shop(exx.sue, 2)
    assert not sue_pitchunit.pitch_id


def test_PitchUnit_validate_spark_nums_ReturnsObj_Scenario0_Basic():
    # ESTABLISH
    sue_pitchunit = pitchunit_shop(exx.sue, exx.bob)
    sue_pitchunit.gift_promiseunit.spark_num = 11
    sue_pitchunit.request_promiseunit.spark_num = 22
    sue_pitchunit.offer_promiseunit.spark_num = 33
    # WHEN
    validate_spark_nums_bool = sue_pitchunit.validate_spark_nums()
    # THEN
    assert validate_spark_nums_bool is True


def test_PitchUnit_validate_spark_nums_ReturnsObj_Scenario1_False():
    # ESTABLISH
    sue_pitchunit = pitchunit_shop(exx.sue, exx.bob)
    sue_pitchunit.gift_promiseunit.spark_num = 30
    sue_pitchunit.request_promiseunit.spark_num = 22
    sue_pitchunit.offer_promiseunit.spark_num = 33
    # WHEN
    validate_spark_nums_bool = sue_pitchunit.validate_spark_nums()
    # THEN
    assert validate_spark_nums_bool is False


def test_PitchUnit_validate_spark_nums_ReturnsObj_Scenario2_False():
    # ESTABLISH
    sue_pitchunit = pitchunit_shop(exx.sue, exx.bob)
    sue_pitchunit.gift_promiseunit.spark_num = 11
    sue_pitchunit.request_promiseunit.spark_num = 35
    sue_pitchunit.offer_promiseunit.spark_num = 33
    # WHEN
    validate_spark_nums_bool = sue_pitchunit.validate_spark_nums()
    # THEN
    assert validate_spark_nums_bool is False


# The pitch process model is as follows from Pitcher to Peer
# 1. offer gift. Gifts are Ideas at the pitcher is vowing to make into a brick. to appeal to the audience
# 2. Describe possible future Gifts. From you, from me.
# Deal deal needs to be added here so the word isn't used anywhere else.
