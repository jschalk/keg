from ch00_py.file_toolbox import create_path, get_level1_dirs, open_json
from ch01_keyword.chapter_desc_main import get_chapter_desc_str_number
from ch95_docs_builder.doc_builder import get_chapter_desc_prefix
from ch98_linter.style import (
    get_chapter_descs,
    get_python_files_with_flag,
    get_semantic_types_filename,
)
from os import listdir as os_listdir, walk as os_walk
from os.path import basename as os_path_basename, exists as os_path_exists
from pathlib import Path as pathlib_Path


def path_contains_subpath(full_path: str, sub_path: str):
    full = pathlib_Path(full_path).resolve()
    sub = pathlib_Path(sub_path).resolve()
    try:
        full.relative_to(sub)
        return True
    except ValueError:
        return False


def test_Chapters_test_TestsInCorrectDirStructure():
    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH / WHEN / THEN
    for chapter_desc, chapter_dir in get_chapter_descs().items():
        chapter_desc_str_number = get_chapter_desc_str_number(chapter_desc)
        desc_number = int(chapter_desc_str_number)
        level1_dirs = get_level1_dirs(chapter_dir)
        print(f"{desc_number} {level1_dirs=}")
        test_str = "test"
        for level1_dir in level1_dirs:
            if level1_dir.find(test_str) > -1:
                if level1_dir != test_str:
                    print(f"{desc_number=} {level1_dir=}")
                assert level1_dir == test_str


def test_Chapters_NonTestPythonFilesDoNotHavePrintOrAssertStrs():
    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH
    not_allowed_strs = {
        "print",
        "assert",
        "ESTABLISH",
        "# THEN",
        "def test_",
        "from src.",
    }
    # style.py should not be in the excluded_files list
    excluded_files = {
        "ch_create_script.py",
        "ch_move_tool.py",
        "ch_move_single_script.py",
        "ch_move_many_script.py",
        "create_dirt_goals_script.py",
        "create_notebook_script.py",
        "glossary_definition.py",
        "image_converter_script.py",
        "line_counter_script.py",
        "puncher_app.py",
        "repo_metrics_script.py",
        "src_paths_rename_script.py",
        "style.py",
    }

    # WHEN / THEN
    for chapter_desc, chapter_dir in get_chapter_descs().items():
        py_files = [f for f in os_listdir(chapter_dir) if f.endswith(".py")]
        for py_file in py_files:
            py_file_path = create_path(chapter_dir, py_file)
            is_excluded_file = any(file in py_file_path for file in excluded_files)
            if not is_excluded_file:
                py_file_str = open(py_file_path, encoding="utf-8").read()
                print_str_in_py_file_bool = False
                for not_allowed_str in not_allowed_strs:
                    print_str_in_py_file_bool = not_allowed_str in py_file_str
                    assertion_fail_str = f"Chapter {chapter_desc} file {py_file_path} has {not_allowed_str=}"
                    assert not print_str_in_py_file_bool, assertion_fail_str


def test_Chapters_ScriptPythonFilesHaveInstructions():
    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH / WHEN / THEN
    for chapter_desc, chapter_dir in get_chapter_descs().items():
        py_files = [f for f in os_listdir(chapter_dir) if f.endswith("_script.py")]
        for py_filename in py_files:
            py_file_path = create_path(chapter_dir, py_filename)
            py_file_str = open(py_file_path, encoding="utf-8").read()
            expected_str = f"""# HOW TO USE:
# Open up CMD, change directory to repo
# $env:PYTHONPATH = "src"
# python -m ch97_utility.{py_filename.replace(".py", "")}
"""
            print(f"{py_file_path=}")
            assert expected_str in py_file_str, f"missing from {py_file_path}"
            # assertion_fail_str = f"Chapter {chapter_desc} file {py_file_path} has {not_allowed_str=}"
            # assert not print_str_in_py_file_bool, assertion_fail_str


def test_Chapters_NonTestFilesDoNotHaveStringFunctionsImports():
    """Check all non-test python files do not import str functions"""

    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH / WHEN / THEN
    for chapter_desc, chapter_dir in get_chapter_descs().items():
        for file_path, file_imports in get_python_files_with_flag(chapter_dir).items():
            filename = str(os_path_basename(file_path))
            file_path = str(file_path)
            # print(f"{file_path=}")
            if not filename.startswith("test") and "_util" not in file_path:
                for file_import in file_imports:
                    if str(file_import[0]).endswith("_str"):
                        print(f"{chapter_desc} {filename} {file_import[0]=}")
                    assert not str(file_import[0]).endswith("_str")


