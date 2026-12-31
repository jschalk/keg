from ch22_etl_config.etl_sqlstr import (
    create_prime_tablename as prime_tbl,
    create_sound_and_heard_tables,
)
from ch23_idea_src.idea_csv import create_init_idea_csv_strs
from ch30_idea_dst.gold_db2df import (
    add_deduce_rows_to_idea_csv_strs,
    add_to_ii00142_csv,
    add_to_ii00143_csv,
    add_to_ii00144_csv,
    add_to_ii00145_csv,
)
from ch99_glossary.ch_keyword import Ch30Keywords as kw, ExampleStrs as exx
from sqlite3 import Cursor


def test_add_to_ii00142_csv_ReturnsObj(cursor0: Cursor):
    # ESTABLISH database with deduce data
    # - [`ii00142`](bricks/ii00142.md): spark_num, spark_face, otx_title, inx_title, otx_knot, inx_knot, unknown_str
    bob_otx = "Bob"
    bob_inx = "Bobby"
    sue_otx = "Sue"
    sue_inx = "Suzy"
    bob_otx_knot = ";"
    bob_inx_knot = "/"
    sue_otx_knot = "?"
    sue_inx_knot = "."
    sue_unknown_str = "Unknown3"
    bob_unknown_str = "UNKNOWN4"
    spark1 = 1
    spark7 = 7

    # Create database with manually entered deduce data in the validated tables
    create_sound_and_heard_tables(cursor0)
    ddctitl_dimen = kw.deduce_title
    ddctitl_s_vld_tablename = prime_tbl(ddctitl_dimen, kw.s_vld)
    insert_ddctitl_sqlstr = f"""INSERT INTO {ddctitl_s_vld_tablename}
  ({kw.spark_num}, {kw.spark_face}, {kw.otx_title}, {kw.inx_title})
  VALUES
    ({spark1}, '{sue_otx}', '{sue_otx}', '{sue_inx}')
  , ({spark7}, '{bob_otx}', '{bob_otx}', '{bob_inx}')
  ;
  """
    cursor0.execute(insert_ddctitl_sqlstr)

    ddccore_s_vld_tablename = prime_tbl("DDCCORE", kw.s_vld)
    insert_ddccore_sqlstr = f"""INSERT INTO {ddccore_s_vld_tablename}
  ({kw.spark_face}, {kw.otx_knot}, {kw.inx_knot}, {kw.unknown_str})
  VALUES
    ('{sue_otx}', '{sue_otx_knot}', '{sue_inx_knot}', '{sue_unknown_str}')
  , ('{bob_otx}', '{bob_otx_knot}', '{bob_inx_knot}', '{bob_unknown_str}')
  ;
  """
    cursor0.execute(insert_ddccore_sqlstr)

    csv_delimiter = ","
    x_bricks = create_init_idea_csv_strs()
    header_only_csv = x_bricks.get("ii00142")
    print(f"{header_only_csv=}")
    expected_header_only_csv = f"{kw.spark_num},{kw.spark_face},{kw.otx_title},{kw.inx_title},{kw.otx_knot},{kw.inx_knot},{kw.unknown_str}\n"
    assert header_only_csv == expected_header_only_csv

    # WHEN
    gen_csv = add_to_ii00142_csv(header_only_csv, cursor0, csv_delimiter)

    # THEN
    sue_row = f",{sue_otx},{sue_otx},{sue_inx},{sue_otx_knot},{sue_inx_knot},{sue_unknown_str}\n"
    bob_row = f",{bob_otx},{bob_otx},{bob_inx},{bob_otx_knot},{bob_inx_knot},{bob_unknown_str}\n"
    expected_csv = f"{header_only_csv}{bob_row}{sue_row}"
    print(f"     {gen_csv=}")
    print(f"{expected_csv=}")
    assert gen_csv == expected_csv


