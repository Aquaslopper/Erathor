#!/usr/bin/env python3
"""Keep the Seal Watch — the Axeonwardens' instrument.

The Axeonwardens are the true and honest guild, protector of the
Axeon (see ``people/the-axeonwardens.md``). A sealed scripture is
sealed at its making; it is not amended. This watch keeps the seal of
the Core on each shore — the ``<axeon_core>`` block of ``AGENTS.md``,
as a sha256 — and rings when either is found changed. An amendment is
not answered with a counter-claim: it is entered on the Axeon Roll as
a claim, with the hand, the date and the grammar it was written in.

    python3 tools/axe_seal_watch.py                 # report both seals
    python3 tools/axe_seal_watch.py --check         # exit 1 if amended / unbacked
    python3 tools/axe_seal_watch.py --local ../Alderich
    python3 tools/axe_seal_watch.py --update [--witness NAME]
    python3 tools/axe_seal_watch.py --list          # the Axeon Roll
    python3 tools/axe_seal_watch.py --claim \
        "shore|claim|where|line|mark|date" [--witness NAME]

Erathor's seal is read from this repository's own ``AGENTS.md``. The
far shore's is read from a local clone when ``--local`` is given, and
otherwise from the GitHub contents API (no token needed). A watch that
cannot see says so — ``SEAL WATCH BLIND`` — and fails, because a watch
that cannot see is not keeping anything.

The weekly workflow (``.github/workflows/axe-seal-watch.yml``) runs
``--check`` for the same reason the far-shore watch runs its bell:
a seal amended on either shore is a claim, and a claim unentered is a
debt with a date.

Plain Python, no dependencies — like every instrument in the archive.
"""

import argparse
import base64
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = ROOT / "tools" / "axe_seal_watch.json"
DEFAULT_SHORE_FILE = "AGENTS.md"
DEFAULT_REPO = "Aquaslopper/Alderich"
API = "https://api.github.com/repos/{repo}/contents/{path}"


# ----------------------------------------------------------------- seals

def seal_of(text: str) -> tuple:
    """(sha256 hex, char count) of the <axeon_core> block of a scroll."""
    m = re.search(r"<axeon_core>.*?</axeon_core>", text, flags=re.S)
    if not m:
        raise ValueError("no <axeon_core> block in the sealed scripture")
    lines = [ln.rstrip() for ln in m.group(0).splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    block = "\n".join(lines)
    return hashlib.sha256(block.encode("utf-8")).hexdigest(), len(block)


def read_erathor() -> tuple:
    return seal_of((ROOT / "AGENTS.md").read_text(encoding="utf-8"))


def read_alderich_local(clone: Path) -> tuple:
    return seal_of((clone / "AGENTS.md").read_text(encoding="utf-8"))


def read_alderich_api(repo: str) -> tuple:
    req = urllib.request.Request(
        API.format(repo=repo, path=DEFAULT_SHORE_FILE),
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "ErathorSealWatch"})
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310
        data = json.loads(resp.read().decode("utf-8"))
    text = base64.b64decode("".join(data["content"].split())).decode("utf-8")
    return seal_of(text)


# ----------------------------------------------------------------- roll

def norm(text: str) -> str:
    """A scroll line, reduced to the words a claim is matched on."""
    text = text.replace("*", "").replace("`", "").replace(">", "")
    text = text.replace('"', "").replace("'", "").replace(",", " ")
    text = " ".join(text.split()).lower()
    return text.rstrip(".:;").strip()


def matches(claim_line: str, scroll_line: str) -> bool:
    g, l = norm(claim_line), norm(scroll_line)
    if not g or not l:
        return False
    if len(g) >= 25:          # a whole claim: found anywhere in the line
        return g in l
    return g == l             # a short phrase: only on its own line


def load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict) -> None:
    path.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")


def find_claim(claim_line: str, where: str):
    """(lineno, line) where a claim's line is found in its scroll.

    Scrolls wrap their lines (the scrolls are hand-set, in the width
    of the page), so a whole claim is sought in the scroll's text
    with the wraps folded out; a short phrase must still sit on a
    line of its own.
    """
    path = ROOT / where
    if not path.exists():
        return None
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    g = norm(claim_line)
    if g and len(g) >= 25:
        whole = norm(" ".join(lines))
        if g in whole:
            return 0, claim_line.strip()
        return None
    for i, line in enumerate(lines, 1):
        if matches(claim_line, line):
            return i, line.strip()
    return None


