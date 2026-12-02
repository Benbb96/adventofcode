"""Lance la solution Python d'un jour : `uv run aoc.py 2025 3`.

Sans argument, lance le jour courant (en décembre). Si le jour n'existe pas encore,
il est créé à partir de python/template.py.
"""
import argparse
import os
import runpy
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON_DIR = ROOT / 'python'


def find_script(year: int, day: int) -> Path | None:
    candidates = [
        PYTHON_DIR / str(year) / f'{day:02d}' / 'main.py',
        PYTHON_DIR / str(year) / f'day{day}' / f'day{day}.py',
    ]
    return next((c for c in candidates if c.exists()), None)


def main():
    today = date.today()
    parser = argparse.ArgumentParser(description="Lance la solution d'un jour de l'Advent of Code")
    parser.add_argument('year', type=int, nargs='?', default=today.year)
    parser.add_argument('day', type=int, nargs='?', default=today.day)
    args = parser.parse_args()

    script = find_script(args.year, args.day)
    if script is None:
        script = PYTHON_DIR / str(args.year) / f'{args.day:02d}' / 'main.py'
        script.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(PYTHON_DIR / 'template.py', script)
        print(f'Créé : {script.relative_to(ROOT)}')
        return

    # input.txt est lu/téléchargé dans le dossier courant, et les imports partent de la racine
    os.chdir(script.parent)
    sys.path.insert(0, str(ROOT))
    runpy.run_path(str(script), run_name='__main__')


if __name__ == '__main__':
    main()
