from ch18_deduce.deduce_main import deduceunit_shop, inherit_deduceunit
from ch18_deduce.test._util.ch18_examples import (
    get_bowl_titlemap,
    get_clean_labelmap,
    get_clean_ropemap,
    get_suita_namemap,
)
from ch99_glossary.ch_keyword import Ch18Keywords as kw, ExampleStrs as exx
from pytest import raises as pytest_raises


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario0_EmptyDeduceUnits():
    # ESTABLISH
    old_deduceunit = deduceunit_shop(exx.sue, 0)
    new_deduceunit = deduceunit_shop(exx.sue, 1)

    # WHEN
    merged_deduceunit = inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert merged_deduceunit
    assert merged_deduceunit == new_deduceunit


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario1_RaiseErrorWhenDifferent_otx_knot():
    # ESTABLISH
    slash_otx_knot = "/"
    old_deduceunit = deduceunit_shop(exx.sue, 0, otx_knot=slash_otx_knot)
    new_deduceunit = deduceunit_shop(exx.sue, 1)

    # WHEN
    with pytest_raises(Exception) as excinfo:
        inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert str(excinfo.value) == "Core attrs in conflict"


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario2_RaiseErrorWhenDifferent_inx_knot():
    # ESTABLISH
    slash_otx_knot = "/"
    old_deduceunit = deduceunit_shop(exx.sue, 0, inx_knot=slash_otx_knot)
    new_deduceunit = deduceunit_shop(exx.sue, 1)

    # WHEN
    with pytest_raises(Exception) as excinfo:
        inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert str(excinfo.value) == "Core attrs in conflict"


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario3_RaiseErrorWhenDifferent_x_unknown_str():
    # ESTABLISH
    x_unknown_str = "UnknownTerm"
    old_deduceunit = deduceunit_shop(exx.sue, 0, unknown_str=x_unknown_str)
    new_deduceunit = deduceunit_shop(exx.sue, 1)

    # WHEN
    with pytest_raises(Exception) as excinfo:
        inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert str(excinfo.value) == "Core attrs in conflict"


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario4_RaiseErrorWhenDifferent_x_spark_face():
    # ESTABLISH
    old_deduceunit = deduceunit_shop(exx.sue, 0)
    new_deduceunit = deduceunit_shop(exx.bob, 1)

    # WHEN
    with pytest_raises(Exception) as excinfo:
        inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert str(excinfo.value) == "Core attrs in conflict"


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario5_RaiseErrorWhenSparkIntsOutOfOrder():
    # ESTABLISH
    old_deduceunit = deduceunit_shop(exx.sue, 5)
    new_deduceunit = deduceunit_shop(exx.sue, 1)

    # WHEN
    with pytest_raises(Exception) as excinfo:
        inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert str(excinfo.value) == "older deduceunit is not older"


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario6_namemap_Inherited():
    # ESTABLISH
    spark1 = 1
    old_deduceunit = deduceunit_shop(exx.sue, 0)
    old_deduceunit.set_namemap(get_suita_namemap())
    old_deduceunit.set_titlemap(get_bowl_titlemap())
    old_deduceunit.set_labelmap(get_clean_labelmap())
    old_deduceunit.set_ropemap(get_clean_ropemap())
    new_deduceunit = deduceunit_shop(exx.sue, spark1)
    assert new_deduceunit.namemap != get_suita_namemap()

    # WHEN
    merged_deduceunit = inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert merged_deduceunit
    merged_contactbridge = get_suita_namemap()
    merged_contactbridge.spark_num = spark1
    assert merged_deduceunit.namemap == merged_contactbridge
    merged_groupbridge = get_bowl_titlemap()
    merged_groupbridge.spark_num = spark1
    assert merged_deduceunit.titlemap == merged_groupbridge
    merged_labelbridge = get_clean_labelmap()
    merged_labelbridge.spark_num = spark1
    assert merged_deduceunit.labelmap == merged_labelbridge
    merged_ropebridge = get_clean_ropemap()
    merged_ropebridge.spark_num = spark1
    merged_ropebridge.labelmap = merged_labelbridge
    assert merged_deduceunit.ropemap == merged_ropebridge


def test_DeduceUnit_inherit_deduceunit_ReturnsObj_Scenario7_namemap_Inherited():
    # ESTABLISH
    spark1 = 1
    old_deduceunit = deduceunit_shop(exx.sue, 0)
    old_deduceunit.set_namemap(get_suita_namemap())
    old_deduceunit.set_titlemap(get_bowl_titlemap())
    new_deduceunit = deduceunit_shop(exx.sue, spark1)
    bob_otx = "Bob"
    bob_inx = "Bobby"
    new_deduceunit.set_otx2inx(kw.NameTerm, bob_otx, bob_inx)
    assert new_deduceunit.namemap != get_suita_namemap()
    assert new_deduceunit.nameterm_exists(bob_otx, bob_inx)

    # WHEN
    merged_deduceunit = inherit_deduceunit(old_deduceunit, new_deduceunit)

    # THEN
    assert merged_deduceunit
    assert new_deduceunit.nameterm_exists(bob_otx, bob_inx)
    merged_contactbridge = get_suita_namemap()
    merged_contactbridge.spark_num = spark1
    merged_contactbridge.set_otx2inx(bob_otx, bob_inx)
    assert merged_deduceunit.namemap == merged_contactbridge
    merged_groupbridge = get_bowl_titlemap()
    merged_groupbridge.spark_num = spark1
    assert merged_deduceunit.titlemap == merged_groupbridge
