from ch21_brick.brick_config import (
    get_brick_config_dict,
    get_brick_format_filename,
    get_brick_types,
    get_brickref_from_file,
)
from ch23_idea_src.fission_step import get_all_fission_steps
from ch23_idea_src.idea_config import (
    get_idea_args,
    get_idea_config_dict,
    get_idea_types,
    get_non_mirror_idea_types,
    idea_config_path,
    is_non_mirror,
)
from ch99_glossary.ch_keyword import Ch23Keywords as kw
from pathlib import Path


def test_idea_config_path_ReturnsObj_Brick() -> str:
    # ESTABLISH / WHEN / THEN
    path_str = idea_config_path()
    assert path_str.endswith("idea_config.json")
    assert Path(path_str).is_file()


def test_get_idea_config_dict_ReturnsObj_Scenario0_AllBrickTypesRepresented():
    # ESTABLISH / WHEN
    x_idea_config = get_idea_config_dict()
    config_idea_types = set(x_idea_config.keys())
    # THEN
    assert x_idea_config
    # Confirm every brick_type is mirrored
    for brick_type in get_brick_types():
        idea_type = brick_type.replace(kw.bk, kw.ii)
        # print(f""""{idea_type}": {{"brick_type": "{brick_type}"}}""")
        assert idea_type in config_idea_types
        config_dict = x_idea_config.get(idea_type)
        assert config_dict == {kw.brick_type: brick_type}


def test_get_idea_config_dict_ReturnsObj_Scenario1_NonMirrored_idea_type_Format():
    # ESTABLISH / WHEN
    x_idea_config = get_idea_config_dict()
    config_idea_types = set(x_idea_config.keys())
    mirrored_brick_types = {bt.replace(kw.bk, kw.ii) for bt in get_brick_types()}
    # THEN
    non_mirror_idea_types = config_idea_types.difference(mirrored_brick_types)
    assert non_mirror_idea_types
    # Confirm every brick_type is mirrored
    all_fission_steps = set(get_all_fission_steps().keys())
    for a_fission_step in sorted(all_fission_steps):
        print(f"{a_fission_step=}")
    for idea_type in non_mirror_idea_types:
        print(f"""{idea_type=}""")
        assert idea_type in config_idea_types
        config_dict = x_idea_config.get(idea_type)
        config_keys = set(config_dict.keys())
        assert config_keys == {
            kw.brick_type,
            "src_columns",
            "description",
            "fission_steps",
        }
        src_columns = config_dict.get("src_columns")
        assert kw.spark_num not in src_columns
        fission_steps = set(config_dict.get("fission_steps"))
        assert fission_steps.issubset(all_fission_steps), fission_steps


# TODO create ii00020 daily pledges clay idea type than converts incomplete planunit with daily reason, missing pledge, to daily tasks with pledge.
# TODO create ii00021 weekly pledges clay idea type than converts incomplete planunit with daily reason, missing pledge, to weekly tasks with pledge.
# TODO create ii00022 montly pledges clay idea type than converts incomplete planunit with daily reason, missing pledge, to monthly tasks with pledge.
# TODO add ii00502 etl app example


def test_get_idea_types_ReturnsObj():
    # ESTABLISH / WHEN
    idea_types = get_idea_types()
    # THEN
    assert idea_types
    x_idea_config = get_idea_config_dict()
    config_idea_types = set(x_idea_config.keys())
    # for config_idea_type in sorted(config_idea_types):
    #     print(f""""{config_idea_type}",""")
    print(f"{config_idea_types=}")
    assert idea_types == config_idea_types


def test_get_non_mirror_idea_types_ReturnsObj():
    # ESTABLISH / WHEN
    non_mirror_idea_types = get_non_mirror_idea_types()
    # THEN
    assert non_mirror_idea_types
    x_idea_config = get_idea_config_dict()
    config_idea_types = set(x_idea_config.keys())
    mirrored_brick_types = {bt.replace(kw.bk, kw.ii) for bt in get_brick_types()}
    # THEN
    expected_non_mirror_idea_types = config_idea_types.difference(mirrored_brick_types)
    assert non_mirror_idea_types == expected_non_mirror_idea_types


def test_is_non_mirror_ReturnsObj():
    # ESTABLISH / WHEN / THEN
    assert is_non_mirror("ii00502")
    assert not is_non_mirror("ii00173")


def test_get_idea_args_ReturnsObj():
    # sourcery skip: no-conditionals-in-tests
    # ESTABLISH / WHEN
    idea_args = get_idea_args()

    # THEN
    assert idea_args
    assert set(idea_args.keys()) == {kw.jkeys, kw.jvalues}
    brick_config_dict = get_brick_config_dict()
    idea_config_dict = get_idea_config_dict()
    expected_idea_args = {kw.jkeys: {}, kw.jvalues: {}}
    all_jkeys = set()
    all_jvalues = set()
    for idea_type, ii_dict in idea_config_dict.items():
        brick_number = ii_dict.get(kw.brick_type)
        brick_format_filename = get_brick_format_filename(brick_number)
        brick_ref_dict = get_brickref_from_file(brick_format_filename)
        brick_ref_attrs = brick_ref_dict.get("attributes")
        # print(f"{brick_number=}")
        for attr_key, attr_dict in brick_ref_attrs.items():
            otx_key_bool = attr_dict.get(kw.otx_key)
            # print(f" {attr_key=} {otx_key_bool=}")
            if otx_key_bool:
                all_jkeys.add(attr_key)
            else:
                all_jvalues.add(attr_key)
    assert len(all_jkeys) == 36
    assert len(all_jvalues) == 53
    assert not all_jvalues.intersection(all_jkeys)
    expected_idea_args = {kw.jkeys: all_jkeys, kw.jvalues: all_jvalues}
    for idea_arg, x_val in expected_idea_args.items():
        if idea_arg not in idea_args.keys():
            print(f"{idea_arg} not in idea_args")
        idea_val = idea_args.get(idea_arg)
        if x_val != idea_val:
            print(f"{idea_arg=} {x_val.difference(idea_val)=}")

        # print(f""""{x_key}": """)
        # for x_arg in sorted(x_val):
        #     print(f""" "{x_arg}",""")
    assert idea_args == expected_idea_args