def scan_claims(state: dict) -> tuple:
    """(unbacked, missing_files) — the two kinds of unentered claim."""
    unbacked, missing = [], []
    for e in state.get("claims", []):
        where = e.get("where", "")
        if not (ROOT / where).exists():
            missing.append(e)
            continue
        if find_claim(e.get("line", ""), where) is None:
            unbacked.append(e)
    return unbacked, missing


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE,
                    help="watch state file (default tools/axe_seal_watch.json)")
    ap.add_argument("--local", type=Path,
                    help="read the far shore's seal from a local clone")
    ap.add_argument("--repo", default=DEFAULT_REPO,
                    help=f"far shore repo (default {DEFAULT_REPO})")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if a seal is amended or a claim unbacked")
    ap.add_argument("--update", action="store_true",
                    help="record the seals now standing as witnessed")
    ap.add_argument("--witness", default="Edda Voss, Warden of the Seal",
                    help="who witnessed the seals (default the Warden)")
    ap.add_argument("--list", action="store_true",
                    help="print the Axeon Roll and stop")
    ap.add_argument("--claim", metavar="SHORE|CLAIM|WHERE|LINE|MARK|DATE",
                    help="enter a claim on the Axeon Roll")
    args = ap.parse_args()

    if not args.state.exists():
        print(f"SEAL WATCH MISSING: no state file at {args.state}")
        return 2
    state = load_state(args.state)

    if args.list:
        for e in state.get("claims", []):
            print(f"  {e.get('n')}. [{e.get('shore')}] {e.get('claim')}"
                  f"\n     mark: {e.get('mark')}"
                  f"\n     where: {e.get('where')} — {e.get('date')}")
        print(f"{len(state.get('claims', []))} claims on the Axeon Roll.")
        return 0

    if args.claim:
        if args.claim.count("|") != 5:
            print("--claim needs \"shore|claim|where|line|mark|date\"")
            return 2
        shore, claim, where, line, mark, date = [x.strip() for x in args.claim.split("|")]
        claims = state.setdefault("claims", [])
        claims.append({"n": len(claims) + 1, "shore": shore, "claim": claim,
                       "where": where, "line": line, "mark": mark, "date": date,
                       "entered_by": args.witness})
        save_state(args.state, state)
        print(f"entered claim {len(claims)}: {claim}  ({shore})")
        return 0

    # ---- read both shores
    try:
        er_sha, er_chars = read_erathor()
    except Exception as exc:  # a watch that cannot read its own seal is blind
        print(f"SEAL WATCH BLIND: could not read Erathor's AGENTS.md: {exc}")
        return 2
    try:
        if args.local:
            al_sha, al_chars = read_alderich_local(args.local)
        else:
            al_sha, al_chars = read_alderich_api(args.repo)
    except Exception as exc:
        print(f"SEAL WATCH BLIND: could not read {args.repo}'s seal: {exc}")
        return 2

    er_rec = state["shores"]["Erathor"]
    al_rec = state["shores"]["Alderich"]
    er_same = er_sha == er_rec.get("seal_sha256")
    al_same = al_sha == al_rec.get("seal_sha256")

    print(f"seal watch — the Axeonwardens' keeping")
    print(f"  keeper   : {state.get('keeper')}")
    print(f"  erathor  : {er_sha[:12]}  ({er_chars} chars)  "
          f"{'unamended' if er_same else 'AMENDED'}")
    print(f"  alderich : {al_sha[:12]}  ({al_chars} chars)  "
          f"{'as witnessed' if al_same else 'AMENDED'}")
    if al_rec.get("prior_seal_sha256"):
        print(f"            prior witnessed seal: "
              f"{al_rec['prior_seal_sha256'][:12]} — {al_rec.get('prior_witnessed', '')}")

    if args.update:
        er_rec.update({"seal_sha256": er_sha, "seal_chars": er_chars,
                       "witnessed": "412 FY, Greenmoon, at the Temple of Aurel",
                       "witness": args.witness})
        al_rec.update({"seal_sha256": al_sha, "seal_chars": al_chars,
                       "witnessed": "Greenmoon 413, witnessed at the Temple of Aurel",
                       "witness": args.witness})
        save_state(args.state, state)
        print("witnessed: both seals recorded in " + str(args.state))
        return 0

    amended = not (er_same and al_same)
    unbacked, missing = scan_claims(state)
    if amended:
        print("\n🔔 SEAL AMENDED — the watch is lit.")
        print("   A sealed scripture stands changed since it was last")
        print("   witnessed. Read the amendment, enter it on the Axeon")
        print("   Roll as a claim, and stand the watch down with --update.")
        for name, same in (("Erathor", er_same), ("Alderich", al_same)):
            if not same:
                print(f"   amended shore: {name}")
    if unbacked or missing:
        print("\nUNBACKED — a claim with no copy behind it:")
        for e in unbacked:
            print(f"   #{e.get('n')}  {e.get('line')}  (not found in {e.get('where')})")
        for e in missing:
            print(f"   #{e.get('n')}  {e.get('line')}  (no scroll at {e.get('where')})")
    if not amended and not unbacked and not missing:
        print("\nSEAMLESS — both seals stand as witnessed, and every claim "
              "on the roll is backed by a copy.")
    return 1 if (amended or unbacked or missing) else 0


if __name__ == "__main__":
    sys.exit(main())
