from ch00_py.file_toolbox import create_path, open_json
from ch33_pitch._ref.ch33_semantic_types import FaceName, SparkInt
from dataclasses import dataclass


def get_promiseidea_filename() -> str:
    return "promise_ii_config.json"


def promiseidea_config_path() -> str:
    "Returns path: ch33_pitch/promise_ii_config.json"
    chapter_dir = create_path("src", "ch33_pitch")
    return create_path(chapter_dir, get_promiseidea_filename())


def get_promiseidea_config_dict() -> dict:
    return open_json(promiseidea_config_path())


PITCH_NUMERICAL_ARGS = {
    'active_requisite': {'sqlite_datatype': 'INTEGER'},
    'addin': {'sqlite_datatype': 'REAL'},
    'amount': {'sqlite_datatype': 'REAL'},
    'begin': {'sqlite_datatype': 'REAL'},
    'bud_time': {'sqlite_datatype': 'INTEGER'},
    'c400_number': {'sqlite_datatype': 'INTEGER'},
    'celldepth': {'sqlite_datatype': 'INTEGER'},
    'close': {'sqlite_datatype': 'REAL'},
    'contact_cred_mass': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'contact_debt_mass': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'credor_respect': {'sqlite_datatype': 'REAL'},
    'cumulative_day': {'sqlite_datatype': 'INTEGER'},
    'cumulative_minute': {'sqlite_datatype': 'INTEGER'},
    'debtor_respect': {'sqlite_datatype': 'REAL'},
    'denom': {'sqlite_datatype': 'INTEGER'},
    'fact_lower': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'fact_upper': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'fund_grain': {'sqlite_datatype': 'REAL'},
    'fund_pool': {'sqlite_datatype': 'REAL'},
    'give_force': {'sqlite_datatype': 'REAL'},
    'gogo_want': {'sqlite_datatype': 'REAL'},
    'group_cred_mass': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'group_debt_mass': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'inx_time': {'sqlite_datatype': 'INTEGER'},
    'job_listen_rotations': {'sqlite_datatype': 'INTEGER'},
    'mana_grain': {'sqlite_datatype': 'REAL'},
    'max_tree_traverse': {'sqlite_datatype': 'INTEGER'},
    'monthday_index': {'sqlite_datatype': 'INTEGER'},
    'morph': {'sqlite_datatype': 'INTEGER'},
    'numor': {'sqlite_datatype': 'INTEGER'},
    'offi_time': {'sqlite_datatype': 'INTEGER', 'pitch_num_type': 'common_change'},
    'otx_time': {'sqlite_datatype': 'INTEGER'},
    'pledge': {'sqlite_datatype': 'INTEGER'},
    'poynt': {'sqlite_datatype': 'INTEGER'},
    'problem_bool': {'sqlite_datatype': 'INTEGER'},
    'quota': {'sqlite_datatype': 'REAL'},
    'reason_divisor': {'sqlite_datatype': 'INTEGER'},
    'reason_lower': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'reason_upper': {'sqlite_datatype': 'REAL', 'pitch_num_type': 'common_change'},
    'respect_grain': {'sqlite_datatype': 'REAL'},
    'solo': {'sqlite_datatype': 'INTEGER'},
    'spark_num': {'sqlite_datatype': 'INTEGER'},
    'stop_want': {'sqlite_datatype': 'REAL'},
    'take_force': {'sqlite_datatype': 'REAL'},
    'tran_time': {'sqlite_datatype': 'INTEGER'},
    'weekday_order': {'sqlite_datatype': 'INTEGER'},
    'yr1_jan1_offset': {'sqlite_datatype': 'INTEGER'},
}


@dataclass
class PromiseUnit:
    spark_face: str = None
    spark_num: str = None
    ideas: dict[str,] = None

    def set_idea(self, idea_type: str, idea_csv: str):
        self.ideas[idea_type] = idea_csv

    def del_idea(self, idea_type: str):
        if idea_type in self.ideas.keys():
            self.ideas.pop(idea_type)


def promiseunit_shop(
    spark_face: FaceName = None, spark_num: SparkInt = None
) -> PromiseUnit:
    return PromiseUnit(spark_face=spark_face, spark_num=spark_num, ideas={})
