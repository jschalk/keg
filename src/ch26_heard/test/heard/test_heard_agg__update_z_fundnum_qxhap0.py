from ch14_time.epoch_main import DEFAULT_EPOCH_LENGTH, get_c400_constants
from ch14_time.test._util.ch14_examples import Ch14ExampleStrs as wx
from ch16_tash.tash_config import get_tash_config_dict
from ch20_db_tool.db_toolbox import create_type_reference_insert_sqlstr, get_row_count
from ch21_brick.brick_config import get_dimens_with_brick_element
from ch22_etl_config.etl_config import create_prime_tablename
from ch22_etl_config.etl_sqlstr import (
    create_prime_db_table,
    create_prime_tablename as prime_tbl,
    get_update_heard_agg_fundnum_sqlstr,
    get_update_heard_agg_moment_timenum_sqlstrs,
)
from ch99_glossary.ch_keyword import Ch26Keywords as kw, ExampleStrs as exx
from sqlite3 import Cursor


def qxhap0_insert_mmtunit(cursor0: Cursor, x_values: list[list]) -> str:
    """x_cols = [kw.spark_num, kw.moment_rope, kw.c400_number]"""

    x_cols = [kw.spark_num, kw.moment_rope, kw.c400_number]
    tablename = create_prime_db_table(cursor0, kw.mmtunit, kw.h_agg)
    insert_sql = create_type_reference_insert_sqlstr(tablename, x_cols, x_values)
    cursor0.execute(insert_sql)
    return insert_sql


def qxhap0_insert_tshfund(cursor0: Cursor, x_values: list[list]) -> str:
    """x_cols = [kw.spark_num, kw.moment_rope, kw.otx_fund, kw.inx_fund]"""

    x_cols = [kw.spark_num, kw.moment_rope, kw.otx_fund, kw.inx_fund]
    tablename = create_prime_db_table(cursor0, kw.tshfund, kw.h_agg)
    insert_sql = create_type_reference_insert_sqlstr(tablename, x_cols, x_values)
    cursor0.execute(insert_sql)
    return insert_sql


def qxhap0_insert_mmtceck(cursor0: Cursor, x_values: list[list]) -> str:
    """x_cols = [kw.spark_num, kw.moment_rope, "amount_otx"]"""

    x_cols = [kw.spark_num, kw.moment_rope, f"{kw.amount_otx}"]
    tablename = create_prime_db_table(cursor0, kw.mmtceck, kw.h_agg)
    insert_sql = create_type_reference_insert_sqlstr(tablename, x_cols, x_values)
    cursor0.execute(insert_sql)
    return insert_sql


def qxhap0_select_mmtceck(cursor0: Cursor, print_rows: bool = False) -> list[tuple]:
    """SELECT spark_num, moment_rope, amount_otx, amount_inx"""

    prnfact_h_agg_table = create_prime_tablename(kw.mmtceck, kw.h_agg)
    sel_prnfact_str = f"""
SELECT {kw.spark_num}, {kw.moment_rope}, {kw.amount_otx}, {kw.amount_inx}
FROM {prnfact_h_agg_table}
ORDER BY {kw.spark_num}, {kw.moment_rope}, {kw.amount_otx}, {kw.amount_inx}
;"""
    x_rows = cursor0.execute(sel_prnfact_str).fetchall()
    if print_rows:
        print(x_rows)
    return x_rows


