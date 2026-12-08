from ch14_time.epoch_main import DEFAULT_EPOCH_LENGTH, get_c400_constants
from ch14_time.test._util.ch14_examples import Ch14ExampleStrs as wx
from ch22_etl_config.etl_sqlstr import (
    create_sound_and_heard_tables,
    update_heard_agg_tashable_columns,
)
from ch26_heard.test.heard.test_heard_agg__update_moment_time_mxhap0 import (
    mxhap0_insert_mmtoffi,
    mxhap0_insert_mmtunit,
    mxhap0_insert_tshtime,
    mxhap0_select_mmtoffi,
)
from ch99_glossary.ch_keyword import Ch26Keywords as kw, ExampleStrs as exx
from sqlite3 import Cursor


# TODO create tests for update_heard_agg_tashable_columns one for TimeNum, one for FundNum
def test_update_heard_agg_tashable_columns_SQLTEST_Scenario0_TwoRecordsAndDoesModularMath(
    cursor0: Cursor,
):
    # ESTABLISH
    create_sound_and_heard_tables(cursor0)
    spark1, spark3 = (1, 3)
    s1_otx_time, s1_inx_time = (44, 55)
    s3_otx_time, s3_inx_time = (400, 550)
    s1_offi_time_otx, s3_offi_time_otx = (200, 2000)
    a23_c400_number = 5
    a23_epoch_length = get_c400_constants().c400_leap_length * a23_c400_number
    print(f"{a23_epoch_length=}")
    print(f"{DEFAULT_EPOCH_LENGTH=}")
    s3_otx_time, s3_inx_time = (400 + a23_epoch_length, 550)

    mmtunit_vals = [[spark1, exx.a23, a23_c400_number]]
    mxhap0_insert_mmtunit(cursor0, mmtunit_vals)
    tshtime_vals = [
        [spark1, exx.a23, s1_otx_time, s1_inx_time],
        [spark3, exx.a23, s3_otx_time, s3_inx_time],
    ]
    mxhap0_insert_tshtime(cursor0, tshtime_vals)
    mmtoffi_vals = [
        [spark1, exx.a23, s1_offi_time_otx],
        [spark3, exx.a23, s3_offi_time_otx],
    ]
    mxhap0_insert_mmtoffi(cursor0, mmtoffi_vals)

    # BEFORE
    assert mxhap0_select_mmtoffi(cursor0, True) == [
        (1, exx.a23, 200, None),
        (3, exx.a23, 2000, None),
    ]

    # WHEN
    update_heard_agg_tashable_columns(cursor0)

    # THEN
    s1_inx_epoch_diff = s1_otx_time - s1_inx_time
    s3_inx_epoch_diff = s3_otx_time - s3_inx_time
    s1_offi_time_inx = s1_offi_time_otx + s1_inx_epoch_diff
    s3_offi_time_inx = (s3_offi_time_otx + s3_inx_epoch_diff) % a23_epoch_length
    assert mxhap0_select_mmtoffi(cursor0, True) == [
        (1, exx.a23, s1_offi_time_otx, s1_offi_time_inx),
        (3, exx.a23, s3_offi_time_otx, s3_offi_time_inx),
    ]
    assert mxhap0_select_mmtoffi(cursor0) == [
        (1, exx.a23, 200, 189),
        (3, exx.a23, 2000, 1850),
    ]
