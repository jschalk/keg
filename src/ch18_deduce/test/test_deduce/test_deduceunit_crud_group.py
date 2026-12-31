from ch18_deduce.deduce_main import deduceunit_shop
from ch18_deduce.map_term import titlemap_shop
from ch99_glossary.ch_keyword import ExampleStrs as exx
from pytest import raises as pytest_raises


def test_DeduceUnit_set_titlemap_SetsAttr():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    x_titlemap = titlemap_shop(spark_face=exx.sue)
    x_titlemap.set_otx2inx("Bob", "Bob of Salem")
    assert sue_deduceunit.titlemap != x_titlemap

    # WHEN
    sue_deduceunit.set_titlemap(x_titlemap)

    # THEN
    assert sue_deduceunit.titlemap == x_titlemap


def test_DeduceUnit_set_titlemap_RaisesErrorIf_titlemap_otx_knot_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    slash_otx_knot = "/"
    x_titlemap = titlemap_shop(otx_knot=slash_otx_knot, spark_face=exx.sue)
    assert sue_deduceunit.otx_knot != x_titlemap.otx_knot
    assert sue_deduceunit.titlemap != x_titlemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_titlemap(x_titlemap)
    exception_str = f"set_mapcore Error: DeduceUnit otx_knot is '{sue_deduceunit.otx_knot}', MapCore is '{slash_otx_knot}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_set_titlemap_RaisesErrorIf_titlemap_inx_knot_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    slash_inx_knot = "/"
    x_titlemap = titlemap_shop(inx_knot=slash_inx_knot, spark_face=exx.sue)
    assert sue_deduceunit.inx_knot != x_titlemap.inx_knot
    assert sue_deduceunit.titlemap != x_titlemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_titlemap(x_titlemap)
    exception_str = f"set_mapcore Error: DeduceUnit inx_knot is '{sue_deduceunit.inx_knot}', MapCore is '{slash_inx_knot}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_set_titlemap_RaisesErrorIf_titlemap_unknown_str_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    casa_unknown_str = "Unknown_casa"
    x_titlemap = titlemap_shop(unknown_str=casa_unknown_str, spark_face=exx.sue)
    assert sue_deduceunit.unknown_str != x_titlemap.unknown_str
    assert sue_deduceunit.titlemap != x_titlemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_titlemap(x_titlemap)
    exception_str = f"set_mapcore Error: DeduceUnit unknown_str is '{sue_deduceunit.unknown_str}', MapCore is '{casa_unknown_str}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_set_titlemap_RaisesErrorIf_titlemap_spark_face_IsNotSame():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    x_titlemap = titlemap_shop(spark_face=exx.yao)
    assert sue_deduceunit.spark_face != x_titlemap.spark_face
    assert sue_deduceunit.titlemap != x_titlemap

    # WHEN / THEN
    with pytest_raises(Exception) as excinfo:
        sue_deduceunit.set_titlemap(x_titlemap)
    exception_str = f"set_mapcore Error: DeduceUnit spark_face is '{sue_deduceunit.spark_face}', MapCore is '{exx.yao}'."
    assert str(excinfo.value) == exception_str


def test_DeduceUnit_get_titlemap_ReturnsObj():
    # ESTABLISH
    sue_deduceunit = deduceunit_shop(exx.sue)
    static_x_titlemap = titlemap_shop(spark_face=exx.sue)
    static_x_titlemap.set_otx2inx("Bob", "Bob of Salem")
    sue_deduceunit.set_titlemap(static_x_titlemap)

    # WHEN
    gen_x_titlemap = sue_deduceunit.get_titlemap()

    # THEN
    assert gen_x_titlemap == static_x_titlemap


def test_DeduceUnit_set_titleterm_SetsAttr_Scenario0():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)
    contact_name_titlemap = zia_deduceunit.get_titlemap()
    assert contact_name_titlemap.otx2inx_exists(sue_otx, sue_inx) is False

    # WHEN
    zia_deduceunit.set_titleterm(sue_otx, sue_inx)

    # THEN
    assert contact_name_titlemap.otx2inx_exists(sue_otx, sue_inx)


def test_DeduceUnit_titleterm_exists_ReturnsObj():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)

    assert zia_deduceunit.titleterm_exists(sue_otx, sue_inx) is False

    # WHEN
    zia_deduceunit.set_titleterm(sue_otx, sue_inx)

    # THEN
    assert zia_deduceunit.titleterm_exists(sue_otx, sue_inx)


def test_DeduceUnit_get_inx_title_ReturnsObj():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)
    assert zia_deduceunit._get_inx_title(sue_otx) != sue_inx

    # WHEN
    zia_deduceunit.set_titleterm(sue_otx, sue_inx)

    # THEN
    assert zia_deduceunit._get_inx_title(sue_otx) == sue_inx


def test_DeduceUnit_del_titleterm_ReturnsObj():
    # ESTABLISH
    sue_otx = "Sue"
    sue_inx = "Suita"
    zia_deduceunit = deduceunit_shop(exx.zia)

    zia_deduceunit.set_titleterm(sue_otx, sue_inx)
    zia_deduceunit.set_titleterm(exx.zia, exx.zia)
    assert zia_deduceunit.titleterm_exists(sue_otx, sue_inx)
    assert zia_deduceunit.titleterm_exists(exx.zia, exx.zia)

    # WHEN
    zia_deduceunit.del_titleterm(sue_otx)

    # THEN
    assert zia_deduceunit.titleterm_exists(sue_otx, sue_inx) is False
    assert zia_deduceunit.titleterm_exists(exx.zia, exx.zia)
