#!/usr/bin/env python3
"""The Crown Ledger of Erathor — budget, markets, musters, and seasons.

A working model of the kingdom's money. The figures here are the same
ones set down in ``crown/treasury-and-finance.md``,
``crown/economy-and-trade.md`` and ``crown/military-of-erathor.md`` —
change a number in one place, change it in the others, and sign the
Chronicle. (Kharr's law: debts written, work finished.)

    python3 tools/crown_ledger.py                  # winter 412 FY dashboard
    python3 tools/crown_ledger.py budget --season Spring
    python3 tools/crown_ledger.py prices gullhaven
    python3 tools/crown_ledger.py trade emberwatch
    python3 tools/crown_ledger.py muster
    python3 tools/crown_ledger.py road             # the mountain road's lamps
    python3 tools/crown_ledger.py simulate 8 --seed 412

Money: 1 flame (gold) = 20 lanterns (silver) = 200 bits (copper).
All ledger sums below are in lanterns unless a name says otherwise.
Soldiers' cash pay excludes rations and quarters, which the Crown —
and the clans, towns and guilds — supply in kind.
"""

import argparse
import json
import random
import sys

# ---------------------------------------------------------------- money

BITS_PER_LANTERN = 10
LANTERNS_PER_FLAME = 20


def fmt(lanterns: float) -> str:
    """Render a lantern sum the way a counting-house clerk would."""
    sign = "-" if lanterns < 0 else ""
    bits = round(abs(lanterns) * BITS_PER_LANTERN)
    flames, rem = divmod(bits, LANTERNS_PER_FLAME * BITS_PER_LANTERN)
    whole, bit = divmod(rem, BITS_PER_LANTERN)
    parts = []
    if flames:
        parts.append(f"{flames:,} flame" + ("" if flames == 1 else "s"))
    if whole:
        parts.append(f"{whole:,} lantern" + ("" if whole == 1 else "s"))
    if bit or not parts:
        parts.append(f"{bit} bit" + ("" if bit == 1 else "s"))
    return sign + " + ".join(parts)


def lnum(lanterns: float) -> str:
    return f"{lanterns:,.0f}"


# ------------------------------------------------------------- the budget
# Annual sums in lanterns, 412 FY (the third year of the Dimming).
# "Received" matters: the Duke of the Ashen Marches disputes part of
# the Marches tax, and the Thornwood treaty is paid in kind.

REVENUE = [
    # (name, assessed for the year, received in 412 FY, note)
    ("Hearth-and-land tax, Crownlands direct", 84000, 84000,
     "paid largely in grain and kind at harvest"),
    ("Gullhaven customs and port dues", 36000, 36000,
     "one-twelfth on imports; officers can be reasoned with"),
    ("Mint seigniorage and Ironvein mining royalty", 21000, 21000,
     "the Stonebridge mint strikes Crown coin under Ironkin assay"),
    ("Lantern Road tolls and Stonebridge bridge toll", 19500, 19500,
     "the bridge toll is farmed by the Ironkin Council"),
    ("Guild charters, market tolls and assize fines", 13500, 13500,
     "charters older than the kingdom are hard to raise"),
    ("Marches land tax and ash-steel royalty", 12000, 9000,
     "3,000 disputed — the Duke holds it against a vacant throne"),
    ("Duskmere channel, reed-bed and boat dues", 6500, 6500,
     "Fenlings pay gladly in coin; the channels take some back"),
    ("Feast of First Light collections", 9000, 5000,
     "falling since the Dimming; was 9,000 before the lanterns died"),
    ("Thornwood treaty (valued in kind)", 3000, 3000,
     "timber rights and wardens' service, not coin — once, taxing "
     "the wood itself (Sable the Quiet, 62 FY) went worse"),
]

