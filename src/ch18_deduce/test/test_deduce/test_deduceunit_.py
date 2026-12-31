from ch05_rope.rope import default_knot_if_None
from ch09_person_atom.atom_config import (
    get_all_person_dimen_delete_keys,
    get_atom_args_obj_types,
)
from ch15_moment.moment_config import get_moment_args_obj_types
from ch18_deduce.deduce_config import (
    deduceable_obj_types,
    default_unknown_str_if_None,
    get_deduce_args_obj_types,
    get_deduce_labelterm_args,
    get_deduce_nameterm_args,
    get_deduce_ropeterm_args,
    get_deduce_titleterm_args,
    get_deduceable_args,
    set_deduceable_otx_inx_args,
)
from ch18_deduce.deduce_main import DeduceUnit, deduceunit_shop
from ch18_deduce.map_term import (
    labelmap_shop,
    namemap_shop,
    ropemap_shop,
    titlemap_shop,
)
from ch99_glossary.ch_keyword import Ch18Keywords as kw, ExampleStrs as exx


def test_get_deduce_args_obj_types_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_args_obj_types = get_deduce_args_obj_types()

    # THEN
    assert deduce_args_obj_types.get(kw.addin) == "float"
    assert deduce_args_obj_types.get(kw.amount) == kw.FundNum
    assert deduce_args_obj_types.get(kw.awardee_title) == kw.TitleTerm
    assert deduce_args_obj_types.get(kw.active_requisite) == "bool"
    assert deduce_args_obj_types.get(kw.begin) == "float"
    assert deduce_args_obj_types.get(kw.bud_time) == kw.TimeNum
    assert deduce_args_obj_types.get(kw.c400_number) == "int"
    assert deduce_args_obj_types.get(kw.celldepth) == "int"
    assert deduce_args_obj_types.get(kw.close) == "float"
    assert deduce_args_obj_types.get(kw.contact_cred_mass) == "float"
    assert deduce_args_obj_types.get(kw.contact_debt_mass) == "float"
    assert deduce_args_obj_types.get(kw.contact_name) == kw.NameTerm
    assert deduce_args_obj_types.get(kw.credor_respect) == "float"
    assert deduce_args_obj_types.get(kw.cumulative_day) == "int"
    assert deduce_args_obj_types.get(kw.cumulative_minute) == "int"
    assert deduce_args_obj_types.get(kw.debtor_respect) == "float"
    assert deduce_args_obj_types.get(kw.denom) == "int"
    assert deduce_args_obj_types.get(kw.epoch_label) == kw.LabelTerm
    assert deduce_args_obj_types.get(kw.fact_context) == kw.RopeTerm
    assert deduce_args_obj_types.get(kw.fund_grain) == "float"
    assert deduce_args_obj_types.get(kw.fact_lower) == kw.FactNum
    assert deduce_args_obj_types.get(kw.fact_state) == kw.RopeTerm
    assert deduce_args_obj_types.get(kw.fact_upper) == kw.FactNum
    assert deduce_args_obj_types.get(kw.fund_pool) == "float"
    assert deduce_args_obj_types.get(kw.give_force) == "float"
    assert deduce_args_obj_types.get(kw.gogo_want) == "float"
    assert deduce_args_obj_types.get(kw.group_cred_mass) == "float"
    assert deduce_args_obj_types.get(kw.group_debt_mass) == "float"
    assert deduce_args_obj_types.get(kw.group_title) == kw.TitleTerm
    assert deduce_args_obj_types.get(kw.healer_name) == kw.NameTerm
    assert deduce_args_obj_types.get(kw.hour_label) == kw.LabelTerm
    assert deduce_args_obj_types.get(kw.knot) == "str"
    assert deduce_args_obj_types.get(kw.labor_title) == kw.TitleTerm
    assert deduce_args_obj_types.get(kw.mana_grain) == "float"
    assert deduce_args_obj_types.get(kw.max_tree_traverse) == "int"
    assert deduce_args_obj_types.get(kw.moment_rope) == kw.RopeTerm
    assert deduce_args_obj_types.get(kw.month_label) == kw.LabelTerm
    assert deduce_args_obj_types.get(kw.monthday_index) == "int"
    assert deduce_args_obj_types.get(kw.morph) == "bool"
    assert deduce_args_obj_types.get(kw.numor) == "int"
    assert deduce_args_obj_types.get(kw.person_name) == kw.NameTerm
    assert deduce_args_obj_types.get(kw.plan_rope) == kw.RopeTerm
    assert deduce_args_obj_types.get(kw.pledge) == "bool"
    assert deduce_args_obj_types.get(kw.poynt) == "int"
    assert deduce_args_obj_types.get(kw.problem_bool) == "bool"
    assert deduce_args_obj_types.get(kw.offi_time) == kw.TimeNum
    assert deduce_args_obj_types.get(kw.quota) == kw.FundNum
    assert deduce_args_obj_types.get(kw.reason_context) == kw.RopeTerm
    assert deduce_args_obj_types.get(kw.reason_divisor) == "int"
    assert deduce_args_obj_types.get(kw.reason_lower) == kw.ReasonNum
    assert deduce_args_obj_types.get(kw.reason_state) == kw.RopeTerm
    assert deduce_args_obj_types.get(kw.reason_upper) == kw.ReasonNum
    assert deduce_args_obj_types.get(kw.respect_grain) == "float"
    assert deduce_args_obj_types.get(kw.spark_face) == kw.NameTerm
    assert deduce_args_obj_types.get(kw.solo) == "int"
    assert deduce_args_obj_types.get(kw.stop_want) == "float"
    assert deduce_args_obj_types.get(kw.take_force) == "float"
    assert deduce_args_obj_types.get(kw.tran_time) == kw.TimeNum
    assert deduce_args_obj_types.get(kw.weekday_label) == kw.LabelTerm
    assert deduce_args_obj_types.get(kw.weekday_order) == "int"
    assert deduce_args_obj_types.get(kw.yr1_jan1_offset) == "int"

    # make sure it deduce_arg_obj_types has all moment and all atom args
    deduce_args = set(deduce_args_obj_types.keys())
    atom_args = set(get_atom_args_obj_types().keys())
    moment_args = set(get_moment_args_obj_types().keys())
    assert atom_args.issubset(deduce_args)
    assert moment_args.issubset(deduce_args)
    assert atom_args & (moment_args) == {
        kw.contact_name,
        kw.fund_grain,
        kw.mana_grain,
        kw.respect_grain,
    }
    assert atom_args.union(moment_args) != deduce_args
    assert atom_args.union(moment_args).union({kw.spark_face}) == deduce_args
    assert check_obj_types_are_correct(deduce_args_obj_types)
    # assert deduce_args_obj_types.keys() == get_atom_args_dimen_mapping().keys()
    # assert all_atom_args_obj_types_are_correct(x_obj_types)

    for deduce_arg in deduce_args_obj_types.keys():
        assert not deduce_arg.endswith("_otx"), f"Error with '{deduce_arg}'"
        assert not deduce_arg.endswith("_inx"), f"Error with '{deduce_arg}'"


