#!/usr/bin/env python3
"""Step 3 of the cases-first build: builds the table and runs the ID check.

Usage:
    python3 tools/audits/sketch-ledgers_step-3_table-build-and-id-check_2026-12-03.py

It holds the mark and the one-line reason for every cell (60 cases x 19 columns), writes the three
part-tables and the gathered lists between the TABLE markers of the report, and fails if any of the 99
inventory IDs is not a table row, a folded row or a named-only row, or if any row lacks its sketch.

A cell is  KEY: MARK | tags | reason   with MARK one of
    H  handled          O  handled with an open line
    C  needs a convention (tags name which)          F  fails          -  not reached
Nothing here states a figure. Internal; report only.
"""
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "tools/audits/sketch-ledgers_all-cases_step-3_2026-12-03_PROPOSED.md"
INVENTORY = ROOT / "tools/audits/case-inventory_cases-first-build_2026-12-03.md"

COLS = OrderedDict([
    ("T", "The taker"),
    ("c1", "1. The severed cost"), ("c2", "2. How costs are found; the unit itself"),
    ("c3", "3. What counts as covered"), ("c4", "4. No offsetting"),
    ("c5", "5. Both ways; the reading date"), ("c6", "6. Cannot be priced or undone"),
    ("c7", "7. The commons bond"),
    ("k1", "Choice 1: the right not to bear a cost is the bearer's"),
    ("k2", "Choice 2: counted only if someone bears it"),
    ("k3", "Choice 3: nothing set against one cost counts against another"),
    ("k4", "Choice 4: each cost to the party whose act causes it"),
    ("k5", "Choice 5: a cost from an act done is counted now"),
    ("k6", "Choice 6: no figure, and a rule decides"),
    ("b1", "The unit and the reading date"), ("b2", "The states of a line"),
    ("b3", "The floor"), ("b4", "One price year"), ("b5", "Beside the rows"),
])
PARTS = [
    ("4a. The taker and the seven concepts", ["T", "c1", "c2", "c3", "c4", "c5", "c6", "c7"]),
    ("4b. The six choices", ["k1", "k2", "k3", "k4", "k5", "k6"]),
    ("4c. The bookkeeping rules of the template", ["b1", "b2", "b3", "b4", "b5"]),
]
MARK_WORD = {"H": "Handled", "O": "Open line", "C": "Convention", "F": "**FAILS**", "-": "—"}

# Standing of each tag, for the gathered list.
TAG_STANDING = OrderedDict([
    ("whole act", "his remark, not ruled"),
    ("question 2", "open"), ("question 4", "open; provisional"), ("question 5", "open"),
    ("question 6", "open"), ("who may say", "not ruled (beneath question 1)"),
    ("risk", "open (beneath question 3)"),
    ("a death as a count", "provisional; step 4"), ("repair as the figure", "provisional; step 4"),
    ("carry forward", "a rule to build"), ("per unit", "a rule to build"),
    ("commons", "new"), ("the hour", "new"), ("sink", "new"), ("later self", "new"),
    ("shared cause", "new"), ("candidate", "new"), ("the remedy", "new"), ("toward", "new"),
    ("a levy", "new"), ("own rule", "new"), ("open by choice", "new"), ("no amount", "new; step 4"),
    ("no holder", "new"), ("roles", "new"), ("who judges", "new"),
])

# The five cross-case questions (added after the author's instruction of 2026-12-03 to look for
# issues common to more than one case before ruling on any single case).
QUESTIONS = OrderedDict([
    ("A. What is in scope", ["commons", "the hour", "sink", "later self", "question 5"]),
    ("B. Who caused it", ["question 2", "the remedy", "shared cause", "candidate", "no holder", "roles"]),
    ("C. What counts as paid", ["toward", "a levy", "question 4", "question 6"]),
    ("D. Whose agreement counts", ["own rule"]),
    ("E. How a line is measured", ["carry forward", "per unit", "whole act", "a death as a count",
                                   "repair as the figure", "risk", "no amount", "open by choice",
                                   "who may say", "who judges"]),
])

FOLDED = {  # folded row -> the row(s) it joins
    "W1": "A1", "W3": "A5", "W5": "S1", "N5": "C10-1", "N7": "H5", "N8": "S8", "N10": "C4-1",
    "N11": "A1", "N12": "A1", "H3": "A1", "H4": "A1", "H6": "N4", "H7": "N9", "H10": "C6-1",
    "H11": "C4-3, W6, C5-6", "C1-2": "C1-3", "C1-5": "W2", "C2-1": "A1", "C2-2": "A1", "C2-3": "A1",
    "C7-1": "S2", "C8-1": "A1", "C9-7": "N9",
}
CANDIDATES = ["H12"]  # added to the inventory after step 3; not sketched (Cyprus, 2026-12-03)
NAMED_ONLY = ["N2", "N3", "N6", "N14", "H8", "C3-10", "C4-2", "C4-4", "C5-8", "C6-2", "C7-4",
              "C8-2", "C8-3", "C8-4", "C9-3", "C10-3"]

