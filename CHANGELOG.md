# 📜 The Royal Chronicle of Edits

*In this kingdom, the history of the world and the history of this
archive are the same document. Each entry below is a change to the
world itself, dated by the year of its acceptance.*

---

## The Third Age — [Unreleased]

### 412 FY — *The Dimming deepens*

- The Archive opens. [`index.html`](index.html), the Interactive
  Atlas & Codex, is raised so travellers may walk the kingdom.
- The first rumour generator is placed in the Gullhaven tavern
  ([`tools/tavern_rumor.py`](tools/tavern_rumor.py)).
- **Stories** — Tale II, *What the Second Hand Writes Next*, is told:
  the temple book begins the return road, and writes one name.
  See [`stories/tale-002-the-second-hand.md`](stories/tale-002-the-second-hand.md).
- **The far shore** — Tale III, *The Grey Gull*, is told: a keeper of the
  River Steps lanterns sails west from Gullhaven with a lantern of the
  Lantern Quarter, to ask whether any flame across the western sea will
  not die. See [`stories/tale-003-the-grey-gull.md`](stories/tale-003-the-grey-gull.md).
- The far kingdom of **Alderich**, the overdue *Grey Gull*, **Avran of
  Aurenhold**, and the Far Lantern are entered into the Canon Sheet, the
  Atlas, the rolls of notable figures, and the artifacts; a new rumour is
  pinned at the Gull & Anchor, and the Atlas & Codex gains the far shore.
- **Stories** — Tale IV, *The First Lantern Up*, is told: the temple book
  walks the sixty-one lamps of the mountain road upward, an hour ahead of
  the lighters; the road is found kept by **Brenna Marlow**, paid for with
  the King's name; the expedition book is recovered from the cairn at the
  Barrow's mouth, and the Barrow's mouth is found to open on a stair going
  down and west. See
  [`stories/tale-004-the-first-lantern-up.md`](stories/tale-004-the-first-lantern-up.md).
- **Lore** — *The name in the wick* is set down in
  [`lore/magic.md`](lore/magic.md): a lamp may burn on a spoken name of the
  blood royal, and a name is spent, not borrowed.
- **Geography** — the mountain road is counted as sixty-one lamps, and the
  entrance of the Dragonspire Barrow is mapped at last
  ([`geography/dungeons-and-ruins.md`](geography/dungeons-and-ruins.md)).
- **People** — **Perrin Ash**, **Sister Ivett**, and **Cleric Oren
  Tallow** take their rows in the rolls; **Brenna Marlow** is named keeper
  of the road.
- **The watch on the far shore** — a stranger was paid for the
  moth-ledgers' figures and counted every dark street of Aurenhold before
  sailing on the winter tide. Three new rumours are pinned to the board,
  and one old one — *the book writes the road* — is at last marked
  **Confirmed**.
- **Tidying** — the Canon Sheet's dates are reconciled with the Chronicle
  (the Ashen War of 87 FY and the second Emberhost rising of 325 FY had
  been written as one).
- **The codex learns to count itself** — a machine-readable layer is
  raised in [`data/`](data/README.md): towns, economy, military,
  people, spells, creatures, factions, quests and rumours,
  *generated* from the Ledger tool and the scrolls by
  [`tools/build_codex_data.py`](tools/build_codex_data.py) (the rival
  kingdom keeps such figures by hand; Erathor computes them, and
  `--check` proves they are fresh). The Atlas gains search across
  the whole kingdom, a market-price explorer fed by the data, and a
  tavern rumour-roller in the browser.
- **Intelligence** — the freight consultant's cipher is decoded in
  part ([`lore/the-far-shore-dossier.md`](lore/the-far-shore-dossier.md)):
  Stormhaven, the Hollow Quay counting-house, Kerrin of the Quays,
  the Nightscale, the Grey Lamp of Tobin — and the news that the far
  shore's count of *our* dark streets predates the road up, the
  Crown Ledger, and the Toll Loan. Their picture is stale; the Order
  means to keep it so. **Stories** — Tale VI, *The Cipher of the
  Grey Gull*, is told. See
  [`stories/tale-006-the-cipher-of-the-grey-gull.md`](stories/tale-006-the-cipher-of-the-grey-gull.md).
