from ch21_brick.brick_config import get_brick_sqlite_types, get_default_sorted_list
from ch22_etl_config.etl_config import get_brick_config_dict
from ch33_pitch.promiseidea_main import (
    PITCH_NUMERICAL_ARGS,
    PromiseUnit,
    promiseunit_shop,
)
from ch99_glossary.ch_keyword import Ch23Keywords as kw, ExampleStrs as exx
from ch99_glossary.sorter import get_keg_elements_sort_order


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
    assert not promiseunit.ideas
    assert set(promiseunit.__dict__.keys()) == {
        f"{kw.idea}s",
        kw.spark_face,
        kw.spark_num,
    }


def test_promiseunit_shop_ReturnsObj():
    # ESTABLISH / WHEN
    x_promiseunit = promiseunit_shop()
    # THEN
    assert x_promiseunit
    assert x_promiseunit.spark_face is None
    assert x_promiseunit.spark_num is None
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