DATA = r"""
ROW A1 | McDowell County coal
T: C | a levy, question 2 | Many takers, some gone. Whether today's taxed producers pay as the taker
c1: C | question 4 | Three cost lines open; what burners paid for carbon is unknown
c2: H | | Admits the lungs, the creeks and the carbon; holds four of Chapter 8's lines as candidates
c3: H | | No agreement shown; the miners struck
c4: H | | Sorts the payments by payer and by cost; ends the all-payer subtraction
c5: H | | Mining done: look back. Holding unreclaimed land is split (ruling 23)
c6: O | | Robert Bailey; the knowledge that scattered
c7: H | | Takers gone; the debt stands; the law assigned a fund
k1: H | | Bearers named; none agreed
k2: H | | Every admitted line has people on it, some not yet born
k3: H | | Black-lung money counts only against black lung
k4: C | question 2, the remedy | Carbon is the burner's; Bailey's cancer came from the treatment
k5: H | | Black lung and carbon are still arriving from acts done
k6: O | | No figure for a miner's life, by the author's choice
b1: H | | The ton. The case's years are to be stated once (stop 11a)
b2: C | candidate, open by choice | Four candidate lines; one line open by choice
b3: C | question 4 | No floor: no line has a cost and a cover from the same party
b4: C | carry forward, per unit | A 2023 figure on a century of tons; national payments over county tons
b5: H | | The tax on later coal sits on its own line (stop 12)

ROW A2 | Deepwater Horizon
T: O | | One taker named; the rig's owner and the contractors are not on file
c1: O | | The cost on file is the taker's own total; lines open until it is itemized
c2: C | question 5 | "The living system": no person is named
c3: H | | No agreement before the fact; a settlement accepted later is payment
c4: C | toward | Penalties on their own line; one settlement paid for three things
c5: H | | One act, done. Continuing damage belongs to the look back
c6: O | | The fishing families' knowledge
c7: H | | Restitution, paid by a solvent taker within the law's reach
k1: H | | Bearers on the coast named; none agreed
k2: C | question 5 | As concept 2
k3: H | | The taker's total cannot be subtracted whole
k4: O | | Other parties' acts are not on file
k5: H | | Damage still arriving is counted now
k6: O | | As concept 6
b1: C | whole act | The unit is one blowout, not a barrel
b2: C | a death as a count | Eleven deaths as a count; no source is filed
b3: O | | No floor: no line is itemized
b4: C | carry forward | Charges booked from 2010 to 2018
b5: C | toward | Penalties shown apart; the gain figure is unsourced

ROW A3 | Libby, Montana (pilot)
T: H | | Pilot. A successor and a trust fit; more takers than the appendix names
c1: C | question 4 | Pilot (strained): the trust's payments are an open cover
c2: H | | Pilot
c3: H | | Pilot. No agreement; the memos on file point the other way
c4: H | | Pilot. One payment, set against the cleanup and nothing else
c5: H | | Pilot marked this strained. Holding waste is split by ruling 23
c6: O | a death as a count | Pilot. Deaths are entered as a count
c7: H | | Pilot. The trust pays as the taker
k1: H | | Residents were at no table
k2: H | | Bearers are people, in Libby and under distant attics
k3: H | | The reimbursement counts only against the cleanup
k4: H | | Pilot
k5: H | | Deaths after 2011 are still arriving
k6: O | | As concept 6
b1: H | | The whole; no tonnage is on file
b2: C | a death as a count, repair as the figure | A count for deaths; the cleanup's cost stands in for the harm
b3: C | question 4 | The floor rests on one row
b4: C | carry forward | A 2008 payment against two decades of spending
b5: H | | The alleged profit is shown and never netted (stop 7)

ROW A4 | Baotou
T: C | question 2 | Operators are not named on file; the buyer is shown, not charged
c1: O | | No line can be filled; no floor
c2: H | | Admits illness, farmland, the waste and the unit itself
c3: H | | No agreement; "few ways to refuse"
c4: - | | Nothing paid is identified
c5: H | | Refining and holding continue: split (ruling 23)
c6: O | | Radioactive waste, on something "closer to geological time"
c7: O | | No reserve and no restitution identified
k1: H | | Bearers named; none agreed
k2: H | | Villagers now, and later people
k3: - | |
k4: C | question 2 | The plants are charged; the chain is shown beside
k5: H | | Damage to health and land still arriving
k6: O | | As concept 6
b1: H | | A ton of oxide
b2: H | | Open, pending sources. The cleanup range ties to no source
b3: O | | No floor
b4: - | |
b5: O | | The revenue figures are unsourced

ROW A5 | Norway's oil and gas (pilot)
T: C | roles | Pilot (strained): one party produces, licenses, taxes and saves
c1: C | question 4 | Pilot (strained): what burners paid is an open cover
c2: C | question 6 | Pilot (strained): what "saved" means on the rent line
c3: H | | Pilot. The Storting's agreement is shown, not counted (ruling 36)
c4: H | | Pilot. Removes the fund-against-carbon figure the ledger prints
c5: H | | Pilot. Barrels produced: back. Barrels in the ground: ahead
c6: - | | Pilot: not reached
c7: H | | Pilot. A standing savings rule; no carbon reserve
k1: H | | Later Norwegians were at no table
k2: H | | Bearers are people, in Norway and far from it
k3: H | | The choice that undoes the printed figure
k4: C | question 2 | Pilot: the open question. The carbon is the burner's
k5: H | | Carbon from barrels already burned is counted now
k6: - | |
b1: H | | A barrel of oil equivalent
b2: H | | The rent is filled as a proxy
b3: C | question 4, question 6 | Not established: the cover is open on two lines
b4: C | carry forward | The fund today against rent summed over past years
b5: C | toward | Norway's carbon tax goes to its treasury

ROW A6 | The Chesapeake oyster reef
T: O | | Takers mostly unnamed and gone; some are also bearers
c1: O | | A repair floor can be filled; the fishery line is open
c2: C | shared cause | Harvest, disease and sediment; the whole loss is assigned to harvest
c3: H | | None shown. The rules of access are not on file
c4: H | | Bay-wide spending counts only against its own river
c5: H | | The harvest is done: look back
c6: - | |
c7: H | | Restitution into the reef; concept 7 leaves the form open
k1: H | | No bearer agreed
k2: H | | A reef counted through those it leaves with less
k3: H | | One river's loss, one river's spending
k4: C | shared cause | As concept 2
k5: H | | The loss is still being carried
k6: - | |
b1: H | | The whole. An acre is the thing damaged, not the thing taken
b2: C | repair as the figure, open by choice | Rebuilding cost as the figure; the fishery line open by choice
b3: O | | The floor is a repair figure; the cover is the public's, not the takers'
b4: C | carry forward, per unit | A loss of 1910 to 1981; spending not split by river
b5: H | | Public money is shown as a cost that moved, not as cover

ROW W2 | The commute trade
T: C | later self | The taker and the bearer are one person
c1: O | | Hours open; three tellings differ
c2: C | later self | "For someone else": no one else is in the case
c3: H | | The second test fails: the hours were not in view
c4: - | |
c5: H | | Signed: look back
c6: - | |
c7: C | later self | Owed, if at all, to himself
k1: H | | He could not see what he agreed to
k2: C | later self | As concept 2
k3: - | |
k4: H | | His own act
k5: H | | The hours arrived after the signing
k6: - | |
b1: C | the hour | An hour of his own life
b2: H | | Open
b3: - | |
b4: - | |
b5: H | | The saving in rent is a gain, shown beside

ROW W4 | The 2008 financial crisis
T: O | | Lenders, packagers and raters by their acts; none is named on file
c1: C | commons | What is drawn on is not said
c2: C | commons, candidate | A fall in prices is not by that fact a cost
c3: H | | Borrowers signed seeing less; savers were at no table
c4: H | | The repayment counts only against the rescue line
c5: H | | All acts done: look back
c6: - | |
c7: O | | No reserve stood behind it
k1: H | | Bearers named; none agreed knowingly
k2: H | | Households, workers, the public
k3: H | | "The public got its money back" answers one line only
k4: C | shared cause | One household on three lines; many takers, one loss
k5: H | | Lost growth of savings still arriving
k6: - | |
b1: C | commons, whole act | The whole; no unit
b2: C | candidate | Foreclosures as a count; the wealth total is a candidate
b3: O | | No floor
b4: C | carry forward | Losses of 2008 against later repayments
b5: C | risk | Public money lent and repaid; the risk carried meanwhile is open

ROW W6 | The Butler pacemaker
T: H | | Those who required, implanted and sold the device, by their acts
c1: C | the hour, commons | A year of a life; what commons is drawn on is not plain
c2: H | | Admits the father's years and the mother's hours
c3: H | | One yes, three tests, three answers; her yes is not his (ruling 36)
c4: H | | Medicare paid for the act, toward no cost
c5: H | | The implant is done: look back
c6: O | | The father's last years
c7: O | | Nothing reserved and nothing paid
k1: H | | The case that tests this choice hardest
k2: H | | Two bearers, in one house
k3: - | |
k4: H | | Charges those who acted, whatever their intent
k5: H | | Years of care followed the one act
k6: O | | As concept 6
b1: C | whole act, the hour | One implant; or a year of a life
b2: H | | Hours filled for 2002 only
b3: O | | No floor
b4: - | |
b5: H | | The fees are shown as gains

ROW W7 | Opioids in Appalachia
T: H | | Maker, distributors and prescribers by their acts; a bankruptcy pays as the taker
c1: C | commons | Nothing is drawn from a stock unless lives are the stock
c2: H | | Admits deaths, broken families, public costs
c3: H | | The risk was understated: the second test fails
c4: C | toward | What the 2022 settlement was toward is not on file
c5: H | | Harm to the next generation still arriving
c6: O | | The deaths
c7: O | | Restitution in part, paid to governments
k1: H | | Bearers named; none agreed knowingly
k2: H | | People, and children after them
k3: H | | Pleas and fines sit on their own line
k4: C | shared cause | Several takers, one loss; it overlaps McDowell's town line
k5: H | | As concept 5
k6: O | | As concept 6
b1: C | commons, the hour | The whole; or a year of a life
b2: C | a death as a count | A rate is on file, not a count
b3: O | | No floor
b4: C | carry forward | Harm since the late 1990s; payments in 2007, 2020, 2022
b5: H | | Withdrawals shown as gain, held until the source is read (16.2)

ROW S1 | Mars colony water (thought experiment)
T: H | | The consortium would take; the administrator decides
c1: O | | No figure
c2: C | question 5 | Possible Martian life: no person
c3: H | | An official's yes is shown, not counted (ruling 36)
c4: - | |
c5: H | | All ahead
c6: H | | The rule decides: keep the option
c7: - | |
k1: H | | Ten thousand bearers, one decision-maker
k2: C | question 5 | As concept 2
k3: - | |
k4: H | | The consortium's act
k5: - | |
k6: H | | Decided with no figure, as the choice says
b1: H | | The whole; all ahead
b2: H | | Open lines only
b3: - | |
b4: - | |
b5: H | | The habitat's share of the profit, shown

ROW S2 | Asteroid iron (thought experiment)
T: H | | A taker with no cost to answer for
c1: H | | Reads zero
c2: H | | No one is left with less: no line
c3: - | |
c4: - | |
c5: H | | Ahead
c6: - | |
c7: H | | Nothing to reserve
k1: - | |
k2: H | | The choice gives zero here, as it should
k3: - | |
k4: - | |
k5: - | |
k6: - | |
b1: H | | A ton of iron
b2: H | | Zero: looked for and not there
b3: H | | A floor of zero
b4: - | |
b5: - | |

ROW S3 | Lunar helium-3 (thought experiment)
T: H | | Whoever would mine it
c1: O | | No figure
c2: H | | Later people, if the need comes
c3: H | | The unborn are at no table
c4: - | |
c5: H | | Ahead
c6: H | | The rule decides: keep it; keeping costs almost nothing
c7: - | |
k1: H | | Bearers not yet born
k2: H | | Later people
k3: - | |
k4: - | |
k5: - | |
k6: H | | As concept 6
b1: H | | A unit of helium-3
b2: H | | Open
b3: - | |
b4: - | |
b5: - | |

ROW S4 | Comet flyby (thought experiment)
T: H | | Whoever takes the sample
c1: H | | Reads zero: taking harms no one
c2: H | | No one is left with less
c3: - | |
c4: - | |
c5: H | | Ahead
c6: H | | Not reached: the lost chance is not a cost of a taking
c7: - | |
k1: - | |
k2: H | | No bearer, no cost
k3: - | |
k4: - | |
k5: - | |
k6: H | | The rule is not needed
b1: H | | The whole
b2: H | | Zero
b3: H | | A floor of zero
b4: - | |
b5: - | |

ROW S5 | A Mars colony mining its own rare earths (thought experiment)
T: H | | The colony takes; its members bear, unequally
c1: O | | No figure
c2: H | | Members now, and those who arrive later
c3: H | | Covered person by person; later arrivals uncovered (ruling 36)
c4: - | |
c5: H | | Ahead
c6: - | |
c7: O | | A reserve is owed for those who did not agree
k1: H | | The choice that changes the appendix's zero
k2: H | | Each member is a bearer
k3: - | |
k4: H | | The colony's own act
k5: - | |
k6: - | |
b1: H | | A ton
b2: H | | Covered for some, open for others
b3: - | |
b4: - | |
b5: - | |

ROW S6 | Europa (thought experiment)
T: H | | Whoever would take the ice
c1: O | | No figure can exist
c2: C | question 5 | Harm to other life; no person
c3: - | |
c4: - | |
c5: H | | Ahead
c6: C | question 5 | The rule applies only if there is a line
c7: - | |
k1: - | |
k2: C | question 5 | The choice this case tests
k3: - | |
k4: - | |
k5: - | |
k6: C | question 5 | As concept 6
b1: H | | The whole
b2: C | question 5 | Open for good, or no line at all
b3: - | |
b4: - | |
b5: - | |

ROW S7 | Exoplanet rare earths (thought experiment)
T: H | | Whoever would mine
c1: O | | No figure
c2: C | question 5 | Harm to a biosphere; no person
c3: - | |
c4: - | |
c5: H | | Ahead
c6: C | who judges | "Too large to bear": the test is named and the judge is not
c7: - | |
k1: - | |
k2: C | question 5 | As concept 2
k3: - | |
k4: - | |
k5: - | |
k6: C | who judges | As concept 6
b1: H | | The whole
b2: H | | Open for good
b3: - | |
b4: - | |
b5: H | | The need is a benefit: outside the ledger, inside the rule

ROW S8 | The crew of twelve (thought experiment; pilot)
T: H | | Pilot. The company; the investors are shown
c1: H | | Pilot
c2: H | | Pilot
c3: H | | Pilot marked this strained (the household). Agreement is personal (ruling 36)
c4: H | | Pilot. The premium covers the danger seen and nothing else
c5: C | whole act | Pilot (strained): the launch causes the cost; the reserve builds by the ton
c6: O | | Pilot. What ten years away does
c7: C | whole act, risk | Pilot, under his correction: a single sum at the act. Expected value or in full
k1: H | | Four costs, sorted by what the crew could see
k2: H | | The crew and their households
k3: H | | One payment, one cost
k4: H | | Pilot
k5: H | | From launch day the whole of the rescue risk is owed
k6: O | | As concept 6
b1: C | whole act | A ton shipped, for costs caused by one launch
b2: H | | Invented numbers, each labelled
b3: H | | The open line reads as a floor
b4: - | |
b5: C | risk | A reserve released while a line is still open

ROW N1 | Platform attention (illustration)
T: O | | The platform; no source
c1: C | commons | Whether attention is a commons
c2: C | commons | Zero for one user; a population over years is not settled
c3: - | |
c4: - | |
c5: - | |
c6: - | |
c7: - | |
k1: - | |
k2: H | | Users would be the bearers
k3: - | |
k4: - | |
k5: - | |
k6: - | |
b1: C | commons, the hour | An hour of attention
b2: - | |
b3: - | |
b4: - | |
b5: - | |

ROW N4 | Slavery and forced labor (structure only)
T: C | question 2 | The chain is on the rows, the government beside them; held for Darity
c1: O | | No figure, by the book's own rule
c2: H | | Admits the labor and the lives
c3: H | | Seen and forced: the third test alone
c4: - | |
c5: H | | All back; costs to descendants still arriving
c6: C | who may say, open by choice | Open by the author's choice, not because no figure can exist
c7: H | | Takers gone; the debt does not end; law and politics decide who answers
k1: H | | The plainest case of a bearer who could not refuse
k2: H | | The enslaved; their descendants
k3: - | |
k4: C | question 2 | As the taker
k5: H | | As concept 5
k6: C | who may say | As concept 6
b1: C | the hour | A year of a life
b2: C | open by choice | The line is open by choice
b3: - | |
b4: C | carry forward | Where the rule matters most; their treatment is the reference
b5: O | | Who holds what was gained is not on file

ROW N9 | Ostrom's ground (types; the pair is still to be chosen)
T: H | | The users take and bear
c1: O | | No case chosen yet
c2: H | | Each catch leaves less for the others now
c3: C | own rule | Rules made together: is that each user's agreement
c4: - | |
c5: - | |
c6: - | |
c7: - | |
k1: C | own rule | As concept 3
k2: H | | The users themselves
k3: - | |
k4: H | | Each user's own act
k5: - | |
k6: - | |
b1: - | |
b2: H | | Would read covered, by agreement
b3: - | |
b4: - | |
b5: - | |

ROW N13 | Earth's air against Mars's air (thought experiment)
T: - | |
c1: - | |
c2: H | | The picture behind the test: plenty hides a cost
c3: - | |
c4: - | |
c5: - | |
c6: - | |
c7: - | |
k1: - | |
k2: - | |
k3: - | |
k4: - | |
k5: - | |
k6: - | |
b1: - | |
b2: - | |
b3: - | |
b4: - | |
b5: - | |

ROW H1 | Newport News coal dust
T: H | | Two named owners, for handling and holding
c1: O | | Nothing can be filled yet
c2: C | candidate | Residents' accounts; no measured harm is on file
c3: H | | None
c4: H | | A fence declined is not a payment
c5: H | | A continuing act, split (ruling 23)
c6: - | |
c7: O | | A remedy priced and declined
k1: H | | Neighbors of the piles; none agreed
k2: H | | Residents
k3: - | |
k4: H | | The case that decided this choice
k5: H | | Dust breathed now, illness later
k6: - | |
b1: H | | A ton handled
b2: C | candidate | The health line is a candidate
b3: O | | No floor
b4: - | |
b5: H | | The fence's price is a cost to prevent, kept apart

ROW H2 | The stockpile (thought experiment)
T: H | | The miner; the holder; the burner
c1: - | |
c2: H | | A pile sheds dust for as long as it sits
c3: - | |
c4: - | |
c5: H | | Ruling 23's own case
c6: - | |
c7: - | |
k1: - | |
k2: - | |
k3: - | |
k4: H | | Three acts, three parties
k5: H | | Burning still to come is the look ahead
k6: - | |
b1: H | | A ton held
b2: - | |
b3: - | |
b4: - | |
b5: - | |

ROW H5 | The offshore oil worker (illustration)
T: H | | The employer
c1: C | the hour | The unit is his time away
c2: H | | Admits depression and divorce, once sourced
c3: H | | He could not see the cost: uncovered
c4: H | | Hazard pay covers the danger seen and no other
c5: H | | Lived, then known
c6: O | | What long absence does
c7: - | |
k1: H | | The standard a reader can reject (ruling 37)
k2: H | | The worker and his household
k3: H | | As concept 4
k4: H | | The employer's act
k5: H | | As concept 5
k6: O | | As concept 6
b1: C | the hour | A year away
b2: H | | Open, pending a source
b3: - | |
b4: - | |
b5: - | |

ROW H9 | Rare earths needed to leave Earth (thought experiment)
T: H | | Whoever uses them up
c1: O | | The rent as a floor; the rest open
c2: H | | The note's third sentence, as written
c3: H | | The unborn are at no table
c4: - | |
c5: H | | Ahead
c6: H | | The rule governs before a deal
c7: - | |
k1: H | | Bearers not yet born
k2: H | | Later people
k3: - | |
k4: - | |
k5: - | |
k6: H | | As concept 6
b1: H | | A ton
b2: H | | A floor and an open remainder on one line
b3: H | | A floor
b4: - | |
b5: - | |

ROW C1-1 | The colleague on a work visa
T: H | | The employer
c1: C | the hour | The difference in pay is a gain; the hour's own cost line is not defined
c2: C | the hour | What the taking leaves him with less of is not said
c3: H | | The third test fails, on the author's understanding
c4: C | the hour | Whether a wage is set against the hour's own line
c5: H | | Look back
c6: - | |
c7: O | | Nothing owed can be stated
k1: H | | A bearer who saw the cost and could not refuse
k2: H | | One man and his family
k3: - | |
k4: H | | The employer's act
k5: - | |
k6: - | |
b1: C | the hour | An hour of his working life
b2: H | | Open; nothing can be sourced
b3: - | |
b4: - | |
b5: H | | The difference in pay is shown as what was gained

ROW C1-3 | Three generations of salaried work
T: H | | The enterprise
c1: H | | Reads nothing owed: no cost is named
c2: H | | A gain to another is not a cost
c3: H | | Salaried by choice; nothing hidden is on file
c4: - | |
c5: H | | Look back
c6: - | |
c7: - | |
k1: H | | No bearer of an uncovered cost
k2: H | | No one is named as left with less
k3: - | |
k4: - | |
k5: - | |
k6: - | |
b1: H | | An hour of salaried work
b2: H | | Zero
b3: H | | A floor of zero
b4: - | |
b5: H | | The value that went to the enterprise, shown

ROW C1-4 | The author's working years
T: C | later self | His own later self; and two others
c1: O | | No figure of his enters any ledger
c2: C | later self | His own hours: no one else. The child and the spouse are someone else
c3: H | | His trade-offs were agreed; the two others were at no table
c4: - | |
c5: H | | Look back
c6: O | | The two family lines
c7: - | |
k1: H | | Two bearers who did not agree
k2: C | later self | As concept 2
k3: - | |
k4: H | | His own act, and the employer's
k5: H | | As concept 5
k6: O | | As concept 6
b1: C | the hour | An hour of his own life
b2: H | | Open for good
b3: - | |
b4: - | |
b5: - | |

ROW C2-4 | Company towns and scrip
T: H | | The employer that owned the house, the store and the currency
c1: O | | Nothing can be filled
c2: C | candidate | The source carries its own counter-evidence
c3: H | | Bears on the third test
c4: - | |
c5: H | | Look back
c6: - | |
c7: - | |
k1: H | | A bearer with one employer and one store
k2: H | | Miners and their households
k3: - | |
k4: H | | The employer's act
k5: - | |
k6: - | |
b1: C | the hour | An hour of a miner's work
b2: C | candidate | A candidate the source does not establish
b3: - | |
b4: C | carry forward | A cost a century old
b5: - | |

ROW C3-1 | Striped bass: the moratorium and the decline now
T: O | | Those who fished the stock down; many are the bearers
c1: O | | No figure on file
c2: H | | A stock taken faster than it renewed
c3: C | own rule | "By agreement" is unsourced; and whose agreement
c4: H | | The recovery is repair in kind, on the stock's own line
c5: H | | Overfishing: back. Fishing now: split
c6: - | |
c7: O | | Repair by restraint; no reserve
k1: C | own rule | As concept 3
k2: H | | Watermen, anglers, everyone who eats the fish
k3: - | |
k4: C | the remedy, shared cause | The closure's cost; warming in the decline now
k5: H | | As concept 5
k6: - | |
b1: H | | The whole stock
b2: C | candidate | The share of the present decline that is fishing
b3: O | | No floor
b4: C | carry forward | Five years lost in the 1980s
b5: - | |

ROW C3-2 | Shad
T: O | | No agreed cause, so no agreed taker
c1: O | | Nothing can be filled
c2: C | candidate | "The science on why has not converged"
c3: - | |
c4: - | |
c5: H | | Look back
c6: O | | The runs did not come back
c7: - | |
k1: - | |
k2: H | | The fishers
k3: - | |
k4: C | shared cause, the remedy | No single cause; the closure's cost
k5: H | | As concept 5
k6: O | | As concept 6
b1: H | | The whole
b2: C | candidate | A candidate that may stay one
b3: - | |
b4: - | |
b5: - | |

ROW C3-3 | Blue crab
T: O | | No taker named
c1: O | | A count from the chapter; no source filed
c2: C | candidate, shared cause | "Changing conditions": no cause is assigned
c3: - | |
c4: - | |
c5: H | | Split
c6: - | |
c7: - | |
k1: - | |
k2: H | | The watermen
k3: - | |
k4: C | shared cause | As concept 2
k5: H | | As concept 5
k6: - | |
b1: H | | The whole
b2: C | candidate | A candidate line
b3: - | |
b4: - | |
b5: - | |

ROW C3-4 | The menhaden reduction fishery
T: H | | One operation, unnamed in the chapter; its buyers are shown
c1: O | | Nothing can be filled
c2: C | candidate | "Would in fact leave less": the science does not exist
c3: H | | A cap and a vote: shown, not counted (ruling 36)
c4: - | |
c5: H | | A continuing act, split
c6: - | | Not reached: nothing on file says the loss could not be undone
c7: O | | Nothing reserved
k1: H | | No bearer agreed
k2: C | question 5 | The ospreys: no person
k3: - | |
k4: H | | The operation's act
k5: H | | As concept 5
k6: - | |
b1: H | | A ton taken from the Bay
b2: C | candidate | Two candidate lines
b3: O | | No floor
b4: - | |
b5: H | | Where the value goes, shown

ROW C3-5 | Runoff and the dead zones
T: O | | Thousands of takers across six states
c1: C | sink | Nothing is drawn; the unit is the product that sheds the load
c2: H | | "Leave it worse" covers it
c3: H | | The bearers had no voice; a governments' agreement, not kept
c4: H | | Reductions at plants count in kind, on this line
c5: H | | Continuing: split
c6: - | |
c7: O | | No reserve
k1: H | | No bearer agreed
k2: H | | Watermen and all who use the Bay
k3: H | | As concept 4
k4: C | shared cause | One cost, thousands of acts
k5: H | | As concept 5
k6: - | |
b1: C | sink | A bushel, an animal, a paved acre
b2: H | | Open
b3: O | | No floor
b4: - | |
b5: - | |

ROW C3-6 | Tangier and Smith Islands
T: C | question 2, shared cause | Every burner, everyone upstream, those who fished
c1: O | | The cost is open
c2: C | shared cause | Three takings on one line; the share that is no one's act
c3: H | | None
c4: - | | Nothing is paid
c5: H | | Acts done and continuing; the loss still arriving
c6: O | | A way of life and a speech
c7: O | | No reserve; the islanders asked government, not a taker
k1: H | | Named bearers; none agreed
k2: H | | Present, named bearers of a carbon cost
k3: - | |
k4: C | question 2, shared cause | As the taker
k5: H | | The plainest real case of a cost still arriving
k6: O | | The rule has nothing left to decide
b1: C | sink | The whole island; the units are other people's products
b2: H | | Open, and open for good
b3: O | | No floor
b4: - | |
b5: - | |

ROW C3-7 | The knowledge that is not being passed on
T: O | | Rides on whatever ended the work
c1: O | | Open for good
c2: H | | Admits it, inside another case
c3: H | | None
c4: - | |
c5: H | | Look back
c6: O | | Cannot be priced or brought back
c7: - | |
k1: H | | No bearer agreed
k2: H | | The communities
k3: - | |
k4: C | shared cause | The taker is the taker of the case it rides on
k5: H | | As concept 5
k6: O | | As concept 6
b1: H | | The whole
b2: H | | Open for good
b3: - | |
b4: - | |
b5: - | |

ROW C3-8 | The Fox Hill crabber
T: O | | No taker named; the decline has several causes
c1: C | the hour | He fills the gap with "more of himself"
c2: C | candidate | As the blue crab
c3: H | | What he says afterward is not agreement at the table
c4: - | |
c5: H | | Split
c6: - | |
c7: - | |
k1: H | | Not asked; the ledger does not speak for him
k2: H | | One man
k3: - | |
k4: C | shared cause | As the blue crab
k5: H | | As concept 5
k6: - | |
b1: C | the hour | An hour of his life
b2: C | candidate | A candidate line
b3: - | |
b4: - | |
b5: - | |

ROW C3-9 | The restoration paradox
T: O | | For the closure, the state; for the old loss, as the reef
c1: O | | One line open
c2: H | | Screens out the market loss and the weather
c3: H | | None shown
c4: H | | Public repair shrinks the harm, not the debt
c5: H | | Split
c6: - | |
c7: O | | Nothing for the watermen
k1: H | | Watermen did not agree to the closure
k2: H | | The watermen
k3: H | | As concept 4
k4: C | the remedy | The sanctuaries' cost falls on those who bore the first loss
k5: H | | As concept 5
k6: - | |
b1: H | | The whole fishery
b2: H | | One line open; one not a cost
b3: O | | No floor
b4: - | |
b5: - | |

ROW C4-1 | The Niger Delta
T: C | question 2 | Operators by their acts; the state's part is not on file; burners for carbon
c1: C | toward | Compensation "captured before they arrived": paid, by the words
c2: H | | Admits spills, illness, lost fishing and the barrel itself
c3: H | | A colonial concession: shown, not counted (ruling 36)
c4: C | toward | As concept 1
c5: H | | Production and flaring continue: split
c6: O | | Nine men hanged
c7: O | | "No bond was posted"
k1: H | | Bearers named; none agreed
k2: H | | The Delta's communities; later Nigerians
k3: H | | The state's revenue is no cover for the Delta's costs
k4: C | question 2 | As the taker
k5: H | | Oil in the soil still arriving
k6: O | | As concept 6
b1: H | | A barrel
b2: C | a death as a count, repair as the figure | The one assessment is a cost of repair
b3: O | | No floor
b4: C | per unit | One region is measured
b5: H | | The state's take, and who captured it, shown

ROW C4-3 | The Alaska Permanent Fund
T: H | | The producers; the state
c1: O | | Open, pending a source
c2: C | question 6 | A dividend paid out is not rent saved; and what "saved" measures
c3: C | own rule | A popular vote: agreement for those who voted yes?
c4: H | | The fund counts against the rent line only
c5: H | | Produced: back. In the ground: ahead
c6: - | |
c7: H | | A reserve in law, for one line
k1: C | own rule | As concept 3
k2: H | | Later Alaskans
k3: H | | As concept 4
k4: C | question 2 | The carbon is the burner's
k5: H | | As concept 5
k6: - | |
b1: H | | A barrel
b2: H | | Open, pending a source
b3: C | question 6 | As concept 2
b4: C | carry forward | Deposits since 1976 against a fund today
b5: H | | The dividend is shown as paid to the living

ROW C5-1 | Medical crowdfunding
T: C | commons | No taker is named
c1: C | commons | No taking is named
c2: - | |
c3: - | |
c4: H | | Donors are "someone other than the taker", if there is one
c5: - | |
c6: - | |
c7: - | |
k1: - | |
k2: H | | The families
k3: - | |
k4: - | |
k5: - | |
k6: - | |
b1: C | commons | No unit
b2: H | | Two shares filled from the figure ledger
b3: - | |
b4: - | |
b5: - | |

ROW C5-2 | Mexico and the BP spill
T: H | | As Deepwater
c1: O | | Two payments filled; the costs they met are not itemized
c2: C | candidate | Whether the oil reached Mexican waters is contested
c3: H | | The government's release is not the fishermen's (ruling 36)
c4: H | | The payment counts only against the two costs it named
c5: H | | Look back
c6: - | |
c7: H | | Restitution on two lines; none on the third
k1: H | | The fishermen agreed to nothing
k2: H | | The public; the fishing communities
k3: H | | The cleanest real instance of this choice
k4: H | | As Deepwater
k5: H | | As concept 5
k6: - | |
b1: C | whole act | As Deepwater
b2: C | candidate | Two lines with a filled payment; one candidate
b3: O | | No floor on the fishermen's line
b4: C | carry forward | A 2018 payment for costs from 2010
b5: H | | The release is shown as a fact

ROW C5-3 | The Exxon Valdez and the herring
T: H | | One taker, solvent and within the law's reach
c1: O | | Nothing filled until the record is read and filed
c2: C | candidate, question 5 | The herring; the loss to people who never use the sound
c3: H | | A court-approved settlement is payment, not agreement
c4: C | toward | A punitive award paid to the bearers
c5: H | | One act, done
c6: O | | The herring, if the cause is ever settled
c7: H | | Restitution after the fact, by the taker
k1: H | | Three groups of bearers; none agreed
k2: C | question 5 | A measured loss to people who never use the place
k3: H | | The fine and the punishment sit on their own line
k4: C | shared cause | Disease and predation are named beside the spill
k5: H | | The crash came four years after the act
k6: O | | As concept 6
b1: C | whole act | One grounding
b2: C | candidate, repair as the figure | The herring a candidate; the cleanup a cost of repair
b3: O | | No floor until the record is filed
b4: C | carry forward | Payments from 1991 to 2008
b5: C | toward | A fine forgiven; a punitive award capped

ROW C5-4 | From the pension to the 401(k)
T: C | commons | The employers, if moving a risk is a taking
c1: C | commons | No stock is drawn on
c2: C | commons | As concept 1
c3: H | | Shown one side: the second test fails
c4: - | |
c5: H | | The risk moved from 1978; it came due in 2008
c6: - | |
c7: C | risk | A risk moved with nothing behind it
k1: H | | Workers saw one side
k2: H | | Workers
k3: - | |
k4: H | | The employers' act
k5: H | | As concept 5
k6: - | |
b1: C | commons | No unit
b2: H | | Open
b3: - | |
b4: - | |
b5: - | |

ROW C5-5 | Sweden: the bank rescue of 1992
T: H | | The banks and their owners
c1: C | commons | Whether a banking system is a commons
c2: C | commons | As concept 1
c3: H | | A government's guarantee, shown (ruling 36)
c4: H | | A cost moved to the public and was then made good by the takers
c5: H | | Look back
c6: - | |
c7: H | | Restitution after the fact, out of the owners' holdings
k1: H | | Depositors were protected; the public carried the risk
k2: H | | Depositors; the public
k3: H | | As concept 4
k4: H | | The owners took the loss for their banks' acts
k5: H | | As concept 5
k6: - | |
b1: C | commons, whole act | The whole
b2: H | | Open; the estimates differ
b3: O | | No floor
b4: C | carry forward | Money out in 1992, back over years
b5: C | risk | Money put up and returned; the risk carried meanwhile

ROW C5-6 | Social Security
T: C | commons | Congress in 1972, if a promise is a commons
c1: C | commons | What is drawn on is "a promise between generations"
c2: C | commons | As concept 1
c3: H | | A statute: shown, not counted. The unborn were at no table (ruling 36)
c4: H | | Later workers' taxes are the bearers paying, not cover
c5: H | | The act is done; the shortfall still to arrive belongs to the look back
c6: - | |
c7: H | | Takers beyond reach; law and politics decide who answers
k1: H | | "None of them could refuse"
k2: H | | Some bearers also gained
k3: - | |
k4: H | | The act of 1972
k5: H | | The plainest case of this choice
k6: - | |
b1: C | commons, whole act | The whole, read as one statute
b2: H | | Filled in the ruled form (stops 5a to 5d)
b3: O | | A projection, not a floor
b4: C | carry forward | A seventy-five-year projection
b5: H | | The political reward shown as what was gained

ROW C5-7 | The phone in your pocket (illustration)
T: C | question 2 | Uses the unit; causes none of the cost at the ponds
c1: - | |
c2: H | | The buyer's own act leaves no one with less
c3: - | |
c4: - | |
c5: - | |
c6: - | |
c7: C | question 2 | Shown, not charged
k1: - | |
k2: - | |
k3: - | |
k4: C | question 2 | The item held open with the core
k5: - | |
k6: - | |
b1: - | |
b2: - | |
b3: - | |
b4: - | |
b5: H | | The buyer's gain is shown beside the rows

ROW C5-9 | Bonds that already exist
T: C | a levy | Today's producers fund the debts of companies that are gone
c1: H | | A sum set aside toward a named cost counts on that line
c2: - | |
c3: - | |
c4: H | | A reclamation bond covers reclamation only
c5: H | | Set ahead of the taking
c6: - | |
c7: H | | The reserve exists in law, and is too small
k1: - | |
k2: - | |
k3: H | | As concept 4
k4: C | a levy | As the taker
k5: H | | Posted before the damage
k6: - | |
b1: C | per unit | Set by the site, not by the ton
b2: H | | Filled for the industry; open for a site
b3: O | | The shortfall is the industry's, not a site's
b4: C | carry forward, per unit | Industry totals over many years
b5: H | | The tax on its own line (stop 12)

ROW C6-1 | Three cases built to read zero (illustrations)
T: H | | An owner; a pit operator; a commuter
c1: H | | Reads zero three ways
c2: H | | Screens the market loss; a renewing stock has no line for the unit
c3: H | | The commuter who knew
c4: H | | A bond covers its own damage
c5: - | |
c6: - | |
c7: H | | A bond sized to the damage
k1: H | | Agreement that passes all three tests
k2: H | | No one left with less
k3: H | | As concept 4
k4: - | |
k5: - | |
k6: - | |
b1: H | | A tree, a load of sand, an hour
b2: H | | Zero and covered are different states
b3: H | | A floor of zero
b4: - | |
b5: - | |

ROW C7-2 | The builders at Giza
T: H | | The king; gone, with no one required to pay his debts
c1: C | the hour | What the line for a year of forced labor is
c2: H | | Admits the years and the bodies
c3: H | | Seen and not free: the third test alone
c4: C | toward | Food, care and burial: toward what cost
c5: H | | Look back
c6: C | who may say, open by choice | The author declines to price it; a figure could exist
c7: H | | The debt does not end; no one answers
k1: H | | Full knowledge, no power to refuse
k2: H | | The laborers
k3: - | |
k4: H | | The king's act
k5: - | |
k6: C | who may say | As concept 6
b1: C | the hour | A year of a life
b2: C | open by choice | Open by choice
b3: - | |
b4: C | carry forward | Forty-five centuries
b5: H | | What the king gained, shown

ROW C7-3 | The conscripts of the Qin wall and tomb
T: H | | The Qin state; gone
c1: C | the hour | As Giza
c2: H | | Admits the years and the deaths
c3: H | | As Giza
c4: - | | Nothing paid is on file
c5: H | | Look back
c6: C | who may say, open by choice | As Giza
c7: H | | As Giza
k1: H | | As Giza
k2: H | | Conscripts, prisoners, convicts
k3: - | |
k4: H | | The state's act
k5: - | |
k6: C | who may say | As concept 6
b1: C | the hour | A year of a life
b2: C | open by choice, a death as a count | The counts are one historian's and are contested
b3: - | |
b4: C | carry forward | Twenty-two centuries
b5: H | | The wall and the tomb, shown

ROW C7-5 | Certified, and the cost still where it was
T: - | |
c1: - | |
c2: - | |
c3: - | |
c4: C | toward | A buyer's premium that reaches no bearer
c5: - | |
c6: - | |
c7: H | | A bond its issuer can certify as paid is not one
k1: - | |
k2: - | |
k3: H | | A certificate covers no cost
k4: C | question 2 | The payer is the buyer
k5: - | |
k6: - | |
b1: - | |
b2: - | |
b3: - | |
b4: - | |
b5: C | toward | Where the premium went is not known

ROW C9-1 | The deep seabed (pilot)
T: H | | Pilot. None yet for mining
c1: O | | Pilot. Every line open
c2: C | question 5 | Pilot (strained): no person bears
c3: H | | Pilot marked this strained. A treaty body's yes is shown, not counted (ruling 36)
c4: H | | Pilot
c5: H | | Pilot. The 1979 test: back. All else: ahead
c6: O | | Pilot. Open; the rule has nothing on file to weigh
c7: C | no amount | Pilot (strained): every figure is open, so no reserve can be sized
k1: H | | "Mankind as a whole" was at no table
k2: C | question 5 | As concept 2
k3: H | | Nothing is set aside, so nothing to sort
k4: H | | Pilot
k5: H | | The 1979 strip still shows
k6: O | | As concept 6
b1: H | | A ton of nodules, or a contract area
b2: H | | Every line open
b3: O | | No floor
b4: - | |
b5: H | | Thirteen areas held back, shown

ROW C9-2 | The United States helium reserve
T: H | | The United States as seller: a government as a taker by its own act
c1: O | | Open, pending the review read at the source
c2: H | | The note: an owner, a price, and the rent as a floor
c3: H | | A statute: shown, not counted (ruling 36)
c4: - | |
c5: H | | Sales: back. What remains: ahead
c6: - | |
c7: O | | Nothing saved for later people is on file
k1: H | | Later people were at no table
k2: H | | Later users
k3: - | |
k4: H | | The seller's act; the users' acts
k5: H | | As concept 5
k6: - | |
b1: H | | A unit of helium
b2: H | | Open, pending a source
b3: O | | No floor
b4: C | carry forward | Sales since 1996
b5: H | | Selling cheap moved the rent to buyers: shown as their gain

ROW C9-4 | Carbon already charged
T: H | | The burner pays for its own act
c1: C | toward | Paid by the taker, toward carbon, to a treasury
c2: - | |
c3: - | |
c4: C | toward | As concept 1
c5: - | |
c6: - | |
c7: O | | A charge is not a reserve held for the bearer
k1: - | |
k2: - | |
k3: H | | The border charge deducts what was already charged
k4: H | | Charged where ruling 10 puts it
k5: - | |
k6: - | |
b1: C | per unit | Levied by place and year; reckoned by the ton
b2: - | |
b3: C | question 4 | The open payment on every carbon line
b4: C | carry forward | Charges of many years against one damage figure
b5: - | |

ROW C9-5 | Stocks already held back
T: O | | Mountain Pass: a bankrupt owner and a later buyer; who paid is not on file
c1: H | | A unit left in place: no cost arises
c2: - | |
c3: - | |
c4: - | |
c5: H | | A stockpile held is a continuing act
c6: H | | Real instances of keeping an option
c7: H | | Not a reserve: a unit not taken
k1: - | |
k2: - | |
k3: - | |
k4: - | |
k5: - | |
k6: H | | Options kept, for other reasons
b1: - | |
b2: - | |
b3: - | |
b4: - | |
b5: - | |

ROW C9-6 | Cobalt from the Democratic Republic of the Congo
T: C | question 2 | The mines' operators on the row; the chain beside it
c1: O | | A count named, not yet read
c2: H | | Admits what the work does to the children
c3: H | | A child cannot agree, and no one can for a child (ruling 36)
c4: - | |
c5: H | | Continuing: split
c6: O | | A childhood
c7: O | | Nothing on file
k1: H | | Bearers who cannot agree at all
k2: H | | The children
k3: - | |
k4: C | question 2 | As the taker
k5: H | | As concept 5
k6: O | | As concept 6
b1: C | the hour | A ton; or a year of a child's life
b2: H | | Open until the two reports are read
b3: O | | No floor
b4: - | |
b5: - | |

ROW C10-1 | The Black Hills (pilot; structure only)
T: H | | Pilot. A government as a taker by its own act
c1: H | | Pilot, by ruling 67: set aside, not accepted
c2: H | | Pilot
c3: H | | Pilot, by ruling 67: a sum set aside is not agreement
c4: H | | Pilot. The rations were no offset
c5: H | | Pilot marked this strained. Holding the land is split by ruling 23
c6: F | | Pilot (broke): who may say it cannot be priced; and it could be undone
c7: H | | Pilot. Held on who answers
k1: H | | The choice the refusal rests on
k2: H | | A nation
k3: H | | As concept 4
k4: H | | Pilot
k5: H | | As concept 5
k6: F | | As concept 6: the same failure, seen from the choice
b1: C | whole act | The whole, read as the Act of 1877
b2: C | who may say | No state fits a line the court priced and the bearer says has no price
b3: - | | No figure is entered
b4: C | carry forward | The court's rule: value at the act, plus interest
b5: H | | The rations shown apart; the land held since, shown

ROW C10-2 | The people in the room (illustration)
T: - | |
c1: C | the hour | Three wage workers with no cost named
c2: - | |
c3: - | |
c4: - | |
c5: - | |
c6: - | |
c7: - | |
k1: - | |
k2: - | |
k3: - | |
k4: - | |
k5: - | |
k6: - | |
b1: C | the hour | An hour of work
b2: - | |
b3: - | |
b4: - | |
b5: - | |
"""


