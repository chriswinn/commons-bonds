# Step 3 of the cases-first build: a sketch ledger for every case, and the table

**Status:** PROPOSED 2026-12-03. Internal. A report. Nothing here is applied to the Technical Appendix, the
engines, the figure ledger or any chapter, and nothing is sent to anyone.

**What was asked.** The step 3 kickoff
(`tools/workstream-handoffs/cases-first-step-3_sketch-ledgers_kickoff_2026-12-03.md`, approved by ruling 68): a
sketch ledger for every case in the inventory, and one table that sets the cases against the taker, the seven
concepts, the six choices and the bookkeeping rules of the pilot template.

**Which side of the line this file is on (ruling 66).** It is built from the core of 2026-12-02 and the
rulings since, so it is on the current side as a proposal; it joins the current list only if he approves it.
The facts of each case are mined from quarry: the Technical Appendix v2.0.1, the chapters on main and the
November drafts. Where a chapter or the appendix states the framework, this file does not follow it. No
current review of this file exists yet. (The kickoff's line about the formula audit was replaced by ruling 66
in the parent plan; this file follows the parent plan.)

**What a reader should take from it.** The ledger's plain mechanics held in almost every case: who caused a
cost, who bears it, who paid, and whether anyone agreed. **There is one failure, and it is carried from the
pilot: the Black Hills under concept 6** (two cells: the concept and its choice). No new failure was found.
What the 99 rows did show is a list of points the core does not state, each of which decides a cell somewhere.
**The four that matter most:**