# TODO make tests for amount and quota, model after moment time tests
def test_get_update_heard_agg_fundnum_sqlstr_SQLTEST_Scenario0_PopulatesTableWithSingleRecord(
    cursor0: Cursor,
):
    # ESTABLISH
    spark7 = 7
    a23_c400_number = 8
    mmtunit_vals = [[spark7, exx.a23, a23_c400_number]]
    qxhap0_insert_mmtunit(cursor0, mmtunit_vals)
    s7_otx_fund = 44
    s7_inx_fund = 55
    s7_amount_otx = 200
    tshfund_vals = [[spark7, exx.a23, s7_otx_fund, s7_inx_fund]]
    qxhap0_insert_tshfund(cursor0, tshfund_vals)
    mmtceck_vals = [[spark7, exx.a23, s7_amount_otx]]
    qxhap0_insert_mmtceck(cursor0, mmtceck_vals)

    # BEFORE
    before_qxhap0_row_values = [(spark7, exx.a23, s7_amount_otx, None)]
    print(f"            {before_qxhap0_row_values=}")
    print(f"{qxhap0_select_mmtceck(cursor0, True)=}")
    assert qxhap0_select_mmtceck(cursor0, True) == before_qxhap0_row_values
    assert qxhap0_select_mmtceck(cursor0, True) == before_qxhap0_row_values

    # WHEN
    qxhap0_table = create_prime_tablename(kw.mmtceck, kw.h_agg)
    update_mmtceck_sql = get_update_heard_agg_fundnum_sqlstr(qxhap0_table, kw.amount)
    cursor0.execute(update_mmtceck_sql)

    # THEN
    s7_amount_inx = s7_amount_otx + (s7_otx_fund - s7_inx_fund)
    after_qxhap0_row_values = [(spark7, exx.a23, s7_amount_otx, s7_amount_inx)]
    assert qxhap0_select_mmtceck(cursor0, True) != before_qxhap0_row_values
    assert qxhap0_select_mmtceck(cursor0, True) == after_qxhap0_row_values
    assert qxhap0_select_mmtceck(cursor0) == [(7, exx.a23, 200, 189)]


# def test_get_update_heard_agg_fundnum_sqlstr_SQLTEST_Scenario1_PopulatesTableWhen_tshfund_RowDoesNotExist(
#     cursor0: Cursor,
# ):
#     # ESTABLISH
#     spark7 = 7
#     a23_c400_number = 8
#     mmtunit_vals = [[spark7, exx.a23, a23_c400_number]]
#     qxhap0_insert_mmtunit(cursor0, mmtunit_vals)
#     s7_amount_otx = 200
#     mmtceck_vals = [[spark7, exx.a23, s7_amount_otx]]
#     create_prime_db_table(cursor0, kw.tshfund, kw.h_agg)
#     qxhap0_insert_mmtceck(cursor0, mmtceck_vals)

#     # BEFORE
#     assert qxhap0_select_mmtceck(cursor0) == [(spark7, exx.a23, s7_amount_otx, None)]

#     # WHEN
#     qxhap0_table = create_prime_tablename(kw.mmtceck, kw.h_agg)
#     update_mmtceck_sql = get_update_heard_agg_fundnum_sqlstr(qxhap0_table, kw.amount)
#     cursor0.execute(update_mmtceck_sql)

#     # THEN
#     s7_amount_inx = s7_amount_otx
#     assert qxhap0_select_mmtceck(cursor0, True) == [
#         (spark7, exx.a23, s7_amount_otx, s7_amount_inx)
#     ]
#     assert qxhap0_select_mmtceck(cursor0) == [(7, exx.a23, 200, 200)]


# def test_get_update_heard_agg_fundnum_sqlstr_SQLTEST_Scenario3_PopulatesTableWithTwoRecords(
#     cursor0: Cursor,
# ):
#     # ESTABLISH
#     spark1, spark3 = (1, 3)
#     s1_otx_fund, s1_inx_fund = (44, 55)
#     s3_otx_fund, s3_inx_fund = (400, 550)
#     s1_amount_otx = 200
#     s3_amount_otx = 2000

#     tshfund_vals = [
#         [spark1, exx.a23, s1_otx_fund, s1_inx_fund],
#         [spark3, exx.a23, s3_otx_fund, s3_inx_fund],
#     ]
#     qxhap0_insert_tshfund(cursor0, tshfund_vals)
#     mmtceck_vals = [
#         [spark1, exx.a23, s1_amount_otx],
#         [spark3, exx.a23, s3_amount_otx],
#     ]
#     qxhap0_insert_mmtceck(cursor0, mmtceck_vals)
#     create_prime_db_table(cursor0, kw.mmtunit, kw.h_agg)

#     # BEFORE
#     assert qxhap0_select_mmtceck(cursor0, True) == [
#         (spark1, exx.a23, s1_amount_otx, None),
#         (spark3, exx.a23, s3_amount_otx, None),
#     ]