def parse_rows():
    rows = OrderedDict()
    cur = None
    for raw in DATA.strip().splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("ROW "):
            rid, name = [s.strip() for s in line[4:].split("|", 1)]
            cur = rid
            rows[rid] = {"name": name, "cells": OrderedDict()}
            continue
        key, rest = line.split(":", 1)
        parts = [p.strip() for p in rest.split("|")]
        while len(parts) < 3:
            parts.append("")
        mark, tags, reason = parts[0], parts[1], "|".join(parts[2:]).strip()
        tags = [t.strip() for t in tags.split(",") if t.strip()]
        assert key in COLS, (cur, key)
        assert mark in MARK_WORD, (cur, key, mark)
        assert not (mark == "C" and not tags), f"{cur} {key}: a convention cell needs a tag"
        assert not (mark != "C" and tags and mark not in ("O",)), f"{cur} {key}: tags on a {mark} cell"
        for t in tags:
            assert t in TAG_STANDING, (cur, key, t)
        if mark in ("H", "O", "C", "F"):
            assert reason, f"{cur} {key}: a marked cell needs a reason"
        rows[cur]["cells"][key] = (mark, tags, reason)
    for rid, r in rows.items():
        missing = [k for k in COLS if k not in r["cells"]]
        assert not missing, (rid, missing)
    return rows


