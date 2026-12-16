# HOW TO USE:
# Open up CMD, change directory to repo
# $env:PYTHONPATH = "src"
# python -m ch97_utility.create_dirt_goals_script

from ch37_goal.goal_main import create_dirt_goals_md
from os.path import exists as os_path_exists

if __name__ == "__main__":
    src_path = input("dirt goals csv path: ").strip()
    dst_path = input("markdown dst path:   ").strip()
    print(f"{src_path=} {os_path_exists(src_path)=}")
    print(f"{dst_path=} {os_path_exists(dst_path)=}")
    create_dirt_goals_md(src_path, dst_path)
