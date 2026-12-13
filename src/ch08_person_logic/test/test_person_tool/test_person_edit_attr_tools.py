from ch07_plan.plan import planunit_shop
from ch08_person_logic.person_main import personunit_shop
from ch08_person_logic.person_tool import (
    person_plan_reason_caseunit_exists,
    person_plan_reason_caseunit_get_obj,
    person_plan_reason_caseunit_set_obj,
)
from ch99_glossary.ch_keyword import Ch08Keywords as kw, ExampleStrs as exx


def test_person_plan_reason_caseunit_set_obj_SetAttr_Scenario0_Pass_reason_case():
    # ESTABLISH
    bob_person = personunit_shop(exx.bob, knot=exx.slash)
    casa_rope = bob_person.make_l1_rope(exx.casa)
    wk_rope = bob_person.make_l1_rope(exx.wk)
    wed_rope = bob_person.make_rope(wk_rope, exx.wed)
    bob_person.set_l1_plan(planunit_shop(exx.casa))
    bob_person.set_l1_plan(planunit_shop(exx.wk))
    bob_person.set_plan_obj(planunit_shop(exx.wed), wk_rope)
    wed_jkeys = {
        kw.plan_rope: casa_rope,
        kw.reason_context: wk_rope,
        kw.reason_state: wed_rope,
    }
    assert not person_plan_reason_caseunit_exists(bob_person, wed_jkeys)

    # WHEN
    person_plan_reason_caseunit_set_obj(bob_person, wed_jkeys)

    # THEN
    assert person_plan_reason_caseunit_exists(bob_person, wed_jkeys)


def test_person_plan_reason_caseunit_set_obj_SetAttr_Scenario1_Pass_reason_lower_reason_upper():
    # ESTABLISH
    bob_person = personunit_shop(exx.bob, knot=exx.slash)
    mop_rope = bob_person.make_l1_rope(exx.mop)
    clean_rope = bob_person.make_l1_rope(exx.clean)
    messyness_rope = bob_person.make_rope(clean_rope, exx.messyness)
    bob_person.add_plan(messyness_rope)
    bob_person.add_plan(mop_rope)
    messyness_reason_lower = 5
    messyness_reason_upper = 7
    messyness_args = {
        kw.plan_rope: mop_rope,
        kw.reason_context: messyness_rope,
        kw.reason_state: messyness_rope,
        kw.reason_lower: messyness_reason_lower,
        kw.reason_upper: messyness_reason_upper,
    }
    assert not person_plan_reason_caseunit_exists(bob_person, messyness_args)

    # WHEN
    person_plan_reason_caseunit_set_obj(person=bob_person, args=messyness_args)

    # THEN
    assert person_plan_reason_caseunit_exists(bob_person, messyness_args)
    messyness_case = person_plan_reason_caseunit_get_obj(bob_person, messyness_args)
    assert messyness_case
    assert messyness_case.reason_lower == messyness_reason_lower
    assert messyness_case.reason_upper == messyness_reason_upper


def test_person_plan_reason_caseunit_set_obj_SetAttr_Scenario2_Pass_reason_divisor():
    # ESTABLISH
    bob_person = personunit_shop(exx.bob, knot=exx.slash)
    mop_rope = bob_person.make_l1_rope(exx.mop)
    clean_rope = bob_person.make_l1_rope(exx.clean)
    messyness_rope = bob_person.make_rope(clean_rope, exx.messyness)
    bob_person.add_plan(messyness_rope)
    bob_person.add_plan(mop_rope)
    messyness_reason_lower = 5
    messyness_reason_upper = 7
    messyness_reason_divisor = 11
    messyness_args = {
        kw.plan_rope: mop_rope,
        kw.reason_context: messyness_rope,
        kw.reason_state: messyness_rope,
        kw.reason_lower: messyness_reason_lower,
        kw.reason_upper: messyness_reason_upper,
        kw.reason_divisor: messyness_reason_divisor,
    }
    assert not person_plan_reason_caseunit_exists(bob_person, messyness_args)

    # WHEN
    person_plan_reason_caseunit_set_obj(bob_person, messyness_args)

    # THEN
    assert person_plan_reason_caseunit_exists(bob_person, messyness_args)
    messyness_case = person_plan_reason_caseunit_get_obj(bob_person, messyness_args)
    assert messyness_case
    assert messyness_case.reason_lower == messyness_reason_lower
    assert messyness_case.reason_upper == messyness_reason_upper
    assert messyness_case.reason_divisor == messyness_reason_divisor
