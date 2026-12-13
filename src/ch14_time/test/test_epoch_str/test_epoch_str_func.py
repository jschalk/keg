from ch05_rope.rope import create_rope, default_knot_if_None
from ch06_reason.reason_main import factunit_shop, reasonunit_shop
from ch08_person_logic.person_main import personunit_shop
from ch14_time.epoch_main import add_epoch_planunit
from ch14_time.epoch_str_func import (
    get_fact_state_readable_str,
    get_reason_case_readable_str,
)
from ch14_time.test._util.ch14_examples import get_creg_config, get_thu
from ch99_glossary.ch_keyword import Ch14Keywords as kw, ExampleStrs as exx


def test_get_reason_case_readable_str_ReturnsObj_Scenario0_Level1():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation casa"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    situation_casa_reason = reasonunit_shop(situation_casa_rope)
    messy_patios_str = "messy patios"
    messy_patios_rope = create_rope(situation_casa_rope, messy_patios_str)
    situation_casa_reason.set_case(messy_patios_rope)
    messy_patios_case = situation_casa_reason.get_case(messy_patios_rope)

    # WHEN
    messy_patios_state_str = get_reason_case_readable_str(
        situation_casa_rope, caseunit=messy_patios_case
    )

    # THEN
    assert messy_patios_state_str
    expected_str = f"case: {messy_patios_str}{default_knot_if_None()}"
    assert messy_patios_state_str == expected_str


def test_get_reason_case_readable_str_ReturnsObj_Scenario1_TwoLevel_state():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    situation_casa_reason = reasonunit_shop(situation_casa_rope)
    non_furniture_str = "non_furniture"
    non_furniture_rope = create_rope(situation_casa_rope, non_furniture_str)
    messy_patios_str = "messy patios"
    messy_patios_rope = create_rope(non_furniture_rope, messy_patios_str)
    situation_casa_reason.set_case(messy_patios_rope)
    messy_patios_case = situation_casa_reason.get_case(messy_patios_rope)

    # WHEN
    messy_patios_state_str = get_reason_case_readable_str(
        reason_context=situation_casa_rope, caseunit=messy_patios_case
    )

    # THEN
    assert messy_patios_state_str
    default_knot = default_knot_if_None()
    expected_str = (
        f"case: {non_furniture_str}{default_knot}{messy_patios_str}{default_knot}"
    )
    assert messy_patios_state_str == expected_str


def test_get_reason_case_readable_str_ReturnsObj_Scenario2_CaseRange():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    situation_casa_reason = reasonunit_shop(situation_casa_rope)
    non_furniture_str = "non_furniture"
    non_furniture_rope = create_rope(situation_casa_rope, non_furniture_str)
    messy_patios_str = "messy patios"
    messy_patios_rope = create_rope(non_furniture_rope, messy_patios_str)
    messyness_lower_int = 4
    messyness_upper_int = 8
    situation_casa_reason.set_case(
        messy_patios_rope,
        reason_lower=messyness_lower_int,
        reason_upper=messyness_upper_int,
    )
    messy_patios_case = situation_casa_reason.get_case(messy_patios_rope)

    # WHEN
    messy_patios_state_str = get_reason_case_readable_str(
        reason_context=situation_casa_rope, caseunit=messy_patios_case
    )

    # THEN
    assert messy_patios_state_str
    x1 = default_knot_if_None()
    expected_str = f"case: {non_furniture_str}{x1}{messy_patios_str}{x1} from {messyness_lower_int} to {messyness_upper_int}"
    assert messy_patios_state_str == expected_str


def test_get_reason_case_readable_str_ReturnsObj_Scenario3_CaseRangeAnd_reason_divisor():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    situation_casa_reason = reasonunit_shop(situation_casa_rope)
    non_furniture_str = "non_furniture"
    non_furniture_rope = create_rope(situation_casa_rope, non_furniture_str)
    messy_patios_str = "messy patios"
    messy_patios_rope = create_rope(non_furniture_rope, messy_patios_str)
    messyness_lower_int = 4
    messyness_upper_int = 8
    messyness_divisor_int = 2
    situation_casa_reason.set_case(
        messy_patios_rope,
        reason_lower=messyness_lower_int,
        reason_upper=messyness_upper_int,
        reason_divisor=messyness_divisor_int,
    )
    messy_patios_case = situation_casa_reason.get_case(messy_patios_rope)

    # WHEN
    messy_patios_state_str = get_reason_case_readable_str(
        situation_casa_rope, messy_patios_case
    )

    # THEN
    assert messy_patios_state_str
    x1 = default_knot_if_None()
    expected_str = f"case: {non_furniture_str}{x1}{messy_patios_str}{x1} divided by {messyness_divisor_int} then from {messyness_lower_int} to {messyness_upper_int}"
    assert messy_patios_state_str == expected_str