- **The Far-Shore Tales open** — a second numbering, kept apart from
  the Tales of the Dimming, for the crossing and the other kingdom.
  **[ I ] — The Ink-Hand** is told: the Nightscale ink-hand walks the
  Lantern Road with Maren's lamp tally and the far shore's updated
  count of Erathor; the Order's count is honest again, and the temple
  book answers the first question before it is asked — *it burns on a
  name; the name is not yours.* See
  [`stories/tale-fs-001-the-ink-hand.md`](stories/tale-fs-001-the-ink-hand.md).
- **Far-Shore [ II ]** — *The Keeper in the Door* is told: the
  ink-hand reaches the Hollow Quay with his name spent into the
  Hand's silence; the Nightscale cannot sell the asking of the far
  lantern, Erathor having answered first. Maren matches her tally
  to Erathor's honest figures, cuts the first west notch, and
  tallies the keeper in the door — Avran of Aurenhold, keeper of
  the Far Lantern since Stillmoon — under it; Kerrin enters the
  Hand owing one lamp, payable west. See
  [`stories/tale-fs-002-the-keeper-in-the-door.md`](stories/tale-fs-002-the-keeper-in-the-door.md).
- **The Atlas is repainted as a kingdom** — the Interactive Atlas &
  Codex is rebuilt: a generated plate of Aurenhold under the First
  Flame for the hero, a crest of sun and lantern, a state-of-the-
  kingdom strip (strongbox, Host, the sixty-one lamps, the overdue
  *Grey Gull*), a compass rose and living lantern-road on the map,
  pinned-notice quest slips, plates of the Lantern Quarter, the
  *Grey Gull* west-bound and Emberwatch at its volcano, and a new
  **Far Shore** section for Alderich — the counting-house lamp, the
  Hollow Quay, Mirrormere. ([`index.html`](index.html),
  [`assets/`](assets/)) *Four paintings were commissioned for this
  work; no more. The Scribe counts such things.*