def check_obj_types_are_correct(deduce_args_obj_types: dict[str, str]) -> bool:
    atom_args_obj_types = get_atom_args_obj_types()
    moment_args_obj_types = get_moment_args_obj_types()
    for deduce_arg, deduce_type in deduce_args_obj_types.items():
        # print(f"check {deduce_arg=} {deduce_type=}")
        if atom_args_obj_types.get(deduce_arg) not in [None, deduce_type]:
            print(
                f"{deduce_arg=} {deduce_type=} {atom_args_obj_types.get(deduce_arg)=}"
            )
            return False
        if moment_args_obj_types.get(deduce_arg) not in [None, deduce_type]:
            print(
                f"{deduce_arg=} {deduce_type=} {moment_args_obj_types.get(deduce_arg)=}"
            )
            return False
    return True


def test_deduceable_obj_types_ReturnsObj():
    # ESTABLISH / WHEN
    x_deduceable_obj_types = deduceable_obj_types()

    # THEN
    assert len(x_deduceable_obj_types) == 4
    assert x_deduceable_obj_types == {
        kw.NameTerm,
        kw.TitleTerm,
        kw.LabelTerm,
        kw.RopeTerm,
    }
    print(f"{set(get_atom_args_obj_types().values())=}")
    all_atom_obj_types = set(get_atom_args_obj_types().values())
    all_atom_obj_types.add(kw.LabelTerm)
    all_atom_obj_types.add(kw.TimeNum)
    x_cL_tyep = set(all_atom_obj_types) & (x_deduceable_obj_types)
    assert x_cL_tyep == x_deduceable_obj_types