def inventory_ids():
    ids = []
    pat = re.compile(r"^\|\s*((?:[AWSNH]\d+|C\d+-\d+))\s*\|")
    for line in INVENTORY.read_text(encoding="utf-8").splitlines():
        m = pat.match(line)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def cell_md(cell):
    mark, tags, reason = cell
    if mark == "-":
        return "—" + (f" *{reason}*" if reason else "")
    head = MARK_WORD[mark]
    if tags:
        head += " [" + "; ".join(tags) + "]"
    return f"{head}. {reason}"


def build(rows):
    out = []
    total = Counter(c[0] for r in rows.values() for c in r["cells"].values())
    n_cells = sum(total.values())
    out.append("## 4. The table")
    out.append("")
    out.append(
        f"Sixty cases, nineteen columns, {n_cells} cells, in three parts so that it prints. Each cell has a "
        "mark and one line. A tag in square brackets names the convention the cell waits on; the standing of "
        "each is in part 2. *Pilot* means the mark is carried from the pilot ledgers.")
    out.append("")
    out.append("**Counts.** " + "; ".join([
        f"handled, {total['H']}", f"open line, {total['O']}", f"needs a convention, {total['C']}",
        f"fails, {total['F']}", f"not reached, {total['-']}"]) + ".")
    out.append("")
    for title, keys in PARTS:
        out.append(f"### {title}")
        out.append("")
        out.append("| Case | " + " | ".join(COLS[k] for k in keys) + " |")
        out.append("|---|" + "---|" * len(keys))
        for rid, r in rows.items():
            out.append(f"| **{rid}** {r['name']} | " + " | ".join(cell_md(r["cells"][k]) for k in keys) + " |")
        out.append("")
    # by column
    out.append("### 4d. The marks by column")
    out.append("")
    out.append("| Column | Handled | Open line | Needs a convention | Fails | Not reached |")
    out.append("|---|---|---|---|---|---|")
    for k, name in COLS.items():
        c = Counter(r["cells"][k][0] for r in rows.values())
        out.append(f"| {name} | {c['H']} | {c['O']} | {c['C']} | {c['F']} | {c['-']} |")
    out.append("")
    # fails
    out.append("### 4e. Every cell marked as a failure")
    out.append("")
    for rid, r in rows.items():
        for k, (mark, tags, reason) in r["cells"].items():
            if mark == "F":
                out.append(f"- **{rid}, {COLS[k]}.** {reason}")
    out.append("")
    # conventions gathered
    out.append("### 4f. Every cell that waits on a convention, gathered by convention")
    out.append("")
    out.append("| Convention | Standing | Cases | Cells | Where |")
    out.append("|---|---|---|---|---|")
    gathered = OrderedDict((t, []) for t in TAG_STANDING)
    for rid, r in rows.items():
        for k, (mark, tags, reason) in r["cells"].items():
            for t in tags:
                gathered[t].append((rid, k))
    short = {"T": "taker", "c1": "1", "c2": "2", "c3": "3", "c4": "4", "c5": "5", "c6": "6", "c7": "7",
             "k1": "ch1", "k2": "ch2", "k3": "ch3", "k4": "ch4", "k5": "ch5", "k6": "ch6",
             "b1": "unit", "b2": "states", "b3": "floor", "b4": "year", "b5": "beside"}
    for t, cells in gathered.items():
        if not cells:
            folded_note = "Folded rows only (see part 3.4)" if t == "no holder" else "—"
            out.append(f"| {t} | {TAG_STANDING[t]} | 0 | 0 | {folded_note} |")
            continue
        by_case = OrderedDict()
        for rid, k in cells:
            by_case.setdefault(rid, []).append(short[k])
        where = "; ".join(f"{rid} ({', '.join(ks)})" for rid, ks in by_case.items())
        out.append(f"| {t} | {TAG_STANDING[t]} | {len(by_case)} | {len(cells)} | {where} |")
    out.append("")
    out.append("### 4g. The same cells, gathered under the five cross-case questions of part 6")
    out.append("")
    out.append("| Question | Conventions under it | Cases | Cells |")
    out.append("|---|---|---|---|")
    seen = set()
    for q, tags in QUESTIONS.items():
        cases, ncell = set(), 0
        for t in tags:
            seen.add(t)
            for rid, k in gathered[t]:
                cases.add(rid)
                ncell += 1
        out.append(f"| **{q}** | {'; '.join(tags)} | {len(cases)} | {ncell} |")
    assert seen == set(TAG_STANDING), set(TAG_STANDING) ^ seen
    out.append("")
    out.append("A cell with two tags is counted under each. A case is counted once under each question.")
    out.append("")
    out.append("*Where:* 1 to 7 are the concepts; ch1 to ch6 the choices; unit, states, floor, year and beside "
               "are the bookkeeping columns.")
    out.append("")
    return "\n".join(out), total, gathered


