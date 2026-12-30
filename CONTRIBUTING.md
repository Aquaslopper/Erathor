# 🍺 Contributing to Erathor — *A Guide for Travelling Bards*

Erathor grows by many hands. You do not need to be a great writer to
add to it — you need one good idea, placed in the right drawer.

## Where does my scroll belong?

| I am adding… | Put it in… |
|---|---|
| A story, chapter, or short tale | `stories/` — number it (`tale-002-…`), and announce it in `stories/chronicle.md` |
| A town, region, or dungeon | `geography/` |
| A person, family, guild, or faction | `people/` |
| A creature | `bestiary/creatures.md` (add a section) |
| A spell or artifact | `magic/spells-and-artifacts.md` |
| A god, rite, or piece of history | `lore/` |
| Economy, treasury, military, politics or law | `crown/` — and if you add a number, add it to `tools/crown_ledger.py` too, so the books still balance |
| The machine-readable codex (`data/*.json`) | **Generated — never hand-edit.** Change the scrolls / the Ledger tool, then run `python3 tools/build_codex_data.py` (see [`data/README.md`](data/README.md)) |
| A rumour | `tavern/rumors.md` — mark it *Unresolved* to invite contradiction |
| A quest others can take up | `tavern/quest-board.md` |
| A generator or tool | `tools/` — plain Python, no dependencies |
| Watch the rival kingdom | `tools/far_shore_watch.py` — run `--check` (or `--local <alderich-clone>`) before you write across the sea; when it lights, Alderich has turned since the head recorded in `tools/far_shore_watch.json`. Answer the turn in a scroll, then `--update` |

New towns and people are welcome as their own files, following the
shape of an existing town in [`geography/towns.md`](geography/towns.md).

## The three laws of canon

1. **Check the canon sheet first** — spellings, dates, gods, and place
   names are gathered in [`lore/canon.md`](lore/canon.md), so the
   kingdom stays one kingdom.
2. **You may contradict a rumour, never a fact — unless you mark it
   *legend*.** Rumours are allowed to be wrong. History is not.
3. **Leave a thread for the next bard.** End a tale with a door
   ajar: an unnamed figure, an unopened barrow, a lantern that
   relights. Sign the [Chronicle](stories/chronicle.md) with what you
   added, and (if you like) add yourself to the
   [Hall of Bards](hall-of-bards.md).

## The practical road

1. Pick a quest from the [Quest Board](tavern/quest-board.md), or pin
   your own idea to it as an **issue**.
2. Make a branch, add your scroll, update the Chronicle entry.
3. Open a **pull request** — the template there is the form the Royal
   Scribe expects. Plain, clear writing beats grand writing.
4. When the Scribe accepts it, the commit enters the Chronicle forever.

## Style notes

- Classic high fantasy: clear prose, a little archaism, no slang from
  the modern world, no jokes that break the spell.
- Magic has a **price** (see [`lore/magic.md`](lore/magic.md)). Power
  without cost makes dull stories.
- Every artifact wants something. Every god asks something. Every
  dungeon remembers someone.
- Length is your choice. A rumour can be two lines. A tale can be
  twenty pages. Both are honoured in the Hall.
