# HOW TO USE:
# Open up CMD, change directory to repo
# $env:PYTHONPATH = "src"
# python -m ch97_utility.repo_metrics_script

from ch97_utility.repo_metrics_main import get_repo_metrics_markdown
from pathlib import Path


def print_repo_metrics_markdown():
    src_dir = Path(__file__).resolve().parent.parent
    repo_metrics_markdown = get_repo_metrics_markdown(src_dir, False)
    print(repo_metrics_markdown)


if __name__ == "__main__":
    x_dict = print_repo_metrics_markdown()
