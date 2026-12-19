#!/usr/bin/env python3
"""Показує, скільки текстових записів локалізовано для кожного джерела."""
import csv
import os
import sys


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
TRANSLATIONS = os.path.join(ROOT, "translations")


def count_desc(type_name):
    path = os.path.join(TRANSLATIONS, "descriptions.tsv")
    count = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) == 3 and parts[0].startswith(type_name + ":"):
                count += 1
    return count


def count_tsv(name):
    path = os.path.join(TRANSLATIONS, name + ".tsv")
    if not os.path.exists(path):
        return 0
    with open(path, encoding="utf-8") as f:
        return sum(
            1
            for line in f
            if line.strip() and not line.startswith("#")
        )


def count_json(name):
    path = os.path.join(TRANSLATIONS, name + ".json")
    if not os.path.exists(path):
        return 0
    import json
    data = json.load(open(path, encoding="utf-8"))
    if name == "missions":
        return len(data.get("M", {})) + len(data.get("J", {}))
    if name == "names":
        return len(data.get("planets", {})) + sum(
            len(fields) for fields in data.get("factions", {}).values()
        )
    return sum(1 for _ in data.keys())


def count_dialogues():
    path = os.path.join(TRANSLATIONS, "dialogues.json")
    if not os.path.exists(path):
        return 0
    import json
    table = json.load(open(path, encoding="utf-8"))
    return sum(
        sum(
            sum(1 for field in ("text", "options") if field in fields)
            for fields in entries.values()
        )
        for entries in table.values()
    )


def main():
    if len(sys.argv) > 2:
        sys.exit(__doc__)
    src = sys.argv[1] if len(sys.argv) == 2 else os.path.join(ROOT, "..", "..", "data")
    if not os.path.isdir(src):
        print("! Не знайдено папку data гри:", src)
        return 1

    csv_tables = [
        "skill_data", "personalities", "abilities", "submarkets",
        "commodities", "industries", "market_conditions",
        "special_items", "hull_mods", "ship_data", "weapon_data",
        "wing_data", "ship_systems",
    ]
    json_tables = ["tooltips", "tips", "strings", "default_ranks", "default_fleet_type_names"]
    print("Локалізація:")
    for name in csv_tables:
        print("  %-24s %4d рядків" % (name, count_tsv(name)))
    for name in json_tables:
        print("  %-24s %4d ключів" % (name, count_json(name)))
    print("  %-24s %4d записів" % ("missions", count_json("missions")))
    print("  %-24s %4d записів" % ("names", count_json("names")))
    print("  %-24s %4d клітинок" % ("dialogues", count_dialogues()))
    print("  descriptions:")
    for type_name in ("ACTION_TOOLTIP", "RESOURCE", "SHIP_SYSTEM", "SHIP", "WEAPON",
                      "CUSTOM", "TERRAIN", "ASTEROID", "PLANET", "FACTION", "GALLERY"):
        print("    %-20s %4d записів" % (type_name, count_desc(type_name)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
