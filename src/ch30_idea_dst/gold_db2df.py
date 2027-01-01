from ch00_py.csv_toolbox import (
    delete_column_from_csv_string,
    replace_csv_column_from_string,
)
from ch00_py.file_toolbox import create_path, get_level1_dirs
from ch05_rope.rope import create_rope, default_knot_if_None
from ch10_person_lesson._ref.ch10_path import create_moments_dir_path
from ch10_person_lesson.lasso import lassounit_shop
from ch12_bud.bud_filehandler import open_person_file
from ch15_moment.moment_main import open_moment_file
from ch21_brick.brick_db_tool import (
    csv_dict_to_excel,
    prettify_excel_file,
    remove_empty_sheets,
)
from ch22_etl_config._ref.ch22_path import create_moment_mstr_path, create_world_db_path
from ch22_etl_config.etl_sqlstr import (
    create_prime_tablename as prime_tbl,
    create_sound_and_heard_tables,
)
from ch23_idea_src.idea_csv import (
    add_momentunit_to_idea_csv_strs,
    add_personunit_to_idea_csv_strs,
    create_init_idea_csv_strs,
)
from ch30_idea_dst._ref.ch30_path import create_gold0001_path, create_gold0002_path
from ch30_idea_dst._ref.ch30_semantic_types import PersonName
from os.path import exists as os_path_exists
from sqlite3 import Cursor as sqlite3_Cursor, connect as sqlite3_connect


def add_to_ii00142_csv(x_csv: str, cursor: sqlite3_Cursor, csv_delimiter: str) -> str:
    ddctitl_s_vld_tablename = prime_tbl("DDCTITL", "s_vld")
    ddccore_s_vld_tablename = prime_tbl("DDCCORE", "s_vld")

    select_sqlstr = f"""
SELECT
  "" spark_num
, ddctitl.spark_face
, ddctitl.otx_title
, ddctitl.inx_title
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
FROM {ddctitl_s_vld_tablename} ddctitl
JOIN {ddccore_s_vld_tablename} ddccore ON ddccore.spark_face = ddctitl.spark_face
ORDER BY 
  spark_num
, ddctitl.spark_face
, ddctitl.otx_title
, ddctitl.inx_title
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
;
"""
    cursor.execute(select_sqlstr)
    rows = cursor.fetchall()
    for row in rows:
        x_csv += f"{csv_delimiter.join(row)}\n"
    return x_csv


def add_to_ii00143_csv(x_csv: str, cursor: sqlite3_Cursor, csv_delimiter: str) -> str:
    ddcname_s_vld_tablename = prime_tbl("DDCNAME", "s_vld")
    ddccore_s_vld_tablename = prime_tbl("DDCCORE", "s_vld")
    select_sqlstr = f"""
SELECT
  "" spark_num
, ddcname.spark_face
, ddcname.otx_name
, ddcname.inx_name
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
FROM {ddcname_s_vld_tablename} ddcname
JOIN {ddccore_s_vld_tablename} ddccore ON ddccore.spark_face = ddcname.spark_face
ORDER BY 
  ddcname.spark_face
, ddcname.otx_name
, ddcname.inx_name
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
;
"""
    cursor.execute(select_sqlstr)
    rows = cursor.fetchall()
    for row in rows:
        x_csv += f"{csv_delimiter.join(row)}\n"
    return x_csv


def add_to_ii00144_csv(x_csv: str, cursor: sqlite3_Cursor, csv_delimiter: str) -> str:
    ddclabe_s_vld_tablename = prime_tbl("DDCLABE", "s_vld")
    ddccore_s_vld_tablename = prime_tbl("DDCCORE", "s_vld")

    select_sqlstr = f"""
SELECT
  "" spark_num
, ddclabe.spark_face
, ddclabe.otx_label
, ddclabe.inx_label
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
FROM {ddclabe_s_vld_tablename} ddclabe
JOIN {ddccore_s_vld_tablename} ddccore ON ddccore.spark_face = ddclabe.spark_face
ORDER BY 
  ddclabe.spark_face
, ddclabe.otx_label
, ddclabe.inx_label
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
;
"""
    cursor.execute(select_sqlstr)
    rows = cursor.fetchall()
    for row in rows:
        x_csv += f"{csv_delimiter.join(row)}\n"
    return x_csv


def add_to_ii00145_csv(x_csv: str, cursor: sqlite3_Cursor, csv_delimiter: str) -> str:
    ddcrope_s_vld_tablename = prime_tbl("DDCROPE", "s_vld")
    ddccore_s_vld_tablename = prime_tbl("DDCCORE", "s_vld")

    select_sqlstr = f"""
SELECT
  "" spark_num
, ddcrope.spark_face
, ddcrope.otx_rope
, ddcrope.inx_rope
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
FROM {ddcrope_s_vld_tablename} ddcrope
JOIN {ddccore_s_vld_tablename} ddccore ON ddccore.spark_face = ddcrope.spark_face
ORDER BY 
  ddcrope.spark_face
, ddcrope.otx_rope
, ddcrope.inx_rope
, ddccore.otx_knot
, ddccore.inx_knot
, ddccore.unknown_str
;
"""
    cursor.execute(select_sqlstr)
    rows = cursor.fetchall()
    for row in rows:
        x_csv += f"{csv_delimiter.join(row)}\n"
    return x_csv