EXPENSES = [
    # (name, lanterns for the year, note)
    ("Road garrisons, town watches and the Lantern Watch", 46000,
     "cash payroll only; rations come from granaries and town stores"),
    ("Emberwatch subsidy — the wall, and the Legion's core", 41000,
     "Marshal Corvath is paid in full or the clans notice"),
    ("Ironkin debt service", 23000,
     "interest and principal on Therion I and II loans; Kharr forbids default"),
    ("Lantern Order grant — oil, lighters, double watches", 28000,
     "was 17,000 before the Dimming; fen oil and overtime now"),
    ("Granaries, roads, bridge and lantern-post upkeep", 15000,
     "a lantern-post unkept is a dark mile, and a dark mile is a rumour"),
    ("Harbour watch and the two Crown cogs at Gullhaven", 13000,
     "chain, signal lanterns, hulls; the Grey Gull was the Order's, not ours"),
    ("Court, Council, High Assize and the messengers", 11500,
     "the Regency runs on ink, horses and patience"),
    ("Muster retainers and the Free Companies", 9500,
     "season's contracts, paid only when actually sworn"),
    ("Diplomacy, Thornwood gifts and the far-shore inquiry", 3500,
     "small gifts, large meanings"),
]

SEASONS = ["Spring", "Summer", "Autumn", "Winter"]
# Share of the year's coin that actually moves in each season.
REVENUE_SHARE = {"Spring": 0.20, "Summer": 0.24, "Autumn": 0.36, "Winter": 0.20}
EXPENSE_SHARE = {"Spring": 0.24, "Summer": 0.24, "Autumn": 0.24, "Winter": 0.28}

OPENING_RESERVE = 24000  # lanterns in the strongbox, winter 412 FY
DIMMING_START = 409      # FY the lanterns began to die


def dimming_uplift(year: int, expense_name: str) -> float:
    """The Dimming's surcharge: only the Lantern Order's bill grows.

    The 412 FY figures in EXPENSES already carry three years of it
    (17,000 lanterns before the Dimming, 28,000 in the third winter).
    The surcharge below is what happens *after* 412 FY if no cure
    is found — the forecast a Treasurer shows a Council, grimly.
    """
    if expense_name.startswith("Lantern Order") and year > 412:
        return 1.0 + 0.12 * (year - 412)
    return 1.0


def season_rows(season: str, year: int = 412):
    """(income rows, expense rows) for one season, in lanterns."""
    income = [(name, received * REVENUE_SHARE[season])
              for name, _assessed, received, _note in REVENUE]
    spending = [(name, amount * EXPENSE_SHARE[season]
                 * dimming_uplift(year, name))
                for name, amount, _note in EXPENSES]
    return income, spending


def budget(season: str = "Winter", year: int = 412) -> dict:
    income, spending = season_rows(season, year)
    in_total = sum(v for _n, v in income)
    out_total = sum(v for _n, v in spending)
    return {"season": season, "year": year, "income": income,
            "expenses": spending, "income_total": in_total,
            "expense_total": out_total, "balance": in_total - out_total}


# --------------------------------------------------------------- markets

# Base prices in lanterns; a "unit" is whatever a shopkeeper means by it.
GOODS = [
    # (good, base price, unit)
    ("Rye loaf", 0.2, "loaf"),
    ("Pint of ale", 0.2, "pint"),
    ("Inn bed for the night", 2, "night"),
    ("Bowl of stew and bread", 0.4, "meal"),
    ("Sack of grain", 14, "sack"),
    ("Barrel of lamp-oil (fen-pressed)", 26, "barrel"),
    ("Keg of smithing nails", 8, "keg"),
    ("Steel longsword, plain", 120, "sword"),
    ("Healing poultice, Duskmere-made", 5, "poultice"),
    ("Healing draught (Body guild, Lv. 2)", 35, "draught"),
    ("Level-1 spell-component pouch", 30, "pouch"),
    ("Spellbook, first-year (used)", 90, "book"),
    ("Boat hire with Fenling guide", 6, "day"),
    ("Ferry crossing, Gullhaven pilot", 1, "crossing"),
    ("Riding horse, sound", 900, "horse"),
    ("Mule with pack-saddle", 400, "mule"),
    ("Ash-steel dagger", 60, "dagger"),
    ("Thornwood woodcraft cup (bring your own iron to trade)", 45, "cup"),
    ("Smoked fish, Tidewater", 0.6, "pair"),
    ("West goods — glass bead, far-shore make (rumoured origin)", 80, "bead"),
]