- **The Atlas is raised to the web.** The Interactive Atlas & Codex is
  served from this repo by GitHub Pages at
  [aquaslopper.github.io/Erathor](https://aquaslopper.github.io/Erathor/),
  and the README now presents the live kingdom.
- **The kingdom is filled in** — the Crown drawer is raised
  ([`crown/`](crown/README.md)): **Economy & Trade** (coin, prices,
  guilds, the three great flows), **Treasury & Finance** (the Crown
  Ledger for 412 FY: 197,500 lanterns received, 190,500 spent, a
  24,000-lantern strongbox and a winter deficit), **the Military of
  Erathor** (the Host's paid core of 1,920, levies, the Emberwatch
  convoy, signal lanterns), and **Politics, Law & Succession** (the
  Regency Council, the Council of Charters, Duke Cassian's case for
  the High Assize, five laws in one kingdom). A working model of all
  four is placed in the archives ([`tools/crown_ledger.py`](tools/crown_ledger.py):
  `budget`, `prices`, `trade`, `muster`, `simulate`).
- **Stories** — Tale V, *The Ledger of Lamps*, is told: the Council
  of the Ledger sits on Palace Hill, refuses the lantern tax, signs
  the Ironkin Toll Loan, doubles the Emberwatch convoy, and the
  temple book enters a lamp as *owed*. See
  [`stories/tale-005-the-ledger-of-lamps.md`](stories/tale-005-the-ledger-of-lamps.md).
- **People** — **Petra Vale** (Keeper of the Crown Ledger), **Ser
  Corwin Hale** (Muster-Master), **Mabs Till** (Guildspeaker) and
  **Ledger-Assessor Karga Ironvein** take their rows; the garrisons,
  tolls and exports of every town are entered in
  [`geography/towns.md`](geography/towns.md); six new Crown quests
  are pinned to the board and three new rumours to the tavern wall.
- **Alderich turns — Thawmoon 413.** The far kingdom asks the Far
  Lantern its first question aloud (*"A name"*), seals the **Ward
  of the True Word** (no name spent under Aldur's Rune; western
  wording filed as attributed foreign speech), shuts the
  moth-ledger channel at the Gull & Anchor, posts a western watch,
  and sends an unciphered open letter west. Erathor is **alerted
  by watch**: [`tools/far_shore_watch.py`](tools/far_shore_watch.py)
  records the Alderich head last answered and lights a bell
  (locally, and weekly in
  [`.github/workflows/far-shore-watch.yml`](.github/workflows/far-shore-watch.yml))
  when Alderich turns again.
- **Stories** — Tale VIII, *The Hour Behind*, is told: the
  sixty-first lamp's entry runs an hour behind its lighter for the
  first time, the sixty-second page stands with no fuel entered
  under it, and the Flame-and-name inquiry reaffirms Prince Rowan
  under the court's protection. See
  [`stories/tale-008-the-hour-behind.md`](stories/tale-008-the-hour-behind.md).
- **Far-Shore [ III ]** — *The Open Letter* is told: the *Grey Gull*
  comes home masterless to Gullhaven; the letter is read aloud at
  the Gull & Anchor and pinned beside the board *East shore — grey
  flames*; Erathor answers figures-only for the far tally, doctrine
  attributed — and finds margin glosses writing themselves into
  walking copies of the moth-ledgers. See
  [`stories/tale-fs-003-the-open-letter.md`](stories/tale-fs-003-the-open-letter.md).
- **Intelligence & law** — the Far-Shore Dossier gains its Thawmoon
  413 addendum; the Canon Sheet, *Magic* and *Gods and Faiths*
  enter Alderich's named gods and bound-name law as attributed
  foreign speech; Crown politics records the Ward, the shut
  channel and the expiring name without moving the Assize an inch.
- **People, places, board** — Ysolde Mark, Tola Renwick and Joss
  Marrow take their rows; Mira's handle, the Kharum golem and the
  Fenling clay crowns are pinned as rumours 25–27 beside the
  letter (24) and the hour behind (28); three new quests (30–32)
  are posted to the board.
- **Stories** — Tale VII, *The Assize of the Unlit Lamp*, is told:
  the High Assize sits at its first spring term without being
  summoned, Duke Cassian's vacancy petition is entered and left
  unproven, the Regency stands under law, Prince Rowan is placed
  under the court's protection, and three inquiries — return or
  death, sealed succession papers, and Flame-and-name — are ordered
  before the first Assize of summer. See
  [`stories/tale-007-the-assize-of-the-unlit-lamp.md`](stories/tale-007-the-assize-of-the-unlit-lamp.md).

### 412 FY, Bloommoon — *The summer Assize, and the account of the road*

- **Alderich's Seedmoon 413 turn arrives, and Erathor answers it.**
  The far shore's reply — the **Assay of the Two Tables** (weighed
  twice, entered once; figures travel, sentences attributed; the
  copy-ward; what is found written is entered, not erased), the
  **register of the Hollow Quay** (a creditor's ledger of Erathor's
  turns, with a bell that fails when we turn), the **quest scroll to
  walk the stair** beneath the Barrow, and a **fourth dossier**
  reporting three of its sealed copies come home glossed — is read at
  Gullhaven and carried to the Assize. Erathor answers in two packets
  plus a roll, one moon after the turn their register named, **with
  the reason entered**: the answer was the court's judgement, and a
  court cannot be hurried by a register. See
  [`stories/tale-fs-004-the-account-of-the-road.md`](stories/tale-fs-004-the-account-of-the-road.md).
- **Stories** — Tale IX, *The Road Below*, is told: the High Assize
  sits its first summer term and judges the three inquiries. The King
  remains **delayed** and the inquiry stands open until the stair
  below the Barrow is walked lower; the sealed succession papers stay
  sealed under the court's own seal and the Regency commission
  continues; and Flame-and-name affirms that a name is spent, not
  borrowed, **orders the sixty-second lamp built on fen oil with no
  name to its wick**, and orders the **Roll of Unclaimed Hands** kept
  in the Temple of Aurel. See
  [`stories/tale-009-the-road-below.md`](stories/tale-009-the-road-below.md).