def main():
    rows = parse_rows()
    inv = inventory_ids()
    problems = []
    if len(inv) != 99 + len(CANDIDATES):
        problems.append(f"inventory IDs found: {len(inv)} (expected {99 + len(CANDIDATES)})")
    covered = set(rows) | set(FOLDED) | set(NAMED_ONLY) | set(CANDIDATES)
    for i in inv:
        if i not in covered:
            problems.append(f"inventory ID not covered: {i}")
    for i in covered:
        if i not in inv:
            problems.append(f"ID not in the inventory: {i}")
    overlap = (set(rows) & set(FOLDED)) | (set(rows) & set(NAMED_ONLY)) | (set(FOLDED) & set(NAMED_ONLY))
    if overlap:
        problems.append(f"IDs in two groups: {sorted(overlap)}")
    for f, into in FOLDED.items():
        for target in [t.strip() for t in into.split(",")]:
            if target not in rows:
                problems.append(f"{f} is folded into {target}, which is not a table row")
    text = REPORT.read_text(encoding="utf-8")
    body = text.split("<!-- TABLE-BEGIN -->")[0]
    for rid in rows:
        if not re.search(rf"(####\s+{re.escape(rid)}[. ]|\*\*{re.escape(rid)}\. |and {re.escape(rid)}\. )", body):
            problems.append(f"table row {rid} has no sketch heading in the report")
    sec33 = body.split("### 3.3")[1].split("### 3.4")[0]
    sec34 = body.split("### 3.4")[1]
    for i in NAMED_ONLY:
        if not re.search(rf"\b{re.escape(i)}\b", sec33):
            problems.append(f"named-only row {i} is not in part 3.3")
    for i in CANDIDATES:
        if not re.search(rf"\b{re.escape(i)}\b", sec33):
            problems.append(f"candidate row {i} is not in part 3.3")
    for i in FOLDED:
        if not re.search(rf"\b{re.escape(i)}\b", sec34):
            problems.append(f"folded row {i} is not in part 3.4")
    table, total, gathered = build(rows)
    new = re.sub(r"<!-- TABLE-BEGIN -->.*<!-- TABLE-END -->",
                 lambda m: "<!-- TABLE-BEGIN -->\n" + table + "\n<!-- TABLE-END -->", text, flags=re.S)
    REPORT.write_text(new, encoding="utf-8")
    print(f"rows: {len(rows)}; folded: {len(FOLDED)}; named only: {len(NAMED_ONLY)}; "
          f"total: {len(rows) + len(FOLDED) + len(NAMED_ONLY)}; inventory IDs: {len(inv)}")
    print("marks:", dict(total))
    for t, cells in gathered.items():
        print(f"  {t}: {len(set(r for r, _ in cells))} cases, {len(cells)} cells")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print(f"ID check: every one of the {len(inv)} inventory IDs is a table row, a folded row, a named-only row or a candidate.")


if __name__ == "__main__":
    main()