def add_deduce_rows_to_idea_csv_strs(
    cursor: sqlite3_Cursor, moment_csv_strs: dict[str, str], csv_delimiter: str
):
    ii00142_csv = moment_csv_strs.get("ii00142")
    ii00143_csv = moment_csv_strs.get("ii00143")
    ii00144_csv = moment_csv_strs.get("ii00144")
    ii00145_csv = moment_csv_strs.get("ii00145")
    ii00142_csv = add_to_ii00142_csv(ii00142_csv, cursor, csv_delimiter)
    ii00143_csv = add_to_ii00143_csv(ii00143_csv, cursor, csv_delimiter)
    ii00144_csv = add_to_ii00144_csv(ii00144_csv, cursor, csv_delimiter)
    ii00145_csv = add_to_ii00145_csv(ii00145_csv, cursor, csv_delimiter)
    moment_csv_strs["ii00142"] = ii00142_csv
    moment_csv_strs["ii00143"] = ii00143_csv
    moment_csv_strs["ii00144"] = ii00144_csv
    moment_csv_strs["ii00145"] = ii00145_csv


def collect_full_world_idea_csv_strs(world_dir: str) -> dict[str, str]:
    moment_mstr_dir = create_moment_mstr_path(world_dir)
    x_csv_strs = create_init_idea_csv_strs()
    moments_dir = create_moments_dir_path(moment_mstr_dir)
    for moment_label in get_level1_dirs(moments_dir):
        x_knot = default_knot_if_None()
        moment_rope = create_rope(moment_label, None, x_knot)
        moment_lasso = lassounit_shop(moment_rope, x_knot)
        x_momentunit = open_moment_file(moment_mstr_dir, moment_lasso)
        add_momentunit_to_idea_csv_strs(x_momentunit, x_csv_strs, ",")
        moment_dir = create_path(moments_dir, moment_lasso.make_path())
        persons_dir = create_path(moment_dir, "persons")
        for person_name in get_level1_dirs(persons_dir):
            person_dir = create_path(persons_dir, person_name)
            gut_dir = create_path(person_dir, "gut")
            gut_person_path = create_path(gut_dir, f"{person_name}.json")
            if os_path_exists(gut_person_path):
                gut_person = open_person_file(gut_person_path)
                add_personunit_to_idea_csv_strs(gut_person, x_csv_strs, ",")
    world_db_path = create_world_db_path(world_dir)
    with sqlite3_connect(world_db_path) as db_conn:
        cursor = db_conn.cursor()
        create_sound_and_heard_tables(cursor)
        add_deduce_rows_to_idea_csv_strs(cursor, x_csv_strs, ",")
    db_conn.close()

    return x_csv_strs


def create_gold0001_file(
    world_dir: str,
    output_dir: str,
    world_name: str,
    prettify_excel_bool: bool = True,
):
    """Returns idea file of every moment, gut, translation table in world_dir"""
    idea_csv_strs = collect_full_world_idea_csv_strs(world_dir)
    with_spark_face_csvs = {}
    for csv_key, csv_str in idea_csv_strs.items():
        csv_str = replace_csv_column_from_string(csv_str, "spark_face", world_name)
        csv_str = delete_column_from_csv_string(csv_str, "spark_num")
        with_spark_face_csvs[csv_key] = csv_str

    csv_dict_to_excel(with_spark_face_csvs, output_dir, "gold0001.xlsx")

    # Hard to test function to prettify the excel file
    if prettify_excel_bool:
        gold0001_path = create_gold0001_path(output_dir)
        prettify_excel_file(gold0001_path)


def collect_gold0002_idea_csv_strs(
    world_dir: str, person_name: PersonName
) -> dict[str, str]:
    """Returns idea file of a person's moment, job data in world_dir"""
    moment_mstr_dir = create_moment_mstr_path(world_dir)
    x_csv_strs = create_init_idea_csv_strs()
    moments_dir = create_moments_dir_path(moment_mstr_dir)
    for moment_label in get_level1_dirs(moments_dir):
        x_knot = default_knot_if_None()
        moment_rope = create_rope(moment_label, None, x_knot)
        moment_lasso = lassounit_shop(moment_rope, x_knot)
        moment_dir = create_path(moments_dir, moment_lasso.make_path())
        persons_dir = create_path(moment_dir, "persons")
        person_dir = create_path(persons_dir, person_name)
        job_dir = create_path(person_dir, "job")
        job_person_path = create_path(job_dir, f"{person_name}.json")
        if os_path_exists(job_person_path):
            x_momentunit = open_moment_file(moment_mstr_dir, moment_lasso)
            add_momentunit_to_idea_csv_strs(x_momentunit, x_csv_strs, ",")
            job_person = open_person_file(job_person_path)
            add_personunit_to_idea_csv_strs(job_person, x_csv_strs, ",")
    return x_csv_strs


def create_gold0002_file(
    world_dir: str,
    output_dir: str,
    person_name: str,
    prettify_excel_bool: bool = True,
):
    """Returns idea file of a person's moment, job data in world_dir"""
    idea_csv_strs = collect_gold0002_idea_csv_strs(world_dir, person_name)
    with_spark_face_csvs = {}
    for csv_key, csv_str in idea_csv_strs.items():
        csv_str = delete_column_from_csv_string(csv_str, "spark_num")
        csv_str = delete_column_from_csv_string(csv_str, "spark_face")
        with_spark_face_csvs[csv_key] = csv_str

    person_dir = create_path(output_dir, person_name)
    csv_dict_to_excel(with_spark_face_csvs, person_dir, f"{person_name}_ideas.xlsx")
    # Hard to test function to prettify the excel file
    if prettify_excel_bool:
        gold0002_path = create_gold0002_path(output_dir, person_name)
        remove_empty_sheets(gold0002_path)
        prettify_excel_file(gold0002_path)
