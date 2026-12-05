from ch32_world.world import worlddir_shop
from ch33_pitch.pitch import AtlaUnit, PitchUnit, pitchunit_shop
from ch99_glossary.ch_keyword import Ch33Keywords as kw, ExampleStrs as exx


def test_AtlaUnit_Exists():
    # ESTABLISH / WHEN
    x_atlaunit = AtlaUnit()

    # THEN
    assert x_atlaunit.atla_name is None
    assert x_atlaunit.src_worlds_dir is None
    assert x_atlaunit.gift_world_dir is None
    assert x_atlaunit.request_world_dir is None
    assert x_atlaunit.offer_world_dir is None
    assert set(x_atlaunit.__dict__.keys()) == {
        "atla_name",
        "src_worlds_dir",
        "gift_world_dir",
        "request_world_dir",
        "offer_world_dir",
    }


# TODO test_atlaunit_shop_ReturnsObj()
# TODO test_AtlaUnit_create_worlds_SetsFiles
# TODO test_AtlaUnit_get_world_metrics_SetsFiles
# TODO test_AtlaUnit_get_world_metrics_SetsFiles