TOWNS = {
    "aurenhold": {
        "name": "Aurenhold", "tax_yield": 84000,
        "exports": ["court and guild services", "grain (re-exported)",
                    "horses", "clerical wards and blessings"],
        "imports": ["grain and ale from the Crownlands", "fen lamp-oil",
                    "Ironvein steel", "salt fish (by way of Gullhaven)"],
        "garrison": "Lantern Watch, 300; household knights, 120",
        "mods": {"Steel longsword, plain": 0.9, "Riding horse, sound": 0.85,
                 "Spellbook, first-year (used)": 0.8},
    },
    "gullhaven": {
        "name": "Gullhaven", "tax_yield": 36000,
        "exports": ["salt and smoked fish", "west goods (re-exported)",
                    "tanned leather", "pilots and honest-ish charts"],
        "imports": ["grain", "Ironvein iron by coast road", "timber",
                    "foreign luxuries, declared and otherwise"],
        "garrison": "Harbour watch and marines, 220; the harbour chain",
        "mods": {"Smoked fish, Tidewater": 0.5, "West goods — glass bead, far-shore make (rumoured origin)": 0.6,
                 "Sack of grain": 1.3, "Ferry crossing, Gullhaven pilot": 0.8},
    },
    "stonebridge": {
        "name": "Stonebridge", "tax_yield": 19500,
        "exports": ["Ironvein steel and tools", "coin from the mint",
                    "ropework", "mountain outfitting"],
        "imports": ["Crownlands grain for the Emberwatch convoys",
                    "fen oil", "ash-steel from the Marches (southbound)"],
        "garrison": "Bridge garrison, 180; Ironkin bridge guard, 80 (Council-paid)",
        "mods": {"Steel longsword, plain": 0.75, "Keg of smithing nails": 0.6,
                 "Ash-steel dagger": 1.4, "Sack of grain": 1.15},
    },
    "duskmere": {
        "name": "Duskmere", "tax_yield": 6500,
        "exports": ["fen lamp-oil", "reeds and reed-leather goods",
                    "poultices", "boats, and the guides to run them"],
        "imports": ["grain", "iron", "salt"],
        "garrison": "Channel wardens, 140 (Fenling boat-soldiers)",
        "mods": {"Barrel of lamp-oil (fen-pressed)": 0.7,
                 "Healing poultice, Duskmere-made": 0.6,
                 "Boat hire with Fenling guide": 0.7,
                 "Steel longsword, plain": 1.5},
    },
    "highspire": {
        "name": "Highspire (Spirefall)", "tax_yield": 2100,
        "exports": ["trained sorcerers (expensive)", "spell components",
                    "spellbooks and star-charts", "storm-lamp oil, when it is not stolen"],
        "imports": ["grain", "books in quantity", "boots, constantly"],
        "garrison": "Storm-lamp signal watch, 60; the Tower wardens (Conclave-paid)",
        "mods": {"Spellbook, first-year (used)": 0.7,
                 "Level-1 spell-component pouch": 0.7,
                 "Sack of grain": 1.5, "Inn bed for the night": 1.5},
    },
    "thornrest": {
        "name": "Thornrest", "tax_yield": 3000,
        "exports": ["woodcraft beyond price", "poison beyond purchase",
                    "dyes", "wardens' escort, by treaty"],
        "imports": ["Ironvein iron", "salt", "grain in lean years"],
        "garrison": "None of the Crown's. The Wardens keep their own wood.",
        "mods": {"Thornwood woodcraft cup (bring your own iron to trade)": 1.0,
                 "Steel longsword, plain": 2.0},
        "note": "Prices at Thornrest are set in courtesy and iron, not coin. "
                "The Ledger lists the treaty value only.",
    },
    "emberwatch": {
        "name": "Emberwatch", "tax_yield": 9000,
        "exports": ["ash-steel", "brimstone and ash-glass", "ash-goat cheese and wool",
                    "miners, legionaries, and very hard experience"],
        "imports": ["grain — everything rides the eight-day convoy",
                    "lamp-oil", "timber", "letters home"],
        "garrison": "Emberwatch Legion core, 900 (Marshal Una Corvath)",
        "mods": {"Ash-steel dagger": 0.7, "Sack of grain": 2.0,
                 "Barrel of lamp-oil (fen-pressed)": 1.8,
                 "Inn bed for the night": 1.5},
    },
}

