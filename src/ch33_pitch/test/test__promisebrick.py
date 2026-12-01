from ch00_py.file_toolbox import create_path
from ch21_brick.brick_config import get_brick_format_filename, get_brickref_from_file
from ch23_idea_src.idea_config import get_idea_args, get_idea_config_dict
from ch33_pitch.promiseidea_main import (
    get_promiseidea_config_dict,
    get_promiseidea_filename,
    promiseidea_config_path,
)
from ch99_glossary.ch_keyword import Ch33Keywords as kw


def test_get_promiseidea_filename_ReturnsObj():
    # ESTABLISH / WHEN / THEN
    assert get_promiseidea_filename() == "promise_ii_config.json"


def test_promiseidea_config_path_ReturnsObj_promiseidea() -> str:
    # ESTABLISH / WHEN / THEN
    chapter_dir = create_path(kw.src, "ch33_pitch")
    expected_path = create_path(chapter_dir, get_promiseidea_filename())
    print(f"{promiseidea_config_path()=}")
    print(f"{expected_path=}")
    assert promiseidea_config_path() == expected_path


def test_get_promiseidea_config_dict_ReturnsObj():
    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH / WHEN
    promiseidea_config = get_promiseidea_config_dict()

    # THEN
    # TODO rebuild the promise_ii_config file, it needs to hold all ideas
    idea_config_dict = get_idea_config_dict()
    idea_args = get_idea_args()
    idea_jkeys_args = idea_args.get(kw.jkeys)
    idea_jvalues_args = idea_args.get(kw.jvalues)
    expected_promiseidea_cofig = {}
    for idea_type, ii_dict in idea_config_dict.items():
        ii_brick_type = ii_dict.get("brick_type")
        brick_filename = get_brick_format_filename(ii_brick_type)
        brick_ref_dict = get_brickref_from_file(brick_filename)
        brick_ref_attrs = brick_ref_dict.get("attributes")
        # print(f"""{ii_brick_type}""")

        ii_config_keys = set(ii_dict.keys())
        if "src_columns" in ii_config_keys:
            src_cols = ii_dict.get("src_columns")
            expected_attrs_dict = {}
            for src_col in src_cols:
                expected_otx_bool = None
                if src_col in idea_jkeys_args:
                    expected_otx_bool = True
                elif src_col in idea_jvalues_args:
                    expected_otx_bool = False
                # print(f"{src_col} {expected_otx_bool=}")
                expected_attrs_dict[src_col] = {"otx_key": expected_otx_bool}
            expected_promiseidea_cofig[idea_type] = {"attributes": expected_attrs_dict}
        else:
            expected_promiseidea_cofig[idea_type] = {"attributes": brick_ref_attrs}
    # print(expected_promiseidea_cofig)
    # To override currrent file
    # save_json(promiseidea_config_path(), None, expected_promiseidea_cofig)
    assert promiseidea_config == expected_promiseidea_cofig

    # expected_config = {}
    # for bc_key, bc_value in brick_config_dict.items():
    #     x_abbv7 = get_dimen_abbv7(bc_key)
    #     x_allowed_crud = bc_value.get("allowed_crud")
    #     expected_jkeys = {x_key: {} for x_key in bc_value.get(kw.jkeys).keys()}
    #     expected_jvalues = {x_key: {} for x_key in bc_value.get(kw.jvalues).keys()}
    #     # print(f"{expected_jkeys=}")
    #     # print(f"{expected_jvalues=}")
    #     # print(f"{bc_value.get(brick_category_str)=}")
    #     if x_allowed_crud in {"delete_insert", "delete_insert_update"}:
    #         expected_config[f"Prom{x_abbv7}_PutUnit"] = {
    #             kw.jkeys: expected_jkeys,
    #             kw.jvalues: expected_jvalues,
    #         }
    #         expected_config[f"Prom{x_abbv7}_DelUnit"] = {
    #             kw.jkeys: expected_jkeys,
    #             kw.jvalues: {},
    #         }
    #     else:
    #         expected_config[f"Prom{x_abbv7}_Unit"] = {
    #             kw.jkeys: expected_jkeys,
    #             kw.jvalues: expected_jvalues,
    #         }

    # To override currrent file
    # save_json(promiseidea_config_path(), None, expected_config)

    # assert promiseidea_config.keys() == expected_config.keys()
    # for pb_key, pb_val in promiseidea_config.items():
    #     expected_dict = expected_config.get(pb_key)
    #     expected_x_jkeys = expected_dict.get(kw.jkeys)
    #     expected_x_jvals = expected_dict.get(kw.jvalues)
    #     assertion_jkeys_fail_str = f"{pb_key} jkeys should have {expected_x_jkeys}"
    #     assertion_jvals_fail_str = f"{pb_key} jvalues should have {expected_x_jvals}"
    #     # if pb_val.get(kw.jkeys) != expected_x_jkeys:
    #     #     print(f""""jkeys": {expected_x_jkeys},""")
    #     assert pb_val.get(kw.jkeys) == expected_x_jkeys, assertion_jkeys_fail_str
    #     # if pb_val.get(kw.jvalues) != expected_x_jvals:
    #     #     print(f""""jvalues": {expected_x_jvals},""")
    #     assert pb_val.get(kw.jvalues) == expected_x_jvals, assertion_jvals_fail_str
    #     assert pb_val == expected_dict, "huh"
    # assert promiseidea_config == expected_config


# TODO change the config from referencing brick source config to referencing ideas
# TODO create tests for all promiseidea classes