def test_Chapters_ReferenceDir_ref_ExistsForEveryChapter_Scenario0():
    """
    Test that all string-related functions in each chapter directory are asserted and tested.
    This test performs the following checks for each chapter:
    Raises:
        AssertionError: If any of the above conditions are not met.
    """

    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH / WHEN / THEN
    for chapter_desc, chapter_dir in get_chapter_descs().items():
        chapter_desc_prefix = get_chapter_desc_prefix(chapter_desc)
        docs_dir = create_path(chapter_dir, "_ref")
        chapter_ref_path = create_path(docs_dir, f"{chapter_desc_prefix}_ref.json")
        ch_ai_1min_filename = f"{chapter_desc_prefix}_ai_summary_1min.md"
        ch_ai_1min_path = create_path(docs_dir, ch_ai_1min_filename)
        # chapter_ref_path = create_chapter_ref_path(chapter_dir,)
        semantic_types_filename = get_semantic_types_filename(chapter_desc_prefix)
        semantics_path = create_path(docs_dir, semantic_types_filename)
        assert os_path_exists(docs_dir)
        assert os_path_exists(chapter_ref_path)
        assert os_path_exists(ch_ai_1min_path)
        assert os_path_exists(semantics_path)
        catalogue_yn = "chapter_ref_catalogue"
        chapter_ref_dict = open_json(chapter_ref_path)
        assert chapter_ref_dict.get(catalogue_yn) in {"n", "y"}, chapter_ref_path
        # save_json(chapter_ref_path, None, chapter_ref_dict)
        # print(f"{chapter_ref_path} \t Items: {len(chapter_ref_dict)}")
        ref_keys = set(chapter_ref_dict.keys())
        chapter_description_str = "chapter_description"
        chapter_blurb_str = "chapter_blurb"
        chapter_number_str = "chapter_number"
        chapter_content_str = "chapter_content"
        chapter_md_required_str = "chapter_md_required"
        ontology_str = "ontology summary"
        keys_assertion_fail_str = f"ref json for {chapter_desc} missing required key(s)"
        required_ref_keys = {
            chapter_blurb_str,
            chapter_description_str,
            chapter_number_str,
            chapter_content_str,
            ontology_str,
            catalogue_yn,
        }
        # print(f"{required_ref_keys=}")
        assert required_ref_keys.issubset(ref_keys), keys_assertion_fail_str
        allowed_ref_keys = {
            chapter_blurb_str,
            chapter_description_str,
            chapter_number_str,
            chapter_content_str,
            ontology_str,
            catalogue_yn,
            chapter_md_required_str,
        }
        # print(f"{required_ref_keys=}")
        keys_assertion_fail2_str = f"{chapter_desc} ref has non-allowed keys"
        assert ref_keys.issubset(allowed_ref_keys), keys_assertion_fail2_str
        assert chapter_ref_dict.get(chapter_description_str) == chapter_desc
        ref_chapter_blurb = chapter_ref_dict.get(chapter_blurb_str)
        MAX_CHAPTER_BLURB_LENGTH = 88  # arbitrarily choosen

        assert len(ref_chapter_blurb) > 0
        assert len(ref_chapter_blurb) <= MAX_CHAPTER_BLURB_LENGTH
        ontology_assertion_fail_str = (
            f"{chapter_desc} {ontology_str} str value is empty"
        )
        ontology_summary = chapter_ref_dict.get(ontology_str)
        # print(f"{ontology_summary=}")
        assert ontology_summary, ontology_assertion_fail_str
        ref_chapter_content = chapter_ref_dict.get(chapter_content_str)
        content_assertion_fail_str = f"{chapter_desc} {chapter_content_str} is invalid"
        assert len(ref_chapter_content) > 0, content_assertion_fail_str
        chapter_desc_ch_int = int(get_chapter_desc_str_number(chapter_desc))
        chapter_ref_ch_int = chapter_ref_dict.get(chapter_number_str)
        assertion_fail_str = f"{chapter_desc} expecting key {chapter_number_str} with value {chapter_desc_ch_int}"
        assert chapter_ref_ch_int == chapter_desc_ch_int, assertion_fail_str


def test_Chapters_DoNotHaveEmptyDirectories():
    # sourcery skip: no-loop-in-tests, no-conditionals-in-tests
    # ESTABLISH
    x_worlds_dir = create_path(
        "src", "ch32_world", "test", "test_world_examples", "worlds"
    )
    z_nootbooks_dir = create_path("src", "ch23_idea_src", "test", "z_notebooks")
    excluded_dirs = {x_worlds_dir, z_nootbooks_dir}

    # WHEN / THEN
    for chapter_desc, chapter_dir in get_chapter_descs().items():
        for dirpath, dirnames, filenames in os_walk(chapter_dir):
            if not is_excluded_subpath(dirpath, excluded_dirs):
                assert_fail_str = f"{chapter_desc} Empty directory found: {dirpath}"
                if dirnames == ["__pycache__"] and filenames == []:
                    print(f"{dirnames} {dirpath}")
                    dirnames = []
                # print(f"{dirnames=}")
                # print(f"{filenames=}")
                assert dirnames or filenames, assert_fail_str


def is_excluded_subpath(dirpath: str, excluded_dirs: set[str]) -> bool:
    return any(
        path_contains_subpath(dirpath, exclude_dir) for exclude_dir in excluded_dirs
    )