def test_get_reason_case_readable_str_ReturnsObj_Scenario4_creg_config():
    # ESTABLISH
    sue_person = personunit_shop("Sue")
    add_epoch_planunit(sue_person, get_creg_config())
    time_rope = sue_person.make_l1_rope(kw.time)
    creg_rope = sue_person.make_rope(time_rope, kw.creg)
    week_rope = sue_person.make_rope(creg_rope, kw.week)
    thu_rope = sue_person.make_rope(week_rope, get_thu())
    thu_plan = sue_person.get_plan_obj(thu_rope)

    casa_rope = sue_person.make_l1_rope(exx.casa)
    mop_rope = sue_person.make_rope(casa_rope, exx.mop)
    sue_person.add_plan(mop_rope, pledge=True)
    sue_person.edit_plan_attr(
        mop_rope,
        reason_context=week_rope,
        reason_case=week_rope,
        reason_lower=1440,
        reason_upper=2880,
    )
    mop_plan = sue_person.get_plan_obj(mop_rope)
    week_reason = mop_plan.get_reasonunit(week_rope)
    week_case = week_reason.get_case(week_rope)

    # WHEN
    display_str = get_reason_case_readable_str(
        week_rope, week_case, kw.creg, sue_person
    )

    # THEN
    assert display_str
    expected_str = f"case: every {get_thu()}"
    assert display_str == expected_str


def test_get_fact_state_readable_str_ReturnsObj_Scenario0_Level1():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation casa"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    messy_str = "messy patios"
    messy_rope = create_rope(situation_casa_rope, messy_str)
    situation_casa_fact = factunit_shop(situation_casa_rope, messy_rope)

    # WHEN
    messy_fact_str = get_fact_state_readable_str(factunit=situation_casa_fact)

    # THEN
    assert messy_fact_str
    default_knot = default_knot_if_None()
    expected_str = f"({situation_casa_str}) fact: {messy_str}{default_knot}"
    assert messy_fact_str == expected_str


def test_get_fact_state_readable_str_ReturnsObj_Scenario1_TwoLevel_state():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    situation_casa_reason = reasonunit_shop(situation_casa_rope)
    non_furniture_str = "non_furniture"
    non_furniture_rope = create_rope(situation_casa_rope, non_furniture_str)
    messy_str = "messy patios"
    messy_rope = create_rope(non_furniture_rope, messy_str)
    situation_casa_reason.set_case(messy_rope)
    situation_casa_fact = factunit_shop(situation_casa_rope, messy_rope)

    # WHEN
    messy_fact_str = get_fact_state_readable_str(situation_casa_fact)

    # THEN
    assert messy_fact_str
    default_knot = default_knot_if_None()
    expected_str = f"({situation_casa_str}) fact: {non_furniture_str}{default_knot}{messy_str}{default_knot}"
    assert messy_fact_str == expected_str


def test_get_fact_state_readable_str_ReturnsObj_Scenario2_CaseRange():
    # ESTABLISH
    casa_rope = create_rope(exx.a23, exx.casa)
    situation_casa_str = "situation"
    situation_casa_rope = create_rope(casa_rope, situation_casa_str)
    non_furniture_str = "non_furniture"
    non_furniture_rope = create_rope(situation_casa_rope, non_furniture_str)
    messy_str = "messy patios"
    messy_rope = create_rope(non_furniture_rope, messy_str)
    messyness_lower_int = 4
    messyness_upper_int = 8
    situation_casa_fact = factunit_shop(
        fact_context=situation_casa_rope,
        fact_state=messy_rope,
        fact_lower=messyness_lower_int,
        fact_upper=messyness_upper_int,
    )

    # WHEN
    messy_fact_str = get_fact_state_readable_str(situation_casa_fact)

    # THEN
    assert messy_fact_str
    x1 = default_knot_if_None()
    expected_str = f"({situation_casa_str}) fact: {non_furniture_str}{x1}{messy_str}{x1} from {messyness_lower_int} to {messyness_upper_int}"
    assert messy_fact_str == expected_str


def test_get_fact_state_readable_str_ReturnsObj_Scenario3_creg_config():
    # ESTABLISH
    sue_person = personunit_shop("Sue")
    time_rope = sue_person.make_l1_rope(kw.time)
    creg_rope = sue_person.make_rope(time_rope, kw.creg)
    add_epoch_planunit(sue_person, get_creg_config())
    sue_person.add_fact(creg_rope, creg_rope, 1234567890, 1334567890)
    root_creg_fact = sue_person.planroot.factunits.get(creg_rope)
    print(f"{root_creg_fact=}")

    # WHEN
    epoch_fact_str = get_fact_state_readable_str(root_creg_fact, kw.creg, sue_person)

    # THEN
    assert epoch_fact_str
    expected_str = (
        "from 7pm:30, Tuesday, 24 June, 2347 to 6am:10, Sunday, 11 August, 2537"
    )
    assert epoch_fact_str == expected_str
