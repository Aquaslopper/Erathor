#!/usr/bin/env python3
"""Keep the far-shore watch — be alerted when Alderich turns.

Erathor and Alderich are kept in step by scrolls carried across
the western sea, and a turn in one kingdom is a debt in the
other: a question asked at the Hollow Quay, a ward sealed at
Alderhelm, a dossier compiled from our own columns. This watch
records the head of Alderich's ``main`` branch that Erathor last
answered (``tools/far_shore_watch.json``) and compares it with
Alderich's head now — from a local clone when a keeper has one,
otherwise from the GitHub API. Plain Python, no dependencies,
like every tool in the archive.

    python3 tools/far_shore_watch.py                 # report only
    python3 tools/far_shore_watch.py --check         # exit 1 on a new turn
    python3 tools/far_shore_watch.py --local ../Alderich
    python3 tools/far_shore_watch.py --update        # record the head answered

After answering a new turn in a tale, run ``--update`` (with the
scrolls that answer it named in the state file) so the watch
stands down. Until then ``--check`` fails — that failure *is*
the bell. The weekly GitHub workflow runs ``--check`` for the
same reason.
"""

import argparse
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = ROOT / "tools" / "far_shore_watch.json"
DEFAULT_REPO = "Aquaslopper/Alderich"
API = "https://api.github.com/repos/{repo}/commits/main"


def load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict) -> None:
    path.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")


def head_from_local(clone: Path) -> dict:
    """HEAD of a local Alderich clone: sha, subject, date."""
    sha = subprocess.run(
        ["git", "-C", str(clone), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=True).stdout.strip()
    subject, date = subprocess.run(
        ["git", "-C", str(clone), "log", "-1", "--format=%s%x00%aI"],
        capture_output=True, text=True, check=True).stdout.strip().split("\x00")
    return {"sha": sha, "subject": subject, "date": date}


def commits_between(clone: Path, since: str, until: str) -> list:
    """Subjects of ``since~..until`` if `since` is reachable, else []."""
    probe = subprocess.run(
        ["git", "-C", str(clone), "merge-base", "--is-ancestor",
         since, until], capture_output=True)
    if probe.returncode != 0:
        return []
    out = subprocess.run(
        ["git", "-C", str(clone), "log", "--reverse",
         "--format=%h %s", f"{since}..{until}"],
        capture_output=True, text=True, check=True).stdout
    return [line for line in out.splitlines() if line.strip()]


def head_from_github(repo: str) -> dict:
    """HEAD of `repo`@main via the GitHub API (no token needed)."""
    req = urllib.request.Request(
        API.format(repo=repo),
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "ErathorFarShoreWatch"})
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310
        data = json.loads(resp.read().decode("utf-8"))
    commit = data["commit"]
    return {
        "sha": data["sha"],
        "subject": commit["message"].splitlines()[0] if commit["message"] else "",
        "date": commit["author"]["date"],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=DEFAULT_REPO,
                    help=f"rival repo to watch (default {DEFAULT_REPO})")
    ap.add_argument("--local", type=Path,
                    help="compare against a local clone instead of the API")
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE,
                    help="watch state file (default tools/far_shore_watch.json)")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if Alderich has turned since the state file")
    ap.add_argument("--update", action="store_true",
                    help="record the current head as the turn Erathor answered")
    ap.add_argument("--answered", action="append", default=[],
                    metavar="SCROLL",
                    help="scroll answering the turn; repeatable, kept in state")
    args = ap.parse_args()

    state = load_state(args.state)
    seen_sha = state.get("last_seen_sha", "")
    try:
        current = (head_from_local(args.local) if args.local
                   else head_from_github(args.repo))
    except Exception as exc:  # a watch that cannot see must say so
        print(f"FAR-SHORE WATCH BLIND: could not read {args.repo} head: {exc}")
        return 2

    print(f"far-shore watch: {args.repo}")
    print(f"  answered head : {seen_sha[:7]}  "
          f"{state.get('last_seen_subject', '')}")
    print(f"  alderich head : {current['sha'][:7]}  {current['subject']}")
    print(f"  alderich date : {current['date']}")

    if current["sha"] == seen_sha:
        print("UP TO DATE — the last turn of Alderich stands answered "
              "in Erathor.")
        if args.update:
            print("(already recorded; nothing to update)")
        return 0

    print()
    print("🔭 NEW TURN IN ALDERICH — the far-shore watch is lit.")
    print("   Erathor has not answered this turn yet. Read it, answer")
    print("   it in a scroll, then stand the watch down with --update.")
    if args.local:
        for line in commits_between(args.local, seen_sha, current["sha"]):
            print(f"   {line}")
    if args.check:
        return 1
    if not args.update:
        return 1

    state.update({
        "last_seen_sha": current["sha"],
        "last_seen_subject": current["subject"],
        "last_seen_date": current["date"],
    })
    if args.answered:
        state["answered_in"] = args.answered
    save_state(args.state, state)
    print(f"watch stood down: recorded {current['sha'][:7]} in {args.state}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