# In winter the roads close, lamps burn more oil, and grain climbs.
SEASON_PRICE_MOD = {
    "Spring": {"Sack of grain": 1.1},
    "Summer": {},
    "Autumn": {"Sack of grain": 0.85, "Riding horse, sound": 0.9},
    "Winter": {"Sack of grain": 1.45, "Barrel of lamp-oil (fen-pressed)": 1.35,
               "Pint of ale": 1.5, "Riding horse, sound": 1.2},
}


def town_prices(key: str, season: str = "Winter"):
    town = TOWNS[key]
    rows = []
    for good, base, unit in GOODS:
        mod = town["mods"].get(good, 1.0) * SEASON_PRICE_MOD[season].get(good, 1.0)
        rows.append((good, base * mod, unit, mod))
    return town, rows


# --------------------------------------------------------------- musters

# (unit, station, strength, CASH pay per head per month in lanterns, commander)
# Rations, quarters and horse-keep are supplied in kind and excluded.
MUSTER = [
    ("Lantern Watch", "Aurenhold", 300, 4.0, "Captain Ysolde Mark"),
    ("Household knights and lances", "Aurenhold / Stonebridge road", 120, 12.0,
     "Ser Corwin Hale, Muster-Master"),
    ("Bridge garrison", "Stonebridge", 180, 3.5, "Bridge-warden Master Tolka Ironvein"),
    ("Harbour watch and marines", "Gullhaven", 220, 3.5, "Harbour-Master Ilsa Rook"),
    ("Channel wardens", "Duskmere", 140, 2.5, "Widow Fen's boat-companies, by charter"),
    ("Storm-lamp signal watch", "Highspire", 60, 3.0, "Road-keeper Perrin Ash's lamp-men"),
    ("Emberwatch Legion (core)", "Emberwatch", 900, 3.5, "Marshal Una Corvath"),
]

LEVIES = [
    ("Crownlands fyrd", "up to 3,000 for 30 days", "fed, not paid; harvest-safe muster only"),
    ("Ashen Clan levies", "1,200–1,800 when the halls muster", "paid — by whom is the whole argument"),
    ("Ironkin bridge guard", "80 at Stonebridge", "paid by the Ironkin Council, not the Crown"),
    ("Thornwood Wardens", "unnumbed, and not talkative about it",
     "treaty service — the wood defended, the kingdom visited"),
    ("Free Companies", "by the season, by the sword", "retained only when sworn; Kael Vane commands his own"),
]

SUPPLY = [
    ("Aurenhold granary", "4 months of bread grain"),
    ("Stonebridge granary", "3 months — the Emberwatch convoy's halfway house"),
    ("Emberwatch stores", "2 months; the eight-day convoy from the Crownlands is its lifeline"),
    ("Gullhaven salt stores", "salt for a season's fish; customs in kind"),
    ("Fen lamp-oil, kingdom reserve", "one winter at double watches — just"),
]


# ------------------------------------------------------ the mountain road
# Highspire to the Dragonspire Barrow and down the stair below it.
# Sixty-one lamps burn on the King's name and cost no coin (the price is
# the name, which is not the Ledger's to count). The sixty-second, set at
# the sixty-second step of the stair in Haymoon 412 FY by order of the
# summer Assize, burns fen oil honestly purchased — at the stair's rate,
# twice the Quarter's. Its oil is paid from the Lantern Order's grant
# (see EXPENSES): entered here, not added to the Crown's bill.
# See stories/tale-011-the-sixty-second-lamp.md.

