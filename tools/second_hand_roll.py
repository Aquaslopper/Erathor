#!/usr/bin/env python3
"""Keep the Roll of Unclaimed Hands — enter what is found, never erase.

The High Assize of Aurel ordered it kept in Bloommoon of 412 FY, on
its judgement of the Flame-and-name inquiry (see
``stories/tale-009-the-road-below.md``): a line written in a copy that
leaves a room — a walking copy, a clerk's copy, a quest scroll carried
west — is an entry, and an entry in Erathor is a debt. No margin is to
be scraped from any copy and no gloss is to be sold. Every such line is
entered on this roll with the copy it was found in, the line itself, and
the grammar it was written in, marked *unclaimed*.

The roll is kept in ``tools/second_hand_roll.json``. The instrument
walks the scrolls in which walking copies and unclaimed lines are
written down (``covered_files`` in the state) and reports two things:

- a line of the steadier hand that is found in a covered scroll and is
  **not** entered in the roll — an unentered gloss, which is a debt
  unwritten;
- an entry in the roll whose line is **not** found in any covered
  scroll — an entry not backed by a copy, which is a debt invented.

    python3 tools/second_hand_roll.py                 # report + scan
    python3 tools/second_hand_roll.py --check         # exit 1 if unpaid
    python3 tools/second_hand_roll.py --list          # the roll alone
    python3 tools/second_hand_roll.py --update --found \
        "copy|line|grammar|where" [--witness NAME]

``--check`` fails on either kind of unpaid debt. The weekly workflow
runs it for the same reason the far-shore watch runs its bell: a debt
entered is a debt carried, and a debt unwritten is a silence with a
date.

Plain Python, no dependencies — like every instrument in the archive.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = ROOT / "tools" / "second_hand_roll.json"

# The lines of the steadier hand that have been found so far, as each
# was written. Long lines are matched anywhere in a line of a scroll;
# short ones must stand alone on it, so that a phrase in ordinary
# prose is not mistaken for a gloss.
KNOWN_GLOSSES = [
    "No name left to spend, and no road below to carry it",
    "One lamp owed to the road",
    "figures only",
    "the road does not end here",
    "The lamp owed west is entered. It is not spent",
    "entered, not spent",
    "the account is kept",
    "Received in oil",
]


def norm(text: str) -> str:
    """A scroll line, reduced to the words a gloss is matched on.

    Markdown, quotes and punctuation are dropped, so that a gloss
    written inside a sentence, in a quotation, or wrapped across a
    line of a scroll is still found by the words it is made of.
    """
    text = text.replace("*", "").replace("`", "").replace(">", "")
    text = text.replace('"', "").replace("'", "").replace(",", " ")
    text = text.lstrip("- ").strip()
    text = " ".join(text.split()).lower()
    return text.rstrip(".:;").strip()


def matches(gloss: str, line: str) -> bool:
    g, l = norm(gloss), norm(line)
    if not g or not l:
        return False
    if len(g) >= 25:          # a whole sentence: found anywhere in the line
        return g in l
    return g == l             # a short phrase: only on its own line


def load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict) -> None:
    path.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")


def entries_of(state: dict) -> list:
    return state.get("entries", [])


def find_glosses(path: Path) -> list:
    """(lineno, gloss) for every known gloss found in one scroll."""
    found = []
    if not path.exists():
        return found
    for i, line in enumerate(
            path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        for gloss in KNOWN_GLOSSES:
            if matches(gloss, line):
                found.append((i, gloss))
    return found


def scan(state: dict) -> tuple:
    """(unentered, unbacked) — the two kinds of unpaid debt."""
    covered = [ROOT / f for f in state.get("covered_files", [])]
    entered = {norm(e.get("line", "")) for e in entries_of(state)}
    known = {norm(g) for g in KNOWN_GLOSSES}

    unentered = []
    for path in covered:
        for lineno, gloss in find_glosses(path):
            if norm(gloss) not in entered:
                unentered.append((path.relative_to(ROOT), lineno, gloss))

    backed = set()
    for path in covered:
        for _lineno, gloss in find_glosses(path):
            backed.add(norm(gloss))
    unbacked = [e for e in entries_of(state)
                if norm(e.get("line", "")) not in backed]
    return unentered, unbacked


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE,
                    help="roll state file (default tools/second_hand_roll.json)")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if a gloss is unentered or an entry unbacked")
    ap.add_argument("--list", action="store_true",
                    help="print the roll's entries and stop")
    ap.add_argument("--update", action="store_true",
                    help="enter a new line on the roll")
    ap.add_argument("--found", metavar="COPY|LINE|GRAMMAR|WHERE",
                    help="copy, the line as written, its grammar, where found")
    ap.add_argument("--witness", default="Sister Ivett",
                    help="who entered the line (default Sister Ivett)")
    args = ap.parse_args()

    if not args.state.exists():
        print(f"ROLL MISSING: no state file at {args.state}")
        return 2
    state = load_state(args.state)

    if args.list:
        for e in entries_of(state):
            print(f"  {e.get('n')}. [{e.get('grammar')}] {e.get('line')}"
                  f"  — {e.get('copy')}, {e.get('where')}")
        print(f"{len(entries_of(state))} entries on the roll.")
        return 0

    print(f"roll of unclaimed hands — {state.get('keeper', '?')}")
    print(f"  ordered : {state.get('ordered', '?')}")
    print(f"  entries : {len(entries_of(state))}")

    if args.update:
        if not args.found or args.found.count("|") != 3:
            print("--update needs --found \"copy|line|grammar|where\"")
            return 2
        copy, line, grammar, where = [x.strip() for x in args.found.split("|")]
        entries = entries_of(state)
        entries.append({"n": len(entries) + 1, "copy": copy, "line": line,
                        "grammar": grammar, "where": where,
                        "entered_by": args.witness})
        save_state(args.state, state)
        print(f"entered line {len(entries)}: {line}  ({grammar})")
        return 0

    unentered, unbacked = scan(state)
    print(f"  scanned : {len(state.get('covered_files', []))} scrolls")
    if unentered:
        print("\nUNENTERED — a gloss found in a copy that is not on the roll:")
        for path, lineno, gloss in unentered:
            print(f"   {path}:{lineno}  {gloss}")
    if unbacked:
        print("\nUNBACKED — a roll entry with no copy behind it:")
        for e in unbacked:
            print(f"   #{e.get('n')}  {e.get('line')}")
    if not unentered and not unbacked:
        print("\nCLEAN — every gloss found is entered, every entry is backed.")
    if args.check:
        return 1 if (unentered or unbacked) else 0
    return 1 if (unentered or unbacked) else 0


if __name__ == "__main__":
    sys.exit(main())
