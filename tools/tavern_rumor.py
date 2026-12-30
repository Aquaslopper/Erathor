#!/usr/bin/env python3
"""Tavern rumour & quest generator for Erathor.

Roll a rumour to pin on the tavern board, or a full quest hook to
hand to a bard (or a party of adventurers).

    python3 tools/tavern_rumor.py            # one rumour
    python3 tools/tavern_rumor.py --quest    # a quest hook
    python3 tools/tavern_rumor.py -n 3 --seed 412
"""

import argparse
import random

PLACES = [
    "the Lantern Quarter of Aurenhold", "Gullhaven harbour",
    "the bridge at Stonebridge", "a Duskmere channel that wasn't there on Tuesday",
    "the Hollow Tower at Highspire", "the Emberdeep mines",
    "Thornrest's outer path", "the Barrow of the Lantern Knights",
    "a waystation on the Lantern Road", "the Sunken Temple's stair",
    "the west breakwater at Gullhaven",
    "the mountain road above Highspire", "the cairn at the Barrow's mouth",
    "a counting-house at a quay they call the Hollow",
]

PEOPLE = [
    "a lantern-lighter's apprentice", "a ferryman named Captain Sef",
    "a Fenling boat-guide", "a retired knight who won't finish his sentences",
    "a cleric of Mora who lies to marshes for a living",
    "an Ironkin smith who collects other people's secrets",
    "a student at Highspire on her final term (possibly)",
    "a Warden who has stopped filing reports",
    "a smuggler who insists the word is 'freight consultant'",
    "Mother Sella's moth-ledger keeper",
    "an overdue lantern-keeper of the River Steps",
    "a road-keeper who has stopped filing reports",
    "a keeper of the moth-ledgers with an honest count and no nerve left",
]

TROUBLES = [
    "a lantern that relit itself, once, at the wrong moment",
    "a door in the harbour that has started making sounds at slack water",
    "a mine-cart that arrived full with nobody pushing",
    "a name being written in the temple book by a hand no one owns",
    "a Feast flame that left Aurenhold lit and arrived dark",
    "channels in the marsh rearranging themselves overnight",
    "a golem in the Ruins of Kharum that has changed its patrol — by one step",
    "a door-handle that grows heavier the further it is carried from the sea",
    "lantern-moths vanishing from exactly one street, in order",
    "a top floor of the Hollow Tower that exists this year and didn't last",
    "a cog out of the west that is overdue, and a harbour lamp that burned without oil",
]

TWISTS = [
    "and everyone who saw it agrees on everything except what it means.",
    "and the Crown's official position is that it is 'delayed'.",
    "and the last person to investigate now keeps perfect ledgers of absences.",
    "and somebody has already offered to pay for it — quietly, in Ashen Marches coin.",
    "and the thing wants something. They always want something.",
    "and the Order has sealed the street. The seals are part of the puzzle.",
    "and a child saw it first, which is how these things always start.",
    "and the rumour is spreading downhill faster than any cart.",
    "and the far shore, if it is a shore, has heard of us.",
]

GOODS = [
    "a Vael door-handle, still wet", "the expedition book of the Lantern Knights",
    "one unlit Feast lantern", "a moth-ledger with tonight's page already filled",
    "a dragon-gold banner cloth, folded once along the mountain",
    "a guardian golem's patrol route, timed to the minute",
    "a child's lantern that has not gone out since spring",
    "a temple book written in two hands",
    "a lantern of the Lantern Quarter whose oil is long spent and whose wick still burns",
]


def rumour(rng: random.Random) -> str:
    return (f"Heard at {rng.choice(PLACES)}: {rng.choice(PEOPLE)} reports "
            f"{rng.choice(TROUBLES)} — {rng.choice(TWISTS)}")


def quest(rng: random.Random) -> str:
    person, trouble = rng.choice(PEOPLE), rng.choice(TROUBLES)
    return "\n".join([
        f"QUEST HOOK — {rng.choice(PLACES)}",
        f"  Who:    {person}",
        f"  Trouble: {trouble}",
        f"  Carrying: {rng.choice(GOODS)} — handle with care.",
        f"  Twist:  {rng.choice(TWISTS)}",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-n", type=int, default=1, help="rumours to roll (default 1)")
    parser.add_argument("--quest", action="store_true", help="roll a quest hook instead")
    parser.add_argument("--seed", type=int, default=None, help="fix the dice (try 412)")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    for i in range(max(1, args.n)):
        print(quest(rng) if args.quest else rumour(rng))
        if args.n > 1:
            print()


if __name__ == "__main__":
    main()
