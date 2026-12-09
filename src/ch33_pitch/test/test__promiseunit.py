from ch00_py.file_toolbox import create_path
from ch21_brick.brick_config import (
    get_brick_format_filename,
    get_brick_sqlite_types,
    get_brickref_from_file,
)
from ch22_etl_config.etl_config import get_brick_config_dict
from ch23_idea_src.idea_config import get_idea_args, get_idea_config_dict
from ch33_pitch.promiseidea_main import (
    PITCH_NUMERICAL_ARGS,
    PromiseUnit,
    get_promiseidea_config_dict,
    get_promiseidea_filename,
    promiseidea_config_path,
    promiseunit_shop,
)
from ch99_glossary.ch_keyword import (
    Ch23Keywords as kw,
    Ch33Keywords as kw,
    ExampleStrs as exx,
)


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
    idea_config_dict = get_idea_config_dict()
    idea_args = get_idea_args()
    idea_jkeys_args = idea_args.get(kw.jkeys)
    idea_jvalues_args = idea_args.get(kw.jvalues)
    expected_promiseidea_cofig = {}
    for idea_type, ii_dict in idea_config_dict.items():
        ii_brick_type = ii_dict.get(kw.brick_type)
        brick_filename = get_brick_format_filename(ii_brick_type)
        brick_ref_dict = get_brickref_from_file(brick_filename)
        brick_ref_attrs = brick_ref_dict.get(kw.attributes)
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
                expected_attrs_dict[src_col] = {kw.otx_key: expected_otx_bool}
            expected_promiseidea_cofig[idea_type] = {kw.attributes: expected_attrs_dict}
        else:
            expected_promiseidea_cofig[idea_type] = {kw.attributes: brick_ref_attrs}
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


def get_arg_pitch_num_type(dimen_arg) -> str:
    common_change_args = {
        kw.offi_time,
        kw.fact_lower,
        kw.fact_upper,
        kw.reason_lower,
        kw.reason_upper,
        kw.contact_debt_mass,
        kw.contact_cred_mass,
        kw.group_cred_mass,
        kw.group_debt_mass,
    }
    return "common_change" if dimen_arg in common_change_args else None


def create_expected_pitch_numerical_args():
    brick_config = get_brick_config_dict()
    expected_pitch_numerical_args = {}
    all_dimen_args = set()
    for dimen, dimen_config in brick_config.items():
        dimen_config = brick_config.get(dimen)
        dimen_jkeys = dimen_config.get(kw.jkeys)
        dimen_jvals = dimen_config.get(kw.jvalues)
        dimen_args = set(dimen_jkeys.keys()).union(set(dimen_jvals.keys()))
        all_dimen_args = all_dimen_args.union(dimen_args)

    brick_sqlite_types = get_brick_sqlite_types()
    for dimen_arg in sorted(all_dimen_args):
        print(f"{dimen_arg=}")
        dimen_type = brick_sqlite_types.get(dimen_arg)
        if dimen_type in {"INTEGER", "REAL"}:
            arg_pitch_num_type = get_arg_pitch_num_type(dimen_arg)
            expected_config = {"sqlite_datatype": dimen_type}
            if arg_pitch_num_type:
                expected_config["pitch_num_type"] = arg_pitch_num_type
            expected_pitch_numerical_args[dimen_arg] = expected_config
    return expected_pitch_numerical_args


def test_PITCH_NUMERICAL_ARGS_Exists():
    # ESTABLISH / WHEN
    x_pitch_numerical_args = PITCH_NUMERICAL_ARGS
    # THEN
    # print(x_pitch_numerical_args)
    expected_pitch_numerical_args = create_expected_pitch_numerical_args()
    print(expected_pitch_numerical_args)
    assert x_pitch_numerical_args == expected_pitch_numerical_args


def test_PromiseUnit_Exists():
    # ESTABLISH / WHEN
    promiseunit = PromiseUnit()
    # THEN
    assert not promiseunit.spark_face
    assert not promiseunit.spark_num
    assert not promiseunit.ideas
    assert set(promiseunit.__dict__.keys()) == {
        f"{kw.idea}s",
        kw.spark_face,
        kw.spark_num,
    }


def test_promiseunit_shop_ReturnsObj_Scenario0():
    # ESTABLISH / WHEN
    x_promiseunit = promiseunit_shop()
    # THEN
    assert x_promiseunit
    assert x_promiseunit.spark_face is None
    assert x_promiseunit.spark_num is None
    assert x_promiseunit.ideas == {}


def test_promiseunit_shop_ReturnsObj_Scenario1():
    # ESTABLISH / WHEN
    x_promiseunit = promiseunit_shop(exx.sue, 77)
    # THEN
    assert x_promiseunit
    assert x_promiseunit.spark_face == exx.sue
    assert x_promiseunit.spark_num == 77
    assert x_promiseunit.ideas == {}


def test_PromiseUnit_set_idea_Scenario0_SetsAttr_ii00001():
    # ESTABLISH
    x_promiseunit = promiseunit_shop()
    x_idea_type = "ii00001"
    x_idea_csv = f"""spark_num,spark_face,moment_rope,person_name,contact_name"
1,{exx.bob},{exx.a23},{exx.sue},{exx.yao}"""
    assert x_promiseunit.ideas == {}

    # WHEN
    x_promiseunit.set_idea(x_idea_type, x_idea_csv)

    # THEN
    assert x_promiseunit.ideas == {x_idea_type: x_idea_csv}


def test_PromiseUnit_del_idea_Scenario0_SetsAttr_ii00001():
    # ESTABLISH
    x_promiseunit = promiseunit_shop()
    x0_idea_type = "ii00003"
    x0_idea_csv = f"""spark_num,spark_face,moment_rope,person_name,contact_name"
1,{exx.bob},{exx.a23},{exx.sue},{exx.yao}"""
    x1_idea_type = "ii00001"
    x1_idea_csv = f"""spark_num,spark_face,moment_rope,person_name,contact_name"
1,{exx.bob},{exx.a23},{exx.sue},{exx.yao}"""
    x_promiseunit.set_idea(x0_idea_type, x0_idea_csv)
    x_promiseunit.set_idea(x1_idea_type, x1_idea_csv)
    assert x_promiseunit.ideas == {x0_idea_type: x0_idea_csv, x1_idea_type: x1_idea_csv}

    # WHEN
    x_promiseunit.del_idea(x0_idea_type)

    # THEN
    assert x_promiseunit.ideas == {x1_idea_type: x1_idea_csv}


def test_PromiseUnit_del_idea_Scenario1_SetsAttr_NothingChanges():
    # ESTABLISH
    x_promiseunit = promiseunit_shop()
    x0_idea_type = "ii00003"
    assert x_promiseunit.ideas == {}

    # WHEN
    x_promiseunit.del_idea(x0_idea_type)

    # THEN
    assert x_promiseunit.ideas == {}


# TODO create tests for all promiseidea classes


# def test_PromiseUnit_set_FactAdd_Sets():
# def test_PromiseUnit_set_ReasonAdd_Sets():
# def test_PromiseUnit_set_OffiAdd_Sets():
# def test_PromiseUnit_set_ContactAdd_Sets():
# def test_PromiseUnit_set_GroupAdd_Sets():
#     # ESTABLISH / WHEN
#     x_promiseunit = promiseunit_shop()
#     # THEN
#     assert x_promiseunit
#     assert x_promiseunit.ideas == {}
#     # assert 1 == 2