ROAD_LAMPS_ON_NAME = 61           # lamps 1–61, fuel: the King's name
STAIR_LAMP = {
    "number": 62,
    "set_at": "the sixty-second step of the stair below the Barrow, west wall",
    "fuel": "fen oil, honestly purchased at Duskmere; no name to its wick",
    "lit": "412 FY, Haymoon, the fourth night — by flint",
    "barrel_weeks_in_quarter": 6,  # a barrel feeds a storm-lamp six weeks above
    "stair_rate": 2.0,             # below the sixty-first step it burns twice as fast
    "bought_at": "duskmere",       # at the press, summer rate (see GOODS, TOWNS)
    "porterage_per_barrel": 8,     # fen-boat, Crown cart up the Lantern Road, mule to the crest
    "first_purchase_barrels": 4,   # 72.8 lanterns + 32 porterage = 104.8
}
# The sixty-first entry in the temple book, minutes behind its lighter.
HOUR_BEHIND = [
    ("412 FY, third week of thaw", 60, "the name nearly spent"),
    ("412 FY, Haymoon, after the sixty-second lamp was lit", 45,
     "the first figure on the road in three years to move toward the lighter"),
]
# Perrin Ash's store at Highspire, entered late (Haymoon 412 FY).
HIGHSPIRE_STORE_SILENCE = {
    "summers": 3, "barrels_taken": 11,
    "paid": "31 lanterns of Therion I's striking — the old price, to the bit",
    "this_summer": "store full; nothing under the flagstone",
}


def stair_lamp_costs() -> dict:
    """Barrels and lanterns a year to keep the sixty-second lamp lit."""
    lamp = STAIR_LAMP
    weeks_per_barrel = lamp["barrel_weeks_in_quarter"] / lamp["stair_rate"]
    barrels = int(52 / weeks_per_barrel)
    _town, rows = town_prices(lamp["bought_at"], "Summer")
    price = next(p for g, p, _u, _m in rows if g.startswith("Barrel of lamp-oil"))
    per_barrel = price + lamp["porterage_per_barrel"]
    first = lamp["first_purchase_barrels"]
    return {"weeks_per_barrel": weeks_per_barrel, "barrels_a_year": barrels,
            "barrel_price": round(price, 1), "per_barrel_at_stair": round(per_barrel, 1),
            "lanterns_a_year": round(barrels * per_barrel, 1),
            "first_purchase": round(first * price, 1),
            "first_porterage": first * lamp["porterage_per_barrel"]}


# ------------------------------------------------------------- simulate

# Chance events, rolled each season. Amounts in lanterns.
EVENTS = [
    (0.12, "customs windfall at Gullhaven — a rich foreign hull", 3000),
    (0.12, "a grain convoy is late and eats its escort's fees", -2000),
    (0.08, "the Duke 'advances' clan pay — and means it as a gift", 0),  # political, handled in text
    (0.10, "extra relighting: a whole street has gone dark", -1500),
    (0.08, "a toll-farm renegotiated upward at Stonebridge", 1500),
    (0.08, "lamp-oil taken from store, paid for in very old coin", 0),
]


def simulate(seasons: int, seed: int, year: int = 412, start_season: str = "Winter"):
    rng = random.Random(seed)
    reserve = float(OPENING_RESERVE)
    idx = SEASONS.index(start_season)
    log = []
    total_events = []
    for step in range(seasons):
        season = SEASONS[idx % 4]
        yr = year + (SEASONS.index(start_season) + step) // 4
        b = budget(season, yr)
        reserve += b["balance"]
        notes = []
        for chance, text, amount in EVENTS:
            if rng.random() < chance:
                reserve += amount
                total_events.append((f"{yr} FY {season}", text, amount))
                if amount:
                    notes.append(f"{text} ({fmt(amount)})")
                else:
                    notes.append(text)
        warnings = []
        if reserve < 0:
            warnings.append("THE STRONGBOX IS EMPTY — pay delayed; Kharr's interest compounds")
        elif reserve < 10000:
            warnings.append("strongbox thin — under two months of pay")
        log.append({"year": yr, "season": season, "income": b["income_total"],
                    "expenses": b["expense_total"], "balance": b["balance"],
                    "reserve": reserve, "notes": notes, "warnings": warnings})
        idx += 1
    return log, total_events


# ------------------------------------------------------------------ cli

