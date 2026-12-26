# Dispatch Exception Triage: submission

Hasan Abbas, Technical Project Manager assessment

## Task 1. Triage

| Rank | Item | This week | Why |
|---|---|---|---|
| 1 | **C. Terminal 3 null scores (DET-121)** | Worked. The question to Corrigan Peak IT goes out today. | Getting the right exception to the right dispatcher is the whole product, and null scores put that at risk, so we don't launch until this is understood. We still need to find out how many exceptions are affected and what happens to them. Until then, the 2 extra days are an assumption. |
| 2 | **B. Duplicate pushes to dispatchers** | Worked. Priya investigates after a short first check on C, while we wait for IT. | A dispatcher could get the same exception twice, and overlapping polls make that more likely under load. The fix is reviewed and tested against both failure cases before the PR merges. |
| 3 | **D. Terminal lead review (DET-118)** | Worked. I contact the three leads today. | The leads confirm that our rules send exceptions to the right people. It ranks below the known defects but doesn't wait for them, because a wrong rule found in launch week would be much harder to fix. |
| 4 | **A. Auto-reassign to a backup carrier** | Deferred. Not committed for September 8. | This is a scope change. Avoiding an awkward "no" to the COO doesn't justify adding risk to the launch. We log it as a change request and size it once C and B are understood, probably for after launch. This week I tell Dana it is not in the September 8 launch, and that a full answer follows once we know what C and B involve. |
| 5 | **E. Different shade of blue** | Declined for this launch. | Cosmetic. It does nothing for launch readiness, so it gets no engineering time now. |

**Noise:** E.

**How these connect**

These are not five separate tickets. For an exception to reach the right dispatcher once, three things have to hold: the data is right (C), the routing rules are right (D), and it is delivered only once (B). A failure in any one breaks the product. A would add automatic decisions on top of all three, so a bad record or a duplicate could move a real shipment with no dispatcher to catch it. That is why A waits. E touches none of this.

**Order of work**

C and D both depend on other people, so both messages go out today. Priya first does a short check on C using our own data: how many Terminal 3 exceptions have null scores, and whether they are misrouted, dropped or just unscored. Then Priya works on B until Corrigan Peak IT replies. If IT has not replied in two working days, I escalate to Dana. If C and D come back together, C goes first. If C and B are both ready to fix, C goes first.

| Work | Owner | Next step |
|---|---|---|
| C. Terminal 3 data | Priya, with Corrigan Peak IT | Priya measures the impact while IT confirms which fields and formats Terminal 3 sends |
| B. Duplicate pushes | Priya | Investigate retries and overlapping polls, then propose a fix |
| D. Terminal lead review | Hasan | Contact the three leads and book the reviews |
| A. Auto-reassign | Hasan, with Priya for sizing | Log the change request and tell Dana |
| E. Blue | Hasan | Tell Marcus it is out of this launch |

**If C is not fixed in time**

The proper fix comes first. These are fallbacks to protect September 8, and I would weigh them with Dana once we know how serious C is:

1. **Send every exception without a score to a person.** A dispatcher reviews it by hand, so nothing is lost. This is a temporary patch, and Priya needs to confirm it can be done.
2. **Launch in stages.** Terminals 1 and 2 go first and Terminal 3 follows. We would need to check that their data is clean.

Moving the date is not an option I would offer. It happens only if we hit the no-go condition below.

**Go/no-go check: September 1**

- **C:** We do not launch on September 8 if Terminal 3 exceptions still get null or incorrect scores and we have no tested manual fallback that gets every affected exception to a dispatcher. We go ahead only when no exception is silently lost, sent to the wrong place or left unhandled, and Corrigan Peak has approved any fallback we use.
- **B:** The fix has passed tests for a failed database update and for overlapping polls.
- **D:** All three terminal leads have reviewed the routing rules, and any wrong rule is corrected.

I track the investigations, keep the risk list current and make sure each decision has an owner and a date.

## Task 2. Build