#     # WHEN
#     mmtceck_tbl = prime_tbl(kw.mmtceck, kw.h_agg)
#     update_mmtceck_sql = get_update_heard_agg_fundnum_sqlstr(mmtceck_tbl, kw.amount)
#     cursor0.execute(update_mmtceck_sql)

#     # THEN
#     s1_inx_epoch_diff = s1_otx_fund - s1_inx_fund
#     s3_inx_epoch_diff = s3_otx_fund - s3_inx_fund
#     s1_amount_inx = s1_amount_otx + s1_inx_epoch_diff
#     s3_amount_inx = s3_amount_otx + s3_inx_epoch_diff
#     assert qxhap0_select_mmtceck(cursor0) == [
#         (spark1, exx.a23, s1_amount_otx, s1_amount_inx),
#         (spark3, exx.a23, s3_amount_otx, s3_amount_inx),
#     ]
#     assert qxhap0_select_mmtceck(cursor0) == [
#         (1, exx.a23, 200, 189),
#         (3, exx.a23, 2000, 1850),
#     ]


# def test_get_update_heard_agg_fundnum_sqlstr_SQLTEST_Scenario4_PopulatesTableWithTwoRecordsAndDoesModularMath(
#     cursor0: Cursor,
# ):
#     # ESTABLISH
#     spark1, spark3 = (1, 3)
#     s1_otx_fund, s1_inx_fund = (44, 55)
#     s3_otx_fund, s3_inx_fund = (400, 550)
#     s1_amount_otx, s3_amount_otx = (200, 2000)
#     a23_c400_number = 5
#     a23_epoch_length = get_c400_constants().c400_leap_length * a23_c400_number
#     print(f"{a23_epoch_length=}")
#     print(f"{DEFAULT_EPOCH_LENGTH=}")
#     s3_otx_fund, s3_inx_fund = (400 + a23_epoch_length, 550)

#     mmtunit_vals = [[spark1, exx.a23, a23_c400_number]]
#     qxhap0_insert_mmtunit(cursor0, mmtunit_vals)
#     tshfund_vals = [
#         [spark1, exx.a23, s1_otx_fund, s1_inx_fund],
#         [spark3, exx.a23, s3_otx_fund, s3_inx_fund],
#     ]
#     qxhap0_insert_tshfund(cursor0, tshfund_vals)
#     mmtceck_vals = [
#         [spark1, exx.a23, s1_amount_otx],
#         [spark3, exx.a23, s3_amount_otx],
#     ]
#     qxhap0_insert_mmtceck(cursor0, mmtceck_vals)

#     # BEFORE
#     assert qxhap0_select_mmtceck(cursor0, True) == [
#         (1, exx.a23, 200, None),
#         (3, exx.a23, 2000, None),
#     ]

#     # WHEN
#     mmtceck_h_agg_tablename = prime_tbl(kw.moment_timeoffi, kw.h_agg)
#     update_mmtceck_sql = get_update_heard_agg_fundnum_sqlstr(
#         mmtceck_h_agg_tablename, kw.amount
#     )
#     cursor0.execute(update_mmtceck_sql)

#     # THEN
#     s1_inx_epoch_diff = s1_otx_fund - s1_inx_fund
#     s3_inx_epoch_diff = s3_otx_fund - s3_inx_fund
#     s1_amount_inx = s1_amount_otx + s1_inx_epoch_diff
#     s3_amount_inx = (s3_amount_otx + s3_inx_epoch_diff) % a23_epoch_length
#     assert qxhap0_select_mmtceck(cursor0, True) == [
#         (1, exx.a23, 200, s1_amount_inx),
#         (3, exx.a23, 2000, s3_amount_inx),
#     ]
#     assert qxhap0_select_mmtceck(cursor0) == [
#         (1, exx.a23, 200, 189),
#         (3, exx.a23, 2000, 1850),
#     ]


