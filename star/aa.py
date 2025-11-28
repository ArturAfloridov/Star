# PJ11_gitinfo_27.py
import subprocess
from datetime import datetime


def get_git_commit_hash():
    """Возвращает хеш последнего коммита."""
    try:
        return subprocess.check_output(
            ['git', 'rev-parse', 'HEAD']
        ).decode().strip()
    except subprocess.CalledProcessError:
        return "Git commit не найден"


def get_git_commit_date():
    """Возвращает дату последнего коммита."""
    try:
        return subprocess.check_output(
            ['git', 'log', '-1', '--format=%cd']
        ).decode().strip()
    except subprocess.CalledProcessError:
        return "Дата коммита не найдена"


def save_build_info():
    """Сохраняет данные сборки в build_info.txt."""
    commit_hash = get_git_commit_hash()
    commit_date = get_git_commit_date()
    build_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("build_info.txt", "w", encoding="utf-8") as file:
        file