Files: [clean_exceptions.py](clean_exceptions.py) (script), [test_clean_exceptions.py](test_clean_exceptions.py) (tests), [exceptions.csv](exceptions.csv) (Material 3), [cleaned_exceptions.csv](cleaned_exceptions.csv) (output). Needs Python 3.8 or later and nothing else.

```
python clean_exceptions.py
python -m unittest -v
```

Output:

```
Records processed: 5

Exceptions by event type
  missed_pickup          2
  doc_mismatch           2
  carrier_substitution   1
  TOTAL                  5

Records not confidently cleaned
  CPX-88213: no timezone supplied, none assumed
  CPX-88214: no timezone supplied, none assumed
  CPX-88216: missing carrier code, left blank; no timezone supplied, none assumed
  CPX-88217: no timezone supplied, none assumed

Cleaned file: cleaned_exceptions.csv
```

**What it does and how it was checked.** The script reads the export, puts terminal names, carrier codes and timestamps into one format, writes a cleaned CSV and prints a count by event type. It keeps every record. If it can't be sure of a value, it leaves the value alone and says why in a `warnings` column. CPX-88216 has no carrier code, and four of the five records have no timezone while CPX-88215 is marked UTC, so Corrigan Peak needs to confirm which timezone Terminal 3 sends. To check the result and not just the run, the tests compare all five cleaned records with expected values written by hand from Material 3, confirm the counts add up to five, and confirm each warning is on the right record. They also feed in bad data that isn't in the sample: an unknown terminal, an impossible date, a date that could be read two ways, and duplicate IDs. All 15 tests pass. As a last check, the carrier code fix was removed on purpose in a copy of the script, and the tests failed as they should.

## Task 3. Client status update

**To:** Dana Okafor, VP Operations, Corrigan Peak Logistics

**Subject:** Dispatch Exception Triage: status is Yellow, and I need an IT contact from you

Hi Dana,

September 8 is still our target, but I'm moving the status from Green to Yellow because the date now depends on resolving the first two items below. Last Friday's update called the Terminal 3 issue minor and said there were no blockers. That was too optimistic.

**Terminal 3 data.** Some Terminal 3 exceptions are coming through without an urgency score. We don't know yet how many, or whether any would miss the right dispatcher, and we're checking that now. To fix it, we need your IT team to confirm which fields and formats Terminal 3 sends. Our early estimate is two more days of work after that, and I'll confirm it once we've investigated.

**Possible duplicate alerts.** Our own review found that, after certain failures or under heavy load, a dispatcher could be sent the same exception twice. We're investigating it now, and the fix will be tested before launch.

**Your COO's request.** Today the tool flags a missed pickup and a dispatcher decides what to do. Reassigning the carrier automatically means the system makes that decision, which is a bigger change than we can safely add before September 8. It won't be in this launch. Once we understand the two issues above, I'll send you the effort, timing and tradeoffs for adding it separately, so you have a proper answer for your COO.

**Routing rules review.** I'm contacting your three terminal leads today to book this. We should have done it sooner. If you could let them know it's a priority, that would help.

**What I need from you:** the name of someone in IT who can answer our Terminal 3 questions within two working days.

On September 1, I'd like us to decide together whether we're ready to launch. The test is simple: every exception reaches the right dispatcher and none are missed. If anything puts the 8th at risk before then, I'll tell you straight away.

Can we take 20 minutes this week to go through it?

Hasan

## Task 4. AI workflow note

**What I used AI for.** Claude wrote the Task 2 script and tests, and I ran both myself. For Task 1 I wrote the ranking and reasoning, and Claude polished it, questioned it and suggested additions such as the go/no-go date. For Task 3 Claude drafted the email from my decisions. I then had AI critique the draft, and went through that critique with Claude to settle what went in and what stayed out.

**What I kept human.** The priority order and the reasons for it, the order of the fallback options, the condition for not launching over Terminal 3, and what Dana is told and when.

**What I chose not to use.** Claude's first draft told Dana about the manual backup plan for Terminal 3. I took it out, because we haven't yet found out how serious the problem is and I didn't want to alarm the client over a plan we may not need. The email still tells Dana about the problem and the risk to the date.