def test_get_deduceable_args_ReturnsObj():
    # ESTABLISH / WHEN / THEN
    print(f"{deduceable_obj_types()=}")
    all_deduce_args = set(get_deduce_args_obj_types().keys())
    print(f"{get_deduceable_args().difference(all_deduce_args)}")
    assert get_deduceable_args().issubset(all_deduce_args)
    static_get_deduceable_args = {
        x_arg
        for x_arg, obj_type in get_deduce_args_obj_types().items()
        if obj_type in deduceable_obj_types()
    }
    assert get_deduceable_args() == static_get_deduceable_args

    assert len(get_deduceable_args()) == 17
    assert get_deduceable_args() == {
        kw.awardee_title,
        kw.person_name,
        kw.epoch_label,
        kw.spark_face,
        kw.fact_context,
        kw.fact_state,
        kw.group_title,
        kw.healer_name,
        kw.hour_label,
        kw.moment_rope,
        kw.month_label,
        kw.plan_rope,
        kw.labor_title,
        kw.reason_context,
        kw.reason_state,
        kw.contact_name,
        kw.weekday_label,
    }


def test_set_deduceable_otx_inx_args_ReturnsObj_Scenario0_All_deduceable_args():
    # sourcery skip: no-loop-in-tests
    # ESTABLISH
    deduceable_args = get_deduceable_args()

    # WHEN
    otx_inx_args = set_deduceable_otx_inx_args(deduceable_args)

    # THEN
    expected_otx_inx_args = set()
    for deduceable_arg in deduceable_args:
        expected_otx_inx_args.add(f"{deduceable_arg}_otx")
        expected_otx_inx_args.add(f"{deduceable_arg}_inx")
    print(f"{otx_inx_args=}")
    assert otx_inx_args == expected_otx_inx_args


def test_set_deduceable_otx_inx_args_ReturnsObj_Scenario1_person_dimen_delete_keys():
    # sourcery skip: no-loop-in-tests
    # ESTABLISH
    person_dimen_delete_keys = get_all_person_dimen_delete_keys()

    # WHEN
    otx_inx_args = set_deduceable_otx_inx_args(person_dimen_delete_keys)

    # THEN
    expected_otx_inx_args = set()
    for deduceable_arg in person_dimen_delete_keys:
        expected_otx_inx_args.add(f"{deduceable_arg}_otx")
        expected_otx_inx_args.add(f"{deduceable_arg}_inx")
    print(f"{otx_inx_args=}")
    assert otx_inx_args == expected_otx_inx_args


def test_set_deduceable_otx_inx_args_ReturnsObj_Scenario2_OtherArgsAreUntouched():
    # sourcery skip: no-loop-in-tests
    # ESTABLISH
    run_str = "run"
    given_person_dimen_delete_keys = get_all_person_dimen_delete_keys()
    given_person_dimen_delete_keys.add(run_str)

    # WHEN
    otx_inx_args = set_deduceable_otx_inx_args(given_person_dimen_delete_keys)

    # THEN
    expected_otx_inx_args = set()
    for deduceable_arg in get_all_person_dimen_delete_keys():
        expected_otx_inx_args.add(f"{deduceable_arg}_otx")
        expected_otx_inx_args.add(f"{deduceable_arg}_inx")
    expected_otx_inx_args.add(run_str)
    print(f"{otx_inx_args=}")
    assert otx_inx_args == expected_otx_inx_args


def test_set_deduceable_otx_inx_args_ReturnsObj_Scenario3_PartialSets():
    # ESTABLISH
    healer_name_ERASE_str = f"{kw.healer_name}_ERASE"
    run_str = "run"
    given_person_dimen_delete_keys = {run_str, healer_name_ERASE_str}

    # WHEN
    otx_inx_args = set_deduceable_otx_inx_args(given_person_dimen_delete_keys)

    # THEN
    healer_name_ERASE_str = f"{kw.healer_name}_ERASE"
    expected_otx_inx_args = {
        f"{healer_name_ERASE_str}_otx",
        f"{healer_name_ERASE_str}_inx",
        run_str,
    }
    print(f"{otx_inx_args=}")
    assert otx_inx_args == expected_otx_inx_args


