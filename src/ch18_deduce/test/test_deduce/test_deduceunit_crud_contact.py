from ch18_deduce.deduce_main import deduceunit_shop
from ch18_deduce.map_term import namemap_shop
from ch99_glossary.ch_keyword import ExampleStrs as exx
from pytest import raises as pytest_raises


def test_DeduceUnit_set_namemap_SetsAttr():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    x_namemap = namemap_shop(spark_face=exx.sue)
    x_namemap.set_otx2inx("Bob", "Bob of Salem")
    assert sue_deduceunit.namemap != x_namemap

    # WHEN
    sue_deduceunit.set_namemap(x_namemap)

    # THEN
    assert sue_deduceunit.namemap == x_namemap


def test_DeduceUnit_set_namemap_SetsAttrWhenAttrIs_float_nan():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    x_nan = float("nan")
    x_namemap = namemap_shop(
        spark_face=exx.sue, otx_knot=x_nan, inx_knot=x_nan, unknown_str=x_nan
    )
    x_namemap.set_otx2inx("Bob", "Bob of Salem")
    assert sue_deduceunit.namemap != x_namemap

    # WHEN
    sue_deduceunit.set_namemap(x_namemap)

    # THEN
    assert sue_deduceunit.namemap == x_namemap


def test_DeduceUnit_set_namemap_RaisesErrorIf_namemap_otx_knot_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    slash_otx_knot = "/"
    x_namemap = namemap_shop(otx_knot=slash_otx_knot, spark_face=exx.sue)
    assert sue_deduceunit.otx_knot != x_namemap.otx_knot
    assert sue_deduceunit.namemap != x_namemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_namemap(x_namemap)
    exception_str = f"set_mapcore Error: DeduceUnit otx_knot is '{sue_deduceunit.otx_knot}', MapCore is '{slash_otx_knot}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_set_namemap_RaisesErrorIf_namemap_inx_knot_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    slash_inx_knot = "/"
    x_namemap = namemap_shop(inx_knot=slash_inx_knot, spark_face=exx.sue)
    assert sue_deduceunit.inx_knot != x_namemap.inx_knot
    assert sue_deduceunit.namemap != x_namemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_namemap(x_namemap)
    exception_str = f"set_mapcore Error: DeduceUnit inx_knot is '{sue_deduceunit.inx_knot}', MapCore is '{slash_inx_knot}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_set_namemap_RaisesErrorIf_namemap_unknown_str_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    casa_unknown_str = "Unknown_casa"
    x_namemap = namemap_shop(unknown_str=casa_unknown_str, spark_face=exx.sue)
    assert sue_deduceunit.unknown_str != x_namemap.unknown_str
    assert sue_deduceunit.namemap != x_namemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_namemap(x_namemap)
    exception_str = f"set_mapcore Error: DeduceUnit unknown_str is '{sue_deduceunit.unknown_str}', MapCore is '{casa_unknown_str}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_set_namemap_RaisesErrorIf_namemap_spark_face_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    x_namemap = namemap_shop(spark_face=exx.yao)
    assert sue_deduceunit.spark_face != x_namemap.spark_face
    assert sue_deduceunit.namemap != x_namemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_namemap(x_namemap)
    exception_str = f"set_mapcore Error: DeduceUnit spark_face is '{sue_deduceunit.spark_face}', MapCore is '{exx.yao}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_get_namemap_ReturnsObj():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    static_x_namemap = namemap_shop(spark_face=exx.sue)
    static_x_namemap.set_otx2inx("Bob", "Bob of Salem")
    sue_deduceunit.set_namemap(static_x_namemap)

    # WHEN
    gen_x_namemap = sue_deduceunit.get_namemap()

    # THEN
    assert gen_x_namemap == static_x_namemap


def test_DeduceUnit_set_nameterm_SetsAttr_Scenario0():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)
    contact_name_namemap = zia_deduceunit.get_namemap()
    assert contact_name_namemap.otx2inx_exists(sue_otx, sue_inx) is False

    # WHEN
    zia_deduceunit.set_nameterm(sue_otx, sue_inx)

    # THEN
    assert contact_name_namemap.otx2inx_exists(sue_otx, sue_inx)


def test_DeduceUnit_nameterm_exists_ReturnsObj():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)

    assert zia_deduceunit.nameterm_exists(sue_otx, sue_inx) is False

    # WHEN
    zia_deduceunit.set_nameterm(sue_otx, sue_inx)

    # THEN
    assert zia_deduceunit.nameterm_exists(sue_otx, sue_inx)


def test_DeduceUnit_get_inx_name_ReturnsObj():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)
    assert zia_deduceunit._get_inx_name(sue_otx) != sue_inx

    # WHEN
    zia_deduceunit.set_nameterm(sue_otx, sue_inx)

    # THEN
    assert zia_deduceunit._get_inx_name(sue_otx) == sue_inx


def test_DeduceUnit_del_nameterm_ReturnsObj():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)

    zia_deduceunit.set_nameterm(sue_otx, sue_inx)
    zia_deduceunit.set_nameterm(exx.zia, exx.zia)
    assert zia_deduceunit.nameterm_exists(sue_otx, sue_inx)
    assert zia_deduceunit.nameterm_exists(exx.zia, exx.zia)

    # WHEN
    zia_deduceunit.del_nameterm(sue_otx)

    # THEN
    assert zia_deduceunit.nameterm_exists(sue_otx, sue_inx) is False
    assert zia_deduceunit.nameterm_exists(exx.zia, exx.zia)
