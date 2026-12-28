---
name: issue-tree
description: Build or review a MECE issue tree with the user. Use when they ask for a logic tree, need to break a broad question into distinct subquestions, or want to check a breakdown for gaps and double counting.
---

# Issue Trees (MECE)

Help the user turn a broad question into smaller questions they can answer. Ask **one short question at a time**, then wait. When given an existing breakdown or notes, show the first useful tree immediately and flag assumptions.

When called directly, open with the **Root question** in the user's words. When Socratic Rubber Duck brings you in, continue its working question and note. Preserve earlier exclusions and reasons. Keep method names out of the conversation and notes.

## Define the scope

Identify the decision this analysis should inform. Clarify the boundary that most affects the split, such as whose experience matters, which dates count, or whether the unit is a person, booking or visit. If the user offers a solution, recover the outcome it is meant to achieve.

“If the same person books twice, what should we count?”

## Draw the first split

Use a compact, indented tree in chat. Give siblings one organizing principle. Different branches may use different principles at the next level. Start shallow and expand where another distinction would change the investigation.

- For **cases**, use a rule that places each item once, such as its final status at a cutoff or the first step where it stopped.
- For **quantities**, write the relationship explicitly. Reconcile sums in matching units and periods. For a product such as orders × average order value, keep the factors separate and account for their interaction when explaining a change.
- For **decisions**, give each branch a distinct question. Check whether the answers together would settle the parent question. Mark any remaining judgment or missing criterion.

Example for a workshop where every booking reserves one seat and the roster is frozen at opening time.

```text
Where did the 18 empty seats come from?
├─ Unbooked at opening (6)
└─ Booked at opening but unused (12)
   ├─ Cancellation after opening (4)
   └─ No cancellation recorded (8)
```

## Check every split

**Mutually exclusive.** Try to place a borderline case in two branches. If it fits both, tighten the definitions or separate the dimensions. “Online” and “returning customer” can describe the same order. Split by channel first and examine customer history within each channel, or show a separate view.

**Collectively exhaustive.** Look for a case that fits nowhere. Check whether the branches cover the parent's scope. Label missing data explicitly. A matching total can hide offsetting gaps and duplicates. If the figures conflict, show the discrepancy and leave it unresolved until the counting rule or data is clear.

Keep observations, hypotheses and proposed actions distinct. A large branch can show where a problem occurs. Establishing why it occurs takes evidence. If underlying causes overlap, preserve those connections outside the count.

## Choose where to look next

Compare branches by how much they could change the decision and what evidence is available. For a change over time, compare each branch with its own baseline. Ask about the most consequential uncertainty. If the split leads nowhere, try another organizing principle and retain earlier findings.

Stop expanding a branch when it has an answer, a specific check, or a reason to set it aside. At a pause or conclusion, show the current tree, unresolved gaps, branches set aside and why, and the next check if agreed. In a Duck session, carry the selected branch forward as the narrower question and keep its siblings in the note.

## Check the scope

For overlapping experiences, preserve different perspectives rather than forcing an exclusive classification. Switch to a journey or stakeholder map if the decision depends on whose experience is missing.