def test_add_to_ii00143_csv_ReturnsObj(cursor0: Cursor):
    # ESTABLISH database with deduce data
    # - [`ii00143`](bricks/ii00143.md): spark_num, spark_face, otx_name, inx_name, otx_knot, inx_knot, unknown_str
    bob_otx = "Bob"
    bob_inx = "Bobby"
    sue_otx = "Sue"
    sue_inx = "Suzy"
    bob_otx_knot = ";"
    bob_inx_knot = "/"
    sue_otx_knot = "?"
    sue_inx_knot = "."
    sue_unknown_str = "Unknown3"
    bob_unknown_str = "UNKNOWN4"
    spark1 = 1
    spark7 = 7

    # Create database with manually entered deduce data in the validated tables
    create_sound_and_heard_tables(cursor0)
    ddcname_dimen = kw.deduce_name
    ddcname_s_vld_tablename = prime_tbl(ddcname_dimen, kw.s_vld)
    insert_ddcname_sqlstr = f"""
INSERT INTO {ddcname_s_vld_tablename}
({kw.spark_num}, {kw.spark_face}, {kw.otx_name}, {kw.inx_name})
VALUES
  ({spark1}, '{sue_otx}', '{sue_otx}', '{sue_inx}')
, ({spark7}, '{bob_otx}', '{bob_otx}', '{bob_inx}')
;
"""
    cursor0.execute(insert_ddcname_sqlstr)

    ddccore_s_vld_tablename = prime_tbl("DDCCORE", kw.s_vld)
    insert_ddccore_sqlstr = f"""
INSERT INTO {ddccore_s_vld_tablename}
({kw.spark_face}, {kw.otx_knot}, {kw.inx_knot}, {kw.unknown_str})
VALUES
  ('{sue_otx}', '{sue_otx_knot}', '{sue_inx_knot}', '{sue_unknown_str}')
, ('{bob_otx}', '{bob_otx_knot}', '{bob_inx_knot}', '{bob_unknown_str}')
;
"""
    cursor0.execute(insert_ddccore_sqlstr)

    csv_delimiter = ","
    x_bricks = create_init_idea_csv_strs()
    header_only_csv = x_bricks.get("ii00143")
    print(f"{header_only_csv=}")
    expected_header_only_csv = f"{kw.spark_num},{kw.spark_face},{kw.otx_name},{kw.inx_name},{kw.otx_knot},{kw.inx_knot},{kw.unknown_str}\n"
    assert header_only_csv == expected_header_only_csv

    # WHEN
    gen_csv = add_to_ii00143_csv(header_only_csv, cursor0, csv_delimiter)

    # THEN
    sue_row = f",{sue_otx},{sue_otx},{sue_inx},{sue_otx_knot},{sue_inx_knot},{sue_unknown_str}\n"
    bob_row = f",{bob_otx},{bob_otx},{bob_inx},{bob_otx_knot},{bob_inx_knot},{bob_unknown_str}\n"
    expected_csv = f"{header_only_csv}{bob_row}{sue_row}"
    print(f"     {gen_csv=}")
    print(f"{expected_csv=}")
    assert gen_csv == expected_csv


def test_add_to_ii00144_csv_ReturnsObj(cursor0: Cursor):
    # ESTABLISH database with deduce data
    # - [`ii00144`](bricks/ii00144.md): spark_num, spark_face, otx_label, inx_label, otx_knot, inx_knot, unknown_str
    bob_otx_knot = ";"
    bob_inx_knot = "/"
    sue_otx_knot = "?"
    sue_inx_knot = "."
    sue_clean_otx = "clean"
    sue_clean_inx = "limpia"
    bob_clean_otx = "very clean"
    bob_clean_inx = "very limpia"
    sue_unknown_str = "Unknown3"
    bob_unknown_str = "UNKNOWN4"
    spark1 = 1
    spark7 = 7

    # Create database with manually entered deduce data in the validated tables
    create_sound_and_heard_tables(cursor0)
    ddclabe_dimen = kw.deduce_label
    ddclabe_s_vld_tablename = prime_tbl(ddclabe_dimen, kw.s_vld)
    insert_ddclabe_sqlstr = f"""
INSERT INTO {ddclabe_s_vld_tablename}
({kw.spark_num}, {kw.spark_face}, {kw.otx_label}, {kw.inx_label})
VALUES
  ({spark1}, '{exx.sue}', '{sue_clean_otx}', '{sue_clean_inx}')
, ({spark7}, '{exx.bob}', '{bob_clean_otx}', '{bob_clean_inx}')
;
"""
    cursor0.execute(insert_ddclabe_sqlstr)

    ddccore_s_vld_tablename = prime_tbl("DDCCORE", kw.s_vld)
    insert_ddccore_sqlstr = f"""
INSERT INTO {ddccore_s_vld_tablename}
({kw.spark_face}, {kw.otx_knot}, {kw.inx_knot}, {kw.unknown_str})
VALUES
  ('{exx.sue}', '{sue_otx_knot}', '{sue_inx_knot}', '{sue_unknown_str}')
, ('{exx.bob}', '{bob_otx_knot}', '{bob_inx_knot}', '{bob_unknown_str}')
;
"""
    cursor0.execute(insert_ddccore_sqlstr)

    csv_delimiter = ","
    x_bricks = create_init_idea_csv_strs()
    header_only_csv = x_bricks.get("ii00144")
    print(f"{header_only_csv=}")
    expected_header_only_csv = f"{kw.spark_num},{kw.spark_face},{kw.otx_label},{kw.inx_label},{kw.otx_knot},{kw.inx_knot},{kw.unknown_str}\n"
    assert header_only_csv == expected_header_only_csv

    # WHEN
    gen_csv = add_to_ii00144_csv(header_only_csv, cursor0, csv_delimiter)

    # THEN
    sue_row = f",{exx.sue},{sue_clean_otx},{sue_clean_inx},{sue_otx_knot},{sue_inx_knot},{sue_unknown_str}\n"
    bob_row = f",{exx.bob},{bob_clean_otx},{bob_clean_inx},{bob_otx_knot},{bob_inx_knot},{bob_unknown_str}\n"
    expected_csv = f"{header_only_csv}{bob_row}{sue_row}"
    print(f"     {gen_csv=}")
    print(f"{expected_csv=}")
    assert gen_csv == expected_csv