def print_budget(season: str, year: int) -> None:
    b = budget(season, year)
    print(f"THE CROWN LEDGER — {season} {year} FY (the Dimming, year {year - DIMMING_START})")
    print("=" * 72)
    print("\nRECEIVED:")
    for name, v in b["income"]:
        print(f"  {name:<52} {lnum(v):>10} lanterns")
    print(f"  {'Season income':<52} {lnum(b['income_total']):>10}")
    print("\nSPENT:")
    for name, v in b["expenses"]:
        print(f"  {name:<52} {lnum(v):>10} lanterns")
    print(f"  {'Season spending':<52} {lnum(b['expense_total']):>10}")
    print(f"\nSeason balance: {fmt(b['balance']) if b['balance'] >= 0 else '-' + fmt(-b['balance'])}")
    annual_in = sum(r[2] for r in REVENUE)
    annual_out = sum(a * dimming_uplift(year, n) for n, a, _t in EXPENSES)
    print(f"Year received: {lnum(annual_in)} lanterns ({fmt(annual_in)})")
    print(f"Year spent:    {lnum(annual_out)} lanterns ({fmt(annual_out)})")
    print(f"Strongbox at winter's start: {lnum(OPENING_RESERVE)} lanterns "
          f"({fmt(OPENING_RESERVE)}) — under two months of the year's spending.")
    disputed = sum(a - r for _n, a, r, _t in REVENUE)
    if disputed:
        print(f"Note: {lnum(disputed)} lanterns assessed but not received this year "
              f"— 3,000 of it the Marches' withheld tax, the rest fallen Feast collections.")


def print_prices(key: str, season: str) -> None:
    town, rows = town_prices(key, season)
    tag = "winter rates — grain and oil dear" if season == "Winter" else f"{season} rates"
    print(f"MARKET PRICES — {town['name']}, {season} ({tag})")
    print("=" * 72)
    for good, price, unit, mod in rows:
        tag2 = "" if mod == 1.0 else f"  (×{mod:.2f})"
        print(f"  {good:<58} {fmt(price):>26} per {unit}{tag2}")
    if "note" in town:
        print(f"\nNote: {town['note']}")


def print_trade(key: str) -> None:
    town = TOWNS[key]
    print(f"TRADE & LEVIES — {town['name']}")
    print("=" * 72)
    print("Exports:  " + "; ".join(town["exports"]))
    print("Imports:  " + "; ".join(town["imports"]))
    print(f"Garrison: {town['garrison']}")
    print(f"Contributes to the Crown: {fmt(town['tax_yield'])} a year "
          f"({lnum(town['tax_yield'])} lanterns, the town's assessed share)")


def print_muster() -> None:
    print("THE HOST OF ERATHOR — 412 FY (cash pay only; rations and quarters in kind)")
    print("=" * 72)
    total_heads = 0
    total_month = 0.0
    for unit, station, strength, pay, commander in MUSTER:
        month = strength * pay
        total_heads += strength
        total_month += month
        print(f"  {unit:<34} {strength:>4} at {station:<28} "
              f"{fmt(month)}/month — {commander}")
    print(f"\nPaid core of the Crown: {total_heads:,} soldiers, "
          f"{fmt(total_month)} a month in cash ({fmt(total_month * 12)} a year)")
    print("Unpaid or otherwise-paid strength:")
    for name, strength, terms in LEVIES:
        print(f"  {name:<28} {strength:<42} {terms}")
    print("\nStores:")
    for place, store in SUPPLY:
        print(f"  {place:<32} {store}")


