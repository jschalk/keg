from ch05_rope.rope import default_knot_if_None
from ch18_deduce.deduce_config import default_unknown_str_if_None
from ch18_deduce.deduce_main import (
    _get_rid_of_deduce_core_keys,
    deduceunit_shop,
    get_deduceunit_from_dict,
)
from ch18_deduce.test._util.ch18_examples import (
    get_slash_labelmap,
    get_slash_namemap,
    get_slash_ropemap,
    get_slash_titlemap,
)
from ch99_glossary.ch_keyword import Ch18Keywords as kw, ExampleStrs as exx


def test_DeduceUnit_to_dict_ReturnsObj_Scenario0():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)

    # WHEN
    sue_dict = sue_deduceunit.to_dict()

    # THEN
    print(sue_dict)
    assert sue_dict
    assert sue_dict.get(kw.spark_face) == exx.sue
    assert sue_dict.get(kw.spark_num) == sue_deduceunit.spark_num
    assert sue_dict.get(kw.otx_knot) == default_knot_if_None()
    assert sue_dict.get(kw.inx_knot) == default_knot_if_None()
    assert sue_dict.get(kw.unknown_str) == default_unknown_str_if_None()
    sue_namemap = sue_deduceunit.namemap.to_dict()
    sue_titlemap = sue_deduceunit.titlemap.to_dict()
    sue_labelmap = sue_deduceunit.labelmap.to_dict()
    sue_ropemap = sue_deduceunit.ropemap.to_dict()
    assert sue_dict.get(kw.namemap) == _get_rid_of_deduce_core_keys(sue_namemap)
    assert sue_dict.get(kw.titlemap) == _get_rid_of_deduce_core_keys(sue_titlemap)
    assert sue_dict.get(kw.labelmap) == _get_rid_of_deduce_core_keys(sue_labelmap)
    assert sue_dict.get(kw.ropemap) == _get_rid_of_deduce_core_keys(sue_ropemap)
    assert sue_dict.keys() == sue_deduceunit.__dict__.keys()


def test_DeduceUnit_to_dict_ReturnsObj_Scenario1():
    # ESTABLISH
    x_unknown_str = "UnknownTerm"
    slash_otx_knot = "/"
    colon_inx_knot = ":"
    sue_deduceunit = deduceunit_shop(
        exx.sue, 0, slash_otx_knot, colon_inx_knot, x_unknown_str
    )
    sue_deduceunit.set_namemap(get_slash_namemap())
    sue_deduceunit.set_titlemap(get_slash_titlemap())
    sue_deduceunit.set_labelmap(get_slash_labelmap())
    sue_deduceunit.set_ropemap(get_slash_ropemap())

    # WHEN
    sue_dict = sue_deduceunit.to_dict()

    # THEN
    assert sue_dict.get(kw.spark_face) == exx.sue
    assert sue_dict.get(kw.otx_knot) == slash_otx_knot
    assert sue_dict.get(kw.inx_knot) == colon_inx_knot
    assert sue_dict.get(kw.unknown_str) == x_unknown_str
    sue_namemap = sue_deduceunit.namemap.to_dict()
    sue_titlemap = sue_deduceunit.titlemap.to_dict()
    sue_labelmap = sue_deduceunit.labelmap.to_dict()
    sue_ropemap = sue_deduceunit.ropemap.to_dict()
    assert sue_dict.get(kw.namemap) == _get_rid_of_deduce_core_keys(sue_namemap)
    assert sue_dict.get(kw.titlemap) == _get_rid_of_deduce_core_keys(sue_titlemap)
    assert sue_dict.get(kw.labelmap) == _get_rid_of_deduce_core_keys(sue_labelmap)
    assert sue_dict.get(kw.ropemap) == _get_rid_of_deduce_core_keys(sue_ropemap)


def test_get_deduceunit_from_dict_ReturnsObj():
    # ESTABLISH
    sue_spark_num = 7
    x_unknown_str = "UnknownTerm"
    slash_otx_knot = "/"
    colon_inx_knot = ":"
    sue_deduceunit = deduceunit_shop(
        exx.sue,
        sue_spark_num,
        slash_otx_knot,
        colon_inx_knot,
        x_unknown_str,
    )
    sue_deduceunit.set_namemap(get_slash_namemap())
    sue_deduceunit.set_labelmap(get_slash_labelmap())
    sue_deduceunit.set_ropemap(get_slash_ropemap())
    sue_deduceunit.set_titlemap(get_slash_titlemap())

    # WHEN
    gen_deduceunit = get_deduceunit_from_dict(sue_deduceunit.to_dict())

    # THEN
    assert gen_deduceunit
    assert gen_deduceunit.spark_face == exx.sue
    assert gen_deduceunit.spark_num == sue_spark_num
    assert gen_deduceunit.otx_knot == slash_otx_knot
    assert gen_deduceunit.inx_knot == colon_inx_knot
    assert gen_deduceunit.unknown_str == x_unknown_str
    assert gen_deduceunit.namemap == get_slash_namemap()
    assert gen_deduceunit.ropemap == get_slash_ropemap()
    assert gen_deduceunit.titlemap == get_slash_titlemap()