1. **The core never says what a commons is.** Concept 1 names a ton, a barrel, an hour and a year of a life.
   Eight cases in the table draw on none of these in any plain way (2008, the pension shift, Social Security,
   Sweden's banks, crowdfunding and others). Whether the ledger reaches them turns on one definition.
2. **Where the hour is the unit, the core does not say what the hour's own line is,** or whether a wage is set
   against it. Fourteen cases wait on it, among them the book's opening case (the colleague on a visa) and
   its closing figures.
3. **A cost caused by the repair or the restraint of a taking** (the transplant drugs, the moratorium years,
   the closed oyster grounds). Choice 4 can be read to charge it to whoever did the repairing, which no case
   could bear. A sentence on what "causes" means would settle it.
4. **Whether "paid toward a cost" is judged by what a payment is levied on or by where the money goes.**
   Carbon taxes paid to a treasury, compensation captured on the way, and a buyer's premium that stops at the
   seller all turn on it.

**By column** (part 4d). Choices 3 and 5 held in every case that reached them, and concept 5 in all but the
crew's. Concept 3 held in 41 cases of 44. The pressure is elsewhere: on choice 4 (22 cells wait on a
convention), on what the unit and the commons are (concepts 1 and 2 and the template's first column), and on
the single price year, which no case with figures could meet.

There is also a finding about the figure ledger, set out in part 7: **its three derived McDowell rows cannot
stand under the core,** for the same reasons its Norway row cannot.

**Added the same day, after the author read the summary** (his instruction: look for issues common to more
than one case before ruling case by case; search for sources; and consider whether the framework should state
a position). Part 6 is recast as five questions that run across the cases. Part 12 reports a first sourcing
pass. Part 13 puts the scope-note question to him as its own item. Parts 1 to 5 and 7 to 11 are as first
written.

**Figures.** This file computes none. A real case is filled only from the canonical figure ledger or a source
read and filed (ruling 64); a figure is repeated here only to say which line it would fill. Where a ruling of
2026-11-27 or 11-28 is recorded and unapplied, the ruled form is used and the line says so. No new source was
read for the sketches themselves; the sources read afterward are in part 12.

**How to re-run the checks.** The table in part 4 is built by
`tools/audits/sketch-ledgers_step-3_table-build-and-id-check_2026-12-03.py`, which also checks that every one
of the 99 inventory IDs is a row of the table, is named as folded into a row, or is listed as named only.

---

## 1. How the 99 rows were grouped

- **Sixty rows of the table.** Forty-two cases with a taker, a bearer and a cost get a full sketch (part 3.1).
  Eighteen thought experiments, illustrations and types get a short sketch (part 3.2).
- **Twenty-three rows are folded into another row,** because they are a part of that case or its worked form.
  Each is named in the sketch it joins and listed in part 3.4.
- **Sixteen rows are named only.** Each has one line saying what would have to be sourced or supplied before
  it could be sketched (part 3.3).
- **The five pilots are not redone.** Their ledgers are in
  `tools/audits/pilot-ledgers_five-cases_step-2_2026-12-03_PROPOSED.md`. Their marks are carried into the
  table, with the Black Hills read under ruling 67 and the crew under his correction.

The reading date of every sketch is 2026-12-03.

## 2. The marks, and what each cell rests on

**The marks.** *Handled.* *Open line:* handled, with a line left open. *Needs a convention:* the core gives
the right answer once a point it does not state is written down. *Fails:* the core's wording gives an answer
the case cannot bear, or gives none. A dash means the case does not reach that column.

A cell marked *needs a convention* names the convention in square brackets. The same tag is used wherever
the same point decides a cell, so that part 4 can gather them.

**Standing of each convention.** The first group is from the kickoff. The second is what this step adds.

| Tag | The convention | Standing |
|---|---|---|
| (in words) | A sum the taker has set aside counts as set aside even where the bearer has not accepted it; shown as "set aside, not accepted"; counts only against its own cost; not the bearer's agreement | **Ruled** (ruling 67). A cell resting on it is marked handled |
| (in words) | What is owed after the fact is called restitution | **Ruled** (ruling 68) |
| (in words) | A government's agreement is shown and is not counted as its people's. With it, from the same ruling: agreement is personal and cannot be given for another | **Ruled** (ruling 36). A cell resting on it is marked handled |
| (in words) | Each cost is sorted by the date of the act that causes it. Holding is an act; a continuing act is split at the reading date | **Ruled** (ruling 23). A cell resting on it is marked handled |
| whole act | "The whole" can be a whole act of taking. A cost caused by one act is reserved, or read, as a single sum at that act | His remark, not ruled. Used, and marked |
| question 2 | Who owes a cost that arises further down the chain. Read as ruled (the party whose act causes it), with the parties who made the act possible, and what they gained, shown beside | **Open** |
| question 4 | A row whose unknown is a payment is named and left out of the floor | **Open.** Provisional |
| question 5 | Whether "someone bears it" includes people who never use the place | **Open** |
| question 6 | Whether rent "saved" means what was deposited or what the savings are worth now | **Open** |
| who may say | Who may say that a loss cannot be priced; how a return in kind is shown | **Not ruled** (left open under ruling 67) |
| risk | Whether a risk is covered at its expected value or in full; when a reserve may be released | **Open** (beneath question 3) |
| a death as a count | A death is entered as a count, with no money figure | Provisional; for step 4 |
| repair as the figure | Where repair was done, the cost of the repair is the line's figure | Provisional; for step 4 |
| carry forward | Every figure at the reading date, in one price year. The rule for carrying an old cost or an old payment forward | **To build** (ruling 58) |
| per unit | How a cost or a payment recorded for a whole industry, a whole country or many years is brought to one unit | **To build** (the per-unit rule) |
| **commons** | What counts as a commons | **New.** The core does not say |
| **the hour** | Where the unit is an hour or a year of a life: what the line for the unit itself is, and whether a wage is set against it | **New** |
| **sink** | Using a commons to carry waste away is a taking, and the unit is the unit of the product that sheds the waste | **New.** Ruling 10 already works this way for carbon; it is not written down |
| **later self** | Whether "someone else" in concept 2 includes the taker's own later self | **New** |
| **shared cause** | How one cost is shared among several takers, and what is charged when part of the cause is natural or unknown | **New.** Noted with ruling 26 ("count once; how shared") |
| **candidate** | A state for a line whose cause is not settled: a candidate under concept 2, neither open nor zero | **New.** A fifth state for the template |
| **the remedy** | A cost caused by the repair or restraint of a taking is charged to the taking that made it necessary | **New** |
| **toward** | What a payment was toward: judged by what it is levied on, by where the money goes, or by what the payer says. Covers money that stops on the way, a tax paid to a treasury, a penalty paid to the bearers, and a sum paid for several purposes at once | **New.** He named "what a payment was toward" among the definitions needed |
| **a levy** | Whether a party required by statute to fund the debts of takers that are gone pays as the taker | **New.** Stop 12 (unapplied) answers no for the black-lung tax; the taker's definition can be read the other way |
| **own rule** | Whether a vote, or a rule the bearers made for agreeing together, counts as each bearer's agreement | **New.** Listed for the sorting list with ruling 36; bears on ruling 35 |
| **open by choice** | A line may be left open by choice where a figure could be had; the line says so | **New.** A state for the template |
| **no amount** | What a reserve is when every figure is open | **New** (the seabed pilot, finding 2); for step 4 |
| **no holder** | A source that keeps causing cost with no one holding it: an act done, or a continuing act | **New.** Flagged with ruling 23 |
| **roles** | One party in several roles is charged for its own acts and shown for the rest | **New** (the Norway pilot, finding 6) |
| **who judges** | Who judges what is "too large to bear" in concept 6's rule | **New.** Noted in the referee test (R11) |

---

## 3. The sketches

**How to read a sketch.** *Fill* says where a figure would come from, or which state the line is in:
*filled* (a figure is on the figure ledger or in a filed source), *open, pending a source*, *open for good*,
*open by choice*, *candidate* (the cause is not settled, so concept 2 has not yet admitted the line), or
*zero*. *Side* is the side of the reading date: *back* (the act is done), *ahead* (the act is still to come),
or *split* (a continuing act). Agreement is read on concept 3's three tests: at the table, could see the cost,
free to refuse.

### 3.1 Full sketches

#### A1. McDowell County coal

*Folds in:* W1 (the black lung line), C2-1 (Robert Bailey), C2-2 (the emptied towns), C2-3 (the children who
left), C8-1 (the politics and speed lines), H3 (the abandoned mine draining acid), H4 (dust breathed, illness
later), N11 (the Isle de Jean Charles benchmark), N12 (a firm that sheds its debts in bankruptcy).

**Kind:** real. **Unit:** a ton of McDowell coal. **Look back:** the mining, by the recorded production of
1883 to 1995 (the ruled form, stop 11a, unapplied; the case's years are to be stated once), and the burning of
what was mined. **Split:** the holding of unreclaimed mine land, by whoever holds it now.

**The takers, by their own acts.** The companies that mined, many of them gone. (The drafts name three coal companies bankrupt between 2014
and 2016; whether they mined in this county is not on file.) Whoever handled and shipped the coal (see H1). Whoever burned it: "steel mills and power
plants" in the drafts' words. **Shown and not charged:** buyers of the steel and the power; the governments
that licensed the mining; coal companies operating today, which pay the black-lung tax (see the first point
below).

| # | The cost | Who bears it | Act, date, taker | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| M1 | Black lung among miners | Miners and their households; then the public, through the trust fund | Employing men in the dust; the mining companies | By the companies directly: open (the appendix's table does not count what operators paid to their own miners). By others: the trust fund, fed by a tax on coal sold today and by Treasury loans, part of them forgiven | None shown. The miners struck and organized for the law of 1969 | The payments are filled and national: the program's payouts through 2009 and the fund's debt (figure ledger, in the ruled wording of stops 12a to 12c). The cost of the illness itself: open | Back; still arriving |
| M2 | Illness among neighbors of the mines; bills moved to Medicare and Medicaid | Residents; the public | The mining | Nothing found | None | Open, pending a source (no source is named for either) | Back |
| M3 | Acid drainage, buried streams, unreclaimed land | People downstream | The mining; then holding the land | **Set aside ahead, by the companies:** reclamation bonds. The one real reserve in the case | None | Open for the county: the cost and the bond figures on file are for the coalfields as a whole | Split |
| M4 | Carbon from burning the coal | People everywhere, now and later | **Burning; the burner** (ruling 10) | What burners have paid for carbon: open | None | Filled per ton from the figure ledger (the emission factor and the EPA's 2023 figure) | Back; still arriving |
| M5 | The towns after the work left | Those who stayed; public programs | The causes on file are machines and one company winding down | Public programs, as evidence that the public carries a cost | None | **Candidate.** Not shown to be a cost the taking causes | Back |
| M6 | The children who left | The families and the county that raised them | Their leaving | Nothing | None | Candidate. A gain to other places is not by that fact a cost | Back |
| M7 | The politics that kept the bill unwritten; the speed of the taking | Not named | Spending to shape the rules; the rate of mining | Nothing | None | Candidate. Chapter 8's entries are the author's own | Back |
| M8 | Robert Bailey: one miner inside M1 | He and his household. His employer went bankrupt and the debt "moved onto a federal fund" | As M1. He died of a cancer brought on "in part" by the drugs that kept his transplanted lungs alive | The federal fund, in his employer's place | None | **Open by choice:** "I will not turn him into a number" | Back |

**Beside the rows.** *What was gained:* no figure on file; the 1960 price and the 2024 field price (stop 11b)
are prices, not gains. *Measures that sit across several lines and are not lines themselves:* the gap in life
expectancy (the ruled form, stop 4: men, 2010); the drug-death rate, which belongs to W7. *The floor:* not
established. No line has a sourced cost and a sourced cover that belong to the same party.

**What the sketch shows.**

1. **Who pays the black-lung tax.** Coal companies operating today pay toward the debts of companies that are
   gone. Stop 12 rules that this tax is its own line and "does not discharge the companies that mined". The
   taker's definition, ruled four days later, includes "whoever is legally required to pay that party's
   debts", and a statute requires exactly this payment. The two can be read against each other. The sketch
   follows stop 12. [a levy]
2. **Concept 2 sorts Chapter 8's eight lines differently from the chapter.** The lungs, the creeks and the
   carbon pass. The town, the children, the politics and the speed are candidates: nothing on file shows the
   taking left less of a commons, or left it worse, in those ways. This is the test doing its work, and it is a
   finding about the chapter, listed in part 7.
3. **The cost of the remedy.** Bailey's cancer came from the treatment of his black lung. [the remedy]
4. **The carbon line is the burner's.** For this coal the burner was often a steel maker. [question 2]
5. A 2023 damage figure sits on tons burned across a century, and national payments sit over county tons.
   [carry forward; per unit]

#### A2. Deepwater Horizon

**Kind:** real. **Unit:** the whole, read as one act: the blowout of 20 April 2010. No cost here is caused by
a barrel produced. **Look back:** all of it. **Look ahead:** none for this well.

**The takers.** BP, for whom the well was being drilled. The rig's owner and the contractors are named in
nothing on file. **Shown and not charged:** the regulator, which Chapter 5 calls captured.

| # | The cost | Who bears it | Act, taker | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| D1 | Eleven workers killed | Their households | The blowout; BP and whoever ran the rig | Not itemized | Not on file (whether the crew was paid for a danger they could see) | A count, from Chapter 5. No source is filed for it | Back |
| D2 | Cleanup and response | The coast; the public | The blowout | BP paid; not itemized on file | None | Open, pending the itemized record | Back |
| D3 | Lost income of fishers and businesses | The claimants | The blowout | BP paid claims and part of the 2015 settlement; not itemized | None before the fact. A settlement accepted afterward is a payment, not agreement to bear | Open, pending the itemized record | Back |
| D4 | Harm to "the living system" | No person named. Public trustees claimed for it | The blowout | Part of the 2015 settlement (natural resource damages) | None | Open | Back; still arriving |
| D5 | Damage continuing beyond what BP was charged | Fishing communities | The blowout | Nothing | None | **Open.** The figure ledger marks its only estimate as having "no primary source cited" | Back; still arriving |
| D6 | The handing down of the fishing families' knowledge | The families | The blowout | Nothing | None | Open for good | Back |
| D7 | Damage in Mexican waters | See C5-2 | | | | Candidate | Back |

**Beside the rows.** *Payments toward no named cost:* the criminal penalty of 2012 and the Clean Water Act
penalties inside the 2015 settlement. *The taker's total:* about $61.6 billion by BP's own estimate (figure
ledger). *What was gained:* open; the appendix's revenue figure is "a framework derivation, not a sourced
figure". *The floor:* not stated.

**What the sketch shows.**

1. **"The polluter paid most" has to be read line by line.** The total includes penalties, which concept 4
   puts on their own line, and one settlement that paid for three different things. Whether any line reads
   covered cannot be said until the total is itemized. [toward]
2. **The documented cost is the taker's own charges.** The cost side and the paid side are one figure seen
   twice, so the appendix's "what remains" is the unsourced estimate alone.
3. The nearest real case to a line that reads covered. It is a candidate for step 5 for that reason.
4. The unit is one act. [whole act] Before a deal, the same cost is a risk on every well. [risk]

#### A3. Libby, Montana

**Pilot; not redone.** The ledger is part 2 of the pilot file. One taker for 1963 to 1990, a predecessor, a
railroad and a bankruptcy trust that pays as the taker. Seven rows; one has both sides filled (the cleanup
against the 2008 reimbursement). The marks are carried into the table. One cell is entered differently from
the pilot: the continuing act of holding mine waste was marked "strained" there and is marked handled here,
because the convention it rests on is ruled (ruling 23).

#### A4. Baotou

**Kind:** real. **Unit:** a ton of rare-earth oxide. **Look back:** mining and processing so far. **Split:**
processing, which continues, and the holding of the tailings.

**The takers.** Whoever mines the ore and whoever refines it; no operator is named in anything on file.
Makers and users of the products, each for the costs of its own act. **Shown and not charged:** the buyer of
the phone (C5-7); the state that restricts what can be published.

| # | The cost | Who bears it | Act, taker | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| B1 | Illness in the villages, as villagers report it | Villagers | Refining; the plants | Nothing identified | None; "few ways to refuse" | Open, pending a source (Chapter 5 names two peer-reviewed papers; neither is filed) | Split |
| B2 | Farmland out of use | Farmers | Refining | Nothing identified | None | Open | Split |
| B3 | The tailings lake: acid, heavy metals and radioactive waste | People nearby and downstream; later people | Holding the waste | Nothing identified | None | **Open.** See the first point below | Split |
| B4 | The unit itself: an element with almost no substitute | Later people | Mining | No fund | None | Open. If a rent can be measured it is a floor (the note to concept 2) | Back |

**What the sketch shows.**

1. **The check the inventory asked for.** The appendix's cleanup range for the tailings lake does not rest on
   the figure Chapter 5 rejects. It is the project's own range, anchored on a program in another province.
   The claims check of 2026-11-15 found that no source ties it to the Baotou lake. So no line of this case can
   be filled, and the case reports no floor.
2. Everything the book says about who pays here is about the buyer, who under the core is shown and not
   charged. [question 2]

#### A5. Norway's oil and gas

**Pilot; not redone.** *Folds in:* W3 (climate damage to later generations, which is row N3 of the pilot
ledger). Five rows. The rent line is filled as a proxy and its cover is not established; the carbon from
burning is the burner's. The marks are carried. **The figure ledger's Norway row cannot stand under the core**
(the pilot's first finding; not yet put to him as its own item).

#### A6. The Chesapeake oyster reef (James River)

**Kind:** real. **Unit:** the whole: the high-quality oyster rock of the James River, 1910 to 1981. The
appendix's unit is an acre of reef, which is the thing damaged and not the thing taken. **Look back:** the
harvest and the sale of the shell. **Look ahead:** any harvest still to come (Chapter 4 leaves a forward
instrument for a living commons open).

**The takers.** Those who harvested: the watermen's own dredges did the work. The packers and shippers; one
firm is named for one harbor, J.S. Darling and Son, 1884 to 1979. Whoever sold the shell for roads. Most are
gone. **Shown and not charged:** the cities that ate the oysters.

| # | The cost | Who bears it | Act, taker | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| R1 | Reef lost | Watermen now and later; everyone the reef served; since the rebuilding, the public | Harvest faster than the reef renewed. Disease and sediment also did damage | By the takers: nothing ("The industry's line in this column is zero"). By others: public restoration money | None shown. Whether the grounds were open to all is not on file | The area lost and three costs of rebuilding an acre are on the figure ledger. The public's spending is filled, bay-wide and by state | Back |
| R2 | The shell: the means of renewal, sold as gravel | As R1 | Selling the shell | Nothing | None | Open. The ledger rules that no figure is built from shell volume | Back |
| R3 | The fishery that would have been | Watermen | As R1 | Nothing | None | Open by choice (figure ledger: "Open by design") | Back |
| R4 | The Navy's reef work at Hampton Roads | The public | Repair, by others | | | Open: "it was never published" | Back |

**What the sketch shows.**

1. **Three causes, one of them the taking.** The appendix assigns the whole loss to harvest and says this is
   "a stated assumption, not a finding". [shared cause]
2. **Concept 4 does the subtraction the appendix could not.** The damage is one river and the spending is
   bay-wide; only the part spent on that river counts against that line, and it is not broken out. [per unit]
3. **Who is owed.** The public paid for repair, so by concept 4 the takers' debt for the repaired part is now
   owed to the public. The chapter's bond "pays into the reef" and pays no waterman. Concept 7 leaves the
   form of restitution open, so this fits; the watermen's own line (R3) stays open.
4. The figure is the cost of repair. [repair as the figure] Some takers are also bearers; they are read
   person by person.
5. Whether a rent of zero applies depends on open access, still unanswered.

#### W2. The commute trade

*Folds in:* C1-5 (the house and its mortgage), which has the same structure.

**Kind:** real; the author's own account. **Unit:** an hour of his own life. **Look back:** the lease signed.

**The taker and the bearer are one person.** He signed; his later self paid in hours. "Nobody did this to me."

| # | The cost | Who bears it | Act | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| W2-1 | Hours on the road | His later self | Signing the lease | Nothing. The saving in rent is what he gained | At the table: yes. Could see the cost: no ("not one of those hours appeared anywhere when I signed"). Free to refuse: yes | Open. Three tellings give different hours | Back |

**What the sketch shows.**

1. **Concept 2 counts a cost only if the taking leaves less "for someone else".** Read plainly, no one else is
   in this case, the ledger is empty, and nothing is owed. Read with the later self as someone else, the cost
   is uncovered because he could not see it, and he owes it to himself. Either way no debt runs between two
   people. [later self]
2. The case works as the book uses it in Chapter 1: a picture of concept 3's second test. It does not work as
   the appendix uses it, as "the framework's smallest case" of a severed cost.
3. The commuter who knew (C6-1) reads zero on either reading.

#### W4. The 2008 financial crisis

**Kind:** real. **Unit:** the whole. What stock is drawn down is not said in anything on file; the appendix
names "institutional commons". **Look back:** the lending and the packaging of loans, about 2001 to 2008; the
rescue.

**The takers.** Those who wrote the loans, those who packaged and sold them, and those who rated them, each
for its own act. **Shown and not charged:** Congress, for the statutes that removed the rules; the government
that chose the rescue.

| # | The cost | Who bears it | Act, taker | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| F1 | Homes lost | The households | Writing loans that could not be repaid | Nothing found | The borrower signed, seeing less than the lender had. The second test fails | A count is on the figure ledger: about 4.1 million completed foreclosures (the ruled form, stop 13) | Back |
| F2 | Household wealth lost | Households; hardest on those with the least | As F1, and the sale of the instruments | Nothing found | Savers in retirement accounts were not at any table | The Federal Reserve's total is on the figure ledger. It is a fall in prices, and how much of it is a cost the taking caused is not established | Back |
| F3 | Jobs, businesses and public services lost in the recession | Workers; states | As F1 | Nothing found | None | Open | Back; still arriving |
| F4 | The rescue: public money lent, and the risk carried while it was out | The public | The same acts | The lenders repaid most of it. By others: the public put it up | A government's decision (ruling 36: shown, not counted) | Open. The cumulative lending total on the figure ledger is a flow, not a cost | Back |

**What the sketch shows.**

1. **Whether this is a ledger case at all turns on what a commons is.** [commons]
2. **Money lent by the public and repaid is handled.** The cost moved to the public (concept 1), and the
   takers then paid the party carrying it. What the repayment does not cover is the risk the public carried
   meanwhile. [risk] It counts only against the rescue line and leaves the households' lines as they were
   (concept 4). The chapter makes the same point in its own words.
3. A fall in prices is not by that fact a cost (H10's first test). The same household is on three lines.
   [candidate; shared cause]

#### W6. The Butler pacemaker

**Kind:** real; a published first-person account, attributed. **Unit:** a year of a life; or the whole, read
as one act, the implant of January 2003. **Look back:** all of it.

**The takers.** The cardiologist who required the device, the surgeon who implanted it, the hospital and the
maker, each for its own act. **Shown and not charged:** Medicare, which paid for the procedure; those who set
what Medicare pays.

| # | The cost | Who bears it | Act, taker | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| P1 | Nearly five more years in decline | The father | The implant | Nothing | He had refused the device before his stroke. Afterward he could not agree, and his wife's yes is not his (ruling 36) | Open for good | Back |
| P2 | The caregiver's hours and health | The mother | The implant | Nothing | At the table: yes. Could see the cost: no; no one told her the battery would last ten years, or that there was another way. Free to refuse: "the person least able to refuse it" | The hours a week are on the figure ledger, for 2002, before the implant. Hours after it: open | Back |
| P3 | The family's money | The household | The implant | Nothing | As P2 | Open | Back |

**Beside the rows.** *What was gained:* the payments to the surgeon and the hospital, and the estimated share
to the maker (figure ledger). Medicare's money paid for the act. It was set against no cost.

**What the sketch shows.**

1. **The three tests each give a different answer for one yes.** A clean test of concept 3, and a real
   instance of one person agreeing for another.
2. Under choice 4 the ledger charges the people who did the procedure, although, in Butler's words, her
   father's doctors "did their best". The core's choice is about whose act it was, not about fault.
3. What commons is drawn on is not plain: the chapter says "a dying body" and, later, the caregiver's labor.
   [the hour; commons]

#### W7. Opioids in Appalachia

**Kind:** real. **Unit:** the whole; or a year of a life. **Look back:** the selling and shipping, from the
late 1990s. **Still arriving:** harm carried into the next generation.

**The takers.** The maker; the three distributors; prescribers and pharmacies, each for its own act. The
maker's bankruptcy puts a party that pays as the taker in the case. **Shown and not charged:** the family
that owned the maker, for what it withdrew.

| # | The cost | Who bears it | Act, taker | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| O1 | Deaths and addiction | The dead, the addicted, their households | Selling and shipping the drug | See beside the rows | Patients took a prescribed drug whose risk was understated: the second test fails | A rate for one county and year (the ruled form, 16.2: restated with its year and source). No count on file | Back |
| O2 | Children in foster care; families broken | Children; kin | As O1 | Not known | A child cannot agree | Open | Back; still arriving |
| O3 | Care, policing and public services | The public | As O1 | The distributors' settlement of 2022, paid to governments; its terms are not on file | A government's settlement (ruling 36) | Open, pending the settlement's terms | Back |

**Beside the rows.** *Payments toward no named cost:* the pleas and fines of 2007 and 2020. *What was gained:*
the family's withdrawals; the ruled form (16.2) holds those sentences until the source is read. *Do not draw
on* Chapter 2 main line 170, which counts a settlement as value taken.

**What the sketch shows.**

1. What a settlement paid to governments was toward decides whether any line reads covered. [toward]
2. Nothing is drawn from a stock unless lives are the stock. Concept 1 names "a year of a life" as a unit, so
   the case can be read; the core does not say that this is what it means. [commons]
3. This is the second taking in one county, and it overlaps McDowell's town line.

#### N4. Slavery and forced labor

*Folds in:* H6 (the chain of takers). **Structure only. No figure is entered, by the book's own rule:** "This
book doesn't write down a dollar figure for forced labor anywhere."

**Kind:** real; named as a boundary. **Unit:** a year of a life. **Look back:** all of it.

**The takers, by their own acts** (ruling 25's own list): the slaver, the ship's captain, the plantation
owner. All gone. **Shown and not charged, on the core as ruled:** the governments that made and enforced the
law of it; heirs; those who hold what was gained. Whether a government that authorized and enforced a taking
is itself a taker is the question held for Darity (ruling 13). Darity and Mullen bill the federal government
"as the responsible party, not as a stand-in" (the ruled text of stop 3, unapplied).

| # | The cost | Who bears it | Agreement | Fill | Side |
|---|---|---|---|---|---|
| E1 | The labor and the lives taken | The enslaved | At the table: no. Could see the cost: yes. Free to refuse: no. Force hides nothing; the third test alone decides | Open by choice | Back |
| E2 | What followed for their descendants | Descendants | None | Others' work, cited as theirs (N2). Not a line this ledger fills | Back; still arriving |

**What the sketch shows.**

1. The ledger reaches the structure: the takers by their acts, the failed test, the debt that does not end
   with the taker (concept 7).
2. **Who owes is exactly the point held open.** The core as ruled puts the government beside the rows. The
   scholars the book defers to put it on them. [question 2]
3. This is where the rule for carrying an old cost forward matters most. Their treatment, compound interest
   at stated rates, is on file as the reference for one case. [carry forward]
4. Nothing here is from the May call, and nothing is sent.

#### H1. Newport News coal dust

**Kind:** real. **Unit:** a ton of coal handled. **Split:** handling and holding coal in open piles, which
continues.

**The takers.** The two terminal owners named in the filed column, for handling and holding. Not the mine
and not the burner (the example that decided ruling 10). **Shown and not charged:** the mines that ship
through; the state agency that permits the terminals.

| # | The cost | Who bears it | Act, taker | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| H1-1 | Dust on homes; illness the residents attribute to it | Residents of the neighborhood beside the piles | Holding and handling; the two owners | Wet suppression, by one owner's account. One owner declined a wind fence; the other did not answer | None | **Candidate for the health line:** the file supports residents' accounts and no measured harm. The dust on property: open | Split |

**Beside the rows.** *A cost to prevent, on file second-hand:* the price of a fence. It is not a measure of
harm and is not entered as one.

**What the sketch shows.** Ruling 23 handles the continuing act without strain. The health line is a
candidate until a study is read. [candidate] The case is small, real and current, with two named takers and
a remedy they have declined: a good test of the look ahead, once sourced.

#### C1-1. The colleague on a work visa

**Kind:** real; the author's account of an unnamed living person. Nothing can be sourced. **Unit:** an hour of
his working life. **Look back.**

**The taker.** The employer. **The bearer.** The colleague.

| # | The cost | Agreement | Set against it | Fill |
|---|---|---|---|---|
| V1 | Whatever the work cost him that a free worker would have refused or been paid for | At the table: yes. Could see: yes. Free to refuse: no, on the author's understanding ("his right to remain in the United States was tied to his job") | His pay | Open. No pay figure for either man is anywhere, by the author's ruling |

**Beside the rows.** *What was gained:* the difference between his pay and his peer's. "That difference went
somewhere. But it did not go to him."

**What the sketch shows.**

1. **The fact the chapter turns on, the difference in pay, is a gain and not a cost.** The core counts costs
   and shows gains beside them; it "does not weigh benefits". So on the core as worded, the book's opening
   case puts its central fact beside the rows and leaves the one cost line open.
2. A convention could bring it onto a line: where the unit is an hour, the line for the hour itself could be
   what a worker free to refuse would have been paid, with the wage set against it. Nothing in the core says
   so. Chapter 5 follows Nancy Fraser in calling what is taken through the wage "exploitation", and keeps it
   apart from what is taken outside any contract. [the hour]
3. The third test of agreement does its work plainly.

#### C1-4. The author's working years

**Kind:** real; first person. **This sketch stays inside what Chapter 1 prints and restates no private
passage.** **Unit:** an hour of his own life.

The bearer is the taker's own later self, as in W2, and the chapter says so: "I had made voluntary
trade-offs, and I had." The chapter names two other bearers, a child and a spouse, who were not at the table.
On the core, those two lines are the ones that would count (they are someone else), and both are open for
good. No figure of his enters any ledger. [later self; the hour]

#### C2-4. Company towns and scrip

**Kind:** real; sourced for West Virginia as a whole, not for McDowell; in the drafts only. **Unit:** an hour
of a miner's work.

The filed source carries its own counter-evidence: store prices "generally similar", and miners "generally
not in debt to the store". So the cost is a candidate that the source does not establish. What the passage
does show is a limit on the third test of agreement: the employer "owned the house, the store and the
currency in between". No line can be filled. [candidate; the hour]

#### C3-1. Striped bass: the moratorium and the decline now

**Kind:** real. **Unit:** the whole: the Bay's spawning stock. **Look back:** the overfishing before 1985; the
moratorium. **Split:** fishing now. **Still arriving:** warming and low oxygen, from other takings.

**The takers.** Those who fished the stock down, commercial and recreational. Many are also the bearers.
**Shown and not charged:** Maryland and Virginia, which closed the fishery.

| # | The cost | Who bears it | Act, taker | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| S-1 | The stock, taken faster than it renewed | Watermen, anglers, everyone who eats the fish | The fishing | The stock came back by 1995: repair in kind | None | Open | Back |
| S-2 | Five years without the work | The watermen | **The closure, an act of two states** | Nothing on file | "By agreement" is the chapter's word and the author's memory as a boy; not sourced | Open | Back |
| S-3 | The decline now | As S-1 | Fishing now; warming, habitat loss and invasive species, by the foundation's account | Nothing | None | Candidate for the share that is fishing | Split |

**What the sketch shows.**

1. **The cost of the restraint.** Read one way, choice 4 charges the watermen's five lost years to the states
   that closed the fishery. [the remedy]
2. A sourced agreement would make this the book's first real line covered by agreement. It would be an
   agreement the bearers reached together, or one the states reached for them. [own rule] *Do not draw on*
   Chapter 3 main line 107.
3. The stock recovered. A repair in kind, by restraint, fits concept 3's "what is set against it".

#### C3-2. Shad

**Kind:** real. **Unit:** the whole. Virginia closed the fishery in 1994 and the runs did not return. "The
science on why has not converged on a single explanation."

With no agreed cause there is no agreed taker, so the loss of the runs is a **candidate** and stays one. The
closure's cost to the fishers is the same line as the rockfish's S-2. Nothing can be filled. [candidate; the
remedy]

#### C3-3. Blue crab

**Kind:** real. **Unit:** the whole. **Split.** The survey's count is low for a sixth year, and "changing
conditions in the Bay are undermining the current management". The chapter names no cost beyond the decline,
and no taker. A candidate line with a count on file from the chapter and no filed source. [candidate; shared
cause]

#### C3-4. The menhaden reduction fishery

**Kind:** real; continuing. **Unit:** a ton of menhaden taken from the Bay. **Split.**

**The takers.** The one industrial operation at Reedville, not named in the chapter; the makers and buyers of
its meal and oil, each for its own act. **Shown and not charged:** the commission that sets the cap; the
state commission that voted down a pause in 2026.

| # | The cost | Who bears it | Act | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| Me-1 | Less food for the rockfish and the ospreys | Watermen who depend on the rockfish; no person, for the birds | The catch | Nothing | A commission's cap and a commission's vote (ruling 36: shown, not counted) | **Candidate.** The scientists quoted say the number of menhaden in the Bay is not known | Split |
| Me-2 | The fish themselves, if taken faster than they renew | Later users | The catch | Nothing | As Me-1 | Open. Not established either way | Split |

**What the sketch shows.**

1. Concept 2 holds the line as a candidate: "A candidate counts only if the taking would in fact leave
   less." The science to say so does not exist, and the state declined to fund it. [candidate]
2. What the petition asked for is concept 6's rule: stop until the science exists. The core applies that rule
   only to a loss that cannot be priced and cannot be undone, and nothing on file says this one could not be
   undone. So the core does not supply the petition's rule here; the ledger shows an untested candidate and a
   continuing act.
3. Part of the harm falls on birds. [question 5]

#### C3-5. Runoff and the dead zones

**Kind:** real; continuing. **Unit:** the unit of whatever sheds the load: a bushel, an animal, a paved acre.
Nothing is taken out of the Bay. **Split.**

**The takers.** Farms, builders and treatment plants across six states. **Shown and not charged:** the
jurisdictions that agreed to load targets and did not meet them.

| # | The cost | Who bears it | Act | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| Ru-1 | Dead zones; lost grass beds; fewer fish and crabs | Watermen; everyone who uses the Bay | Releasing nutrients and sediment upstream | Reductions at treatment plants and factories, in kind and in part | None by the bearers. An agreement among governments, not kept | Open. No figure in the chapter | Split |

**What the sketch shows.**

1. The core's opening words are "any unit drawn from a commons". Here nothing is drawn. Concept 2's "leave it
   worse" covers the case; concept 1's unit needs one sentence. [sink]
2. Thousands of takers cause one cost. [shared cause]
3. The bearers "have never had any voice": none of the three tests is met.

#### C3-6. Tangier and Smith Islands

**Kind:** real. **Unit:** the whole. **Look ahead:** the island is expected to become uninhabitable within the
lifetime of children now in its school.

**The takers.** The chapter names three takings together: "runoff", "climate forcing" and "harvest pressure".
So: everyone who burned carbon, everyone upstream, and those who fished.

| # | The cost | Who bears it | Act | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| T-1 | The land, the homes, and the cost of moving | The islanders | The three takings the chapter names; shares not on file | Nothing. The islanders asked government for engineering | None | The rate of shoreline loss is a chapter-level ledger entry. The cost: open | Split |
| T-2 | A way of life and a speech eight generations old | The islanders; their children | As T-1 | Nothing | None | Open for good | Ahead |

**What the sketch shows.**

1. **Three takings on one line, and perhaps a share that is no one's act.** The chapter gives a long-term
   rate of shoreline loss and names three takings. What share of the loss each carries, and whether part of it
   is no one's act, is not on file. [shared cause]
2. A carbon cost with named, present bearers. The takers are every burner. [question 2]
3. Concept 6's rule has nothing to decide: the acts are spread over the world and largely done.

#### C3-7. The knowledge that is not being passed on

**Kind:** real; rests on the author's account. *Do not draw on* Chapter 3 main line 193 or Chapter 8 main
line 108.

A loss with no price and no way back: open for good under concept 6. What act causes it, and so who the
taker is, is not said: the knowledge goes when the work goes, so the line rides on whatever ended the work
(the reef, the spill, the mine). It is a line inside those cases and not a case of its own. Chapter 8's
dollar entry for it is the author's own and fills nothing. [shared cause]

#### C3-8. The Fox Hill crabber

**Kind:** real; a living man, unnamed under the consent policy. **Unit:** an hour of his life.

The catch no longer pays, and he has filled the gap with "more of himself". The cost is real and open. No
taker is named, because the decline has several causes (C3-3). "I have not asked him what he would say about
all this." Concept 3 asks about agreement at the table when the deal was made, so how he speaks of the cost
afterward does not enter the ledger either way, and the sketch handles that without strain. No detail from
Chapter 10's figure in the room is added to him. [the hour; candidate]

#### C3-9. The restoration paradox

**Kind:** real. **Unit:** the whole: Maryland's wild oyster fishery.

**The takers.** For the old loss, as A6. For the watermen's present loss, the chapter gives three causes:
sanctuaries closed to harvest, competition from other growers, and extreme weather.

| # | The cost | Who bears it | Act | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| X-1 | Harvest closed in the sanctuaries | Watermen | The state's closure, as part of the repair | Nothing on file | None shown | Open | Split |
| X-2 | Undersold by other growers; seasons lost to weather | Watermen | Competition; weather | A federal disaster declaration was asked for; the outcome and year are not on file | None | **Not a cost of a taking,** on H10's first test | Back |

**What the sketch shows.**

1. The cost of the remedy again, falling on the people who already bore the first loss. [the remedy]
2. Concept 2 screens out the market loss. The chapter counts it because the competitors "did not bear the
   costs the Bay's recovery is now being asked to carry"; that is an argument about the competitors' ledgers
   and not a line on this one. Listed in part 7.

#### C4-1. The Niger Delta (Ogoniland)

*Folds in:* N10. **Kind:** real. **Unit:** a barrel. **Look back:** production since the 1950s. **Split:**
production and flaring now; oil left in soil and creeks.

**The takers.** The oil companies that operate there; the Nigerian state as their partner, if it is one
(not on file); the refiners and burners. **Shown and not charged:** the colonial authority that wrote the
first concessions; elites who captured the state's share.

| # | The cost | Who bears it | Act, taker | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|---|---|
| ND-1 | Oil in the creeks, the sediment and the farmland | The communities of the Delta | Spills; the operators | Compensation "often unpaid, or captured before they arrived" | None by the bearers. Concessions "written before independence" (ruling 36) | One region has a careful assessment (UNEP, 2011): a cost of repair, not filed. The rest of the Delta: open | Split |
| ND-2 | Illness from spilled crude, flared gas and heavy metals | Residents | Spills and flaring | Nothing | None | Open | Split |
| ND-3 | Fishing and farming lost | Households | Spills | As ND-1 | None | Open | Back; still arriving |
| ND-4 | Nine men hanged in 1995; political violence | The dead and their households | The state's act | Nothing | None | A count, from the historical record | Back |
| ND-5 | The barrel itself | Later Nigerians | Production | No fund | The state's agreement, shown | Open. A rent could be measured; none is filed | Back |
| ND-6 | Carbon from burning | Everyone | The burner | Open | None | As Norway's row N3 | Back |

**What the sketch shows.**

1. **Money that left the payer and did not reach the bearer.** By the words of concept 1 the taker "has paid".
   Ruling 67's reason points the other way: money counts as set aside because it is still there for the
   bearer. Captured money is not. [toward]
2. The chapter says the severed cost "approaches the whole of the value". The core counts from costs, and no
   cost figure is on file beside that sentence. Listed in part 7.
3. The party that agreed is among those who gained. Ruling 36 handles it: shown, not counted.
4. Only one region is measured. [per unit]

#### C4-3. The Alaska Permanent Fund

*Folds in, with W6 and C5-6:* H11 (a treasury; one person agreeing for another; a person who voted yes).
**Kind:** real. **Unit:** a barrel. **Look back:** production so far. **Look ahead:** barrels still in the
ground.

| # | The cost | Who bears it | Set against it | Agreement | Fill |
|---|---|---|---|---|---|
| AK-1 | The barrel itself | Later Alaskans | At least a quarter of royalties, into a fund whose principal is protected. The yearly dividend goes to people now living and is not saved | **A vote of the people, 1976.** Those not yet born were not at the table | Open, pending a source. The share, the fund's size and the vote's margin differ between main and the drafts, for his ruling |
| AK-2 | Carbon from burning | Everyone | Open | None | As Norway's row N3. The chapter does not mention it |

**What the sketch shows.**

1. **A vote.** Ruling 36 left open whether a person who voted yes has agreed for themselves. If so, the
   ledger reads covered by agreement for those voters on a line they bear, and uncovered for everyone else.
   [own rule]
2. Part of the rent is paid out each year. On the note to concept 2 only rent saved for those who come later
   covers the line, so the dividend does not. [question 6]

#### C5-1. Medical crowdfunding

**Kind:** real; one study is on the figure ledger. **Unit:** none named.

Donors pay part of a family's medical bill: "someone other than the taker" in concept 4's sense, if there is
a taker. The passage names no taking and no commons. As told, the case shows where a cost lands when no one
covers it; it is not a ledger of a taking. The share of campaigns that met their goal and the share that
received nothing are filled from the figure ledger, as a measure of how far others' payments reach. [commons]

#### C5-2. Mexico and the BP spill

**Kind:** real; figures verified against the articles on 2026-11-15. **Unit:** as A2.

| # | The cost | Who bears it | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|
| Mx-1 | The Mexican government's own monitoring and other costs | The Mexican public | **Paid by BP, toward this cost** | A settlement and release by the government | Filled (figure ledger) | Back |
| Mx-2 | Protection and restoration of the Gulf | The Mexican public | Paid by BP, to a government institute for programs | As Mx-1 | Filled (figure ledger) | Back |
| Mx-3 | Losses of fishing communities | About 25,000 fishermen sued | Nothing. "Nothing was set aside for the fishing communities" | None. The government's release is not theirs (ruling 36) | **Candidate.** Whether the oil reached Mexican waters is contested in the sources | Back |

**What the sketch shows.** **Concept 4 and ruling 36 sort this case cleanly.** The payment counts against
the two costs it was made toward and against nothing else. The release binds the government and is shown.
The fishermen's line stays a candidate until a source establishes the damage; the studies that might have
done so were withheld. The open wording item for the author (the oil stated as reaching Mexican waters)
stands, and the ruled forms of stops 1 and 16.1 are unapplied.

#### C5-3. The Exxon Valdez and the herring

**Kind:** real. **Unit:** the whole, read as one act: the grounding of 1989. **Look back:** all of it.
**No figure below is filled: the record was read by a drafting session and no extract is filed.** The
drafts' figures are named only to say which line each would fill.

**The taker.** Exxon. The captain is in the public record and is not named in the drafts.

| # | The cost | Who bears it | Set against it, and by whom | Agreement | Fill | Side |
|---|---|---|---|---|---|---|
| V-1 | Oiled shoreline | The public; residents | The taker's own cleanup. "Not every beach was cleaned" | None | Open, pending the record. A cost of repair | Back |
| V-2 | Injury to fish, wildlife and land | The public, through state and federal trustees | Restitution, and a sum over ten years "toward restoring them" | A settlement approved by a court | Open, pending the consent decree | Back |
| V-3 | Losses of commercial fishermen, Native Alaskans and landowners | Those three groups | Direct payments; a jury's award for losses | None | Open, pending the record | Back |
| V-4 | The loss to people who never use the sound | People elsewhere | Nothing named for it | None | A state-funded study exists; not filed | Back |
| V-5 | The herring | Fishers; the sound | **Nothing** | None | **Candidate.** The trustees say the spill's effect on the population "was never clearly established" (the ruled form, stops 6a and 6b) | Back; still arriving |
| V-6 | Animals killed | No person | Part of V-2 | None | Counts exist as estimates; not filed | Back |

**Beside the rows.** *Payments toward no named cost:* the fine, most of it forgiven; the punitive award, cut
on appeal and then capped.

**What the sketch shows.**

1. **The case has the core's three columns in the public record,** and the chapter says so: what repair cost,
   what the taker paid, what was lost.
2. **The punitive award went to the bearers.** Concept 4 puts a payment "toward no named cost" on its own
   line, where it covers nothing. But this one was paid to the people carrying the loss. [toward]
3. **The largest loss is a candidate,** as with the shad. [candidate]
4. A real line for a loss to people who never use the place, with an established way of measuring it.
   [question 5]
5. One taker, solvent and within reach of the law. With Deepwater, the best real test of whether any line
   reads covered. The record must be read and filed first.

#### C5-4. From the pension to the 401(k)

**Kind:** real. **Unit:** none. No stock is drawn on.

Three risks moved "off the corporate balance sheet and onto individuals". **The taker,** if there is one:
the employers who made the change. **The bearers:** workers. **Agreement:** at the table in name; shown one
side ("sold as freedom and ownership"), so the second test fails. **The cost:** a risk, which came due for
some in 2008. Nothing can be filled.

The transfer of a risk without the bearer seeing it is the shape of the crew's row b. Whether it is a taking
from a commons is the definition's question. [commons; risk]

#### C5-5. Sweden: the bank rescue of 1992

**Kind:** real; a contrast case. **Unit:** the whole. *Do not draw on* Chapter 9 main line 126 for 1992.

**The takers.** The banks that made the loans; their owners. **The bearers:** depositors and lenders, until
the state guaranteed them; then the public.

| # | The cost | Who bears it | Set against it, and by whom | Fill |
|---|---|---|---|---|
| Sw-1 | The banks' bad loans | First depositors and lenders; then the public, by guarantee | The owners lost their shares. The state's two companies sold the loans and "returned what was left to the treasury" | Open. One economist's judgment of the final cost is in the drafts; other estimates are higher; none is filed |

**What the sketch shows.** A cost moved to the public and was then largely made good out of the takers'
own holdings. Concepts 1 and 4 read it without strain, as at W4: this may be the nearest thing on file to a
line the takers covered after the fact. The reading that it is "the bond's logic applied after the fact" is
the drafting session's and is flagged for him. Whether a banking system is a commons is the same question as
at W4. [commons] The 1930s are named with no cost line.

#### C5-6. Social Security

**Kind:** real. **Unit:** the whole, read as one act: the statute of 1972. **Look back:** the increase and its
timing, and with it the shortfall, which is a cost still to arrive from an act already done (concept 5).
**Look ahead:** any promise still to be made.

**The taker,** if there is one: the Congress that passed the increase; the beneficiaries of 1972 gained.
**The bearers:** workers of later decades; "many of them had not yet been born, and none of them could
refuse." Some bearers also gained: they "were partly the people who paid in".

| # | The cost | Set against it | Agreement | Fill | Side |
|---|---|---|---|---|---|
| SS-1 | The gap between what is promised and what is funded | The tax increases of 1977 and 1983, paid by later workers, who are bearers and not takers | A statute (ruling 36). The unborn were not at the table | The Trustees' shortfall, in the ruled form of stops 5a to 5d (unapplied; it amends a figure-ledger entry). Two chapters on main give different years and shares | Back; still to arrive |

**What the sketch shows.**

1. The chapter's commons is "a promise between generations". Whether a promise is a commons is the
   definition's question. [commons]
2. If it is, the ledger reads well: one act, a cost still to arrive, bearers not at the table, a government's
   agreement shown and not counted, and the takers beyond the reach of any adjustment (concept 7's last
   sentence). The cost is a projection. [whole act]
3. A treasury as the bearer is handled: bearing is open to anyone.

#### C5-9. Bonds that already exist

**Kind:** real; a type, with figures for a whole industry and no single site. **Unit:** an acre mined, or a
ton.

| # | The instrument | Set aside by | Toward | Fill | What it shows |
|---|---|---|---|---|---|
| Bd-1 | Reclamation bonds under the 1977 Act | The mining company, before it mines | Putting the land back | The shortfall is a chapter-level ledger entry, for the coalfields; the drafts name the source. Per ton for McDowell: on the figure ledger, derived from industry totals, and reopened by stop 11a | **The one real reserve in the book.** Set ahead, toward a named cost, by the taker. Too small |
| Bd-2 | The black-lung tax and trust fund | Coal companies operating today, by statute; the Treasury when the tax falls short | Benefits owed to miners of companies that are gone or cannot pay | Filled, in the ruled wording of stops 12a to 12c | A payment after the fact, by a party that is not the taker for the old costs |
| Bd-3 | Decommissioning bonds | Named only | | Open | |

**What the sketch shows.**

1. Concept 7's reserve exists in law and counts on the ledger exactly as the core says: set against one cost
   and no other. The shortfall is the severed cost on that line. Handled.
2. The bond is set per site, not per ton. [per unit]
3. The tax: see A1's first point. [a levy]

#### C7-2 and C7-3. The builders at Giza; the conscripts of the Qin wall and tomb

**Kind:** real; ancient; sources named and not yet checked against a page. **Unit:** a year of a life.
**Look back.** **The takers:** the king; the Qin state. Both gone, with no one legally required to pay their
debts.

| # | The cost | Set against it | Agreement | Fill |
|---|---|---|---|---|
| G-1 | Giza: the years and the bodies | Food from the king's stores, treatment of injuries, burial with care | At the table: no. Could see the cost: yes. Free to refuse: no; "the king's economy was the only economy there was" | **Open by choice:** "I won't put a price on what those laborers were owed" |
| Q-1 | Qin: the years, and the deaths | Nothing on file | As G-1 | Open by choice. The counts are Sima Qian's and are contested |

**What the sketch shows.**

1. A case of full knowledge and no agreement. Only the third test fails, and it is enough.
2. What the workers at Giza received is payment of a kind. Toward what cost is not said; the rations are
   close to a wage. [the hour; toward]
3. Concept 7 handles a taker long gone: the debt does not end, the ledger shows who bore it and who gained,
   and no one answers.
4. The line is open because the author declines to fill it, not because no figure could exist. Concept 6's
   "cannot be priced" was glossed as "no sourced figure exists or can exist". [open by choice; who may say]

#### C7-5. Certified, and the cost still where it was

**Kind:** real; a type. *Do not draw on* Chapter 7 main line 221. The facts about the scheme are from a
drafting session's memory, to verify.

A buyer pays extra for a certified stone and "has no way to tell where the extra went". On the ledger of the
mine: a payment by someone other than the taker, toward no cost that anyone can name, received by a seller.
It covers nothing, and concept 4 says so without strain. The drafts' own test for any fix ("Did money reach
the people who bear the cost?") is the question the core has not answered. [toward]

#### C9-1. The deep seabed

**Pilot; not redone.** Five rows, every figure open, one act done (the test of 1979) and everything else
ahead. The marks are carried. One cell is entered differently from the pilot: the agreement of a treaty body
was marked "strained" and is marked handled here, by ruling 36.

#### C9-2. The United States helium reserve

**Kind:** real; from a drafting session's memory, to verify at the source. **Unit:** a unit of helium sold.
**Look back:** the sales under the 1996 statute. **Look ahead:** any helium still to be sold.

**The takers.** The United States, as seller, by statute: a government as a taker by its own act. The users
of the helium, each for its own act.

| # | The cost | Who bears it | Set against it | Agreement | Fill |
|---|---|---|---|---|---|
| He-1 | The unit itself: "something that cannot be made and does not come back" | Later people | Nothing saved for them is on file | A statute (ruling 36) | Open, pending the 2010 review read at the source |

**What the sketch shows.** The note to concept 2 handles it: the stock has an owner and a price, so the rent
measures the line, as a floor. Selling below the market does not change the loss. It changes who received
the rent, which goes beside the rows as what the buyers gained. A real case of a public stock where the note
can be tested with a price on record.

#### C9-4. Carbon already charged

**Kind:** real; instruments in force. Not a case of its own. **It is a payment that belongs on every carbon
line in this file** (A1, A5, C4-1, C4-3, C3-6), and none of the chapters or the appendix sets it there.

| # | The payment | Paid by | Toward | Received by | Fill |
|---|---|---|---|---|---|
| Cc-1 | Carbon taxes and permits | The party that burns or emits: the taker for that cost | Carbon | A treasury | Open, pending the 2026 report read at the source |
| Cc-2 | The European border charge | The importer | Carbon released in making the goods; what the exporting country already charged "is deducted" | A treasury | Open |

**What the sketch shows.**

1. Under ruling 10 these are payments by the taker toward the cost its own act causes. They count on the
   carbon line. The money goes to a treasury and not to the people the carbon harms. [toward]
2. The border charge's deduction is concept 4 in an instrument already running: a payment counted once,
   against one cost.
3. The charge is levied by place and year; the cost is reckoned by the ton. [per unit; carry forward]

#### C9-5. Stocks already held back

**Kind:** real; a type. Strategic oil reserves, mineral stockpiles, the seabed's closed blocks: each keeps an
option, and none is sized to a cost. The note recorded with ruling 26 says this already: a unit left in place
is a unit not taken, and no cost arises on it. A stockpile dug up and stored is different: the
taking is done and holding is an act. One named instance, the Mountain Pass mine (a bankrupt owner and a
later buyer), could be a sourced case of a taker gone and a successor; the chapter says nothing of who paid
for what. Open, pending a source.

#### C9-6. Cobalt from the Democratic Republic of the Congo

**Kind:** real; one estimate, named to its source and not yet read. **Unit:** a ton of cobalt; or a year of
a child's life. **Split.**

**The takers.** Whoever runs the mines and employs the children; traders, refiners, makers and users, each
for its own act. **Shown and not charged:** the buyer of the phone.

| # | The cost | Who bears it | Agreement | Fill |
|---|---|---|---|---|
| Co-1 | What the work does to the children | The children | A child cannot agree, and no one can agree for a child (ruling 36) | A count is named to two reports. Open until they are read |

**What the sketch shows.** No agreement can cover this line, so only what is set against it could, and
nothing is on file. Who owes it down the chain is question 2 at its plainest. [question 2; the hour]

#### C10-1. The Black Hills

**Pilot; not redone.** *Folds in:* N5 (Indigenous dispossession, named in the appendix with no case).
Structure only; no figure is entered by this ledger. Under ruling 67 the land's row reads "set aside, not
accepted". **Concept 6 is the one cell in this file marked as a failure,** carried from the pilot; it is
part 5. One cell is entered differently from the pilot: holding the land was marked "strained" and is marked
handled here, by ruling 23, which makes it a continuing act split at the reading date.

### 3.2 Short sketches: thought experiments, illustrations and types

Each is labelled. No invented number is used; none was needed.

**S1. Mars colony water** (thought experiment). *Folds in:* W5, the asteroid miner, whose costs are this
habitat's and the crew's (S8). Two versions exist. In the appendix the community that draws the water
chooses for itself and the ledger "goes to zero". In the chapters one administrator decides for ten thousand
people on a request from a trading consortium, and refuses. The chapters' version: a look ahead; the taker
would be the consortium; the bearers are the residents, the children, and possibly other life; an official's
agreement is shown and not counted (ruling 36). Concept 6's rule decides, with no figure. Handled. The
appendix's zero rests on a collective choice that ruling 36 does not count.

**S2. Asteroid iron** (thought experiment). *Folds in:* C7-1, lunar dust for building, the same low edge. No
one is left with less, now or later. Every line reads zero and nothing is owed. Handled: this is the case
the ledger must be able to read as nothing, and it does.

**S3. Lunar helium-3** (thought experiment). A look ahead. Bearers not yet born; the need uncertain; keeping
it costs almost nothing. Concept 6's rule decides: keep the option. Handled. The size of the stock is named to
a source not yet read.

**S4. Comet flyby** (thought experiment). Taking a sample harms no one, so no cost arises and the ledger
reads zero. The appendix says concept 6's rule "flips" here. On the core it is never reached, because the
loss that cannot be undone comes from not taking, and the ledger counts only costs a taking causes (the scope
note). Handled, by a shorter road than the appendix's.

**S5. A Mars colony mining its own rare earths** (thought experiment). The same people gain and pay. The
appendix reads zero by the colony's informed choice. On the core, agreement is personal (ruling 36): the
line is covered for each colonist who agreed, seeing the cost, and uncovered for those who did not, for
those who arrive later, and for the miner who breathes more dust than the accountant if no one told him. The
variant with a hazard no one could see reads uncovered either way. Handled; the answer differs from the
appendix's.

**S6. Europa** (thought experiment). A possible biosphere; harm to other life. Choice 2 counts a cost "only if
someone bears it". If people who never see the place are counted, the line is open for good and concept 6's
rule decides. If not, there is no line, and the rule has nothing to apply to. [question 5]

**S7. Exoplanet rare earths** (thought experiment). A real need against a biosphere. The only scenario built
on the last clause of concept 6's rule: "unless what is given up by keeping it is itself too large to bear".
The core names the test and does not say who applies it. [who judges; question 5] The appendix says the
model "does not resolve" the case, and the chapter on main gives a recommendation anyway; in the drafts the
case is gone.

**S8. The crew of twelve** (thought experiment). **Pilot; not redone.** *Folds in:* N8, the worker paid for a
danger he could see and nothing for one he could not, of which this is the worked form. The marks are carried,
with the reserve cell read under his correction. [whole act; risk]

**H2. The stockpile** (thought experiment). Coal mined and held. Mining and holding so far: back. Burning:
ahead. Holding is an act, and it is split at the reading date. Handled, by ruling 23; this is the case the
ruling was worked on.

**H9. Rare earths needed to leave an Earth that can no longer support life** (thought experiment; the
author's). The market rent is entered as a floor and the rest of the line is left open, by the note to
concept 2. Before a deal, concept 6's rule governs. Handled.

**N13. Earth's air against Mars's air** (thought experiment). The picture behind concept 2: plenty hides a
cost. It has no ledger of its own. Handled, as an illustration of how candidates are found.

**C6-1. Three cases built to read zero** (illustrations; no instance is sourced). *Folds in:* H10. A forest
cut no faster than it grows, with a bond for the streams: the unit's own line is zero, because the note to
concept 2 applies only to a stock taken faster than it renews, and the bond covers the rest. Sand from a
bonded pit: zero, then covered. The commuter who knew: covered by agreement. A mine that undercuts its
neighbor (H10): an ordinary market loss, which concept 2 does not admit. A fishery within its renewal rate
(H10): nothing owed to later people; any cost among present users is the next row's ground. All handled.
**None is a real case. The sourced case that reads covered (ruling 40) is still to find.**

**N9. Ostrom's ground** (types; the real pair is still to be chosen from her book). *Folds in:* H7 and C9-7
(stocks said to recover under ownership). A fishery governed by its fishers: each boat's catch leaves less
for the others now, so concept 2 admits the cost, and concept 3 covers it if the users agreed. They agree by
making rules together. Ruling 36 says agreement is personal. **So the case the finding needs, a real commons
that reads zero by agreement, depends on whether a rule the bearers made together counts as each bearer's
agreement.** [own rule] The domain line with Ostrom is paused hard call 7.

**N1. Platform attention** (illustration; no source). One evening's attention "restores itself by morning", so
at the level of one user the note to concept 2 gives zero. Whether a population's attention over years is a
stock is not settled by anything on file. [commons]

**C5-7. The phone in your pocket** (illustration). The buyer's own act, using the phone, causes none of the
cost at the ponds: "the ponds would be exactly the same". On the core as ruled the buyer is shown and not
charged. This is the test case for the item held open with the core, whether the taker includes those who
benefit. [question 2] The homeowner with the mine's insulation in the attic stands in the same place and
also bears a cost (Libby, row L5).

**C10-2. The people in the room** (illustration; imagined, and said to be). Six stand for the book's cases
and add nothing to them; no detail of them is a fact. Three have no case: a rural nurse, a warehouse worker
on the third shift, a long-haul driver. Each is a wage worker, with the hour as the unit and no cost named.
[the hour]

**C1-3. Three generations of salaried work** (real; the author's family; only what the chapter prints).
*Folds in:* C1-2, the worker paid for the hour while the thing goes on earning. The value of the
grandfather's work went to the enterprise. "No one reached into his pocket." The chapter names no cost and no
force. On the core, a gain that flows to someone else is not a cost, so the ledger reads nothing owed.
Handled, as a low edge: the ledger does not turn every unequal exchange into a debt.

**H5. The offshore oil worker** (illustration; his example, not sourced). *Folds in:* N7, dangerous work and
long absence, for which a literature file exists. A worker who was not aware of the risk of depression or
divorce cannot have agreed to it: the second test fails, and the line is uncovered. Handled by concept 3. The
appendix itself says the military evidence carries over to civilian work "only by analogy". A source is
needed before any text uses the example.

### 3.3 Named only: what would be needed before a sketch

| ID | Case | What would have to be sourced or supplied |
|---|---|---|
| N2, N3 | The racial wealth gap; the longevity gap | Prior work, cited as its authors' and never computed here. A gap between groups today is a different measure from a ledger built line by line from acts. Whether a gap can fill a line is a question for step 4. The ruled forms of stops 1 to 3 are unapplied; nothing from the May call is used |
| N6 | NFL concussions; cigarette-industry concealment | One source each for what was known and when. Both are harms from a product or a job, so both wait on the definition of a commons |
| N14 | The lists of resource classes | Lists, not cases. Phosphorus and the aquifers have no case behind them |
| H8 | The Japanese squid fishery | A source for one line (a rent near zero beside a depleted stock), already filed with its caution. Not a case |
| C3-10 | Other fisheries, named in one sentence | A source for each of the four before any use |
| C4-2 | Alberta's Heritage Fund | Deposits and withdrawals by year. It would be the test of "saved" when savings are later spent [question 6] |
| C4-4 | Chattanooga's fiber; Mondragón; Vienna's housing | Nothing: no taking and no cost is named. They show an arrangement can be built. Not ledger cases |
| C5-8 | Climate debt as others have reckoned it | The three sources read. They reckon by nation; the core charges by act. Prior work, like N2 |
| C6-2 | Restitution already paid elsewhere (four named) | Each read at its source. Each is a government paying toward an old cost: evidence for step 4 on how old costs have in fact been carried forward |
| C7-4 | Other systems (serfs; the company town; Soviet planning; a state-owned mine; a cooperative) | A sourced instance of any one. As written, a sentence each |
| C8-2 | The rent-burdened household | Out of the book by his call of 2026-11-14. No stock is drawn on; the passage argues over the cause |
| C8-3 | Alberta's tar sands and the First Nations of Treaty 8 | Cut from the drafts by his call. If restored: the treaty, the court record and the health claims, read at the source. A treaty with the bearers, said not to be kept, as at the Black Hills |
| C8-4 | Leaded gasoline | A source for the harm and for the ban. A cost ended by a ban, with nothing said of payment for what came before |
| C9-3 | The Ogallala aquifer | Everything: who may pump, at what cost to whom, and what has been paid. The book names it in its last two chapters and never tells it. It sits on Ostrom's ground |
| C10-3 | Care that appears on no ledger | Only he can supply it. The line has the shape of the caregiver's line in W6. Nothing private is restated |
| H12 | **Cyprus** (added to the inventory 2026-12-03 as a candidate, after this report's table was built; not sketched and not in the counts) | Sources are filed and are session-read: the UN Secretary-General's report on the 2004 referendums, the Cypriot President's published reasons, and three European Court texts. Still needed: the plan's own property annex, a survey of voters' reasons, Turkish Cypriot voices, and a source on 1974 itself. It would test whose agreement counts, who sets the price, and the date at which a taken thing is valued |

### 3.4 Rows folded into another row

| Folded row | Into | Why |
|---|---|---|
| W1 | A1 | The black lung line of the same case |
| W3 | A5 | The carbon line of the same case |
| W5 | S1 | The habitat's and the crew's costs, listed for a gate test |
| N5 | C10-1 | The Black Hills is the full case that N5 lacked |
| N7 | H5 | The evidence for the kind of cost H5 illustrates |
| N8 | S8 | S8 is its worked form |
| N10 | C4-1 | One line in the appendix; the full case is in Chapter 4 |
| N11 | A1 | A benchmark for one McDowell estimate, not a case |
| N12 | A1 | A type; its sourced instance is in A1. Others appear at A3 and C9-5 |
| H3 | A1 | A type with no sourced mine; it is A1's creeks line [no holder] |
| H4 | A1 | An illustration of a cost still arriving; it is A1's black lung line |
| H6 | N4 | The chain of takers, named for that case |
| H7 | N9 | The pair to be chosen from Ostrom's book |
| H10 | C6-1 | Two low-edge tests, read with the cases built to read zero |
| H11 | C4-3, W6, C5-6 | Three types, each with a real instance: a vote; one person agreeing for another; a treasury |
| C1-2 | C1-3 | The same low edge: a gain to another, with no cost named |
| C1-5 | W2 | The same structure as the commute |
| C2-1, C2-2, C2-3 | A1 | Parts of the McDowell case (rows M8, M5, M6) |
| C7-1 | S2 | The same low edge |
| C8-1 | A1 | Two more lines of the McDowell bill (row M7) |
| C9-7 | N9 | A type with no instance named; where a sourced zero could be looked for |

---

<!-- TABLE-BEGIN -->
## 4. The table

Sixty cases, nineteen columns, 1140 cells, in three parts so that it prints. Each cell has a mark and one line. A tag in square brackets names the convention the cell waits on; the standing of each is in part 2. *Pilot* means the mark is carried from the pilot ledgers.

**Counts.** handled, 463; open line, 112; needs a convention, 203; fails, 2; not reached, 360.

### 4a. The taker and the seven concepts

| Case | The taker | 1. The severed cost | 2. How costs are found; the unit itself | 3. What counts as covered | 4. No offsetting | 5. Both ways; the reading date | 6. Cannot be priced or undone | 7. The commons bond |
|---|---|---|---|---|---|---|---|---|
| **A1** McDowell County coal | Convention [a levy; question 2]. Many takers, some gone. Whether today's taxed producers pay as the taker | Convention [question 4]. Three cost lines open; what burners paid for carbon is unknown | Handled. Admits the lungs, the creeks and the carbon; holds four of Chapter 8's lines as candidates | Handled. No agreement shown; the miners struck | Handled. Sorts the payments by payer and by cost; ends the all-payer subtraction | Handled. Mining done: look back. Holding unreclaimed land is split (ruling 23) | Open line. Robert Bailey; the knowledge that scattered | Handled. Takers gone; the debt stands; the law assigned a fund |
| **A2** Deepwater Horizon | Open line. One taker named; the rig's owner and the contractors are not on file | Open line. The cost on file is the taker's own total; lines open until it is itemized | Convention [question 5]. "The living system": no person is named | Handled. No agreement before the fact; a settlement accepted later is payment | Convention [toward]. Penalties on their own line; one settlement paid for three things | Handled. One act, done. Continuing damage belongs to the look back | Open line. The fishing families' knowledge | Handled. Restitution, paid by a solvent taker within the law's reach |
| **A3** Libby, Montana (pilot) | Handled. Pilot. A successor and a trust fit; more takers than the appendix names | Convention [question 4]. Pilot (strained): the trust's payments are an open cover | Handled. Pilot | Handled. Pilot. No agreement; the memos on file point the other way | Handled. Pilot. One payment, set against the cleanup and nothing else | Handled. Pilot marked this strained. Holding waste is split by ruling 23 | Open line [a death as a count]. Pilot. Deaths are entered as a count | Handled. Pilot. The trust pays as the taker |
| **A4** Baotou | Convention [question 2]. Operators are not named on file; the buyer is shown, not charged | Open line. No line can be filled; no floor | Handled. Admits illness, farmland, the waste and the unit itself | Handled. No agreement; "few ways to refuse" | — *Nothing paid is identified* | Handled. Refining and holding continue: split (ruling 23) | Open line. Radioactive waste, on something "closer to geological time" | Open line. No reserve and no restitution identified |
| **A5** Norway's oil and gas (pilot) | Convention [roles]. Pilot (strained): one party produces, licenses, taxes and saves | Convention [question 4]. Pilot (strained): what burners paid is an open cover | Convention [question 6]. Pilot (strained): what "saved" means on the rent line | Handled. Pilot. The Storting's agreement is shown, not counted (ruling 36) | Handled. Pilot. Removes the fund-against-carbon figure the ledger prints | Handled. Pilot. Barrels produced: back. Barrels in the ground: ahead | — *Pilot: not reached* | Handled. Pilot. A standing savings rule; no carbon reserve |
| **A6** The Chesapeake oyster reef | Open line. Takers mostly unnamed and gone; some are also bearers | Open line. A repair floor can be filled; the fishery line is open | Convention [shared cause]. Harvest, disease and sediment; the whole loss is assigned to harvest | Handled. None shown. The rules of access are not on file | Handled. Bay-wide spending counts only against its own river | Handled. The harvest is done: look back | — | Handled. Restitution into the reef; concept 7 leaves the form open |
| **W2** The commute trade | Convention [later self]. The taker and the bearer are one person | Open line. Hours open; three tellings differ | Convention [later self]. "For someone else": no one else is in the case | Handled. The second test fails: the hours were not in view | — | Handled. Signed: look back | — | Convention [later self]. Owed, if at all, to himself |
| **W4** The 2008 financial crisis | Open line. Lenders, packagers and raters by their acts; none is named on file | Convention [commons]. What is drawn on is not said | Convention [commons; candidate]. A fall in prices is not by that fact a cost | Handled. Borrowers signed seeing less; savers were at no table | Handled. The repayment counts only against the rescue line | Handled. All acts done: look back | — | Open line. No reserve stood behind it |
| **W6** The Butler pacemaker | Handled. Those who required, implanted and sold the device, by their acts | Convention [the hour; commons]. A year of a life; what commons is drawn on is not plain | Handled. Admits the father's years and the mother's hours | Handled. One yes, three tests, three answers; her yes is not his (ruling 36) | Handled. Medicare paid for the act, toward no cost | Handled. The implant is done: look back | Open line. The father's last years | Open line. Nothing reserved and nothing paid |
| **W7** Opioids in Appalachia | Handled. Maker, distributors and prescribers by their acts; a bankruptcy pays as the taker | Convention [commons]. Nothing is drawn from a stock unless lives are the stock | Handled. Admits deaths, broken families, public costs | Handled. The risk was understated: the second test fails | Convention [toward]. What the 2022 settlement was toward is not on file | Handled. Harm to the next generation still arriving | Open line. The deaths | Open line. Restitution in part, paid to governments |
| **S1** Mars colony water (thought experiment) | Handled. The consortium would take; the administrator decides | Open line. No figure | Convention [question 5]. Possible Martian life: no person | Handled. An official's yes is shown, not counted (ruling 36) | — | Handled. All ahead | Handled. The rule decides: keep the option | — |
| **S2** Asteroid iron (thought experiment) | Handled. A taker with no cost to answer for | Handled. Reads zero | Handled. No one is left with less: no line | — | — | Handled. Ahead | — | Handled. Nothing to reserve |
| **S3** Lunar helium-3 (thought experiment) | Handled. Whoever would mine it | Open line. No figure | Handled. Later people, if the need comes | Handled. The unborn are at no table | — | Handled. Ahead | Handled. The rule decides: keep it; keeping costs almost nothing | — |
| **S4** Comet flyby (thought experiment) | Handled. Whoever takes the sample | Handled. Reads zero: taking harms no one | Handled. No one is left with less | — | — | Handled. Ahead | Handled. Not reached: the lost chance is not a cost of a taking | — |
| **S5** A Mars colony mining its own rare earths (thought experiment) | Handled. The colony takes; its members bear, unequally | Open line. No figure | Handled. Members now, and those who arrive later | Handled. Covered person by person; later arrivals uncovered (ruling 36) | — | Handled. Ahead | — | Open line. A reserve is owed for those who did not agree |
| **S6** Europa (thought experiment) | Handled. Whoever would take the ice | Open line. No figure can exist | Convention [question 5]. Harm to other life; no person | — | — | Handled. Ahead | Convention [question 5]. The rule applies only if there is a line | — |
| **S7** Exoplanet rare earths (thought experiment) | Handled. Whoever would mine | Open line. No figure | Convention [question 5]. Harm to a biosphere; no person | — | — | Handled. Ahead | Convention [who judges]. "Too large to bear": the test is named and the judge is not | — |
| **S8** The crew of twelve (thought experiment; pilot) | Handled. Pilot. The company; the investors are shown | Handled. Pilot | Handled. Pilot | Handled. Pilot marked this strained (the household). Agreement is personal (ruling 36) | Handled. Pilot. The premium covers the danger seen and nothing else | Convention [whole act]. Pilot (strained): the launch causes the cost; the reserve builds by the ton | Open line. Pilot. What ten years away does | Convention [whole act; risk]. Pilot, under his correction: a single sum at the act. Expected value or in full |
| **N1** Platform attention (illustration) | Open line. The platform; no source | Convention [commons]. Whether attention is a commons | Convention [commons]. Zero for one user; a population over years is not settled | — | — | — | — | — |
| **N4** Slavery and forced labor (structure only) | Convention [question 2]. The chain is on the rows, the government beside them; held for Darity | Open line. No figure, by the book's own rule | Handled. Admits the labor and the lives | Handled. Seen and forced: the third test alone | — | Handled. All back; costs to descendants still arriving | Convention [who may say; open by choice]. Open by the author's choice, not because no figure can exist | Handled. Takers gone; the debt does not end; law and politics decide who answers |
| **N9** Ostrom's ground (types; the pair is still to be chosen) | Handled. The users take and bear | Open line. No case chosen yet | Handled. Each catch leaves less for the others now | Convention [own rule]. Rules made together: is that each user's agreement | — | — | — | — |
| **N13** Earth's air against Mars's air (thought experiment) | — | — | Handled. The picture behind the test: plenty hides a cost | — | — | — | — | — |
| **H1** Newport News coal dust | Handled. Two named owners, for handling and holding | Open line. Nothing can be filled yet | Convention [candidate]. Residents' accounts; no measured harm is on file | Handled. None | Handled. A fence declined is not a payment | Handled. A continuing act, split (ruling 23) | — | Open line. A remedy priced and declined |
| **H2** The stockpile (thought experiment) | Handled. The miner; the holder; the burner | — | Handled. A pile sheds dust for as long as it sits | — | — | Handled. Ruling 23's own case | — | — |
| **H5** The offshore oil worker (illustration) | Handled. The employer | Convention [the hour]. The unit is his time away | Handled. Admits depression and divorce, once sourced | Handled. He could not see the cost: uncovered | Handled. Hazard pay covers the danger seen and no other | Handled. Lived, then known | Open line. What long absence does | — |
| **H9** Rare earths needed to leave Earth (thought experiment) | Handled. Whoever uses them up | Open line. The rent as a floor; the rest open | Handled. The note's third sentence, as written | Handled. The unborn are at no table | — | Handled. Ahead | Handled. The rule governs before a deal | — |
| **C1-1** The colleague on a work visa | Handled. The employer | Convention [the hour]. The difference in pay is a gain; the hour's own cost line is not defined | Convention [the hour]. What the taking leaves him with less of is not said | Handled. The third test fails, on the author's understanding | Convention [the hour]. Whether a wage is set against the hour's own line | Handled. Look back | — | Open line. Nothing owed can be stated |
| **C1-3** Three generations of salaried work | Handled. The enterprise | Handled. Reads nothing owed: no cost is named | Handled. A gain to another is not a cost | Handled. Salaried by choice; nothing hidden is on file | — | Handled. Look back | — | — |
| **C1-4** The author's working years | Convention [later self]. His own later self; and two others | Open line. No figure of his enters any ledger | Convention [later self]. His own hours: no one else. The child and the spouse are someone else | Handled. His trade-offs were agreed; the two others were at no table | — | Handled. Look back | Open line. The two family lines | — |
| **C2-4** Company towns and scrip | Handled. The employer that owned the house, the store and the currency | Open line. Nothing can be filled | Convention [candidate]. The source carries its own counter-evidence | Handled. Bears on the third test | — | Handled. Look back | — | — |
| **C3-1** Striped bass: the moratorium and the decline now | Open line. Those who fished the stock down; many are the bearers | Open line. No figure on file | Handled. A stock taken faster than it renewed | Convention [own rule]. "By agreement" is unsourced; and whose agreement | Handled. The recovery is repair in kind, on the stock's own line | Handled. Overfishing: back. Fishing now: split | — | Open line. Repair by restraint; no reserve |
| **C3-2** Shad | Open line. No agreed cause, so no agreed taker | Open line. Nothing can be filled | Convention [candidate]. "The science on why has not converged" | — | — | Handled. Look back | Open line. The runs did not come back | — |
| **C3-3** Blue crab | Open line. No taker named | Open line. A count from the chapter; no source filed | Convention [candidate; shared cause]. "Changing conditions": no cause is assigned | — | — | Handled. Split | — | — |
| **C3-4** The menhaden reduction fishery | Handled. One operation, unnamed in the chapter; its buyers are shown | Open line. Nothing can be filled | Convention [candidate]. "Would in fact leave less": the science does not exist | Handled. A cap and a vote: shown, not counted (ruling 36) | — | Handled. A continuing act, split | — *Not reached: nothing on file says the loss could not be undone* | Open line. Nothing reserved |
| **C3-5** Runoff and the dead zones | Open line. Thousands of takers across six states | Convention [sink]. Nothing is drawn; the unit is the product that sheds the load | Handled. "Leave it worse" covers it | Handled. The bearers had no voice; a governments' agreement, not kept | Handled. Reductions at plants count in kind, on this line | Handled. Continuing: split | — | Open line. No reserve |
| **C3-6** Tangier and Smith Islands | Convention [question 2; shared cause]. Every burner, everyone upstream, those who fished | Open line. The cost is open | Convention [shared cause]. Three takings on one line; the share that is no one's act | Handled. None | — *Nothing is paid* | Handled. Acts done and continuing; the loss still arriving | Open line. A way of life and a speech | Open line. No reserve; the islanders asked government, not a taker |
| **C3-7** The knowledge that is not being passed on | Open line. Rides on whatever ended the work | Open line. Open for good | Handled. Admits it, inside another case | Handled. None | — | Handled. Look back | Open line. Cannot be priced or brought back | — |
| **C3-8** The Fox Hill crabber | Open line. No taker named; the decline has several causes | Convention [the hour]. He fills the gap with "more of himself" | Convention [candidate]. As the blue crab | Handled. What he says afterward is not agreement at the table | — | Handled. Split | — | — |
| **C3-9** The restoration paradox | Open line. For the closure, the state; for the old loss, as the reef | Open line. One line open | Handled. Screens out the market loss and the weather | Handled. None shown | Handled. Public repair shrinks the harm, not the debt | Handled. Split | — | Open line. Nothing for the watermen |
| **C4-1** The Niger Delta | Convention [question 2]. Operators by their acts; the state's part is not on file; burners for carbon | Convention [toward]. Compensation "captured before they arrived": paid, by the words | Handled. Admits spills, illness, lost fishing and the barrel itself | Handled. A colonial concession: shown, not counted (ruling 36) | Convention [toward]. As concept 1 | Handled. Production and flaring continue: split | Open line. Nine men hanged | Open line. "No bond was posted" |
| **C4-3** The Alaska Permanent Fund | Handled. The producers; the state | Open line. Open, pending a source | Convention [question 6]. A dividend paid out is not rent saved; and what "saved" measures | Convention [own rule]. A popular vote: agreement for those who voted yes? | Handled. The fund counts against the rent line only | Handled. Produced: back. In the ground: ahead | — | Handled. A reserve in law, for one line |
| **C5-1** Medical crowdfunding | Convention [commons]. No taker is named | Convention [commons]. No taking is named | — | — | Handled. Donors are "someone other than the taker", if there is one | — | — | — |
| **C5-2** Mexico and the BP spill | Handled. As Deepwater | Open line. Two payments filled; the costs they met are not itemized | Convention [candidate]. Whether the oil reached Mexican waters is contested | Handled. The government's release is not the fishermen's (ruling 36) | Handled. The payment counts only against the two costs it named | Handled. Look back | — | Handled. Restitution on two lines; none on the third |
| **C5-3** The Exxon Valdez and the herring | Handled. One taker, solvent and within the law's reach | Open line. Nothing filled until the record is read and filed | Convention [candidate; question 5]. The herring; the loss to people who never use the sound | Handled. A court-approved settlement is payment, not agreement | Convention [toward]. A punitive award paid to the bearers | Handled. One act, done | Open line. The herring, if the cause is ever settled | Handled. Restitution after the fact, by the taker |
| **C5-4** From the pension to the 401(k) | Convention [commons]. The employers, if moving a risk is a taking | Convention [commons]. No stock is drawn on | Convention [commons]. As concept 1 | Handled. Shown one side: the second test fails | — | Handled. The risk moved from 1978; it came due in 2008 | — | Convention [risk]. A risk moved with nothing behind it |
| **C5-5** Sweden: the bank rescue of 1992 | Handled. The banks and their owners | Convention [commons]. Whether a banking system is a commons | Convention [commons]. As concept 1 | Handled. A government's guarantee, shown (ruling 36) | Handled. A cost moved to the public and was then made good by the takers | Handled. Look back | — | Handled. Restitution after the fact, out of the owners' holdings |
| **C5-6** Social Security | Convention [commons]. Congress in 1972, if a promise is a commons | Convention [commons]. What is drawn on is "a promise between generations" | Convention [commons]. As concept 1 | Handled. A statute: shown, not counted. The unborn were at no table (ruling 36) | Handled. Later workers' taxes are the bearers paying, not cover | Handled. The act is done; the shortfall still to arrive belongs to the look back | — | Handled. Takers beyond reach; law and politics decide who answers |
| **C5-7** The phone in your pocket (illustration) | Convention [question 2]. Uses the unit; causes none of the cost at the ponds | — | Handled. The buyer's own act leaves no one with less | — | — | — | — | Convention [question 2]. Shown, not charged |
| **C5-9** Bonds that already exist | Convention [a levy]. Today's producers fund the debts of companies that are gone | Handled. A sum set aside toward a named cost counts on that line | — | — | Handled. A reclamation bond covers reclamation only | Handled. Set ahead of the taking | — | Handled. The reserve exists in law, and is too small |
| **C6-1** Three cases built to read zero (illustrations) | Handled. An owner; a pit operator; a commuter | Handled. Reads zero three ways | Handled. Screens the market loss; a renewing stock has no line for the unit | Handled. The commuter who knew | Handled. A bond covers its own damage | — | — | Handled. A bond sized to the damage |
| **C7-2** The builders at Giza | Handled. The king; gone, with no one required to pay his debts | Convention [the hour]. What the line for a year of forced labor is | Handled. Admits the years and the bodies | Handled. Seen and not free: the third test alone | Convention [toward]. Food, care and burial: toward what cost | Handled. Look back | Convention [who may say; open by choice]. The author declines to price it; a figure could exist | Handled. The debt does not end; no one answers |
| **C7-3** The conscripts of the Qin wall and tomb | Handled. The Qin state; gone | Convention [the hour]. As Giza | Handled. Admits the years and the deaths | Handled. As Giza | — *Nothing paid is on file* | Handled. Look back | Convention [who may say; open by choice]. As Giza | Handled. As Giza |
| **C7-5** Certified, and the cost still where it was | — | — | — | — | Convention [toward]. A buyer's premium that reaches no bearer | — | — | Handled. A bond its issuer can certify as paid is not one |
| **C9-1** The deep seabed (pilot) | Handled. Pilot. None yet for mining | Open line. Pilot. Every line open | Convention [question 5]. Pilot (strained): no person bears | Handled. Pilot marked this strained. A treaty body's yes is shown, not counted (ruling 36) | Handled. Pilot | Handled. Pilot. The 1979 test: back. All else: ahead | Open line. Pilot. Open; the rule has nothing on file to weigh | Convention [no amount]. Pilot (strained): every figure is open, so no reserve can be sized |
| **C9-2** The United States helium reserve | Handled. The United States as seller: a government as a taker by its own act | Open line. Open, pending the review read at the source | Handled. The note: an owner, a price, and the rent as a floor | Handled. A statute: shown, not counted (ruling 36) | — | Handled. Sales: back. What remains: ahead | — | Open line. Nothing saved for later people is on file |
| **C9-4** Carbon already charged | Handled. The burner pays for its own act | Convention [toward]. Paid by the taker, toward carbon, to a treasury | — | — | Convention [toward]. As concept 1 | — | — | Open line. A charge is not a reserve held for the bearer |
| **C9-5** Stocks already held back | Open line. Mountain Pass: a bankrupt owner and a later buyer; who paid is not on file | Handled. A unit left in place: no cost arises | — | — | — | Handled. A stockpile held is a continuing act | Handled. Real instances of keeping an option | Handled. Not a reserve: a unit not taken |
| **C9-6** Cobalt from the Democratic Republic of the Congo | Convention [question 2]. The mines' operators on the row; the chain beside it | Open line. A count named, not yet read | Handled. Admits what the work does to the children | Handled. A child cannot agree, and no one can for a child (ruling 36) | — | Handled. Continuing: split | Open line. A childhood | Open line. Nothing on file |
| **C10-1** The Black Hills (pilot; structure only) | Handled. Pilot. A government as a taker by its own act | Handled. Pilot, by ruling 67: set aside, not accepted | Handled. Pilot | Handled. Pilot, by ruling 67: a sum set aside is not agreement | Handled. Pilot. The rations were no offset | Handled. Pilot marked this strained. Holding the land is split by ruling 23 | **FAILS**. Pilot (broke): who may say it cannot be priced; and it could be undone | Handled. Pilot. Held on who answers |
| **C10-2** The people in the room (illustration) | — | Convention [the hour]. Three wage workers with no cost named | — | — | — | — | — | — |

### 4b. The six choices

| Case | Choice 1: the right not to bear a cost is the bearer's | Choice 2: counted only if someone bears it | Choice 3: nothing set against one cost counts against another | Choice 4: each cost to the party whose act causes it | Choice 5: a cost from an act done is counted now | Choice 6: no figure, and a rule decides |
|---|---|---|---|---|---|---|
| **A1** McDowell County coal | Handled. Bearers named; none agreed | Handled. Every admitted line has people on it, some not yet born | Handled. Black-lung money counts only against black lung | Convention [question 2; the remedy]. Carbon is the burner's; Bailey's cancer came from the treatment | Handled. Black lung and carbon are still arriving from acts done | Open line. No figure for a miner's life, by the author's choice |
| **A2** Deepwater Horizon | Handled. Bearers on the coast named; none agreed | Convention [question 5]. As concept 2 | Handled. The taker's total cannot be subtracted whole | Open line. Other parties' acts are not on file | Handled. Damage still arriving is counted now | Open line. As concept 6 |
| **A3** Libby, Montana (pilot) | Handled. Residents were at no table | Handled. Bearers are people, in Libby and under distant attics | Handled. The reimbursement counts only against the cleanup | Handled. Pilot | Handled. Deaths after 2011 are still arriving | Open line. As concept 6 |
| **A4** Baotou | Handled. Bearers named; none agreed | Handled. Villagers now, and later people | — | Convention [question 2]. The plants are charged; the chain is shown beside | Handled. Damage to health and land still arriving | Open line. As concept 6 |
| **A5** Norway's oil and gas (pilot) | Handled. Later Norwegians were at no table | Handled. Bearers are people, in Norway and far from it | Handled. The choice that undoes the printed figure | Convention [question 2]. Pilot: the open question. The carbon is the burner's | Handled. Carbon from barrels already burned is counted now | — |
| **A6** The Chesapeake oyster reef | Handled. No bearer agreed | Handled. A reef counted through those it leaves with less | Handled. One river's loss, one river's spending | Convention [shared cause]. As concept 2 | Handled. The loss is still being carried | — |
| **W2** The commute trade | Handled. He could not see what he agreed to | Convention [later self]. As concept 2 | — | Handled. His own act | Handled. The hours arrived after the signing | — |
| **W4** The 2008 financial crisis | Handled. Bearers named; none agreed knowingly | Handled. Households, workers, the public | Handled. "The public got its money back" answers one line only | Convention [shared cause]. One household on three lines; many takers, one loss | Handled. Lost growth of savings still arriving | — |
| **W6** The Butler pacemaker | Handled. The case that tests this choice hardest | Handled. Two bearers, in one house | — | Handled. Charges those who acted, whatever their intent | Handled. Years of care followed the one act | Open line. As concept 6 |
| **W7** Opioids in Appalachia | Handled. Bearers named; none agreed knowingly | Handled. People, and children after them | Handled. Pleas and fines sit on their own line | Convention [shared cause]. Several takers, one loss; it overlaps McDowell's town line | Handled. As concept 5 | Open line. As concept 6 |
| **S1** Mars colony water (thought experiment) | Handled. Ten thousand bearers, one decision-maker | Convention [question 5]. As concept 2 | — | Handled. The consortium's act | — | Handled. Decided with no figure, as the choice says |
| **S2** Asteroid iron (thought experiment) | — | Handled. The choice gives zero here, as it should | — | — | — | — |
| **S3** Lunar helium-3 (thought experiment) | Handled. Bearers not yet born | Handled. Later people | — | — | — | Handled. As concept 6 |
| **S4** Comet flyby (thought experiment) | — | Handled. No bearer, no cost | — | — | — | Handled. The rule is not needed |
| **S5** A Mars colony mining its own rare earths (thought experiment) | Handled. The choice that changes the appendix's zero | Handled. Each member is a bearer | — | Handled. The colony's own act | — | — |
| **S6** Europa (thought experiment) | — | Convention [question 5]. The choice this case tests | — | — | — | Convention [question 5]. As concept 6 |
| **S7** Exoplanet rare earths (thought experiment) | — | Convention [question 5]. As concept 2 | — | — | — | Convention [who judges]. As concept 6 |
| **S8** The crew of twelve (thought experiment; pilot) | Handled. Four costs, sorted by what the crew could see | Handled. The crew and their households | Handled. One payment, one cost | Handled. Pilot | Handled. From launch day the whole of the rescue risk is owed | Open line. As concept 6 |
| **N1** Platform attention (illustration) | — | Handled. Users would be the bearers | — | — | — | — |
| **N4** Slavery and forced labor (structure only) | Handled. The plainest case of a bearer who could not refuse | Handled. The enslaved; their descendants | — | Convention [question 2]. As the taker | Handled. As concept 5 | Convention [who may say]. As concept 6 |
| **N9** Ostrom's ground (types; the pair is still to be chosen) | Convention [own rule]. As concept 3 | Handled. The users themselves | — | Handled. Each user's own act | — | — |
| **N13** Earth's air against Mars's air (thought experiment) | — | — | — | — | — | — |
| **H1** Newport News coal dust | Handled. Neighbors of the piles; none agreed | Handled. Residents | — | Handled. The case that decided this choice | Handled. Dust breathed now, illness later | — |
| **H2** The stockpile (thought experiment) | — | — | — | Handled. Three acts, three parties | Handled. Burning still to come is the look ahead | — |
| **H5** The offshore oil worker (illustration) | Handled. The standard a reader can reject (ruling 37) | Handled. The worker and his household | Handled. As concept 4 | Handled. The employer's act | Handled. As concept 5 | Open line. As concept 6 |
| **H9** Rare earths needed to leave Earth (thought experiment) | Handled. Bearers not yet born | Handled. Later people | — | — | — | Handled. As concept 6 |
| **C1-1** The colleague on a work visa | Handled. A bearer who saw the cost and could not refuse | Handled. One man and his family | — | Handled. The employer's act | — | — |
| **C1-3** Three generations of salaried work | Handled. No bearer of an uncovered cost | Handled. No one is named as left with less | — | — | — | — |
| **C1-4** The author's working years | Handled. Two bearers who did not agree | Convention [later self]. As concept 2 | — | Handled. His own act, and the employer's | Handled. As concept 5 | Open line. As concept 6 |
| **C2-4** Company towns and scrip | Handled. A bearer with one employer and one store | Handled. Miners and their households | — | Handled. The employer's act | — | — |
| **C3-1** Striped bass: the moratorium and the decline now | Convention [own rule]. As concept 3 | Handled. Watermen, anglers, everyone who eats the fish | — | Convention [the remedy; shared cause]. The closure's cost; warming in the decline now | Handled. As concept 5 | — |
| **C3-2** Shad | — | Handled. The fishers | — | Convention [shared cause; the remedy]. No single cause; the closure's cost | Handled. As concept 5 | Open line. As concept 6 |
| **C3-3** Blue crab | — | Handled. The watermen | — | Convention [shared cause]. As concept 2 | Handled. As concept 5 | — |
| **C3-4** The menhaden reduction fishery | Handled. No bearer agreed | Convention [question 5]. The ospreys: no person | — | Handled. The operation's act | Handled. As concept 5 | — |
| **C3-5** Runoff and the dead zones | Handled. No bearer agreed | Handled. Watermen and all who use the Bay | Handled. As concept 4 | Convention [shared cause]. One cost, thousands of acts | Handled. As concept 5 | — |
| **C3-6** Tangier and Smith Islands | Handled. Named bearers; none agreed | Handled. Present, named bearers of a carbon cost | — | Convention [question 2; shared cause]. As the taker | Handled. The plainest real case of a cost still arriving | Open line. The rule has nothing left to decide |
| **C3-7** The knowledge that is not being passed on | Handled. No bearer agreed | Handled. The communities | — | Convention [shared cause]. The taker is the taker of the case it rides on | Handled. As concept 5 | Open line. As concept 6 |
| **C3-8** The Fox Hill crabber | Handled. Not asked; the ledger does not speak for him | Handled. One man | — | Convention [shared cause]. As the blue crab | Handled. As concept 5 | — |
| **C3-9** The restoration paradox | Handled. Watermen did not agree to the closure | Handled. The watermen | Handled. As concept 4 | Convention [the remedy]. The sanctuaries' cost falls on those who bore the first loss | Handled. As concept 5 | — |
| **C4-1** The Niger Delta | Handled. Bearers named; none agreed | Handled. The Delta's communities; later Nigerians | Handled. The state's revenue is no cover for the Delta's costs | Convention [question 2]. As the taker | Handled. Oil in the soil still arriving | Open line. As concept 6 |
| **C4-3** The Alaska Permanent Fund | Convention [own rule]. As concept 3 | Handled. Later Alaskans | Handled. As concept 4 | Convention [question 2]. The carbon is the burner's | Handled. As concept 5 | — |
| **C5-1** Medical crowdfunding | — | Handled. The families | — | — | — | — |
| **C5-2** Mexico and the BP spill | Handled. The fishermen agreed to nothing | Handled. The public; the fishing communities | Handled. The cleanest real instance of this choice | Handled. As Deepwater | Handled. As concept 5 | — |
| **C5-3** The Exxon Valdez and the herring | Handled. Three groups of bearers; none agreed | Convention [question 5]. A measured loss to people who never use the place | Handled. The fine and the punishment sit on their own line | Convention [shared cause]. Disease and predation are named beside the spill | Handled. The crash came four years after the act | Open line. As concept 6 |
| **C5-4** From the pension to the 401(k) | Handled. Workers saw one side | Handled. Workers | — | Handled. The employers' act | Handled. As concept 5 | — |
| **C5-5** Sweden: the bank rescue of 1992 | Handled. Depositors were protected; the public carried the risk | Handled. Depositors; the public | Handled. As concept 4 | Handled. The owners took the loss for their banks' acts | Handled. As concept 5 | — |
| **C5-6** Social Security | Handled. "None of them could refuse" | Handled. Some bearers also gained | — | Handled. The act of 1972 | Handled. The plainest case of this choice | — |
| **C5-7** The phone in your pocket (illustration) | — | — | — | Convention [question 2]. The item held open with the core | — | — |
| **C5-9** Bonds that already exist | — | — | Handled. As concept 4 | Convention [a levy]. As the taker | Handled. Posted before the damage | — |
| **C6-1** Three cases built to read zero (illustrations) | Handled. Agreement that passes all three tests | Handled. No one left with less | Handled. As concept 4 | — | — | — |
| **C7-2** The builders at Giza | Handled. Full knowledge, no power to refuse | Handled. The laborers | — | Handled. The king's act | — | Convention [who may say]. As concept 6 |
| **C7-3** The conscripts of the Qin wall and tomb | Handled. As Giza | Handled. Conscripts, prisoners, convicts | — | Handled. The state's act | — | Convention [who may say]. As concept 6 |
| **C7-5** Certified, and the cost still where it was | — | — | Handled. A certificate covers no cost | Convention [question 2]. The payer is the buyer | — | — |
| **C9-1** The deep seabed (pilot) | Handled. "Mankind as a whole" was at no table | Convention [question 5]. As concept 2 | Handled. Nothing is set aside, so nothing to sort | Handled. Pilot | Handled. The 1979 strip still shows | Open line. As concept 6 |
| **C9-2** The United States helium reserve | Handled. Later people were at no table | Handled. Later users | — | Handled. The seller's act; the users' acts | Handled. As concept 5 | — |
| **C9-4** Carbon already charged | — | — | Handled. The border charge deducts what was already charged | Handled. Charged where ruling 10 puts it | — | — |
| **C9-5** Stocks already held back | — | — | — | — | — | Handled. Options kept, for other reasons |
| **C9-6** Cobalt from the Democratic Republic of the Congo | Handled. Bearers who cannot agree at all | Handled. The children | — | Convention [question 2]. As the taker | Handled. As concept 5 | Open line. As concept 6 |
| **C10-1** The Black Hills (pilot; structure only) | Handled. The choice the refusal rests on | Handled. A nation | Handled. As concept 4 | Handled. Pilot | Handled. As concept 5 | **FAILS**. As concept 6: the same failure, seen from the choice |
| **C10-2** The people in the room (illustration) | — | — | — | — | — | — |

### 4c. The bookkeeping rules of the template

| Case | The unit and the reading date | The states of a line | The floor | One price year | Beside the rows |
|---|---|---|---|---|---|
| **A1** McDowell County coal | Handled. The ton. The case's years are to be stated once (stop 11a) | Convention [candidate; open by choice]. Four candidate lines; one line open by choice | Convention [question 4]. No floor: no line has a cost and a cover from the same party | Convention [carry forward; per unit]. A 2023 figure on a century of tons; national payments over county tons | Handled. The tax on later coal sits on its own line (stop 12) |
| **A2** Deepwater Horizon | Convention [whole act]. The unit is one blowout, not a barrel | Convention [a death as a count]. Eleven deaths as a count; no source is filed | Open line. No floor: no line is itemized | Convention [carry forward]. Charges booked from 2010 to 2018 | Convention [toward]. Penalties shown apart; the gain figure is unsourced |
| **A3** Libby, Montana (pilot) | Handled. The whole; no tonnage is on file | Convention [a death as a count; repair as the figure]. A count for deaths; the cleanup's cost stands in for the harm | Convention [question 4]. The floor rests on one row | Convention [carry forward]. A 2008 payment against two decades of spending | Handled. The alleged profit is shown and never netted (stop 7) |
| **A4** Baotou | Handled. A ton of oxide | Handled. Open, pending sources. The cleanup range ties to no source | Open line. No floor | — | Open line. The revenue figures are unsourced |
| **A5** Norway's oil and gas (pilot) | Handled. A barrel of oil equivalent | Handled. The rent is filled as a proxy | Convention [question 4; question 6]. Not established: the cover is open on two lines | Convention [carry forward]. The fund today against rent summed over past years | Convention [toward]. Norway's carbon tax goes to its treasury |
| **A6** The Chesapeake oyster reef | Handled. The whole. An acre is the thing damaged, not the thing taken | Convention [repair as the figure; open by choice]. Rebuilding cost as the figure; the fishery line open by choice | Open line. The floor is a repair figure; the cover is the public's, not the takers' | Convention [carry forward; per unit]. A loss of 1910 to 1981; spending not split by river | Handled. Public money is shown as a cost that moved, not as cover |
| **W2** The commute trade | Convention [the hour]. An hour of his own life | Handled. Open | — | — | Handled. The saving in rent is a gain, shown beside |
| **W4** The 2008 financial crisis | Convention [commons; whole act]. The whole; no unit | Convention [candidate]. Foreclosures as a count; the wealth total is a candidate | Open line. No floor | Convention [carry forward]. Losses of 2008 against later repayments | Convention [risk]. Public money lent and repaid; the risk carried meanwhile is open |
| **W6** The Butler pacemaker | Convention [whole act; the hour]. One implant; or a year of a life | Handled. Hours filled for 2002 only | Open line. No floor | — | Handled. The fees are shown as gains |
| **W7** Opioids in Appalachia | Convention [commons; the hour]. The whole; or a year of a life | Convention [a death as a count]. A rate is on file, not a count | Open line. No floor | Convention [carry forward]. Harm since the late 1990s; payments in 2007, 2020, 2022 | Handled. Withdrawals shown as gain, held until the source is read (16.2) |
| **S1** Mars colony water (thought experiment) | Handled. The whole; all ahead | Handled. Open lines only | — | — | Handled. The habitat's share of the profit, shown |
| **S2** Asteroid iron (thought experiment) | Handled. A ton of iron | Handled. Zero: looked for and not there | Handled. A floor of zero | — | — |
| **S3** Lunar helium-3 (thought experiment) | Handled. A unit of helium-3 | Handled. Open | — | — | — |
| **S4** Comet flyby (thought experiment) | Handled. The whole | Handled. Zero | Handled. A floor of zero | — | — |
| **S5** A Mars colony mining its own rare earths (thought experiment) | Handled. A ton | Handled. Covered for some, open for others | — | — | — |
| **S6** Europa (thought experiment) | Handled. The whole | Convention [question 5]. Open for good, or no line at all | — | — | — |
| **S7** Exoplanet rare earths (thought experiment) | Handled. The whole | Handled. Open for good | — | — | Handled. The need is a benefit: outside the ledger, inside the rule |
| **S8** The crew of twelve (thought experiment; pilot) | Convention [whole act]. A ton shipped, for costs caused by one launch | Handled. Invented numbers, each labelled | Handled. The open line reads as a floor | — | Convention [risk]. A reserve released while a line is still open |
| **N1** Platform attention (illustration) | Convention [commons; the hour]. An hour of attention | — | — | — | — |
| **N4** Slavery and forced labor (structure only) | Convention [the hour]. A year of a life | Convention [open by choice]. The line is open by choice | — | Convention [carry forward]. Where the rule matters most; their treatment is the reference | Open line. Who holds what was gained is not on file |
| **N9** Ostrom's ground (types; the pair is still to be chosen) | — | Handled. Would read covered, by agreement | — | — | — |
| **N13** Earth's air against Mars's air (thought experiment) | — | — | — | — | — |
| **H1** Newport News coal dust | Handled. A ton handled | Convention [candidate]. The health line is a candidate | Open line. No floor | — | Handled. The fence's price is a cost to prevent, kept apart |
| **H2** The stockpile (thought experiment) | Handled. A ton held | — | — | — | — |
| **H5** The offshore oil worker (illustration) | Convention [the hour]. A year away | Handled. Open, pending a source | — | — | — |
| **H9** Rare earths needed to leave Earth (thought experiment) | Handled. A ton | Handled. A floor and an open remainder on one line | Handled. A floor | — | — |
| **C1-1** The colleague on a work visa | Convention [the hour]. An hour of his working life | Handled. Open; nothing can be sourced | — | — | Handled. The difference in pay is shown as what was gained |
| **C1-3** Three generations of salaried work | Handled. An hour of salaried work | Handled. Zero | Handled. A floor of zero | — | Handled. The value that went to the enterprise, shown |
| **C1-4** The author's working years | Convention [the hour]. An hour of his own life | Handled. Open for good | — | — | — |
| **C2-4** Company towns and scrip | Convention [the hour]. An hour of a miner's work | Convention [candidate]. A candidate the source does not establish | — | Convention [carry forward]. A cost a century old | — |
| **C3-1** Striped bass: the moratorium and the decline now | Handled. The whole stock | Convention [candidate]. The share of the present decline that is fishing | Open line. No floor | Convention [carry forward]. Five years lost in the 1980s | — |
| **C3-2** Shad | Handled. The whole | Convention [candidate]. A candidate that may stay one | — | — | — |
| **C3-3** Blue crab | Handled. The whole | Convention [candidate]. A candidate line | — | — | — |
| **C3-4** The menhaden reduction fishery | Handled. A ton taken from the Bay | Convention [candidate]. Two candidate lines | Open line. No floor | — | Handled. Where the value goes, shown |
| **C3-5** Runoff and the dead zones | Convention [sink]. A bushel, an animal, a paved acre | Handled. Open | Open line. No floor | — | — |
| **C3-6** Tangier and Smith Islands | Convention [sink]. The whole island; the units are other people's products | Handled. Open, and open for good | Open line. No floor | — | — |
| **C3-7** The knowledge that is not being passed on | Handled. The whole | Handled. Open for good | — | — | — |
| **C3-8** The Fox Hill crabber | Convention [the hour]. An hour of his life | Convention [candidate]. A candidate line | — | — | — |
| **C3-9** The restoration paradox | Handled. The whole fishery | Handled. One line open; one not a cost | Open line. No floor | — | — |
| **C4-1** The Niger Delta | Handled. A barrel | Convention [a death as a count; repair as the figure]. The one assessment is a cost of repair | Open line. No floor | Convention [per unit]. One region is measured | Handled. The state's take, and who captured it, shown |
| **C4-3** The Alaska Permanent Fund | Handled. A barrel | Handled. Open, pending a source | Convention [question 6]. As concept 2 | Convention [carry forward]. Deposits since 1976 against a fund today | Handled. The dividend is shown as paid to the living |
| **C5-1** Medical crowdfunding | Convention [commons]. No unit | Handled. Two shares filled from the figure ledger | — | — | — |
| **C5-2** Mexico and the BP spill | Convention [whole act]. As Deepwater | Convention [candidate]. Two lines with a filled payment; one candidate | Open line. No floor on the fishermen's line | Convention [carry forward]. A 2018 payment for costs from 2010 | Handled. The release is shown as a fact |
| **C5-3** The Exxon Valdez and the herring | Convention [whole act]. One grounding | Convention [candidate; repair as the figure]. The herring a candidate; the cleanup a cost of repair | Open line. No floor until the record is filed | Convention [carry forward]. Payments from 1991 to 2008 | Convention [toward]. A fine forgiven; a punitive award capped |
| **C5-4** From the pension to the 401(k) | Convention [commons]. No unit | Handled. Open | — | — | — |
| **C5-5** Sweden: the bank rescue of 1992 | Convention [commons; whole act]. The whole | Handled. Open; the estimates differ | Open line. No floor | Convention [carry forward]. Money out in 1992, back over years | Convention [risk]. Money put up and returned; the risk carried meanwhile |
| **C5-6** Social Security | Convention [commons; whole act]. The whole, read as one statute | Handled. Filled in the ruled form (stops 5a to 5d) | Open line. A projection, not a floor | Convention [carry forward]. A seventy-five-year projection | Handled. The political reward shown as what was gained |
| **C5-7** The phone in your pocket (illustration) | — | — | — | — | Handled. The buyer's gain is shown beside the rows |
| **C5-9** Bonds that already exist | Convention [per unit]. Set by the site, not by the ton | Handled. Filled for the industry; open for a site | Open line. The shortfall is the industry's, not a site's | Convention [carry forward; per unit]. Industry totals over many years | Handled. The tax on its own line (stop 12) |
| **C6-1** Three cases built to read zero (illustrations) | Handled. A tree, a load of sand, an hour | Handled. Zero and covered are different states | Handled. A floor of zero | — | — |
| **C7-2** The builders at Giza | Convention [the hour]. A year of a life | Convention [open by choice]. Open by choice | — | Convention [carry forward]. Forty-five centuries | Handled. What the king gained, shown |
| **C7-3** The conscripts of the Qin wall and tomb | Convention [the hour]. A year of a life | Convention [open by choice; a death as a count]. The counts are one historian's and are contested | — | Convention [carry forward]. Twenty-two centuries | Handled. The wall and the tomb, shown |
| **C7-5** Certified, and the cost still where it was | — | — | — | — | Convention [toward]. Where the premium went is not known |
| **C9-1** The deep seabed (pilot) | Handled. A ton of nodules, or a contract area | Handled. Every line open | Open line. No floor | — | Handled. Thirteen areas held back, shown |
| **C9-2** The United States helium reserve | Handled. A unit of helium | Handled. Open, pending a source | Open line. No floor | Convention [carry forward]. Sales since 1996 | Handled. Selling cheap moved the rent to buyers: shown as their gain |
| **C9-4** Carbon already charged | Convention [per unit]. Levied by place and year; reckoned by the ton | — | Convention [question 4]. The open payment on every carbon line | Convention [carry forward]. Charges of many years against one damage figure | — |
| **C9-5** Stocks already held back | — | — | — | — | — |
| **C9-6** Cobalt from the Democratic Republic of the Congo | Convention [the hour]. A ton; or a year of a child's life | Handled. Open until the two reports are read | Open line. No floor | — | — |
| **C10-1** The Black Hills (pilot; structure only) | Convention [whole act]. The whole, read as the Act of 1877 | Convention [who may say]. No state fits a line the court priced and the bearer says has no price | — *No figure is entered* | Convention [carry forward]. The court's rule: value at the act, plus interest | Handled. The rations shown apart; the land held since, shown |
| **C10-2** The people in the room (illustration) | Convention [the hour]. An hour of work | — | — | — | — |

### 4d. The marks by column

| Column | Handled | Open line | Needs a convention | Fails | Not reached |
|---|---|---|---|---|---|
| The taker | 31 | 12 | 14 | 0 | 3 |
| 1. The severed cost | 8 | 28 | 20 | 0 | 4 |
| 2. How costs are found; the unit itself | 29 | 0 | 25 | 0 | 6 |
| 3. What counts as covered | 41 | 0 | 3 | 0 | 16 |
| 4. No offsetting | 21 | 0 | 8 | 0 | 31 |
| 5. Both ways; the reading date | 50 | 0 | 1 | 0 | 9 |
| 6. Cannot be priced or undone | 5 | 16 | 5 | 1 | 33 |
| 7. The commons bond | 19 | 16 | 5 | 0 | 20 |
| Choice 1: the right not to bear a cost is the bearer's | 41 | 0 | 3 | 0 | 16 |
| Choice 2: counted only if someone bears it | 43 | 0 | 9 | 0 | 8 |
| Choice 3: nothing set against one cost counts against another | 22 | 0 | 0 | 0 | 38 |
| Choice 4: each cost to the party whose act causes it | 24 | 1 | 22 | 0 | 13 |
| Choice 5: a cost from an act done is counted now | 37 | 0 | 0 | 0 | 23 |
| Choice 6: no figure, and a rule decides | 5 | 16 | 5 | 1 | 33 |
| The unit and the reading date | 27 | 0 | 28 | 0 | 5 |
| The states of a line | 31 | 0 | 21 | 0 | 8 |
| The floor | 6 | 21 | 5 | 0 | 28 |
| One price year | 0 | 0 | 22 | 0 | 38 |
| Beside the rows | 23 | 2 | 7 | 0 | 28 |

### 4e. Every cell marked as a failure

- **C10-1, 6. Cannot be priced or undone.** Pilot (broke): who may say it cannot be priced; and it could be undone
- **C10-1, Choice 6: no figure, and a rule decides.** As concept 6: the same failure, seen from the choice

### 4f. Every cell that waits on a convention, gathered by convention

| Convention | Standing | Cases | Cells | Where |
|---|---|---|---|---|
| whole act | his remark, not ruled | 9 | 11 | A2 (unit); W4 (unit); W6 (unit); S8 (5, 7, unit); C5-2 (unit); C5-3 (unit); C5-5 (unit); C5-6 (unit); C10-1 (unit) |
| question 2 | open | 10 | 18 | A1 (taker, ch4); A4 (taker, ch4); A5 (ch4); N4 (taker, ch4); C3-6 (taker, ch4); C4-1 (taker, ch4); C4-3 (ch4); C5-7 (taker, 7, ch4); C7-5 (ch4); C9-6 (taker, ch4) |
| question 4 | open; provisional | 4 | 7 | A1 (1, floor); A3 (1, floor); A5 (1, floor); C9-4 (floor) |
| question 5 | open | 7 | 16 | A2 (2, ch2); S1 (2, ch2); S6 (2, 6, ch2, ch6, states); S7 (2, ch2); C3-4 (ch2); C5-3 (2, ch2); C9-1 (2, ch2) |
| question 6 | open | 2 | 4 | A5 (2, floor); C4-3 (2, floor) |
| who may say | not ruled (beneath question 1) | 4 | 7 | N4 (6, ch6); C7-2 (6, ch6); C7-3 (6, ch6); C10-1 (states) |
| risk | open (beneath question 3) | 4 | 5 | W4 (beside); S8 (7, beside); C5-4 (7); C5-5 (beside) |
| a death as a count | provisional; step 4 | 5 | 6 | A2 (states); A3 (6, states); W7 (states); C4-1 (states); C7-3 (states) |
| repair as the figure | provisional; step 4 | 4 | 4 | A3 (states); A6 (states); C4-1 (states); C5-3 (states) |
| carry forward | a rule to build | 21 | 21 | A1 (year); A2 (year); A3 (year); A5 (year); A6 (year); W4 (year); W7 (year); N4 (year); C2-4 (year); C3-1 (year); C4-3 (year); C5-2 (year); C5-3 (year); C5-5 (year); C5-6 (year); C5-9 (year); C7-2 (year); C7-3 (year); C9-2 (year); C9-4 (year); C10-1 (year) |
| per unit | a rule to build | 5 | 6 | A1 (year); A6 (year); C4-1 (year); C5-9 (unit, year); C9-4 (unit) |
| commons | new | 8 | 23 | W4 (1, 2, unit); W6 (1); W7 (1, unit); N1 (1, 2, unit); C5-1 (taker, 1, unit); C5-4 (taker, 1, 2, unit); C5-5 (1, 2, unit); C5-6 (taker, 1, 2, unit) |
| the hour | new | 14 | 23 | W2 (unit); W6 (1, unit); W7 (unit); N1 (unit); N4 (unit); H5 (1, unit); C1-1 (1, 2, 4, unit); C1-4 (unit); C2-4 (unit); C3-8 (1, unit); C7-2 (1, unit); C7-3 (1, unit); C9-6 (unit); C10-2 (1, unit) |
| sink | new | 2 | 3 | C3-5 (1, unit); C3-6 (unit) |
| later self | new | 2 | 7 | W2 (taker, 2, 7, ch2); C1-4 (taker, 2, ch2) |
| shared cause | new | 11 | 15 | A6 (2, ch4); W4 (ch4); W7 (ch4); C3-1 (ch4); C3-2 (ch4); C3-3 (2, ch4); C3-5 (ch4); C3-6 (taker, 2, ch4); C3-7 (ch4); C3-8 (ch4); C5-3 (ch4) |
| candidate | new | 11 | 20 | A1 (states); W4 (2, states); H1 (2, states); C2-4 (2, states); C3-1 (states); C3-2 (2, states); C3-3 (2, states); C3-4 (2, states); C3-8 (2, states); C5-2 (2, states); C5-3 (2, states) |
| the remedy | new | 4 | 4 | A1 (ch4); C3-1 (ch4); C3-2 (ch4); C3-9 (ch4) |
| toward | new | 8 | 13 | A2 (4, beside); A5 (beside); W7 (4); C4-1 (1, 4); C5-3 (4, beside); C7-2 (4); C7-5 (4, beside); C9-4 (1, 4) |
| a levy | new | 2 | 3 | A1 (taker); C5-9 (taker, ch4) |
| own rule | new | 3 | 6 | N9 (3, ch1); C3-1 (3, ch1); C4-3 (3, ch1) |
| open by choice | new | 5 | 8 | A1 (states); A6 (states); N4 (6, states); C7-2 (6, states); C7-3 (6, states) |
| no amount | new; step 4 | 1 | 1 | C9-1 (7) |
| no holder | new | 0 | 0 | Folded rows only (see part 3.4) |
| roles | new | 1 | 1 | A5 (taker) |
| who judges | new | 1 | 2 | S7 (6, ch6) |

### 4g. The same cells, gathered under the five cross-case questions of part 6

| Question | Conventions under it | Cases | Cells |
|---|---|---|---|
| **A. What is in scope** | commons; the hour; sink; later self; question 5 | 28 | 72 |
| **B. Who caused it** | question 2; the remedy; shared cause; candidate; no holder; roles | 25 | 58 |
| **C. What counts as paid** | toward; a levy; question 4; question 6 | 12 | 27 |
| **D. Whose agreement counts** | own rule | 3 | 6 |
| **E. How a line is measured** | carry forward; per unit; whole act; a death as a count; repair as the figure; risk; no amount; open by choice; who may say; who judges | 27 | 71 |

A cell with two tags is counted under each. A case is counted once under each question.

*Where:* 1 to 7 are the concepts; ch1 to ch6 the choices; unit, states, floor, year and beside are the bookkeeping columns.

<!-- TABLE-END -->

**Four pilot cells are entered differently from the pilot file, all in the same direction.** The pilot marked
each "strained" because it worked only with a convention the core does not state. In each, that convention is
one he has ruled (ruling 23 or ruling 36), and the kickoff lists both as ruled, so the cell is marked handled
and says so: Libby and the Black Hills under concept 5 (a continuing act is split at the reading date); the
seabed and the crew under concept 3 (agreement is personal, and a body's agreement is shown and not counted).
Every other pilot mark is carried as it stood.

---

## 5. The failure, as a question for him

**One failure, in two cells of one case: the Black Hills under concept 6 and under choice 6.** It is carried
from the pilot ledgers. Ruling 67 settled the other two cells the pilot had marked. No other case in the
inventory produced a failure.

**What fails.** Concept 6 covers a loss that "cannot be priced and cannot be undone". Both halves miss this
case.

- *Cannot be undone.* The land is still there, and its return is what is asked. So by its wording concept 6
  does not apply, and the row is an ordinary row.
- *Cannot be priced.* The gloss recorded with ruling 24 says this means "no sourced figure exists or can
  exist". A court set a figure.

So on the core's wording the land's row is a priced row, covered up to the sum set aside and shown as "set
aside, not accepted". Chapter 10 says the opposite: "The land is not substitutable by money. Not at any
amount." The case cannot bear the answer the wording gives.

**The question.** How should the ledger read a loss that a court has priced and that the bearer says has no
price, where the thing taken still exists?

**Three ways to answer it,** in the kickoff's terms (change the method; state the limit; record the case as
one the framework does not reach):

1. **A convention, with the core left as it is.** A sourced figure is entered as a floor, and the rest of the
   line is left open for good where the bearer holds that no sum is the price. A return in kind is entered on
   the land's own line as the thing set against it. This is the move the note to concept 2 already makes for
   rent ("the rent is entered as a floor and the rest is left open"). It was the session's point with ruling
   67, and he did not rule on it.
2. **State the limit.** The appendix's section on limits says that the ledger shows what was set aside and
   that it was not accepted, and does not say whether money can stand in for the return of a thing that still
   exists.
3. **Record the case as beyond the framework's reach,** as Chapter 10 does now. The ledger would still show
   the structure: the takers, the failed agreement, what was and was not paid.

**The session's recommendation:** the first and the second together. The first keeps the court's figure from
reading as the price; the second says honestly what the ledger cannot decide. The third is true of the figure
and too broad for the case, since most of the ledger works. A change to concept 6's own wording is also
possible and is his alone; the session does not propose one.

**Still needed whatever he rules:** a source for the refusal and for the account's terms and balance; the
book should not supply the bearers' reason for them.

---

## 6. Five questions that run across the cases

**Recast on the author's instruction of 2026-12-03:** look for issues common to more than one case before
ruling on any single case. The eleven conventions this part first listed are the same points; they are now
grouped under five questions, and part 4g counts the cases and cells under each. Only the Black Hills (part 5)
is an issue of one case, and it can wait.

Each question is offered as **points to cover, not as wording.** None is a failure of the core. The session's
lean is given where it has one, and is marked as a lean.

### A. What is in scope? (28 cases)

*The question:* what may a ledger be opened on, and who may appear on it as a bearer.

| The point | Cases | What turns on it | The session's lean |
|---|---|---|---|
| **What a commons is.** Concept 1 opens "any unit drawn from a commons" and names a ton, a barrel, an hour and a year of a life | 2008; Sweden's banks; the pension shift; Social Security; crowdfunding; opioids; attention; the Butler case | Whether the ledger reaches three chapters' worth of cases | Decide this first. Chapter 5's own sentence is the candidate on file ("anything people depend on and share that was never produced as a commodity for sale"). It predates the core and would admit a promise and a community's trust. Ostrom's narrower definition should be read beside it |
| **The hour as the unit.** What the line for the hour itself is, and whether a wage is set against it | Fourteen cases: the colleague; Giza; the Qin; cobalt; the caregivers; the crabber; the figures in the room | In the book's opening case the fact the chapter turns on, the difference in pay, is a gain and not a cost | Wait for what labor economics does with a wage held down by a constraint. Until then the hour's own line is open and the wage is shown beside the rows |
| **A sink.** Using a commons to carry waste away | The runoff; the islands; every carbon line | Nothing is "drawn", so concept 1's first words do not fit as written | Write down what ruling 10 already does: the waste is a cost on the unit of the product that sheds it |
| **The later self.** Whether "someone else" includes the taker's own later self | The commute; the house; the author's own hours | Whether these are ledger cases or pictures of concept 3's second test | Read "someone else" plainly. They stay in the book as Chapter 1 uses them |
| **People who never use the place** (question 5, already open) | The seabed; Europa; the exoplanet; the Valdez; Deepwater; the ospreys; Mars | Whether any loss of living things can be on the ledger | The Valdez gives a real, measured instance. For the study |

### B. Who caused it? (25 cases)

*The question:* what "the party whose act causes it" means when the chain is long, the cause is shared, or
the act is a repair.

| The point | Cases | What turns on it | The session's lean |
|---|---|---|---|
| **A cost further down the chain** (question 2, already open) | Ten cases: Norway; McDowell; Baotou; the Delta; cobalt; the islands; slavery; the phone | Whether the producer or the last user owes the carbon; whether a buyer or a government is on the rows or beside them. Held for Darity | As recommended before: as ruled, with those who made the act possible, and what they gained, shown beside each line |
| **The cost of a remedy** | Bailey's cancer; the moratorium years; the oyster sanctuaries; the shad closure | Read one way, choice 4 charges the cost to whoever did the repairing | Charge it to the taking that made the remedy necessary. It is the mirror of question 2 and can be put with it |
| **A shared cause** | Eleven cases: the reef; the herring; the islands; the runoff; 2008; the rockfish now; opioids | What share of one loss each taker carries, and what is charged when part of the cause is natural | For the study. The matched-place comparison Chapter 5 proposes, and no chapter carries out, is one method to test |
| **A cause not settled** | Eleven cases: the herring; the shad; the menhaden; Mexico; Newport News; the towns | Concept 2 admits a cost only if the taking "would in fact leave less". These lines are neither open nor zero | Add *candidate* to the states of a line now. The core already uses the word |
| Two smaller points: a source of cost with no one holding it (the abandoned mine); one party in several roles (Norway) | One case each | Wording in the appendix | At step 7 |

### C. What counts as paid? (12 cases)

*The question:* when money has moved, whose debt has shrunk.

| The point | Cases | What turns on it | The session's lean |
|---|---|---|---|
| **What a payment was toward** | Every carbon line; the Delta; the Valdez; Deepwater; opioids; certified goods; Giza | A tax paid to a treasury; compensation captured on the way; a punitive award paid to the bearers; one sum for several purposes | Two readings pull apart. *By what it is levied on:* a carbon tax counts on the carbon line, marked "paid, not received", as ruling 67 marks "set aside, not accepted". This is the reading recorded with ruling 10. *By where the money goes:* a payment covers a cost only when it reaches the bearer or is held for the bearer, which is the reason he gave for ruling 67. The session leans to the second and flags that it reverses the first |
| **A levy that pays the debts of takers that are gone** | The black-lung tax; the bonds | Whether McDowell's bill was "paid by the public" or by the industry | Follow stop 12 (its own line), and add a clause to the taker's definition so the two do not read against each other |
| **An unknown payment** (question 4, already open) | Libby; Norway; McDowell; carbon charges | Whether "the total is a floor" stays true | Largely a sourcing gap; see part 12 |
| **What rent "saved" means** (question 6, already open) | Norway; Alaska; Alberta | Whether any real line reads covered | Needs the deposits by year; see part 12 |

### D. Whose agreement counts? (3 cases in the table; it decides more)

*The question:* whether a rule the bearers made for agreeing together, or a vote, is each bearer's agreement.

Ruling 36 says agreement is personal. Ostrom's users agree by making rules together; Alaska's voters ratified
a fund; the watermen are said to have agreed to a moratorium; the treaty of 1868 set a three-fourths rule.
**What turns on it:** ruling 40's finding says the ledger "can also read covered" and names where. No real
case in the inventory reads covered by agreement, and whether one can depends on this. It should be put to him
as its own question, with ruling 35 ("person") beside it.

### E. How is a line measured? (27 cases)

*The question:* how a figure gets onto a line, and what stands there when none can.

| The point | Cases | Standing |
|---|---|---|
| **Carrying an old cost or an old payment to the reading date** | Twenty-one cases | A rule to build (ruling 58). The largest single need |
| **Bringing a total to one unit** | McDowell; the reef; the Delta; the bonds; carbon charges | A rule to build |
| **"The whole" as a whole act** | Nine cases: Deepwater; the Valdez; Social Security; the Butler implant; the crew; the Black Hills | His remark; not ruled |
| **A death as a count; repair as the figure** | Libby; Deepwater; opioids; the Delta; the reef; the Valdez | Provisional; for the study |
| **A risk: expected value or in full; release** | The crew; 2008; Sweden; the pension shift | Open; for the study |
| **A line left open by choice** | Bailey; the reef's fishery; forced labor; Giza; the Qin | New. Lean: add it as a state; the line says whose choice it is |
| **Who may say a loss cannot be priced; who judges "too large to bear"** | The Black Hills; forced labor; Giza; the Qin; the exoplanet | Not ruled. Part 5 |
| **A reserve when every figure is open** | The seabed | For the study |

**Much of E is a sourcing question before it is a question of method.** Part 12 reports what a search for
sources filled and what stayed open.

### The order I would put them to him

A first (it decides which cases are in), then B with question 2, then C, then D. E waits for the sourcing
pass and the study, except "open by choice", which can be ruled at any time.

---

## 7. Where the core reads a case differently from the book

These are not failures of the core. They are places where the appendix, a chapter or the figure ledger says
something the core as ruled does not. All are quarry under ruling 66. They are listed for whoever applies
rulings, and for the chapter-by-chapter list STATE.md says is due before winter break. Nothing is changed.

**The figure ledger (needs his ruling, an amendment and a gate pattern in one commit; not yet put to him):**

1. **Norway's row,** "CS ≥ about $34/BOE": it subtracts the fund from the carbon, and the carbon is the
   burner's. Flagged in the last handoff.
2. **Three McDowell rows, new with this step.** "Realized bond $88–100 a ton from all payers" counts payments
   by parties other than the taker as cover (ruling 5). "Cost severance at least about $425–450" is the
   integral less that bond: the formula ruling 59 retired, on an integral whose foreclosure half ruling 58
   cut, with the carbon charged to the mine (ruling 10) and a tonnage stop 11a reopened. "The integral is the
   headline" was reversed by ruling 12. The sourced inputs under them stand (the emission factor, the EPA's
   figure, the payouts, the fund's debt).

**The appendix and the chapters:**

| Case | What the text says | What the core as ruled gives |
|---|---|---|
| McDowell (Ch 8, all versions) | Eight lines, four of them entered at "a dollar or two" | The town, the children, the politics and the speed are candidates under concept 2; nothing on file shows they pass |
| McDowell (Ch 6 drafts) | "Most of it is being paid by the public" | Turns on how the black-lung tax is read [a levy]; stop 12 gives three payers |
| Norway (Ch 6 drafts) | The domestic cost "is covered twice, by their consent and by the fund" | A government's agreement is shown and not counted (ruling 36). Whether the fund covers the rent is not established (question 6) |
| Deepwater (appendix §11.2) | What remains is the cost less everything BP paid | The total includes penalties, which cover nothing; lines must be itemized |
| The commute (appendix, walkthrough 2) | "The framework's smallest case" of a severed cost | No one else bears it; a picture of the second test of agreement |
| The colleague (Ch 1) | The case turns on the difference in pay | A gain, shown beside the rows; the cost line is open |
| Mars water and the colony's rare earths (appendix §12) | Zero, by the community's informed choice | Agreement is personal; covered only for those who agreed |
| The comet (appendix §12) | The rule "flips" | The rule is never reached: no cost arises from taking |
| The exoplanet (Ch 7 main) | "Extract with extreme accountability" | The rule names a test and does not decide it |
| The Niger Delta (Ch 4) | The severed cost "approaches the whole of the value" | The core counts from costs; no cost figure is on file |
| The restoration paradox (Ch 3) | The watermen's loss to competitors is part of the cost | An ordinary market loss; only the closed grounds are a line |
| Menhaden (Ch 3) | The petition's pause until the science exists | Not concept 6's rule: the loss could be undone. A candidate line and a continuing act |
| Opioids (appendix; Ch 2 main 170) | The settlement is "a partial bond"; or it is value taken | A payment whose purpose is not on file; the withdrawals are the gain |
| Social Security (Ch 5: 256) | No forward bond stands against it | The act is done, so the shortfall belongs to the look back |
| Every carbon line | Nothing is set against the carbon | What burners paid for carbon belongs on the line, or beside it, depending on convention 3 |

---

## 8. Cases recorded as ones the framework does not reach

Proposed, for his confirmation. Each is stated as narrowly as the sketches allow.

**Not reached, on the core as it stands:**

- **The Black Hills, as to a figure.** The ledger reaches the structure. Part 5.
- **A gain that is no one's cost.** The difference in pay (C1-1); the value that went to the enterprise
  (C1-2, C1-3); the return on children raised in one place and working in another (C2-3). The ledger shows a
  gain beside the rows and does not turn it into a debt.
- **An ordinary market loss.** The towns after the work left (C2-2); watermen undersold (C3-9); a mine that
  undercuts its neighbor (H10).
- **Who shaped the rules.** The politics line (C8-1), and the book's second question generally.
- **A present need against a permanent loss** (S7). The rule names the test. It does not say which way it
  comes out.
- **Cases with no taking named.** Crowdfunding (C5-1); the three places of C4-4; housing (C8-2).

**Reached or not, depending on a point still open:**

- On **question 5:** Europa; the animals of the seabed; the ospreys.
- On **what a commons is:** 2008, Sweden's banks, the pension shift, Social Security, platform attention.
- On **the later self:** the commute, the house, the author's own hours.

---

## 9. The set of cases for full ledgers (step 5): a proposal for his approval

The parent plan gives the rule: the appendix's own cases, plus any case step 3 shows to be a hard edge.

| # | Case | Why | What must be read first |
|---|---|---|---|
| 1 | Libby | Pilot. The main case; one row already has both sides | The trust's payments; a cleanup total at the source |
| 2 | Norway | Pilot. The case that may read covered on one line | Deposits by year; what burners paid |
| 3 | McDowell | The book's central case; every convention in part 6 touches it | The tonnage and price as ruled (stops 11a, 11b); what operators paid directly |
| 4 | Deepwater Horizon, with Mexico as its second part | The taker paid most; the only real test of a line reading covered. Mexico is the cleanest instance of concept 4 and ruling 36 | The itemized record of what BP paid, by purpose |
| 5 | The Exxon Valdez | Not in the appendix today. The three columns are in the public record; one taker; the largest loss a candidate | The Trustee Council's pages, the consent decree and the Supreme Court's opinion, read and filed |
| 6 | The Chesapeake reef | The appendix's one backward case; shared cause; repair as the figure | A source on whether the grounds were open to all |
| 7 | The deep seabed | Pilot. The one real case with every act still to come | The primary sources listed in the pilot file |
| 8 | The crew of twelve | Pilot. A thought experiment; the only reserve sized per unit; tests the risk and release rules | None |
| 9 | The Black Hills | Pilot. Structure only | The refusal and the account, at a source |
| 10 | The Butler pacemaker | A small case with its source already filed; the hardest test of concept 3 | None |
| 11 | One real commons that reads covered by agreement | Ruling 40 needs it. To be chosen from Ostrom's book, after convention 6 is ruled | Her book |
| 12 | One case that tests the definition of a commons | Social Security is the session's suggestion: one act, a sourced projection, figures already ruled | His ruling on convention 1 first |

**Not proposed for a full ledger: Baotou.** It is one of the appendix's six. No line of it can be filled, and
the one figure the appendix prints ties to no source. The session recommends it be reported as a case with no
floor, in a paragraph, unless the two papers Chapter 5 names turn out to fill a line. **Also held:** Newport
News, until a study of the dust is read; it would then be a small, real look ahead.

---

## 10. The kickoff for the measurement study (step 4)

Drafted for his approval as its own file:
`tools/workstream-handoffs/cases-first-step-4_measurement-study_kickoff_2026-12-03_PROPOSED.md`. It is aimed by
the gaps above, and it proposes that the study run over three sessions, one at a time.

---

## 11. Sources, redline flags and watch items

**Sources this step shows are needed** (adding to part 9 of the pilot file):

- The Valdez record, read and filed.
- What BP paid, itemized by purpose.
- Whether the oyster grounds were public, leased or private.
- The 2022 opioid settlement's terms.
- A study of the Newport News dust; the WHRO report.
- The two cobalt reports; the 2010 helium review; the 2026 carbon-pricing report.
- A sourced case of agreement that covers a cost (Ostrom; a fishery under catch shares).
- For the rockfish: whether the watermen agreed, and whether anyone paid them for the five years.

**For his redline, in text not touched:** the two items from the pilot file stand (Chapter 10 main line 128;
the Chapter 9 drafts, line 12). Added: the passages in part 7's table.

**Watch items.**

- "Do not overcall a break" was applied throughout. Where a clarifying sentence would do, the mark is *needs
  a convention*.
- No sub-agent was used. No source was read. No figure was computed.
- The summary at the head of this file names four conventions as the ones that matter most. That ranking is
  the session's judgment, by how many cases and how much of the book each decides; part 4f gives the counts.
- Not yet ruled, and not blocking: that the case list is complete; the 23 added tags; the rest of Part 1 of
  the register of working rules; questions 2 to 6.

**To render the printable copy after any change:**
`tools/scripts/render-md-print-copy.sh tools/audits/sketch-ledgers_all-cases_step-3_2026-12-03_PROPOSED.md --landscape`

---

## 12. The sourcing pass (added 2026-12-03, on the author's instruction)

**Why.** He observed that part of the open-line problem was self-imposed: the step 3 kickoff said no new
sources were needed, so none was sought. This part reports a first pass. The main session fetched and read
each source; the extracts, word for word, are in
`research/citations/sketch-ledgers_sourcing-pass_extracts_2026-12-03.md`. When this part was written nothing had been
added to the canonical figure ledger. **Later the same day, on his instruction,** the figures that contradict
nothing on the ledger were added to it in their own section, marked as read by a session and not yet verified
by him; the rest are held for his review. He holds every finding here as unverified until he has seen its
source. This part computes nothing.

**What it shows, across cases.**

1. **He was right about a good share of the open lines.** One case went from no line filled to most lines
   filled (the Exxon Valdez). Four standing questions of fact were answered (Alaska's vote; whether the oyster
   beds were public; what the Norway fund's deposits are; who else was charged for Deepwater).
2. **Sourcing sharpens question C (what counts as paid). It does not settle it.** Read at the source, the
   payments are mixed in purpose: 80 percent of BP's penalty "will go to restoration"; BP's criminal payment
   includes "$2.4 billion for natural resource restoration"; Grace's $250 million went into an account for
   "future cleanup work"; the World Bank counts carbon revenue as raised "for public budgets". A penalty that
   funds repair and a tax that funds a budget are exactly what the "toward" convention has to sort.
3. **The sources correct the book in seven places** (listed below, for his redline).
4. **The gain lines are still nearly empty.** Only one new figure for what a taker gained was found (the
   opioid maker's owners). Gains need their own pass, mostly in company filings.
5. **Some sources refuse sessions.** Nine are listed in the extract file. Three matter: the helium report, the
   Ogoniland assessment, and the Justice Department's BP pages. They are candidates for his library list only
   after the other routes are tried.

**Lines the pass filled or moved.**

| Sketch, line | Before | Now | Source |
|---|---|---|---|
| C5-3 Valdez, V-1 cleanup | Open | **Filled:** what Exxon spent on cleanup | Supreme Court, *Exxon Shipping Co. v. Baker* (2008) |
| V-2 fish, wildlife and land | Open | **Filled:** the restitution, the ten-year sum toward restoration, the reopener and the 2006 claim | Trustee Council; the opinion |
| V-3 fishermen, Native Alaskans, landowners | Open | **Filled, with a caution:** the jury's award is not in addition to the earlier payments; the Court says they were deducted from it | The opinion |
| V-4 people who never use the sound | Open | **Filled as a published estimate** | Trustee Council, reporting the 1992 study |
| V-5 the herring | Candidate | **Candidate, now with its source:** effects on the population "were never clearly established" | Trustee Council |
| Valdez, beside the rows | Open | **Filled:** the fine, the part forgiven and where the rest went; the punitive award and its cap | Both |
| A2 Deepwater, D1 | A count with no source | **Filled as a count** | Interior; EPA |
| A2, the takers | One named | **Three more named,** each with its own payment: the rig's owner and operator, a 10 percent partner, and one more | Interior; EPA |
| A2, payments to governments | Not itemized | **Itemized by purpose** (penalty; natural resources; other claims; states' and local governments' economic claims; the criminal payment) | Interior |
| A2, the taker's total | On the ledger | **Confirmed at the taker's own release,** before and after tax | BP |
| A2, D3 private claims; D5 continuing damage | Open | **Still open** | Not found |
| A3 Libby, L1 | $250 million, as a reimbursement | **Confirmed, and changed in kind:** it settled past and future costs and went into an account for future work | EPA, 2008 |
| A3 Libby, L7 the dam | "No sum set aside that any source shows" | **A sum is set aside:** financial assurance for the dam, and a payment for natural resource damages, under a 2022 agreement with Montana. Read in part | Montana Department of Justice |
| A3, cleanup total; trust payments | Not re-read; open | **Still so** | Not on the pages read |
| A5 Norway, N1 cover | Open | **The deposits are filled:** net inflows, and inflows by year since 2022, in nominal kroner | The fund's manager |
| C4-3 Alaska | Vote and share differ between versions | **Filled:** the count of the vote and the constitution's words | The Fund Corporation |
| A6 the reef, access | Not on file | **Partly answered:** the natural beds are public by Virginia's constitution and cannot be leased or sold. Not answered: when that began, and whether the lost rock lay inside them | Constitution of Virginia |
| C3-6 Tangier | Shares not on file | **Sourced:** land lost since 1850; the causes named together, not divided; a date for the town; a yearly value for the wetlands | Schulte, Dridge and Hudgins (2015) |
| C5-5 Sweden | Open | **Filled, with a caution:** the cost to the treasury "close to zero", with "no official estimate"; the cost to society "huge" | Jonung (2009) |
| C10-1 Black Hills, the account | No source | **A dated secondary source:** the refusal, the account in the Treasury, its size in 2011, and a tribal attorney's own words | PBS NewsHour, 2011 |
| C9-4 carbon charges | From coverage | **Confirmed at the release,** with a new figure for revenue | World Bank, 2026 |
| H1 Newport News | Second-hand | **The fence's cost at its first report.** The health line is still a candidate | WHRO, 2026 |
| C3-1 rockfish, S-2 | Open | **One on-record account of a waterman's loss.** No agreement found | Maryland DNR; Chesapeake Quarterly |
| W7 opioids, O3 and the gain | Open | **Filled as statements:** the distributors' sum, its term and its stated purpose; what the owners withdrew | New York Attorney General; a House hearing |
| C5-9 bonds; A1, M3 | Named | **Confirmed at the report's page:** acres and cost. The bond total is not on the page | Appalachian Voices |
| C9-2 helium | From memory | **Partly supported.** The primary source refused | Physics Today |
| C9-6 cobalt | Named | **Still open:** the count is not on the page read | Amnesty International |

**Where the sources differ from the book (for his redline; nothing is changed).**

1. *The Valdez (Chapter 6 drafts).* The jury's $287 million is listed after the $303 million as if it were
   more. The Court says earlier payments were deducted, leaving about $19.6 million outstanding.
2. *The rockfish (Chapter 3).* Both sources say the state "imposed" or "instituted" the moratorium. Neither
   supports "by agreement", on which the paragraph about Hardin rests. The sources also differ on the year.
3. *Helium (Chapter 9 drafts).* Nothing read says the review found the price was held "below what the market
   would have set".
4. *Alaska (Chapter 4 on main).* The vote was about two to one, not three to one.
5. *Sweden (Chapter 9 drafts).* The paper the drafts rely on also says the cost to society was "huge".
6. *Libby (pilot row L7; Chapter 6 drafts).* A sum is now set aside for the dam.
7. *The Black Hills (Chapter 10).* The broadcast gives the award as $105 million. The chapter's figure and the
   opinion's differ from it and from each other (pilot finding 7).

**Also for his rulings:** three official wordings of how much oil Deepwater released now sit side by side (the
extract file, section 2). The opioid owners' withdrawals are "more than $10 billion" in the hearing record,
where the appendix and Chapter 2 say eleven.

**Not tried in this pass.** The two Baotou papers. What Grace's trust has paid in Libby. What coal operators
paid their own miners directly. BP's payments to private claimants. Norway's carbon tax receipts and the carbon
from production. The cobalt report itself. The Maryland budget record of a compensation program for the
moratorium. Menhaden, runoff, crab and shad. Alberta's fund. Gains in nearly every case. The Ostrom case.

### Second round (2026-12-03): everything left untried

On his instruction ("try all of the untried things"). Extracts are in the same file, sections 17 to 27.

| Sketch, line | Before | Now | Source |
|---|---|---|---|
| A2 Deepwater, D2 cleanup | Open | **Filled as the taker's statement:** what BP says it spent on response and cleanup, and on the damage assessment | BP's own page |
| A2, D3 private claims | Open | **Filled from two sources:** what BP says it paid through the first claims facility; and the court's statement of awards issued by the court program, with the number of claims and claimants | BP; the federal court's order of 22 January 2021 |
| A5 Norway, N2 carbon from production | No tonnage, no total | **One year filled (2025):** the tonnage, the carbon tax accrued, the cost of permits, and the cost per tonne. Since 1991: still open | Norway's petroleum site |
| A5 Norway, what was gained | The state's cash flow | **Added:** the sector's contribution to Norway's GDP since the 1970s, in current kroner | The same |
| A3 Libby, L1 and L7 | Payment less spending | **Changed:** part of Grace's payment is unspent and held in two EPA accounts and one state account, with balances as of March 2025; when the federal funds run out, the state pays | Montana DEQ, 2025 |
| C4-2 Alberta (named only) | Nothing on file | **Can now be sketched:** deposits stopped in 1987; the fund's income is paid out each year; more has been paid out than the fund holds | The fund's annual report, 2019–20 |
| C9-6 cobalt | Open | **Filled, with the report's own caution:** the count is for all mines of the south, "many of them" in cobalt | Amnesty International and Afrewatch (2016) |
| H7, N9 Ostrom | No case | **A lead, not yet the case:** farmer-managed irrigation systems in Nepal, with her findings. From her Nobel lecture, where the ruling asks for the book | Ostrom (2009) |
| C3-1 rockfish, S-2 | Nothing set against it | **Something was:** Maryland ran a compensation program tied to the moratorium. The sum is not legible in the archive's scan | Laws of Maryland, 1985 |
| C3-4 menhaden, what was gained | Not on file | **Filled for one year:** the plant's sales and payroll in 2008 | Kirkley (2011), VIMS |
| C3-5 runoff, Ru-1 | Open | **Filled as a published estimate of part of the cost:** yearly benefits of meeting the load targets, for commercial fishing, recreational fishing and other recreation | Massey and others (2017), EPA working paper |
| C3-3 blue crab | A count from the chapter | **Confirmed at the survey's own table** | Maryland DNR |
| C3-2 shad | Candidate | **Candidate, now with its source:** eight "possible causes", none given a share | Virginia, Report Document 587 (2023) |

**What the second round adds to the cross-case picture.**

1. **"Paid" and "spent" are different money at Libby.** Part of the taker's payment is still held. So a line's
   debt cannot be read as spending less payment, which is what pilot row L1 does. This belongs under question C.
2. **Awards issued are not sums paid** (Deepwater's court program). The same caution applies to every "up to"
   figure in a settlement (BP's "up to" sums; the opioid distributors' "up to $21 billion").
3. **A government paid watermen for the moratorium.** With the public reef money and the shad stocking, that is
   three Bay cases where the public, not the taker, paid for the remedy. Question B's remedy point has a second
   half: who paid for the remedy.
4. **Gains are still thin, and the reason is now clear.** A gain figure was found wherever a source states one
   plainly (a plant's sales; a sector's share of GDP; an owner's withdrawals). For McDowell, Baotou, the Delta,
   helium, cobalt and the Valdez none was found, and each needs a decision first on what "the gain" is: revenue,
   profit or rent. That is a question for him before another pass.

**Two more differences from the book, for his redline.** *Alberta (Chapter 4):* the fund was not "drawn on in
downturn after downturn"; deposits stopped and its income is paid out. *Cobalt (Chapter 9 drafts):* the wording
matches the report, and the report's limit should travel with it.

**Still not found after two rounds:** the two Baotou papers under the names Chapter 5 gives; what Grace's trust
has paid in Libby; what coal operators paid their own miners; a total for Libby's cleanup; Nigeria's revenue
since 1960. **Refused and not gone around:** the helium report; the Ogoniland assessment; the Justice
Department's BP pages; one GAO report; the SEC filing. These five are the candidates for his library list.

---

## 13. A question about the scope note (added 2026-12-03; his to rule; points only, no wording)

**What the core says now.** "The ledger measures what is owed and unpaid. It does not weigh benefits, and it
does not say whether a taking was worth it." (the scope note, ruling 44). The chapters go further and say, in
several places, that the author takes no position.

**What he said on 2026-12-03.** That it is probably not true that he has no opinion: the framework was written
to show whether a future taking should go ahead, given its costs, and what is owed for past ones. And that
leaving out any estimate of rent or income makes the framework less useful to anyone deciding.

**The question.** Should the framework state a position, and should every ledger show what the taker gains or
expects to gain?

**Three ways to answer.**

| | What it says | What changes |
|---|---|---|
| **A. As now** | The ledger does not decide, and the book says the author takes no position | Nothing. The claim he now doubts stays in print |
| **B. State the position; show the gain; keep the ledger's limit** | Three points. (1) The framework holds that a taking should cover its costs or have the bearers' knowing and free agreement, and that a past taking owes restitution; choice 1 already says "must". (2) Every ledger shows, beside the rows, what the taker gained or expects to gain, sourced, and never subtracted from any cost. (3) Whether a taking that covers its costs is worth doing is left to those deciding | The scope note is amended (his ruling; ruled text is not patched). "What was gained" becomes a required line of the template. The chapters' "I take no position" lines are reviewed one by one |
| **C. A decision test** | As B, and the framework gives a verdict: a taking goes ahead only where its gain exceeds its full cost | The ledger starts to weigh gain against cost. That is the netting choice 3 was written to prevent, and it turns the framework into a form of cost-benefit analysis |

**The session's lean: B.** It says what he holds, and it keeps the one guardrail that protects the bearers: a
taker's gain never cancels a bearer's cost. Shown side by side, gain and cost still give a decider a real test
(can this taking cover its full cost and still be worth doing?), without the ledger making the call.

**Does stating it help or hurt?**

- *It helps defensibility.* The premise is already in the core, and a reader will find it. A premise stated as
  a choice can be disagreed with; a hidden one discredits the figures around it. The core already takes this
  line: "These are the framework's choices, not its findings."
- *The computations are untouched,* so long as the position sits after the ledger and never inside it: the
  lowest defensible figure, sourced, with open lines left open.
- *It could hurt in two ways.* If a figure is ever chosen to reach a verdict; or if the book claims the ledger
  proves the verdict. Neither follows from B.

**Two cautions.**

- The Black Hills is different. "I do not say who else may" is not evasion there, and should stay.
- Showing the gain needs sources the project does not yet have (part 12, point 4).

**What it would touch if he rules B:** the scope note (ruling 44); the template's "beside the rows"; ruling
12's two conditions, which already describe this use; Chapter 9's lines on the seabed, where main says both
that the reasoning "produces a clear preserve-and-study verdict" and that the framework "does not take a
position"; and the step 4 kickoff, which would gain a need for sourcing gains and rent.
