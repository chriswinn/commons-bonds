# Kickoff: step 3 of the cases-first build, a sketch ledger for every case

**Status:** APPROVED to run by the author 2026-12-03 (ruling 68: "run the rest of the cases, but create a
prompt to run them in a fresh session"). No work under it has started.
**Internal.** Addressed to the next Claude session. Report only: nothing is applied to the Technical Appendix,
the engines, the figure ledger or any chapter. Nothing is sent to anyone.

**Parent plan:** `tools/workstream-handoffs/cases-first-appendix-build-kickoff_2026-12-03.md`, step 3. Its
rules all apply. This file adds what step 2 taught.

## What to read first, in this order

1. `CLAUDE.md`, `STATE.md`, the newest session handoff.
2. The core: `tools/audits/slim-core_seven-concepts_assembled-for-set-ruling_2026-12-02.html`.
3. The five pilot ledgers: `tools/audits/pilot-ledgers_five-cases_step-2_2026-12-03_PROPOSED.md`. Part 1 is
   the template. Parts 2 to 6 are worked examples. Part 7 holds the questions and what he has ruled.
4. The case inventory: `tools/audits/case-inventory_cases-first-build_2026-12-03.md` (99 rows; sections A to G
   and observations 1 to 35).
5. Rulings 57 to 68 at the end of
   `tools/audits/framework-core-sentences_economic-translation_2026-11-29_PROPOSED.md`.

## The job

For every case in the inventory, a sketch ledger: the cost lines; who bears each; which party's act causes
each, and when; what was set against it and by whom; whether the bearer agreed (three tests); which lines can
be filled from the figure ledger or a filed source and which stay open; and which side of the reading date
each line falls on. **No new figures.** A sketch names where a figure would come from. It does not compute one.

Then one table. Cases down the side. Across the top: the taker; the seven concepts; the six choices; the
bookkeeping rules of the template. Each cell gets a mark and a reason of one line.

## The marks

The parent plan gives three: *handled*, *handled with an open line*, *fails*. Step 2 showed a fourth is
needed, and the author corrected the session for calling too much a break:

- **Handled.**
- **Handled with an open line.**
- **Needs a convention.** The core gives the right answer once a point it does not state is written down.
  This is not a failure. His example: a cost caused by one act is reserved as a single sum, because "the
  whole" can be a whole act of taking and not only a whole commons.
- **Fails.** Only where the core's wording gives an answer the case cannot bear, or gives none.

Under the parent plan, a case that fails is a finding and is brought to him. Do not patch the core. Do not
bend a case to fit.

## Conventions to use, and which of them are ruled

State these at the top of the report so he can see what each cell rests on.

| Convention | Standing |
|---|---|
| A sum the taker has set aside counts as set aside even where the bearer has not accepted it. The row reads "set aside, not accepted". It counts only against its own cost and is not the bearer's agreement. | **Ruled** (ruling 67) |
| What is owed after the fact is called restitution, as in concept 7. | **Ruled** (ruling 68) |
| A government's agreement is shown and is not counted as its people's. | **Ruled** (ruling 36) |
| Each cost is sorted by the date of the act that causes it. Holding is an act; a continuing act is split at the reading date. | **Ruled** (ruling 23) |
| "The whole" can be a whole act of taking. A cost caused by one act is reserved as a single sum at that act. | His remark, not ruled. Use it, and mark each cell that rests on it |
| Who owes a cost that arises further down the chain. | **Open** (question 2). Read every such line as ruled (the party whose act causes it) and print beside it who made the act possible and what they gained. Mark the cell "depends on question 2" |
| A row whose unknown is a payment is named and left out of the floor. | **Open** (question 4). Provisional |
| Whether "someone bears it" includes people who never use the place. | **Open** (question 5). Mark each cell that rests on it |
| Whether rent "saved" means what was deposited or what the savings are worth now. | **Open** (question 6). Mark each cell that rests on it |
| A death is entered as a count. No money figure is entered. | Provisional; a question for step 4 |
| Where repair was done, the cost of the repair is the line's figure. | Provisional; a question for step 4 |

## How to group the 99 rows

Many rows are parts of one case, or a case named in one sentence. Sketch at the level of the case.

- **A full sketch** for each case that the appendix or a chapter works: the appendix's six; the walkthroughs
  that are not parts of another case (the commute, 2008, the Butler pacemaker, opioids); the chapter cases
  with a taker, a bearer and a cost (among them the rockfish, the menhaden, the runoff, Tangier, the Niger
  Delta, Mexico and the spill, the Exxon Valdez, Social Security, the pension shift, Sweden in 1992, the
  helium reserve, cobalt, the carbon charges, Giza, the Qin). Fold a part into its case and say so (Robert
  Bailey, the towns, the children and the politics and speed lines belong to McDowell).
- **A short sketch,** three or four lines, for the thought experiments and the built illustrations, each
  labelled. Invented numbers are allowed there if each is labelled as invented (ruling 64). None is needed.
- **One line** for a case that is only named, saying what would have to be sourced before it could be
  sketched.
- **The five pilots** are done. Carry their marks into the table. Update the Black Hills column for ruling 67
  and the crew's for his correction; the pilot file already shows both.

Before the table is final, check that every one of the 99 row IDs appears in it or is named as folded into
another row. A script should do the check.

## Rules carried from the first two steps

- The main session does the work. The sub-agent exception (ruling 61) covers locating and quoting cases
  only, and step 1 is finished.
- A real case is filled only from the canonical figure ledger or a source read and filed. The rulings of
  2026-11-27 and 11-28 are recorded and unapplied; use the ruled form and say so on the line. Observation 32
  of the inventory lists passages no ledger should draw on.
- Chapters 6 to 9 on main are the old versions, and the November drafts were written before the core.
  Neither is ratified. A sketch follows the facts, not either version's framing.
- Sources can be fetched and read directly from the session with `curl`. Read at the source, quote word for
  word, and file an extract in `research/citations/`. Nothing factual is created. Step 3 does not need new
  sources; if one is read, file it.
- Named living people: the consent policy. Private family passages are not restated (inventory rows C1-4
  and C10-3). The Black Hills stays structure only, with no figure entered by a ledger.
- With every recommendation, say what the formula audit of 2026-11-28 recommended, and that it predates the
  slim core.
- One item at a time when a question is put to him. Record a ruling only when he gives one. When a reply
  could mean two things, ask.
- One session at a time. If the work outgrows one session, stop at a clean point (the sketches for sections A
  to F, then section G and the table), write the handoff, and say so. Do not thin the later cases to finish.

## What to deliver

- `tools/audits/sketch-ledgers_all-cases_step-3_<date>_PROPOSED.md`, with a printable copy
  (`tools/scripts/render-md-print-copy.sh <file> --landscape`; the .pdf is git-ignored, so send it to him).
- The table, and under it: every cell marked *fails*, each as a question for him; every cell marked *needs a
  convention*, gathered into one list of conventions to write; and the cases recorded as ones the framework
  does not reach.
- A proposed set of cases for the full ledgers of step 5, and a draft kickoff for the measurement study of
  step 4, both for his approval (the parent plan's decision 3).
- The handoff, the STATE.md line, and the three closing lines.

## What he decides after it

One ruling on each failure, one at a time. The set of cases for full ledgers. The kickoff for the study.
Questions 2 to 6 from the pilot ledgers are still open and can be answered before, during or after.

**Not yet ruled, and not blocking:** that the case list is complete; the 23 added tags; the rest of Part 1 of
the register of working rules.

**Paste line:** "Read CLAUDE.md, STATE.md, the newest session handoff and
tools/workstream-handoffs/cases-first-step-3_sketch-ledgers_kickoff_2026-12-03.md. Do step 3: a sketch ledger
for every case in the inventory, and the table. Report only."
