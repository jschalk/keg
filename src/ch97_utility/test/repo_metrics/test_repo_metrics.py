from ch97_utility.repo_metrics_main import get_repo_metrics_markdown
from os import makedirs
from os.path import join


def test_get_repo_metrics_markdown_ReturnsObj_Scenario0_EmptyDirectory(tmp_path):
    # ESTABLISH
    src_dir = str(tmp_path)

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir)

    # THEN
    print(repo_metrics_md)
    assert repo_metrics_md.startswith("# Repo Metrics")
    assert "- Python files: 0 (0 lines) (0.0 KB)" in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario1_CountsPyFilesAndLines(
    tmp_path,
):
    # ESTABLISH
    src_dir = str(tmp_path)
    sub_dir = join(src_dir, "sub")
    makedirs(sub_dir)
    with open(join(src_dir, "a.py"), "w", encoding="utf-8") as f:
        f.write("x = 1\ny = 2\n")
    with open(join(sub_dir, "b.py"), "w", encoding="utf-8") as f:
        f.write("z = 3\n")
    with open(join(src_dir, "notes.txt"), "w", encoding="utf-8") as f:
        f.write("ignored\n")

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir)

    # THEN
    assert "- Python files: 2 (3 lines)" in repo_metrics_md
    assert "| a.py | 2 |" in repo_metrics_md
    assert f"| {join('sub', 'b.py')} | 1 |" in repo_metrics_md
    assert "notes.txt" not in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario2_HidesFileLines(
    tmp_path,
):
    # ESTABLISH
    src_dir = str(tmp_path)
    sub_dir = join(src_dir, "sub")
    makedirs(sub_dir)
    with open(join(src_dir, "a.py"), "w", encoding="utf-8") as f:
        f.write("x = 1\ny = 2\n")
    with open(join(sub_dir, "b.py"), "w", encoding="utf-8") as f:
        f.write("z = 3\n")
    with open(join(src_dir, "notes.txt"), "w", encoding="utf-8") as f:
        f.write("ignored\n")

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir, False)

    # THEN
    print(repo_metrics_md)
    assert "- Python files: 2 (3 lines)" in repo_metrics_md
    assert not "| a.py | 2 |" in repo_metrics_md
    assert not f"| {join('sub', 'b.py')} | 1 |" in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario3_SumsFileSizesKb(tmp_path):
    # ESTABLISH
    src_dir = str(tmp_path)
    with open(join(src_dir, "a.py"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(src_dir, "pic.png"), "wb") as f:
        f.write(b"x" * 2048)
    with open(join(src_dir, "notes.txt"), "wb") as f:
        f.write(b"x" * 512)

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir)

    # THEN
    print(repo_metrics_md)
    assert "- Python files: 1 (1 lines) (1.0 KB)" in repo_metrics_md
    assert "- Image files: 1 (2.0 KB)" in repo_metrics_md
    assert "- All files size: 3.5 KB" in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario4_CountsMarkdownFiles(
    tmp_path,
):
    # ESTABLISH
    src_dir = str(tmp_path)
    sub_dir = join(src_dir, "docs")
    makedirs(sub_dir)
    with open(join(src_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Title\n\nbody\n")
    with open(join(sub_dir, "guide.md"), "w", encoding="utf-8") as f:
        f.write("line\n")
    with open(join(src_dir, "a.py"), "w", encoding="utf-8") as f:
        f.write("x = 1\n")

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir)

    # THEN
    print(repo_metrics_md)
    assert "Markdown files: 2 (4 lines) (0.02 KB)" in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario5_FileTypesTableSumsToTotal(
    tmp_path,
):
    # ESTABLISH
    src_dir = str(tmp_path)
    with open(join(src_dir, "a.py"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(src_dir, "b.py"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(src_dir, "pic.PNG"), "wb") as f:
        f.write(b"x" * 512)
    with open(join(src_dir, "Makefile"), "wb") as f:
        f.write(b"x" * 1536)

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir, show_file_types_table=True)

    # THEN
    assert "## File Types" in repo_metrics_md
    assert "| .py | 2 | 2.0 |" in repo_metrics_md
    assert "| (none) | 1 | 1.5 |" in repo_metrics_md
    assert "| .png | 1 | 0.5 |" in repo_metrics_md
    assert "| **Total** | 4 | 4.0 |" in repo_metrics_md
    assert repo_metrics_md.index("| .py |") < repo_metrics_md.index("| (none) |")


def test_get_repo_metrics_markdown_ReturnsObj_Scenario6_FileTypesTableIsHidden(
    tmp_path,
):
    # ESTABLISH
    src_dir = str(tmp_path)
    with open(join(src_dir, "a.py"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(src_dir, "b.py"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(src_dir, "pic.PNG"), "wb") as f:
        f.write(b"x" * 512)
    with open(join(src_dir, "Makefile"), "wb") as f:
        f.write(b"x" * 1536)

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir, show_file_types_table=False)

    # THEN
    assert not "## File Types" in repo_metrics_md
    assert not "| .py | 2 | 2.0 |" in repo_metrics_md
    assert not "| (none) | 1 | 1.5 |" in repo_metrics_md
    assert not "| .png | 1 | 0.5 |" in repo_metrics_md
    assert not "| **Total** | 4 | 4.0 |" in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario7_CountsJsonFiles(tmp_path):
    # ESTABLISH
    src_dir = str(tmp_path)
    sub_dir = join(src_dir, "data")
    makedirs(sub_dir)
    with open(join(src_dir, "config.json"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(sub_dir, "rows.JSON"), "wb") as f:
        f.write(b"x" * 512)
    with open(join(src_dir, "a.py"), "wb") as f:
        f.write(b"x" * 256)

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir)

    # THEN
    print(repo_metrics_md)
    assert "JSON files: 2  (1.5 KB)" in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario8_ExcludesPycFiles(tmp_path):
    # ESTABLISH
    src_dir = str(tmp_path)
    cache_dir = join(src_dir, "__pycache__")
    makedirs(cache_dir)
    with open(join(src_dir, "a.py"), "wb") as f:
        f.write(b"x" * 1024)
    with open(join(cache_dir, "a.cpython-312.pyc"), "wb") as f:
        f.write(b"x" * 4096)

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir, show_file_types_table=True)

    # THEN
    print(repo_metrics_md)
    assert "- All files size: 1.0 KB" in repo_metrics_md
    assert "| **Total** | 1 | 1.0 |" in repo_metrics_md
    assert ".pyc" not in repo_metrics_md


def test_get_repo_metrics_markdown_ReturnsObj_Scenario9_CountsLevel1Dirs(tmp_path):
    # ESTABLISH
    src_dir = str(tmp_path)
    for dirname in ["ch01_rope", "_ref", "utils"]:
        makedirs(join(src_dir, dirname))
    makedirs(join(src_dir, "utils", "nested"))
    with open(join(src_dir, "a.py"), "w", encoding="utf-8") as f:
        f.write("x = 1\n")

    # WHEN
    repo_metrics_md = get_repo_metrics_markdown(src_dir)

    # THEN
    print(repo_metrics_md)
    assert "- Chapters: 3" in repo_metrics_md