def print_road() -> None:
    c = stair_lamp_costs()
    grant = next(a for n, a, _t in EXPENSES if n.startswith("Lantern Order"))
    print("THE MOUNTAIN ROAD — Highspire to the Barrow, and one step past the line")
    print("=" * 72)
    print(f"  Lamps 1–{ROAD_LAMPS_ON_NAME:<3} on the King's name — no oil, no coin; "
          "the price is the name")
    print(f"  Lamp {STAIR_LAMP['number']}      {STAIR_LAMP['fuel']}")
    print(f"              set at {STAIR_LAMP['set_at']}")
    print(f"              lit {STAIR_LAMP['lit']}")
    print(f"\n  Stair rate: ×{STAIR_LAMP['stair_rate']:.0f} — a barrel lasts "
          f"{c['weeks_per_barrel']:.0f} weeks below the line "
          f"({STAIR_LAMP['barrel_weeks_in_quarter']} in the Quarter)")
    print(f"  Oil at the press: {fmt(c['barrel_price'])} a barrel; at the stair, "
          f"with porterage: {fmt(c['per_barrel_at_stair'])}")
    print(f"  First purchase: {STAIR_LAMP['first_purchase_barrels']} barrels, "
          f"{c['first_purchase']:,.1f} lanterns at the press + "
          f"{c['first_porterage']:,} porterage = "
          f"{c['first_purchase'] + c['first_porterage']:,.1f} lanterns")
    print(f"  A year's keeping: {c['barrels_a_year']} barrels, "
          f"{c['lanterns_a_year']:,.1f} lanterns ({fmt(c['lanterns_a_year'])}) — "
          f"{100 * c['lanterns_a_year'] / grant:.1f}% of the Order's grant")
    print("\n  The sixty-first entry, behind its lighter:")
    for when, minutes, note in HOUR_BEHIND:
        print(f"    {when:<56} {minutes:>3} min — {note}")
    s = HIGHSPIRE_STORE_SILENCE
    print(f"\n  Highspire store, entered late: {s['barrels_taken']} barrels in "
          f"{s['summers']} summers, paid in {s['paid']}; this summer: {s['this_summer']}.")


def print_dashboard() -> None:
    print_budget("Winter", 412)
    print("\n" + "=" * 72)
    print_muster()
    print("\nRun `prices <town>` for a market, `trade <town>` for a town's "
          "exports, `road` for the mountain road's lamps, or `simulate N` to turn the seasons. Towns: "
          + ", ".join(TOWNS))


def print_simulation(seasons: int, seed: int, write_path=None) -> None:
    log, events = simulate(seasons, seed)
    print(f"CHRONICLE OF THE STRONGBOX — {seasons} seasons from winter 412 FY (seed {seed})")
    print("Treat what follows as a forecast the bards may argue with, not as canon.")
    print("=" * 72)
    for row in log:
        print(f"{row['year']} FY {row['season']:<7} in {lnum(row['income']):>8} | "
              f"out {lnum(row['expenses']):>8} | strongbox {fmt(row['reserve'])}")
        for note in row["notes"]:
            print(f"    · {note}")
        for warn in row["warnings"]:
            print(f"    ⚠ {warn}")
    if write_path:
        payload = {"seed": seed, "opening_reserve": OPENING_RESERVE,
                   "seasons": log, "events": events}
        with open(write_path, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
        print(f"\nLedger written to {write_path} — enter it in the Chronicle by hand.")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="The Crown Ledger of Erathor: budget, prices, muster, simulate.")
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser("budget", help="one season's accounts")
    p.add_argument("--season", choices=SEASONS, default="Winter")
    p.add_argument("--year", type=int, default=412)

    p = sub.add_parser("prices", help="market prices in a town")
    p.add_argument("town", choices=sorted(TOWNS))
    p.add_argument("--season", choices=SEASONS, default="Winter")

    p = sub.add_parser("trade", help="a town's exports, imports and garrison")
    p.add_argument("town", choices=sorted(TOWNS))

    sub.add_parser("muster", help="the Host of Erathor, with payroll")

    sub.add_parser("road", help="the mountain road's lamps, and the oil below the line")

    p = sub.add_parser("simulate", help="turn the seasons and watch the strongbox")
    p.add_argument("seasons", type=int, nargs="?", default=8)
    p.add_argument("--seed", type=int, default=412)
    p.add_argument("--write", metavar="PATH", default=None,
                   help="also write the forecast as JSON to PATH")

    args = parser.parse_args(argv)
    if args.cmd == "budget":
        print_budget(args.season, args.year)
    elif args.cmd == "prices":
        print_prices(args.town, args.season)
    elif args.cmd == "trade":
        print_trade(args.town)
    elif args.cmd == "muster":
        print_muster()
    elif args.cmd == "road":
        print_road()
    elif args.cmd == "simulate":
        print_simulation(args.seasons, args.seed, args.write)
    else:
        print_dashboard()
    return 0


if __name__ == "__main__":
    sys.exit(main())