- **The counted walk.** The head of the stair below the Barrow is
  counted and walked, in daylight, by three sworn before the court on
  an oil-fed lamp with no name: **one hundred and eight steps** to the
  first landing, the stair running down and west, the **air changing
  at the sixty-first step**, the flame leaning west below it,
  **sixty-one cut marks complete and a sixty-second begun** on the
  landing's wall in no clerk's hand, a **clay tree-and-crown carried
  up out of the stair's water** (older than the Fenling practice on
  our western shore — found, not taught), and a **shadow that does not
  move when the lamp moves**. Nothing is taken from the head of the
  stair except figures.
- **The finding on the two hands.** The Assize answers the far
  shore's question: the hand at Aurenhold is the temple book's own
  steadier hand — not Brenna Marlow's, whatever the far shore's cipher
  called it — the hand at the Hollow Quay is **Avran of Aurenhold's**,
  and the two are two hands who have learned the same account, each
  writing in the wording of the book it keeps. Whether the hand at
  Aurenhold is only the book, or whether something at the foot of the
  stair is teaching both alphabets, is left *Unresolved*.
- **The Roll of Unclaimed Hands** — a new Crown instrument, ordered by
  the Assize and kept by Sister Ivett in the Temple of Aurel under the
  court's seal at both ends: every line found in a copy that leaves a
  room is entered with the copy, the line and the grammar it was
  written in, marked *unclaimed*. No margin is scraped; no gloss is
  sold. Eight entries stand on it in two grammars, three of them
  written in a foreign Rune behind unbroken seals. The instrument that
  checks it is [`tools/second_hand_roll.py`](tools/second_hand_roll.py),
  with its state in [`tools/second_hand_roll.json`](tools/second_hand_roll.json)
  and its bell in
  [`.github/workflows/second-hand-roll.yml`](.github/workflows/second-hand-roll.yml).
- **The far-shore watch stands down.** The watch is updated to record
  Alderich's Seedmoon 413 head (`ea38fa7`) as the turn answered, in
  [`tools/far_shore_watch.json`](tools/far_shore_watch.json); the
  bell will light again only when Alderich turns once more.
- **The weighing, on Erathor's beam.** The far shore's figures are
  weighed against our own instruments and entered mark by mark:
  Maren's grey-flame tally and Marrow's coast count **agreed** (the
  same weeks, in the same order, as our moth-ledgers' count of
  absences); the ash-field observations and the twice-weighed
  Embervein spearheads **unweighed** (no beam for their Mournlands, no
  Embervein iron on our shore); **1,800 Crowns bound in the Rune of
  Aldur agreed** — our debt at the Eastern Ford since Fademoon and
  their three names in the Thornwood, the same number, the same Rune,
  two books, unpaid and standing. Nothing was refused.
- **People, places, board** — Judge **Liora Vey**, Clerk **Saren
  Voss** and lampwright **Rook Hali** take their rows; the Dragonspire
  Barrow's stair is mapped to its first landing in
  [`geography/dungeons-and-ruins.md`](geography/dungeons-and-ruins.md);
  the Assize's judgement is set down in
  [`crown/politics-law-and-succession.md`](crown/politics-law-and-succession.md);
  the Canon Sheet, the Far-Shore Dossier and the Chronicle take the
  new dates and the new instruments; five new rumours (29–33) are
  pinned to the tavern wall; the spring Assize and the three
  inquiries are carried to the board's Completed list, three new
  quests (33–35) are posted, and the old ones are advanced.

---

## v1.0.0 — The Founding of the Archive *(412 FY)*

*The kingdom is founded in scrolls.*

- **Lore** — the making of the world, the gods and their faiths, the
  schools of magic, and the peoples of Erathor are set down.
- **Geography** — the Atlas, the capital Aurenhold, six towns, and
  six dungeons & ruins are mapped.
- **People** — the Royal House and its crisis of succession, the
  guilds and factions, and the first notable figures are recorded.
- **Magic & Bestiary** — the spell schools, five great artifacts,
  and eight creatures are entered into the Codex.
- **Stories** — Tale I, *The Last Lantern of Aurenhold*, is told.
- **The Tavern** — the Quest Board and Rumours are pinned up for
  future bards.

*Signed: the First Chronicler, in the year the lanterns began to fail.*
