from ch00_py.file_toolbox import create_path
from ch18_deduce.deduce_config import (
    deduce_config_path,
    default_unknown_str,
    default_unknown_str_if_None,
    get_deduce_args_dimen_mapping,
    get_deduce_column_ref,
    get_deduce_config_dict,
    get_deduce_dimens,
    get_deduce_filename,
)
from ch99_glossary.ch_keyword import Ch18Keywords as kw


def test_get_deduce_filename_ReturnsObj():
    # ESTABLISH / WHEN / THEN
    assert get_deduce_filename() == "deduce.json"


def test_deduce_config_path_ReturnsObj_Deduce() -> str:
    # ESTABLISH / WHEN / THEN
    chapter_dir = create_path(kw.src, "ch18_deduce")
    assert deduce_config_path() == create_path(chapter_dir, "deduce_config.json")


def test_get_deduce_config_dict_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_config = get_deduce_config_dict()

    # THEN
    assert deduce_config
    deduce_config_dimens = set(deduce_config.keys())
    assert kw.deduce_name in deduce_config_dimens
    assert kw.deduce_title in deduce_config_dimens
    assert kw.deduce_label in deduce_config_dimens
    assert kw.deduce_rope in deduce_config_dimens
    assert len(deduce_config) == 4

    _validate_deduce_config(deduce_config)
    deduce_rope_dict = deduce_config.get(kw.deduce_rope)
    deduce_label_dict = deduce_config.get(kw.deduce_label)
    assert len(deduce_rope_dict.get(kw.jkeys)) == 1
    assert len(deduce_label_dict.get(kw.jkeys)) == 1
    assert len(deduce_rope_dict.get(kw.jvalues)) == 4
    assert len(deduce_label_dict.get(kw.jvalues)) == 4


def _validate_deduce_config(deduce_config: dict):
    x_possible_args = {
        kw.inx_knot,
        kw.otx_knot,
        kw.inx_title,
        kw.otx_title,
        kw.inx_name,
        kw.otx_name,
        kw.inx_label,
        kw.otx_label,
        kw.inx_rope,
        kw.otx_rope,
        kw.unknown_str,
    }

    # for every deduce_format file there exists a unique deduce_number with leading zeros to make 5 digits
    for deduce_dimen, dimen_dict in deduce_config.items():
        # print(f"_validate_deduce_config {deduce_dimen=}")
        assert dimen_dict.get(kw.jkeys)
        assert dimen_dict.get(kw.jvalues)
        assert dimen_dict.get("description")
        assert dimen_dict.get(kw.UPDATE) is None
        assert dimen_dict.get(kw.INSERT) is None
        assert dimen_dict.get(kw.DELETE) is None
        assert dimen_dict.get(kw.normal_specs) is None
        assert len(dimen_dict) == 3

        deduce_jkeys_keys = set(dimen_dict.get(kw.jkeys).keys())
        expected_description_str = f"'{deduce_dimen}' is a translation dimen where"
        for jkey_key in deduce_jkeys_keys:
            # print(f"_validate_deduce_config {deduce_dimen=} {jkey_key=} ")
            expected_description_str += f" {jkey_key}"
            assert jkey_key in x_possible_args
        expected_description_str += " is translated by"
        deduce_jvalues_keys = sorted(list(dimen_dict.get(kw.jvalues).keys()))
        for jvalue_key in deduce_jvalues_keys:
            # print(f"_validate_deduce_config {deduce_dimen=} {jvalue_key=} ")
            expected_description_str += f" {jvalue_key},"
            assert jvalue_key in x_possible_args

        expected_description_str = expected_description_str[:-1]
        print(expected_description_str)
        assert dimen_dict.get("description") == expected_description_str


def test_get_deduce_dimens_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_config_dimens = get_deduce_dimens()

    # THEN
    assert kw.deduce_name in deduce_config_dimens
    assert kw.deduce_title in deduce_config_dimens
    assert kw.deduce_label in deduce_config_dimens
    assert kw.deduce_rope in deduce_config_dimens
    assert len(deduce_config_dimens) == 4
    expected_config_dimen = set(get_deduce_config_dict().keys())
    assert deduce_config_dimens == expected_config_dimen


def test_get_deduce_args_dimen_mapping_ReturnsObj():
    # ESTABLISH / WHEN
    x_deduce_args_dimen_mapping = get_deduce_args_dimen_mapping()
    print(f"{x_deduce_args_dimen_mapping=}")

    # THEN
    assert x_deduce_args_dimen_mapping
    assert x_deduce_args_dimen_mapping.get(kw.otx_rope)
    rope_dimens = {kw.deduce_rope}
    assert x_deduce_args_dimen_mapping.get(kw.otx_rope) == rope_dimens
    assert x_deduce_args_dimen_mapping.get(kw.inx_knot)
    inx_knot_dimens = x_deduce_args_dimen_mapping.get(kw.inx_knot)
    assert len(inx_knot_dimens) == 4
    assert len(x_deduce_args_dimen_mapping) == 11


def _get_all_deduce_config_attrs() -> dict[str, set[str]]:
    deduce_config = get_deduce_config_dict()
    x_deduce_attrs = {}
    for deduce_dimen, jkeys_jvalues_dict in deduce_config.items():
        attrs_set = set(jkeys_jvalues_dict.get(kw.jkeys).keys())
        attrs_set.update(set(jkeys_jvalues_dict.get(kw.jvalues).keys()))
        x_deduce_attrs[deduce_dimen] = attrs_set
    return x_deduce_attrs


def test_get_deduce_column_ref_ReturnsObj():
    # ESTABLISH
    all_deduce_config_attrs = _get_all_deduce_config_attrs()
    # print(f"{all_deduce_config_attrs=}")

    # WHEN / THEN
    assert kw.deduce_rope in set(get_deduce_column_ref().keys())
    assert len(get_deduce_column_ref().keys()) == 4
    assert get_deduce_column_ref() == all_deduce_config_attrs


def test_default_unknown_str_ReturnsObj():
    # ESTABLISH / WHEN / THEN
    assert default_unknown_str() == "UNKNOWN"


def test_default_unknown_str_if_None_ReturnsObj():
    # ESTABLISH
    unknown33_str = "unknown33"
    x_nan = float("nan")

    # WHEN / THEN
    assert default_unknown_str_if_None() == default_unknown_str()
    assert default_unknown_str_if_None(None) == default_unknown_str()
    assert default_unknown_str_if_None(unknown33_str) == unknown33_str
    assert default_unknown_str_if_None(x_nan) == default_unknown_str()
