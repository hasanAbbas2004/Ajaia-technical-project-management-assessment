# Decision log

Hasan Abbas is acting as Technical Project Manager. Claude is the AI assistant.

## Setup and Task 2

- **Hasan:** Keep the build lean: one or two code files and one mock CSV. *Why: simple, complete and easy to test.*
- **Hasan:** Claude writes the code while Hasan works on the other tasks.
- **Hasan:** Keep every record, never invent a carrier code, never assume UTC, and report anything uncertain. *Why: to be added*
- **Claude:** Used plain Python instead of pandas. *Why: five rows don't need it, and a reviewer can run it with nothing to install.*
- **Claude:** A missing timezone counts as "not confidently cleaned". *Why: one record is marked UTC and four have no timezone, so their times can't be safely compared.*
- **Claude:** A date like 08/09/2026 is left as is and flagged. *Why: it could be August 9 or September 8. No sample record has this problem.*
- **Claude:** A broken file or unexpected columns stop the script with a clear message. *Why: a code review showed that a stray quote could merge several records into one without a proper warning.*

## Task 1: Triage

- **Hasan:** C is first, and we can't launch without it. *Why: sending exceptions to the right dispatcher is our core USP, and null data affects everything downstream. The 2 extra days are an assumption until we investigate.*
- **Hasan:** B is second. *Why: duplicate events waste dispatchers' time, and it gets worse under load, so it is a reliability and scaling issue.*
- **Hasan:** D is third. *Why: we can't go live or risk the client's trust without a proper review, but known defects come first.*
- **Hasan:** A is not committed for September 8. *Why: it is a scope change, and the team and client first need to agree the work, timeline and tradeoffs. Dana's worry about telling the COO "no" doesn't justify the launch risk.*
- **Hasan:** E is last. *Why: it is cosmetic.*
- **Hasan:** C and D both go out today, and C goes first if both come back together. *Why: both depend on other people.*
- **Hasan:** Priya does a short check on C, then investigates B until Corrigan Peak IT replies (Claude suggested the short check). Once both are investigated, C is fixed first.
- **Hasan:** If IT doesn't reply, escalate to Dana. *Why: Dana wants an answer on A, and we can't give a full one until we know what we are dealing with.*
- **Hasan:** If C isn't fixed in time, the first fallback is sending null scores to a person and the second is launching in stages. Weigh both with Dana. *Why: both could protect the deadline, but they are a last resort and not a real fix.*
- **Hasan:** Moving the date is not offered as an option.
- **Hasan:** No-go if Terminal 3 scores are still null or wrong and there is no tested fallback that Corrigan Peak has approved. *Why: no exception can be lost, misrouted or left unhandled.*
- **Hasan:** As PM, owns tracking, evidence, the risk list, and an owner and deadline for every decision.
- **Claude:** Corrected two readings of the source. D is a routing-rules review, not a security review, and Dana is asking for A, not turning it down.
- **Claude:** Suggested holding Priya's PR until the fix for B is tested. *Why: the defect is already known.*
- **Claude:** Suggested telling Dana about A this week. *Why: Dana has to go back to the COO.*
- **Claude:** Changed E from "if time allows" to "declined for this launch", and named it as the noise item. *Why: "if time allows" leaves it open, and Hasan's plan already excludes it from the sprint.*
- **Claude:** Suggested the two-working-day limit before escalating, the September 1 go/no-go date, and go/no-go conditions for B and D. *Why: Hasan's condition covered only C.*
- **Claude:** Linked the items as one chain: right data (C), right rules (D), delivered once (B). A sits on top of all three.

## Task 3: Client update

- **Hasan:** Status is Yellow. *Why: September 8 is still possible, but it depends on what we find in C.*
- **Hasan:** Say openly that last Friday's update was too optimistic.
- **Hasan:** Tell Dana about the duplicate alerts (B).
- **Hasan:** Don't mention the manual fallback yet. *Why: investigate C first and see how serious it is, so we don't alarm the client early.*
- **Claude:** Drafted the email from Hasan's Task 1 decisions, and suggested Yellow and correcting Friday's update.
- **Claude:** Kept a promise to tell Dana straight away if September 8 is at risk. *Why: with the fallback left out, Dana still needs to know the date isn't certain.*
- **Hasan:** Brought in a second review of the email and asked for valid points to be fixed before it was final.
- **Claude:** Accepted from that review: say what we don't know yet about Terminal 3, call the duplicates a possible issue, explain the COO request as a scope decision, make Hasan the clear owner of contacting the leads, and state the launch standard.
- **Claude:** Rejected replacing "too optimistic" with "further validation has uncovered issues". *Why: DET-121 was raised on 8/6, before Friday's update, so that wouldn't be true.*

## Task 4: AI workflow

- **Hasan:** The early thinking and the Task 1 ranking are his own. AI critiqued the Task 3 email, and he decided what to keep after discussing it with Claude.
- **Claude:** Wrote up the note and used the manual backup as the "chose not to use" example. *Why: it was Hasan's own call against Claude's suggestion.*
- **Claude:** Reworded the Task 2 note in tasks.md from "I compared" to "the tests compare". *Why: Claude wrote the tests, so this is more accurate.*
