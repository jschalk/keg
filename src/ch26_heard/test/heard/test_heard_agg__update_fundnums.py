# from ch22_etl_config.etl_sqlstr import (
#     create_sound_and_heard_tables,
#     update_heard_agg_fundnum_columns,
# )
# from ch26_heard.test.heard.test_heard_agg__update_z_fundnum_qxhap0 import (
#     qxhap0_insert_mmtceck,
#     qxhap0_insert_mmtunit,
#     qxhap0_insert_tshfund,
#     qxhap0_select_mmtceck,
# )
# from ch99_glossary.ch_keyword import Ch26Keywords as kw, ExampleStrs as exx
# from sqlite3 import Cursor


# def test_update_heard_agg_fundnum_columns_SQLTEST_Scenario0_TwoRecordsAndDoesModularMath(
#     cursor0: Cursor,
# ):
#     # ESTABLISH
#     create_sound_and_heard_tables(cursor0)
#     spark1, spark3 = (1, 3)
#     s1_otx_fund, s1_inx_fund = (44, 55)
#     s3_otx_fund, s3_inx_fund = (400, 550)
#     s1_offi_fund_otx, s3_offi_fund_otx = (200, 2000)
#     a23_c400_number = 5
#     s3_otx_fund, s3_inx_fund = (400, 550)

#     mmtunit_vals = [[spark1, exx.a23, a23_c400_number]]
#     mxhap0_insert_mmtunit(cursor0, mmtunit_vals)
#     tshfund_vals = [
#         [spark1, exx.a23, s1_otx_fund, s1_inx_fund],
#         [spark3, exx.a23, s3_otx_fund, s3_inx_fund],
#     ]
#     mxhap0_insert_tshfund(cursor0, tshfund_vals)
#     mmtoffi_vals = [
#         [spark1, exx.a23, s1_offi_fund_otx],
#         [spark3, exx.a23, s3_offi_fund_otx],
#     ]
#     mxhap0_insert_mmtoffi(cursor0, mmtoffi_vals)

#     # BEFORE
#     assert mxhap0_select_mmtoffi(cursor0, True) == [
#         (1, exx.a23, 200, None),
#         (3, exx.a23, 2000, None),
#     ]

#     # WHEN
#     update_heard_agg_fundnum_columns(cursor0)

#     # THEN
#     s1_inx_epoch_diff = s1_otx_fund - s1_inx_fund
#     s3_inx_epoch_diff = s3_otx_fund - s3_inx_fund
#     s1_offi_fund_inx = s1_offi_fund_otx + s1_inx_epoch_diff
#     s3_offi_fund_inx = (s3_offi_fund_otx + s3_inx_epoch_diff) % a23_epoch_length
#     assert mxhap0_select_mmtoffi(cursor0, True) == [
#         (1, exx.a23, s1_offi_fund_otx, s1_offi_fund_inx),
#         (3, exx.a23, s3_offi_fund_otx, s3_offi_fund_inx),
#     ]
#     assert mxhap0_select_mmtoffi(cursor0) == [
#         (1, exx.a23, 200, 189),
#         (3, exx.a23, 2000, 1850),
#     ]


# def test_update_heard_agg_fundnum_columns_SQLTEST_Scenario1_CaseUnit_FundNums(
#     cursor0,
# ):
#     # ESTABLISH modeled after # def test_update_caseunit_heard_agg_fundnum_columns_SQLTEST_Scenario0_NoWarp_range

#     create_sound_and_heard_tables(cursor0)
#     spark7 = 7
#     fund_otx, fund_inx = (300, 200)
#     reason_lower_otx, reason_upper_otx = (600, 690)
#     plan_denom, plan_morph = (1440, True)
#     tshfund_val = [spark7, wx.root_rope, fund_otx, fund_inx]
#     prnplan_val = [spark7, wx.Bob, wx.mop_rope, plan_denom, plan_morph]
#     prncase_val = [
#         spark7,
#         wx.Bob,
#         wx.clean_rope,
#         wx.mop_rope,
#         reason_lower_otx,
#         reason_upper_otx,
#     ]

#     insert_tshfund_sql = pchapx_insert_tshfund(cursor0, [tshfund_val])
#     insert_prnplan_sql = pchapx_insert_prnplan(cursor0, [prnplan_val])
#     insert_prncase_sql = pchapx_insert_prncase(cursor0, [prncase_val])

#     # BEFORE
#     assert pchapx_select_prncase(cursor0) == [
#         (reason_lower_otx, None, reason_upper_otx, None)
#     ]

#     # WHEN
#     update_heard_agg_fundnum_columns(cursor0)

#     # THEN
#     inx_epoch_diff = fund_otx - fund_inx
#     reason_lower_inx = reason_lower_otx + inx_epoch_diff
#     reason_upper_inx = reason_upper_otx + inx_epoch_diff
#     assert pchapx_select_prncase(cursor0, True) == [
#         (reason_lower_otx, reason_lower_inx, reason_upper_otx, reason_upper_inx)
#     ]
#     assert pchapx_select_prncase(cursor0) == [(600, 700, 690, 790)]


# def test_update_heard_agg_fundnum_columns_SQLTEST_Scenario2_FactUnit_FundNums(
#     cursor0,
# ):
#     # ESTABLISH modeled after # def test_update_heard_agg_fundnum_columns_SQLTEST_Scenario0_NoWarp_range

#     create_sound_and_heard_tables(cursor0)
#     spark7 = 7
#     fund_otx, fund_inx = (300, 200)
#     fact_lower_otx, fact_upper_otx = (7777, 8000)
#     plan_close = 5259492000
#     tshfund_val = [spark7, wx.root_rope, fund_otx, fund_inx]
#     prnplan_val = [spark7, wx.Bob, wx.mop_rope, plan_close]
#     prnfact_val = [
#         spark7,
#         wx.Bob,
#         wx.clean_rope,
#         wx.mop_rope,
#         fact_lower_otx,
#         fact_upper_otx,
#     ]

#     insert_tshfund_sql = pfhapx_insert_tshfund(cursor0, [tshfund_val])
#     insert_prnplan_sql = pfhapx_insert_prnplan(cursor0, [prnplan_val])
#     insert_prnfact_sql = pfhapx_insert_prnfact(cursor0, [prnfact_val])

#     # BEFORE
#     assert pfhapx_select_prnfact(cursor0) == [
#         (fact_lower_otx, None, fact_upper_otx, None)
#     ]

#     # WHEN
#     update_heard_agg_fundnum_columns(cursor0)

#     # THEN
#     inx_epoch_diff = fund_otx - fund_inx
#     fact_lower_inx = fact_lower_otx + inx_epoch_diff
#     fact_upper_inx = fact_upper_otx + inx_epoch_diff
#     assert pfhapx_select_prnfact(cursor0, True) == [
#         (fact_lower_otx, fact_lower_inx, fact_upper_otx, fact_upper_inx)
#     ]
#     assert pfhapx_select_prnfact(cursor0) == [(7777, 7877, 8000, 8100)]
