from os import listdir, walk
from os.path import getsize, isdir, join, relpath, splitext

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".webp", ".ico")


def get_all_filepaths(src_dir: str) -> list[str]:
    all_filepaths = []
    for dirpath, dirnames, filenames in walk(src_dir):
        dirnames.sort()
        for filename in sorted(filenames):
            if not filename.lower().endswith(".pyc"):
                all_filepaths.append(join(dirpath, filename))
    return all_filepaths


def get_size_kb(filepaths: list[str]) -> float:
    return round(sum(getsize(filepath) for filepath in filepaths) / 1024, 2)


def get_py_filepaths(src_dir: str) -> list[str]:
    py_filepaths = []
    for dirpath, dirnames, filenames in walk(src_dir):
        dirnames.sort()
        for filename in sorted(filenames):
            if filename.endswith(".py"):
                py_filepaths.append(join(dirpath, filename))
    return py_filepaths


def get_line_count(filepath: str) -> int:
    with open(filepath, encoding="utf-8") as f:
        return sum(1 for _ in f)


def get_filepaths_by_extension(filepaths: list[str]) -> dict[str, list[str]]:
    filepaths_by_extension = {}
    for filepath in filepaths:
        extension = splitext(filepath)[1].lower() or "(none)"
        filepaths_by_extension.setdefault(extension, []).append(filepath)
    return filepaths_by_extension


def get_level1_dir_count(src_dir: str) -> int:
    return sum(1 for dirname in listdir(src_dir) if isdir(join(src_dir, dirname)))


def get_repo_metrics_markdown(
    src_dir: str, show_each_file: bool = True, show_file_types_table: bool = False
) -> str:
    py_filepaths = get_py_filepaths(src_dir)
    file_line_counts = {
        relpath(filepath, src_dir): get_line_count(filepath)
        for filepath in py_filepaths
    }
    total_lines = sum(file_line_counts.values())
    all_filepaths = get_all_filepaths(src_dir)
    image_filepaths = [
        filepath
        for filepath in all_filepaths
        if filepath.lower().endswith(IMAGE_EXTENSIONS)
    ]
    md_filepaths = [
        filepath for filepath in all_filepaths if filepath.lower().endswith(".md")
    ]
    md_total_lines = sum(get_line_count(filepath) for filepath in md_filepaths)
    json_filepaths = [
        filepath for filepath in all_filepaths if filepath.lower().endswith(".json")
    ]

    md_lines = [
        "# Repo Metrics",
        "",
        "## Summary",
        "",
        f"- Chapters: {get_level1_dir_count(src_dir)}",
        f"- Python files: {len(file_line_counts)} ({total_lines} lines) ({get_size_kb(py_filepaths)} KB)",
        f"- Image files: {len(image_filepaths)} ({get_size_kb(image_filepaths)} KB)",
        f"- Markdown files: {len(md_filepaths)} ({md_total_lines} lines) ({get_size_kb(md_filepaths)} KB)",
        f"- JSON files: {len(json_filepaths)}  ({get_size_kb(json_filepaths)} KB)",
        f"- All files size: {get_size_kb(all_filepaths)} KB",
        "",
    ]
    if show_each_file:
        md_lines.extend(
            [
                "## Files",
                "",
                "| File | Lines |",
                "| --- | --- |",
            ]
        )
        for file_relpath, line_count in file_line_counts.items():
            md_lines.append(f"| {file_relpath} | {line_count} |")
    md_lines.append("")
    if show_file_types_table:
        md_lines.extend(
            [
                "",
                "## File Types",
                "",
                "| Extension | Files | Size KB |",
                "| --- | --- | --- |",
            ]
        )
        filepaths_by_extension = get_filepaths_by_extension(all_filepaths)
        sorted_extensions = sorted(
            filepaths_by_extension,
            key=lambda extension: (
                -get_size_kb(filepaths_by_extension[extension]),
                extension,
            ),
        )
        for extension in sorted_extensions:
            extension_filepaths = filepaths_by_extension[extension]
            md_lines.append(
                f"| {extension} | {len(extension_filepaths)} | {get_size_kb(extension_filepaths)} |"
            )
        md_lines.append(
            f"| **Total** | {len(all_filepaths)} | {get_size_kb(all_filepaths)} |"
        )
        md_lines.append("")

    return "\n".join(md_lines)