# def test_get_update_heard_agg_fundnum_sqlstr_SQLTEST_Scenario5_CanDstTableCanJoinOnPreviousSparkNum(
#     cursor0: Cursor,
# ):
#     # ESTABLISH
#     spark3 = 3
#     s7_otx_fund, s7_inx_fund = (44, 55)
#     tshfund_vals = [[spark3, exx.a23, s7_otx_fund, s7_inx_fund]]
#     qxhap0_insert_tshfund(cursor0, tshfund_vals)
#     spark7 = 7
#     s7_amount_otx = 200
#     mmtceck_vals = [[spark7, exx.a23, s7_amount_otx]]
#     qxhap0_insert_mmtceck(cursor0, mmtceck_vals)
#     a23_c400_number = 8
#     mmtunit_vals = [[spark7, exx.a23, a23_c400_number]]
#     qxhap0_insert_mmtunit(cursor0, mmtunit_vals)

#     # BEFORE
#     assert qxhap0_select_mmtceck(cursor0) == [(spark7, exx.a23, s7_amount_otx, None)]

#     # WHEN
#     qxhap0_table = create_prime_tablename(kw.mmtceck, kw.h_agg)
#     update_mmtceck_sql = get_update_heard_agg_fundnum_sqlstr(qxhap0_table, kw.amount)
#     print(update_mmtceck_sql)
#     cursor0.execute(update_mmtceck_sql)

#     # THEN
#     s7_amount_inx = s7_amount_otx + (s7_otx_fund - s7_inx_fund)
#     assert qxhap0_select_mmtceck(cursor0, True) == [
#         (spark7, exx.a23, s7_amount_otx, s7_amount_inx)
#     ]
#     assert qxhap0_select_mmtceck(cursor0) == [(7, exx.a23, 200, 189)]


# def test_get_update_heard_agg_moment_fundnum_sqlstrs_ReturnsObj():
#     # ESTABLISH / WHEN
#     gen_update_sqlstrs = get_update_heard_agg_moment_fundnum_sqlstrs()

#     # THEN
#     assert gen_update_sqlstrs
#     expected_update_sqlstrs = {}
#     tash_fundnum_dict = get_tash_config_dict().get(kw.tash_fundnum)
#     Fundnum_dict = tash_fundnum_dict.get("affected_semantic_types").get("Fundnum")
#     tashable_dict = Fundnum_dict.get("tashable_values")
#     for fundnum_arg in tashable_dict:
#         arg_dimens = get_dimens_with_brick_element(fundnum_arg)
#         print(f"{fundnum_arg=} {arg_dimens=}")
#         for arg_dimen in arg_dimens:
#             prime_tablename = prime_tbl(arg_dimen, kw.h_agg)
#             update_sqlstr = get_update_heard_agg_fundnum_sqlstr(
#                 prime_tablename, fundnum_arg
#             )
#             expected_update_sqlstrs[(arg_dimen, fundnum_arg)] = update_sqlstr
#     assert set(gen_update_sqlstrs.keys()) == {
#         (kw.moment_timeoffi, kw.amount),
#         (kw.moment_ceckbook, kw.tran_time),
#         (kw.moment_budunit, kw.bud_time),
#     }
#     assert gen_update_sqlstrs == expected_update_sqlstrs


# def test_get_update_heard_agg_fundnum_sqlstr_ReturnsObj_Scenario1_MMTCECK():
#     # ESTABLISH
#     mmtunit_h_agg_tablename = prime_tbl(kw.momentunit, kw.h_agg)
#     tshfund_h_agg_tablename = prime_tbl(kw.tash_fundnum, kw.h_agg)
#     mmtceck_h_agg_tablename = prime_tbl(kw.moment_ceckbook, kw.h_agg)
#     c400_leap_length = get_c400_constants().c400_leap_length

#     # WHEN
#     generated_update_heard_agg_fundnum_sqlstr = get_update_heard_agg_fundnum_sqlstr(
#         mmtceck_h_agg_tablename, kw.tran_time
#     )

