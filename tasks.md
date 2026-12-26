# Tasks: short version

The full reasoning is in [submission.md](https://github.com/hasanAbbas2004/Ajaia-technical-project-management-assessment/blob/main/submission.md).

Video submission
Video 1: https://www.loom.com/share/77dd2fedb81f4475bef7a2df14f9feb0
Video 2: https://www.loom.com/share/f5c21092b63c48f99a117f6a3e16ff5c

Repo Link: https://github.com/hasanAbbas2004/Ajaia-technical-project-management-assessment


## Task 1. Triage

1. **C. Terminal 3 null scores: worked.** Sending exceptions to the right dispatcher is the whole product, and null scores put that at risk. Priya checks the impact and the question to Corrigan Peak IT goes out today.
2. **B. Duplicate pushes: worked.** A dispatcher could get the same exception twice, and it is more likely under load. Priya works on it while we wait for IT, and the PR doesn't merge until the fix is tested.
3. **D. Terminal lead review: worked.** The leads confirm our routing rules send exceptions to the right people. I contact all three today because their calendars need notice.
4. **A. Auto-reassign to a backup carrier: deferred.** It is a scope change that would add risk to the launch. I tell Dana this week that it is not in the September 8 launch, and we size it once C and B are understood.
5. **E. Different shade of blue: declined for this launch.** It is cosmetic and does nothing for launch readiness.

**Noise:** E.

**How they connect.** For an exception to reach the right dispatcher once, three things have to hold: the data is right (C), the routing rules are right (D), and it is delivered only once (B).

**Go/no-go, September 1.** We launch on September 8 only if:

- **C:** Terminal 3 scores are correct, or a tested manual fallback approved by Corrigan Peak gets every affected exception to a dispatcher.
- **B:** the fix passes tests for a failed database update and for overlapping polls.
- **D:** all three leads have reviewed the routing rules, and any wrong rule is corrected.

## Task 2. Build

The script is [clean_exceptions.py](clean_exceptions.py). Run it with `python clean_exceptions.py` and test it with `python -m unittest -v`.

**Event counts**

| Event type | Count |
|---|---|
| missed_pickup | 2 |
| doc_mismatch | 2 |
| carrier_substitution | 1 |
| **Total** | **5** |

**Records not confidently cleaned**

| Record | Why |
|---|---|
| CPX-88216 | No carrier code, so it was left blank. No timezone either. |
| CPX-88213, CPX-88214, CPX-88217 | No timezone supplied. CPX-88215 is marked UTC, so we can't assume the others are too. |

**Note.** The script reads the export, puts terminal names, carrier codes and timestamps into one format, writes a cleaned CSV and counts exceptions by event type. It keeps every record, never guesses a value and gives a reason for anything uncertain. To check that it worked and not just that it ran, the tests compare all five cleaned records with expected values written by hand from Material 3, and confirm that the counts add up to five and each warning is on the right record. The tests also feed in bad data, such as impossible dates, unknown terminals and duplicate IDs, to confirm it gets flagged. All 15 tests pass. Breaking the carrier code step on purpose in a copy made the tests fail, as they should.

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