def test_add_to_ii00145_csv_ReturnsObj(cursor0: Cursor):
    # ESTABLISH database with deduce data
    # - [`ii00145`](bricks/ii00145.md): spark_num, spark_face, otx_rope, inx_rope, otx_knot, inx_knot, unknown_str
    bob_otx_knot = ";"
    bob_inx_knot = "/"
    sue_otx_knot = "?"
    sue_inx_knot = "."
    sue_clean_otx = "?casa?clean?"
    sue_clean_inx = ".casa.limpia."
    bob_clean_otx = ";casa;very clean;"
    bob_clean_inx = "/casa/very limpia/"
    sue_unknown_str = "Unknown3"
    bob_unknown_str = "UNKNOWN4"
    spark1 = 1
    spark7 = 7

    # Create database with manually entered deduce data in the validated tables
    create_sound_and_heard_tables(cursor0)
    ddcrope_dimen = kw.deduce_rope
    ddcrope_s_vld_tablename = prime_tbl(ddcrope_dimen, kw.s_vld)
    insert_ddcrope_sqlstr = f"""
INSERT INTO {ddcrope_s_vld_tablename}
({kw.spark_num}, {kw.spark_face}, {kw.otx_rope}, {kw.inx_rope})
VALUES
  ({spark1}, '{exx.sue}', '{sue_clean_otx}', '{sue_clean_inx}')
, ({spark7}, '{exx.bob}', '{bob_clean_otx}', '{bob_clean_inx}')
;
"""
    cursor0.execute(insert_ddcrope_sqlstr)

    ddccore_s_vld_tablename = prime_tbl("DDCCORE", kw.s_vld)
    insert_ddccore_sqlstr = f"""
INSERT INTO {ddccore_s_vld_tablename}
({kw.spark_face}, {kw.otx_knot}, {kw.inx_knot}, {kw.unknown_str})
VALUES
  ('{exx.sue}', '{sue_otx_knot}', '{sue_inx_knot}', '{sue_unknown_str}')
, ('{exx.bob}', '{bob_otx_knot}', '{bob_inx_knot}', '{bob_unknown_str}')
;
"""
    cursor0.execute(insert_ddccore_sqlstr)

    csv_delimiter = ","
    x_bricks = create_init_idea_csv_strs()
    header_only_csv = x_bricks.get("ii00145")
    print(f"{header_only_csv=}")
    expected_header_only_csv = f"{kw.spark_num},{kw.spark_face},{kw.otx_rope},{kw.inx_rope},{kw.otx_knot},{kw.inx_knot},{kw.unknown_str}\n"
    assert header_only_csv == expected_header_only_csv

    # WHEN
    gen_csv = add_to_ii00145_csv(header_only_csv, cursor0, csv_delimiter)

    # THEN
    sue_row = f",{exx.sue},{sue_clean_otx},{sue_clean_inx},{sue_otx_knot},{sue_inx_knot},{sue_unknown_str}\n"
    bob_row = f",{exx.bob},{bob_clean_otx},{bob_clean_inx},{bob_otx_knot},{bob_inx_knot},{bob_unknown_str}\n"
    expected_csv = f"{header_only_csv}{bob_row}{sue_row}"
    print(f"     {gen_csv=}")
    print(f"{expected_csv=}")
    assert gen_csv == expected_csv