def test_get_deduce_nameterm_args_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_NameTerm_args = get_deduce_nameterm_args()

    # THEN
    assert deduce_NameTerm_args == {
        kw.contact_name,
        kw.spark_face,
        kw.healer_name,
        kw.person_name,
    }
    expected_args = {
        x_arg
        for x_arg, obj_type in get_deduce_args_obj_types().items()
        if obj_type == kw.NameTerm
    }
    assert deduce_NameTerm_args == expected_args


def test_get_deduce_titleterm_args_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_TitleTerm_args = get_deduce_titleterm_args()

    # THEN
    assert deduce_TitleTerm_args == {
        kw.awardee_title,
        kw.group_title,
        kw.labor_title,
    }
    expected_args = {
        x_arg
        for x_arg, obj_type in get_deduce_args_obj_types().items()
        if obj_type == kw.TitleTerm
    }
    assert deduce_TitleTerm_args == expected_args


def test_get_deduce_labelterm_args_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_LabelTerm_args = get_deduce_labelterm_args()

    # THEN
    assert deduce_LabelTerm_args == {
        kw.hour_label,
        kw.month_label,
        kw.epoch_label,
        kw.weekday_label,
    }
    expected_args = {
        x_arg
        for x_arg, obj_type in get_deduce_args_obj_types().items()
        if obj_type == kw.LabelTerm
    }
    assert deduce_LabelTerm_args == expected_args


def test_get_deduce_ropeterm_args_ReturnsObj():
    # ESTABLISH / WHEN
    deduce_RopeTerm_args = get_deduce_ropeterm_args()

    # THEN
    assert deduce_RopeTerm_args == {
        kw.moment_rope,
        kw.fact_state,
        kw.fact_context,
        kw.plan_rope,
        kw.reason_context,
        kw.reason_state,
    }
    expected_args = {
        x_arg
        for x_arg, obj_type in get_deduce_args_obj_types().items()
        if obj_type == kw.RopeTerm
    }
    assert deduce_RopeTerm_args == expected_args


def test_DeduceUnit_Exists():
    # ESTABLISH
    x_deduceunit = DeduceUnit()

    # WHEN / THEN
    assert not x_deduceunit.spark_face
    assert not x_deduceunit.spark_num
    assert not x_deduceunit.titlemap
    assert not x_deduceunit.namemap
    assert not x_deduceunit.labelmap
    assert not x_deduceunit.ropemap
    assert not x_deduceunit.unknown_str
    assert not x_deduceunit.otx_knot
    assert not x_deduceunit.inx_knot
    assert set(x_deduceunit.__dict__.keys()) == {
        kw.spark_face,
        kw.spark_num,
        kw.titlemap,
        kw.namemap,
        kw.labelmap,
        kw.ropemap,
        kw.unknown_str,
        kw.otx_knot,
        kw.inx_knot,
    }


def test_deduceunit_shop_ReturnsObj_Scenario0():
    # ESTABLISH

    # WHEN
    sue_deduceunit = deduceunit_shop(exx.sue)

    # THEN
    assert sue_deduceunit.spark_face == exx.sue
    assert sue_deduceunit.spark_num == 0
    assert sue_deduceunit.unknown_str == default_unknown_str_if_None()
    assert sue_deduceunit.otx_knot == default_knot_if_None()
    assert sue_deduceunit.inx_knot == default_knot_if_None()
    assert sue_deduceunit.titlemap == titlemap_shop(spark_face=exx.sue)
    assert sue_deduceunit.namemap == namemap_shop(spark_face=exx.sue)
    assert sue_deduceunit.labelmap == labelmap_shop(spark_face=exx.sue)
    assert sue_deduceunit.ropemap == ropemap_shop(spark_face=exx.sue)
    assert sue_deduceunit.namemap.spark_num == 0
    assert sue_deduceunit.namemap.unknown_str == default_unknown_str_if_None()
    assert sue_deduceunit.namemap.otx_knot == default_knot_if_None()
    assert sue_deduceunit.namemap.inx_knot == default_knot_if_None()
    assert sue_deduceunit.titlemap.spark_num == 0
    assert sue_deduceunit.titlemap.unknown_str == default_unknown_str_if_None()
    assert sue_deduceunit.titlemap.otx_knot == default_knot_if_None()
    assert sue_deduceunit.titlemap.inx_knot == default_knot_if_None()
    assert sue_deduceunit.labelmap.spark_num == 0
    assert sue_deduceunit.labelmap.unknown_str == default_unknown_str_if_None()
    assert sue_deduceunit.labelmap.otx_knot == default_knot_if_None()
    assert sue_deduceunit.labelmap.inx_knot == default_knot_if_None()
    assert sue_deduceunit.ropemap.spark_num == 0
    assert sue_deduceunit.ropemap.unknown_str == default_unknown_str_if_None()
    assert sue_deduceunit.ropemap.otx_knot == default_knot_if_None()
    assert sue_deduceunit.ropemap.inx_knot == default_knot_if_None()


