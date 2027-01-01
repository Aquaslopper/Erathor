# ⚔️ ERATHOR

> *A fantasy kingdom in the classic style — knights, clerics, sorcerers,
> elementals, ancient ruins, haunted dungeons, and a throne that is not
> yet secure. Built in the open, one scroll at a time.*
>
> Rival Kingdom: https://github.com/Aquaslopper/Alderich

🌐 **The kingdom is live.** Open the Interactive Atlas & Codex in your
browser at **[aquaslopper.github.io/Erathor](https://aquaslopper.github.io/Erathor/)**
— served from this repo by GitHub Pages.

**Erathor is not just a place in this repo. This repo *is* Erathor.**

Its files are the Royal Archives. Its history is the Royal Chronicle.
Its issues are notices pinned to the tavern board. Its pull requests are
scrolls carried to the Royal Scribe by travelling bards. Every commit,
told, map, and rumour adds a brick to the kingdom.

Welcome, traveller — mind your manners in the temple, and never trust a
lantern that has gone out.

---

## 🗺️ How to explore the kingdom

| Door | What you will find |
|---|---|
| 🌍 [`index.html`](index.html) · 🌐 [Live Atlas](https://aquaslopper.github.io/Erathor/) | The **Interactive Atlas & Codex** — open it in a browser or online for a map, towns, and the codex |
| 📖 [`lore/`](lore/) | How the world was made, its gods, its magic, its peoples |
| 🏰 [`geography/`](geography/) | The kingdom, its capital, its towns, its dungeons |
| 👑 [`people/`](people/) | The troubled Royal House, guilds & factions, notable figures |
| 🏛️ [`crown/`](crown/) | **How the kingdom runs** — economy & trade, the Treasury Ledger, the Host, politics, law & succession. With a working model in [`tools/crown_ledger.py`](tools/crown_ledger.py) |
| 🔮 [`magic/`](magic/) | Spell schools, spells, and cursed artifacts |
| 🐉 [`bestiary/`](bestiary/) | Creatures of the wild, the deep, and the Below |
| 📜 [`stories/`](stories/) | The **Chronicle** and the tales of Erathor, in order |
| 🍺 [`tavern/`](tavern/) | Open quests and unresolved rumours — *your* way in |
| 🎲 [`tools/`](tools/) | A tavern-rumour & quest generator for bards and game masters |
| 🗂️ [`data/`](data/README.md) | The machine-readable codex — towns, economy, people, spells, quests & rumours as JSON, *generated* from the scrolls and the Ledger (never hand-edited) |

**New here? Take this path:**

1. Read [`stories/tale-001-the-last-lantern.md`](stories/tale-001-the-last-lantern.md) — 10 minutes, the heart of the present mystery.
2. Read [`stories/tale-002-the-second-hand.md`](stories/tale-002-the-second-hand.md) — what the second hand writes next.
3. Read [`stories/tale-003-the-grey-gull.md`](stories/tale-003-the-grey-gull.md) — the lantern-keeper who sailed west.
4. Read [`stories/tale-004-the-first-lantern-up.md`](stories/tale-004-the-first-lantern-up.md) — the road up the mountain, the lamps that burn on a name, and the stair below the last dragon.
5. Read [`stories/tale-007-the-assize-of-the-unlit-lamp.md`](stories/tale-007-the-assize-of-the-unlit-lamp.md) and [`stories/tale-fs-003-the-open-letter.md`](stories/tale-fs-003-the-open-letter.md) — the Assize sits, the sixty-first lamp falls an hour behind, and Alderich answers across the sea in an open letter.
6. Read [`stories/tale-011-the-sixty-second-lamp.md`](stories/tale-011-the-sixty-second-lamp.md) and [`stories/tale-fs-005-the-reply-box.md`](stories/tale-fs-005-the-reply-box.md) — the lamp the book drew is lit on oil below the line, the book writes a receipt, and the far shore's new Press is read aloud whole at Gullhaven and answered in its own reply box.
7. Open the [Atlas](https://aquaslopper.github.io/Erathor/) (or [`index.html`](index.html)) and click the towns on the map.
8. Read [`crown/README.md`](crown/README.md) — how the kingdom is fed, paid, defended and argued over — and run `python3 tools/crown_ledger.py`.
9. Glance at the [Quest Board](tavern/quest-board.md) and pick a hook of your own.

---

## 🔥 The present crisis: *The Dimming*

Three years ago King **Therion II** rode to the Dragonspire Barrow and
never returned. In Aurenhold, the sacred Lanterns of the streets —
lit from the First Flame by the Lantern Order — have begun to die,
one by one, though no wind can reach them.

The Queen-Regent rules for a child prince. A duke in the Ashen
Marches says the throne stands empty. Sorcerers say the ley-lines
are sick. Clerics say the Flame is abandoning the city.

No one agrees on the cure. That disagreement is the story.

And beyond the western sea, a rumour of another kingdom — and a
lantern-keeper sailing west to ask whether any flame there will not
die. *See [Tale III](stories/tale-003-the-grey-gull.md).* A ledger on
each shore has begun to keep the other's lamps, and someone across the
water has been paying for a count of our dark streets. *See
[Tale IV](stories/tale-004-the-first-lantern-up.md).*

Alderich has now answered in the open: its King asked the Far
Lantern what it wants and heard *"A name"*; its Justiciar sealed a
Ward shutting Erathor's wording out of its law and taking figures
only across the sea; and the *Grey Gull* came home without her
master. Erathor answered the same way — figures for their tally,
our sentences attributed as ours — because the kingdoms serve
different gods, and that is a law on both shores. *See Far-Shore
[ III ](stories/tale-fs-003-the-open-letter.md).*

Alderich has since answered in kind: an **Assay of the Two Tables**
weighing our figures on its own beam, a copy-ward over every copy
that leaves its counting-rooms, a register of Erathor's turns, and a
quest scroll to walk the stair down and west beneath the Dragonspire
Barrow. Erathor's answer — in Bloommoon, one moon after the turn
their register named, with the reason entered — is the **summer
Assize's judgement** (Tale IX, *The Road Below*: the three inquiries
judged, the sixty-second lamp ordered built on fen oil with no name to
its wick, the Roll of Unclaimed Hands ordered kept) and Far-Shore
[ IV ], *The Account of the Road*: the far shore's figures weighed on
Erathor's beam, the finding on the two hands, and the count of the
stair's head. And in the green moon the far shore made its quietest
move: it amended its own **sealed scripture** — a brotherhood oath
inside the seal, a true-gods rule beside it, its own law against
editing the Core struck in the same week — and then, before Erathor's
answer could arrive, renewed the brotherhood in the open, named and
rolled. Erathor's answer is not a counter-oath: **the Axeonwardens**
(Tale X, and the charter scroll
[`people/the-axeonwardens.md`](people/the-axeonwardens.md)) — the true
and honest guild, protector of the Axeon, chartered by no crown,
holding no lever, selling nothing, sworn to no god, and open to any
hand of any shore that keeps the three vows. Its **Axeon Roll** keeps
both shores' claims entered as found — the far shore's renewal
*included* — and its **Seal Watch**
([`tools/axe_seal_watch.py`](tools/axe_seal_watch.py)) rings when
either shore's Core is amended. The far-shore watch
([`tools/far_shore_watch.py`](tools/far_shore_watch.py)) rings when
Alderich turns again; the roll
([`tools/second_hand_roll.py`](tools/second_hand_roll.py)) keeps every
line found in a copy that leaves a room, entered and not erased.

In **Haymoon** the lamp the book drew was lit at last — **Tale XI**,
*The Sixty-Second Lamp*: set at the sixty-second step of the stair
below the Barrow, fed on fen oil with no name to its wick, at twice the
Quarter's rate. The sixty-first lamp, an hour behind since the thaw,
is now **three-quarters of an hour behind** — the first figure on the
road in three years to move toward the lighter — and under the fuel
entry the book wrote a receipt: *Received in oil.* The shadow on the
stair has gone down one step. And the far shore began printing its own
news: the **True Word Press**, whose First Broadsheet came west
written for a hostile reader. Gullhaven read it aloud whole, pinned it
unstruck, and answered in its own reply box (**Far-Shore [ V ]**, *The
Reply Box*) — the stale figure corrected by count, a misquoted law
sent whole, the guild's charter sent east for their beam, and
Erathor's own debts printed beneath in the same ink. The Crown Ledger
now keeps a road account: `python3 tools/crown_ledger.py road`.

---

## 🏛️ How this repo *lives* as a world

| GitHub thing | In Erathor |
|---|---|
| **Commits** | Entries in the [Royal Chronicle](CHANGELOG.md) — dated, signed, permanent |
| **Issues** | Notices on the [Tavern Quest Board](tavern/quest-board.md) |
| **Pull requests** | Scrolls delivered to the Royal Scribe (see [`.github/pull_request_template.md`](.github/pull_request_template.md)) |
| **Releases / tags** | A new **Age** begins: `v1.0` *The Founding of the Archive*, and so on |
| **Contributors** | Bards entered in the [Hall of Bards](hall-of-bards.md) |
| **Branches** | Roads not yet taken — *what if* the duke marched on Aurenhold? |
| **The file tree** | The kingdom itself: every town, guild, dungeon, and tale in its place |

A file is not finished when it is written. A town gains a new NPC when
a tale needs one. A dungeon is only "mapped" once someone survives it
in a story. The world grows the way a real chronicle grows: unevenly,
by many hands, with rumours that contradict each other.

---

## ✍️ Add to the kingdom

You do not need to ask the Crown's permission. Read
[`CONTRIBUTING.md`](CONTRIBUTING.md) — the short version: put the right
scroll in the right drawer, sign the Chronicle, and do not contradict
established canon unless you mark it clearly as *legend*.

Beginners: the [Quest Board](tavern/quest-board.md) has gentle first
tasks (“invent a tavern rumour”, “name a shop in Gullhaven”) that take
five minutes and last forever.

---

## 🗺️ The future of Erathor *(roads not yet built)*

Ideas waiting for a bard, a game-master, or a builder:

- **Interactive fiction** — a playable text adventure / visual novel
  set in Aurenhold during the Dimming, built from these files
- **A full Atlas site** — the [`index.html`](index.html) Codex grows
  into a browsable kingdom map with every town, dungeon, and tale
- **A classic-style RPG ruleset** — classes, spell guilds, and dungeon
  crawling in the spirit of the old west-coast computer epics
- **Generators** — more tools like the rumour generator: tavern names,
  dungeon rooms, dragon hoards, cursed artifacts *(the Crown Ledger
  — budget, markets, musters and seasons — is built:
  [`tools/crown_ledger.py`](tools/crown_ledger.py))*
- **An anthology** — many voices, one kingdom: every contributor a
  traveller with a tale to tell by lantern-light
- **The far shore** — the kingdom of Alderich across the western sea,
  and the road between; the *Grey Gull* is home masterless and Avran
  stays keeper of the joint-custody Far Lantern, their open letter
  is pinned at the Gull & Anchor, the far shore's quest to walk the
  stair beneath the Barrow is answered with our count of its head, and
  the margin glosses in our walking copies are entered on the roll
  rather than erased *(the far-shore watch is built:
  [`tools/far_shore_watch.py`](tools/far_shore_watch.py); the roll of
  unclaimed hands: [`tools/second_hand_roll.py`](tools/second_hand_roll.py))*

The throne is empty. The map is unfinished. The lanterns are going out.

*Come and help us keep them lit.*

— *The Royal Scribe, Aurenhold, 412th Year after the Founding*