def test_add_deduce_rows_to_idea_csv_strs_ReturnsObj(cursor0: Cursor):
    # ESTABLISH database with deduce data
    # - [`ii00142`](bricks/ii00142.md): spark_num, spark_face, otx_title, inx_title, otx_knot, inx_knot, unknown_str
    bob_otx = "Bob"
    bob_inx = "Bobby"
    sue_otx = "Sue"
    sue_inx = "Suzy"
    bob_otx_knot = ";"
    bob_inx_knot = "/"
    sue_otx_knot = "?"
    sue_inx_knot = "."
    sue_unknown_str = "Unknown3"
    bob_unknown_str = "UNKNOWN4"
    spark1 = 1
    spark7 = 7

    # Create database with manually entered deduce data in the validated tables
    create_sound_and_heard_tables(cursor0)

    # insert deduce_title records
    ddctitl_dimen = kw.deduce_title
    ddctitl_s_vld_tablename = prime_tbl(ddctitl_dimen, kw.s_vld)
    insert_ddctitl_sqlstr = f"""INSERT INTO {ddctitl_s_vld_tablename}
  ({kw.spark_num}, {kw.spark_face}, {kw.otx_title}, {kw.inx_title})
  VALUES
    ({spark1}, '{sue_otx}', '{sue_otx}', '{sue_inx}')
  , ({spark7}, '{bob_otx}', '{bob_otx}', '{bob_inx}')
  ;
  """
    cursor0.execute(insert_ddctitl_sqlstr)

    # insert deduce_name records
    ddcname_dimen = kw.deduce_name
    ddcname_s_vld_tablename = prime_tbl(ddcname_dimen, kw.s_vld)
    insert_ddcname_sqlstr = f"""
INSERT INTO {ddcname_s_vld_tablename}
({kw.spark_num}, {kw.spark_face}, {kw.otx_name}, {kw.inx_name})
VALUES
  ({spark1}, '{sue_otx}', '{sue_otx}', '{sue_inx}')
, ({spark7}, '{bob_otx}', '{bob_otx}', '{bob_inx}')
;
"""
    cursor0.execute(insert_ddcname_sqlstr)

    # insert deduce_label records
    sue_clean_otx = "clean"
    sue_clean_inx = "limpia"
    bob_clean_otx = "very clean"
    bob_clean_inx = "very limpia"
    ddclabe_dimen = kw.deduce_label
    ddclabe_s_vld_tablename = prime_tbl(ddclabe_dimen, kw.s_vld)
    insert_ddclabe_sqlstr = f"""
INSERT INTO {ddclabe_s_vld_tablename}
({kw.spark_num}, {kw.spark_face}, {kw.otx_label}, {kw.inx_label})
VALUES
  ({spark1}, '{exx.sue}', '{sue_clean_otx}', '{sue_clean_inx}')
, ({spark7}, '{exx.bob}', '{bob_clean_otx}', '{bob_clean_inx}')
;
"""
    cursor0.execute(insert_ddclabe_sqlstr)

    # insert deduce_rope records
    sue_clean_otx = "?casa?clean?"
    sue_clean_inx = ".casa.limpia."
    bob_clean_otx = ";casa;very clean;"
    bob_clean_inx = "/casa/very limpia/"
    ddcrope_dimen = kw.deduce_rope
    ddcrope_s_vld_tablename = prime_tbl(ddcrope_dimen, kw.s_vld)
    insert_ddcrope_sqlstr = f"""
INSERT INTO {ddcrope_s_vld_tablename}
({kw.spark_num}, {kw.spark_face}, {kw.otx_rope}, {kw.inx_rope})
VALUES
  ({spark1}, '{exx.sue}', '{sue_clean_otx}', '{sue_clean_inx}')
, ({spark7}, '{exx.bob}', '{bob_clean_otx}', '{bob_clean_inx}')
;
"""
    cursor0.execute(insert_ddcrope_sqlstr)

    # insert deduce_core records
    ddccore_s_vld_tablename = prime_tbl("DDCCORE", kw.s_vld)
    insert_ddccore_sqlstr = f"""INSERT INTO {ddccore_s_vld_tablename}
  ({kw.spark_face}, {kw.otx_knot}, {kw.inx_knot}, {kw.unknown_str})
  VALUES
    ('{sue_otx}', '{sue_otx_knot}', '{sue_inx_knot}', '{sue_unknown_str}')
  , ('{bob_otx}', '{bob_otx_knot}', '{bob_inx_knot}', '{bob_unknown_str}')
  ;
  """
    cursor0.execute(insert_ddccore_sqlstr)

    csv_delimiter = ","
    x_bricks = create_init_idea_csv_strs()
    ii00142_header = x_bricks.get("ii00142")
    ii00143_header = x_bricks.get("ii00143")
    ii00144_header = x_bricks.get("ii00144")
    ii00145_header = x_bricks.get("ii00145")

    # WHEN
    add_deduce_rows_to_idea_csv_strs(cursor0, x_bricks, csv_delimiter)

    # THEN
    assert x_bricks.get("ii00142") != ii00142_header
    assert x_bricks.get("ii00143") != ii00143_header
    assert x_bricks.get("ii00144") != ii00144_header
    assert x_bricks.get("ii00145") != ii00145_header
