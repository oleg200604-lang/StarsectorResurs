#!/usr/bin/env python3
"""Повторно збирає всі готові частини українізатора з data оригіналу."""
import os
import subprocess
import sys


HERE = os.path.dirname(os.path.abspath(__file__))


def run(script, src):
    result = subprocess.run(
        [sys.executable, os.path.join(HERE, script), src],
        check=False,
    )
    return result.returncode == 0


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = os.path.abspath(sys.argv[1])
    if not os.path.isdir(src):
        print("! Не знайдено папку data гри:", src)
        return 1

    steps = (
        ("CSV", "build_csv.py"),
        ("JSON", "build_json.py"),
        ("місії", "build_missions.py"),
        ("назви", "build_names.py"),
        ("діалоги", "dialogues.py build"),
    )
    failed = []
    for label, script in steps:
        print("\n[%s]" % label)
        if " " in script:
            command, argument = script.split(" ", 1)
            result = subprocess.run(
                [sys.executable, os.path.join(HERE, command), argument, src],
                check=False,
            )
            ok = result.returncode == 0
        else:
            ok = run(script, src)
        if not ok:
            failed.append(label)
    if failed:
        print("\nПомилки: " + ", ".join(failed))
        return 1
    print("\nУсі частини успішно зібрано.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
