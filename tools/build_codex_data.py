#!/usr/bin/env python3
"""Build Erathor's machine-readable codex (`data/*.json`) from the scrolls.

The rival kingdom keeps its data by hand. Erathor *computes* its own:
the economy, towns and muster come straight from
``tools/crown_ledger.py``, and the people, spells, creatures,
factions, quests and rumours are parsed out of the markdown scrolls
themselves. Change a scroll, re-run this, and the website's search,
market prices and tavern roller stay honest — no second hand-copy
to drift out of date.

    python3 tools/build_codex_data.py           # (re)write data/*.json
    python3 tools/build_codex_data.py --check   # fail if data/ is stale

Plain Python, no dependencies — like every tool in the archive.
"""

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
YEAR = 412

# The Ledger is the kingdom's single source of monetary truth.
_spec = importlib.util.spec_from_file_location(
    "crown_ledger", ROOT / "tools" / "crown_ledger.py")
ledger = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ledger)


# ----------------------------------------------------------------- utils

def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def clean(text: str) -> str:
    """Markdown -> plain text good enough for JSON and search."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("*", "").replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def table_rows(text: str):
    """Yield cell-lists for every markdown table row in `text`."""
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or "---" in line:
            continue
        cells = [clean(c) for c in line.strip("|").split("|")]
        if cells and not all(c.lower() in ("name", "creature", "spell",
                                            "artifact", "faction", "lever",
                                            "person") or c == "" for c in cells[:1]):
            yield cells


def meta(sources):
    return {"realm": "Erathor", "year_fy": YEAR, "generated_by":
            "tools/build_codex_data.py",
            "sources": sources,
            "note": "Generated — do not hand-edit. Change the scrolls "
                    "or the Ledger tool, then rebuild."}


def dump(name: str, payload: dict, check: bool) -> bool:
    """Write one JSON file; return False if --check found it stale."""
    text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    path = DATA / name
    if check:
        stale = not path.exists() or path.read_text(encoding="utf-8") != text
        if stale:
            print(f"STALE  data/{name}")
        return not stale
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote  data/{name} ({len(text)} bytes)")
    return True


# -------------------------------------------------------------- builders

def build_economy() -> dict:
    return {
        **meta(["tools/crown_ledger.py", "crown/economy-and-trade.md",
                "crown/treasury-and-finance.md"]),
        "currency": [
            {"name": "flame", "metal": "gold", "worth_lanterns": 20,
             "face": "a lantern over a rising sun"},
            {"name": "lantern", "metal": "silver", "worth_bits": 10,
             "face": "a lit lantern"},
            {"name": "bit", "metal": "copper", "worth_lanterns": 0.1,
             "face": "a thorn through a leaf (Syl's mark)"},
        ],
        "treasury412": {
            "revenue_assessed": sum(a for _n, a, _r, _t in ledger.REVENUE),
            "revenue_received": sum(r for _n, _a, r, _t in ledger.REVENUE),
            "expenses": sum(a for _n, a, _t in ledger.EXPENSES),
            "opening_reserve": ledger.OPENING_RESERVE,
            "revenue": [{"source": n, "assessed": a, "received": r, "note": t}
                        for n, a, r, t in ledger.REVENUE],
            "expenses_detail": [{"purpose": n, "lanterns": a, "note": t}
                                for n, a, t in ledger.EXPENSES],
            "season_shares": {"revenue": ledger.REVENUE_SHARE,
                              "expenses": ledger.EXPENSE_SHARE},
        },
        "goods": [{"name": g, "base_lanterns": b, "unit": u}
                  for g, b, u in ledger.GOODS],
        "season_price_modifiers": ledger.SEASON_PRICE_MOD,
        "mountain_road": {
            "lamps_on_name": ledger.ROAD_LAMPS_ON_NAME,
            "stair_lamp": {k: v for k, v in ledger.STAIR_LAMP.items()},
            "stair_lamp_costs": ledger.stair_lamp_costs(),
            "hour_behind": [{"when": w, "minutes_behind": m, "note": n}
                            for w, m, n in ledger.HOUR_BEHIND],
            "highspire_store_silence": ledger.HIGHSPIRE_STORE_SILENCE,
            "source": "stories/tale-011-the-sixty-second-lamp.md",
        },
        "wages": [
            {"work": "farm labourer, in season", "lanterns_per_day": 1,
             "note": "plus food"},
            {"work": "journeyman smith", "lanterns_per_day": "3–5"},
            {"work": "soldier of the Host (cash only)",
             "lanterns_per_month": "2.5–12 by arm",
             "note": "rations and quarters in kind; see data/military.json"},
            {"work": "boat hire with Fenling guide, per day",
             "lanterns": 6, "source": "market table"},
        ],
    }


def build_towns() -> dict:
    towns = []
    for key, t in ledger.TOWNS.items():
        towns.append({
            "id": key, "name": t["name"],
            "tax_yield_lanterns": t["tax_yield"],
            "exports": t["exports"], "imports": t["imports"],
            "garrison": t["garrison"], "price_modifiers": t["mods"],
            **({"note": t["note"]} if "note" in t else {}),
        })
    return {**meta(["tools/crown_ledger.py", "geography/towns.md"]),
            "towns": towns,
            "atlas_note": "Distances from Aurenhold: Stonebridge 1 day, "
                          "Thornrest 3, Gullhaven 4, Duskmere 5, "
                          "Highspire 6, Emberwatch 8."}


def build_military() -> dict:
    return {
        **meta(["tools/crown_ledger.py", "crown/military-of-erathor.md"]),
        "units": [{"unit": u, "station": s, "strength": n,
                   "cash_pay_per_month": p, "commander": c}
                  for u, s, n, p, c in ledger.MUSTER],
        "levies": [{"force": n, "strength": s, "terms": t}
                   for n, s, t in ledger.LEVIES],
        "supply": [{"place": p, "stores": s} for p, s in ledger.SUPPLY],
        "paid_core_total": sum(n for _u, _s, n, _p, _c in ledger.MUSTER),
        "cash_payroll_per_month": sum(n * p for _u, _s, n, p, _c
                                      in ledger.MUSTER),
    }


def build_people() -> dict:
    people = []
    for cells in table_rows(read("people/notable-figures.md")):
        if len(cells) != 4 or cells[0].startswith("Name") \
                or cells[1].startswith("Who") or "New figures" in cells[0]:
            continue
        people.append({"name": cells[0], "who": cells[1],
                       "wants": cells[2], "keeps_hidden": cells[3]})
    return {**meta(["people/notable-figures.md"]), "people": people}


def build_spells_and_artifacts() -> dict:
    text = read("magic/spells-and-artifacts.md")
    schools, current = {}, None
    artifacts = []
    for line in text.splitlines():
        m = re.match(r"###\s+(.+)", line)
        if m:
            current = clean(m.group(1))
            schools[current] = []
            continue
        if line.strip().startswith("|") and "---" not in line:
            cells = [clean(c) for c in line.strip().strip("|").split("|")]
            if current and len(cells) == 4 and cells[0] != "Spell":
                try:
                    lvl = int(cells[1])
                except ValueError:
                    continue
                schools[current].append({"spell": cells[0], "level": lvl,
                                         "effect": cells[2],
                                         "price": cells[3]})
            elif len(cells) == 3 and cells[0] != "Artifact":
                artifacts.append({"name": cells[0], "does": cells[1],
                                  "wants": cells[2]})
    return {**meta(["magic/spells-and-artifacts.md", "lore/magic.md"]),
            "schools": schools, "artifacts": artifacts,
            "price_law": "Every spell costs something — exhaustion, "
                         "memory, years, appetite, luck."}


def build_creatures() -> dict:
    creatures = []
    for cells in table_rows(read("bestiary/creatures.md")):
        if len(cells) == 4 and cells[0] != "Creature":
            creatures.append({"creature": cells[0], "habitat": cells[1],
                              "threat": cells[2], "notes": cells[3]})
    return {**meta(["bestiary/creatures.md"]), "creatures": creatures,
            "dragons": "Told in the past tense — with one exception, "
                       "the last dragon in the Dragonspire Barrow, "
                       "said to be listening."}


def build_factions() -> dict:
    """Two tables in one scroll: factions, then the Crown's levers.

    Split the scroll at its 'Who holds what lever' heading and parse
    each table on its own terms — no shape guessing.
    """
    text = read("people/factions-and-guilds.md")
    head, _, tail = text.partition("Who holds what lever")
    factions = []
    for cells in table_rows(head):
        if len(cells) == 4 and cells[0] != "Faction":
            factions.append({"faction": cells[0],
                             "stands_for": cells[1], "against": cells[2],
                             "entry_point": cells[3]})
    levers = []
    for cells in table_rows(tail):
        if len(cells) == 3 and cells[0] != "Lever":
            levers.append({"lever": cells[0], "holder": cells[1],
                           "crown": cells[2]})
    return {**meta(["people/factions-and-guilds.md"]), "factions": factions,
            "levers": levers}


def build_quests() -> dict:
    quests = []
    text = read("tavern/quest-board.md")
    for m in re.finditer(r"^(\d+)\.\s+\*\*(.+?)\*\*(.*?)(?=^\d+\.\s+\*\*|^## )",
                         text, flags=re.M | re.S):
        body = clean(m.group(3))[:500]
        quests.append({"number": int(m.group(1)), "title": clean(m.group(2)),
                       "text": body})
    return {**meta(["tavern/quest-board.md"]), "quests": quests}


def build_rumours() -> dict:
    rumours = []
    text = read("tavern/rumors.md")
    for m in re.finditer(r"^(\d+)\.\s+\*\*(.+?)\*\*(.*?)(?=^\d+\.\s+\*\*|\n\*Add a rumour)",
                         text, flags=re.M | re.S):
        body_raw = m.group(3)
        status = "Confirmed" if "Confirmed" in body_raw else "Unresolved"
        heard = re.search(r"Heard (?:at|in|from|everywhere)[^.—\n]*", body_raw)
        rumours.append({
            "number": int(m.group(1)), "title": clean(m.group(2)),
            "status": status,
            "heard": clean(heard.group(0)) if heard else "",
            "text": clean(body_raw)[:600],
        })
    return {**meta(["tavern/rumors.md"]), "rumours": rumours}


BUILDERS = {
    "economy.json": build_economy,
    "towns.json": build_towns,
    "military.json": build_military,
    "people.json": build_people,
    "spells.json": build_spells_and_artifacts,
    "creatures.json": build_creatures,
    "factions.json": build_factions,
    "quests.json": build_quests,
    "rumours.json": build_rumours,
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if any data file is stale (CI-style)")
    args = ap.parse_args()
    ok = True
    for name, builder in BUILDERS.items():
        if not dump(name, builder(), args.check):
            ok = False
    if args.check:
        print("codex data is fresh." if ok else
              "codex data is STALE — run: python3 tools/build_codex_data.py")
        return 0 if ok else 1
    counts = {n: len(b()) for n, b in BUILDERS.items()}
    print("built:", ", ".join(f"{n} ({c})" for n, c in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