#     # THEN
#     expected_sqlstr = f"""
# WITH {kw.mmtunit} AS (
#     SELECT {kw.moment_rope}, {kw.c400_number}
#     FROM {mmtunit_h_agg_tablename}
#     GROUP BY {kw.moment_rope}, {kw.c400_number}
# ),
# enriched AS (
#     SELECT
#         dst2_table.{kw.spark_num},
#         dst2_table.{kw.moment_rope},
#         {kw.tshfund}.{kw.otx_fund} - {kw.tshfund}.{kw.inx_fund} AS {kw.inx_epoch_diff},
#         {kw.mmtunit}.{kw.c400_number}
#     FROM {mmtceck_h_agg_tablename} as dst2_table
#     LEFT JOIN {tshfund_h_agg_tablename} as {kw.tshfund}
#         ON {kw.tshfund}.{kw.spark_num} = (
#             SELECT MAX(n2.{kw.spark_num})
#             FROM {tshfund_h_agg_tablename} as n2
#             WHERE n2.{kw.spark_num} <= dst2_table.{kw.spark_num}
#                 AND dst2_table.{kw.moment_rope} LIKE n2.{kw.moment_rope} || '%'
#         )
#     LEFT JOIN {kw.mmtunit}
#         ON {kw.mmtunit}.{kw.moment_rope} = {kw.tshfund}.{kw.moment_rope}
# )
# UPDATE {mmtceck_h_agg_tablename} as dst_table
# SET {kw.tran_time}_inx = mod(
#     dst_table.{kw.tran_time}_otx + IFNULL(enriched.{kw.inx_epoch_diff}, 0)
#     , IFNULL(enriched.{kw.c400_number} * {c400_leap_length}, {DEFAULT_EPOCH_LENGTH})
#     )
# FROM enriched
# WHERE enriched.{kw.spark_num} = dst_table.{kw.spark_num}
#     AND enriched.{kw.moment_rope} = dst_table.{kw.moment_rope}
# ;
# """
#     assert generated_update_heard_agg_fundnum_sqlstr == expected_sqlstr


# def test_get_update_heard_agg_fundnum_sqlstr_ReturnsObj_Scenario0_MMTCECK():
#     # ESTABLISH
#     mmtunit_h_agg_tablename = prime_tbl(kw.momentunit, kw.h_agg)
#     tshfund_h_agg_tablename = prime_tbl(kw.tash_fundnum, kw.h_agg)
#     mmtceck_h_agg_tablename = prime_tbl(kw.moment_timeoffi, kw.h_agg)
#     c400_leap_length = get_c400_constants().c400_leap_length

#     # WHEN
#     generated_update_heard_agg_fundnum_sqlstr = get_update_heard_agg_fundnum_sqlstr(
#         mmtceck_h_agg_tablename, kw.amount
#     )

#     # THEN
#     expected_sqlstr = f"""
# WITH {kw.mmtunit} AS (
#     SELECT {kw.moment_rope}, {kw.c400_number}
#     FROM {mmtunit_h_agg_tablename}
#     GROUP BY {kw.moment_rope}, {kw.c400_number}
# ),
# enriched AS (
#     SELECT
#         dst2_table.{kw.spark_num},
#         dst2_table.{kw.moment_rope},
#         {kw.tshfund}.{kw.otx_fund} - {kw.tshfund}.{kw.inx_fund} AS {kw.inx_epoch_diff},
#         {kw.mmtunit}.{kw.c400_number}
#     FROM {mmtceck_h_agg_tablename} as dst2_table
#     LEFT JOIN {tshfund_h_agg_tablename} as {kw.tshfund}
#         ON {kw.tshfund}.{kw.spark_num} = (
#             SELECT MAX(n2.{kw.spark_num})
#             FROM {tshfund_h_agg_tablename} as n2
#             WHERE n2.{kw.spark_num} <= dst2_table.{kw.spark_num}
#                 AND dst2_table.{kw.moment_rope} LIKE n2.{kw.moment_rope} || '%'
#         )
#     LEFT JOIN {kw.mmtunit}
#         ON {kw.mmtunit}.{kw.moment_rope} = {kw.tshfund}.{kw.moment_rope}
# )
# UPDATE {mmtceck_h_agg_tablename} as dst_table
# SET {kw.amount}_inx = mod(
#     dst_table.{kw.amount_otx} + IFNULL(enriched.{kw.inx_epoch_diff}, 0)
#     , IFNULL(enriched.{kw.c400_number} * {c400_leap_length}, {DEFAULT_EPOCH_LENGTH})
#     )
# FROM enriched
# WHERE enriched.{kw.spark_num} = dst_table.{kw.spark_num}
#     AND enriched.{kw.moment_rope} = dst_table.{kw.moment_rope}
# ;
# """
#     assert generated_update_heard_agg_fundnum_sqlstr == expected_sqlstr