def test_deduceunit_shop_ReturnsObj_Scenario1():
    # ESTABLISH
    five_spark_num = 5
    y_uk = "UnknownTerm"
    slash_otx_knot = "/"
    colon_inx_knot = ":"

    # WHEN
    sue_deduceunit = deduceunit_shop(
        spark_face=exx.sue,
        spark_num=five_spark_num,
        otx_knot=slash_otx_knot,
        inx_knot=colon_inx_knot,
        unknown_str=y_uk,
    )

    # THEN
    assert sue_deduceunit.spark_num == five_spark_num
    assert sue_deduceunit.unknown_str == y_uk
    assert sue_deduceunit.otx_knot == slash_otx_knot
    assert sue_deduceunit.inx_knot == colon_inx_knot

    # x_titlemap = titlemap_shop(
    #     slash_otx_knot, colon_inx_knot, {}, y_uk, exx.sue, five_spark_num
    # )
    # x_namemap = namemap_shop(
    #     slash_otx_knot, colon_inx_knot, {}, y_uk, exx.sue, five_spark_num
    # )
    # x_ropemap = ropemap_shop(
    #     slash_otx_knot, colon_inx_knot, None, {}, y_uk, exx.sue, five_spark_num
    # )
    # assert sue_deduceunit.titlemap == x_titlemap
    # assert sue_deduceunit.namemap == x_namemap
    # assert sue_deduceunit.ropemap == x_ropemap

    assert sue_deduceunit.namemap.spark_face == exx.sue
    assert sue_deduceunit.namemap.spark_num == five_spark_num
    assert sue_deduceunit.namemap.unknown_str == y_uk
    assert sue_deduceunit.namemap.otx_knot == slash_otx_knot
    assert sue_deduceunit.namemap.inx_knot == colon_inx_knot
    assert sue_deduceunit.titlemap.spark_face == exx.sue
    assert sue_deduceunit.titlemap.spark_num == five_spark_num
    assert sue_deduceunit.titlemap.unknown_str == y_uk
    assert sue_deduceunit.titlemap.otx_knot == slash_otx_knot
    assert sue_deduceunit.titlemap.inx_knot == colon_inx_knot
    assert sue_deduceunit.labelmap.spark_face == exx.sue
    assert sue_deduceunit.labelmap.spark_num == five_spark_num
    assert sue_deduceunit.labelmap.unknown_str == y_uk
    assert sue_deduceunit.labelmap.otx_knot == slash_otx_knot
    assert sue_deduceunit.labelmap.inx_knot == colon_inx_knot
    assert sue_deduceunit.ropemap.spark_face == exx.sue
    assert sue_deduceunit.ropemap.spark_num == five_spark_num
    assert sue_deduceunit.ropemap.unknown_str == y_uk
    assert sue_deduceunit.ropemap.otx_knot == slash_otx_knot
    assert sue_deduceunit.ropemap.inx_knot == colon_inx_knot


def test_deduceunit_shop_ReturnsObj_Scenario2_DeduceCoreAttrAreDefaultWhenGiven_float_nan():
    # ESTABLISH
    spark7 = 7
    x_nan = float("nan")

    # WHEN
    x_deduceunit = deduceunit_shop(
        spark_face=exx.bob,
        spark_num=spark7,
        unknown_str=x_nan,
        otx_knot=x_nan,
        inx_knot=x_nan,
    )

    # THEN
    assert x_deduceunit.spark_face == exx.bob
    assert x_deduceunit.spark_num == spark7
    assert x_deduceunit.unknown_str == default_unknown_str_if_None()
    assert x_deduceunit.otx_knot == default_knot_if_None()
    assert x_deduceunit.inx_knot == default_knot_if_None()
