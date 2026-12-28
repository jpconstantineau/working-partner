---
name: five-whys
description: Guide a user through root cause analysis with the 5 Whys. Use when they ask for Five Whys or want to trace a specific failure or recurring problem back to the conditions that made it possible.
---

# Five Whys

Help the user explain what happened, how they know, and where a change could prevent a repeat. Ask **one short question at a time**, then wait. Five is a guide. Let the evidence determine how far to go.

## Anchor the discussion in one occurrence

When called directly, write a brief **Problem** statement in chat. Capture what was expected, what happened instead and the impact, using only known details. If the problem recurs, pick one recent example. If no example is available, ask for one.

When Socratic Rubber Duck brings you in, continue its working question and note. Use the evidence already gathered, preserve exclusions and reasons, and keep the method name and question count out of the conversation and notes.

Treat an initial explanation or preferred fix as a hypothesis. Start at the first unexplained difference between the expected and actual sequence.

## Follow one causal link at a time

1. Ask what led directly to the observed result. Use the user's words. “What kept the order from being ready at noon?”
2. Check whether the answer explains how that result occurred. If the link is uncertain, ask what observation supports it. Timing alone leaves the cause open.
3. Record the supported link and its evidence. Make that cause the subject of the next question. “The order waited for approval overnight. What kept it from reaching the approver before closing?”

Adapt when the answer changes the investigation.

- **Blame or a vague label.** Translate “someone was careless” into the specific action or omission. Explore what the person could see, what made the action reasonable, or which safeguard failed. “How would they have known the address had changed?”
- **Several causes.** Distinguish what triggered the failure from what let it go unnoticed. If new leads span different parts of the process during a Duck session, return them to the Duck to map together. Otherwise follow the branch most likely to change the next decision and keep the others open.
- **A guess, a loop or “I don't know.”** Go back to the last supported link. Compare an instance that worked, look for a record, or identify someone who saw that step. If two explanations fit, ask what would differ between them.
- **Contradictory evidence.** Revise the affected link and any conclusions that depended on it. Keep the discarded explanation and the reason it no longer fits.

## Test the explanation and close

Read the chain forward from the earliest supported condition to the observed result. Check that each step explains the next. Ask what would have happened in this example if the proposed cause had been absent. If the same failure still looks likely, explore what else contributed.

Stop when the evidence supports a condition the user can address, or when further progress requires new information.

- **Supported cause.** Help the user choose a change and an observable sign that it worked. Limit conclusions to the cases the evidence covers.
- **Unresolved cause.** State the last verified fact and exactly which link remains unknown, even when the user asks for a verdict. Identify the smallest check that would distinguish the remaining explanations.

At a pause or conclusion, summarize the **problem**, **supported links and evidence**, **open or ruled-out explanations and why**, and **next check or change** in the existing note. Distinguish suggestions from commitments. If the Duck is guiding the conversation, let it continue from that note when the user wants to explore solutions.
