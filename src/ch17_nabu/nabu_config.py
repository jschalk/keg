from ch00_py.file_toolbox import create_path, open_json


def get_nabu_config_filename() -> str:
    return "nabu_config.json"


def create_nabu_config_path() -> str:
    "Returns path: src\\ch17_nabu\\nabu_config.json"
    chapter_dir = create_path("src", "ch17_nabu")
    return create_path(chapter_dir, "nabu_config.json")


def get_nabu_config_dict() -> dict[str,]:
    return open_json(create_nabu_config_path())


def get_nabu_dimens() -> set:
    return {"nabu_timenum", "nabu_fundnum"}


def get_nabu_args() -> set:
    return {
        "iux_fund",
        "aux_fund",
        "iux_time",
        "aux_time",
        "moment_rope",
        "speech_audie",
    }


def get_nabuable_args() -> set:
    return {
        'amount',
        'quota',
        "bud_time",
        "fact_lower",
        "fact_upper",
        "offi_time",
        "reason_lower",
        "reason_upper",
        "tran_time",
    }


def get_context_nabuable_args() -> set:
    return {
        "fact_lower",
        "fact_upper",
        "reason_lower",
        "reason_upper",
    }


def set_nabuable_iux_aux_args(args: set) -> set:
    """Receives set of args, returns a set with all "Nabuable" args replaced with "_iux" and "_aux" """
    all_nabuable = get_nabuable_args()
    transformed_args = set()
    for arg in args:
        if arg in all_nabuable:
            transformed_args.add(f"{arg}_iux")
            transformed_args.add(f"{arg}_aux")
        else:
            transformed_args.add(arg)
    return transformed_args


# TODO create nabu_main.py where the math of how a internal time is turned into an
# external time is described.
# There needs to be iux_time: "Time as understood internally for the moment"
# There needs to be aux_time: "Time as understand externally for the audience of that moment"
