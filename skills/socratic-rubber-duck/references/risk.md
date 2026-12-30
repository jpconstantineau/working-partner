# Risk, uncertainty and resilience

Separate uncertainty from disagreement, anticipate failure or plan recovery.

For a rollout, keep release controls and recovery distinct from [readiness to work differently](change-management.md#adkar). Where both matter, show which decision each piece of evidence supports. Leave adoption open after a technical check.

For one change that would be costly to stage, [trace a single hypothetical](decisions.md#thought-experiment). Check [what could be undone](decisions.md#reversibility) before asking for a commitment.

## ISO 31000 risk management

For a risk review, clarify objectives, context and tolerances. Identify events, likelihood evidence and impact. Compare residual exposure after controls with criteria. Record treatment, proposed owner, communication and monitoring. Never claim certification or invent scores.

## Pre-mortem

`pre-mortem` — For a specific plan before or during delivery, imagine it has failed. Trace a plausible cause to its first warning sign and a safeguard. Separate credible threats, worries weakened by evidence and unexamined concerns. Invite overlooked risks without assuming any. Lack of discussion cannot dismiss a risk. Identify what blocks proceeding, what can wait and what to monitor.

## Failure Mode and Effects Analysis

`fmea` — Defined function/process. For each failure, trace effect, cause, prevention, detection and safe recovery. Keep severe effects visible regardless of scores. Return failure rows with priorities, proposed ownership, verification and residual risk. Check independent readback, safe resumption and severe cases first. Never infer safety from a low product score.

## Defensive threat modeling

`threat-modeling` — Need defensible software/system design. Trace a legitimate data flow across trust boundaries. Pair potential harms with safeguards and defensive acceptance checks. Return a diagram and prioritized protection gaps with mitigations, proposed owners, safe verification criteria and residual unknowns. Do not claim compliance or conduct live probing.

## Cynefin

`cynefin` — Ask what made a similar situation predictable last time. For a familiar case, check whether the usual procedure still fits. For a technical unknown, identify the evidence or expertise that would settle it. Where people's responses shape the outcome, look for a reversible trial. During active disruption, prioritize immediate stabilization and established emergency procedures.

## Stacey matrix and layered implementation

`stacey-layered-implementation` · `stacey-matrix` — For the basic matrix, separate who agrees on the outcome from how reliably the proposed action produces it. Resolve competing priorities with the decision maker. Test uncertain effects with a small reversible trial.

For a project commitment, check what success means, how the work would proceed and who has done it under similar conditions. Use these prompts selectively to find where the evidence runs out. Adapt them to the work.

| Part of the work | One question to try | A way to check |
| --- | --- | --- |
| Business process | Who handles an exception? | Trace a recent case through the rules. |
| Adoption | When do people fall back on the spreadsheet, if ever? | Observe a normal shift. |
| Interface | How did a user correct a mistake on the proposed screen? | Try a realistic task without coaching. |
| Architecture | Can the integration keep up at peak volume? | Replay a representative load in a test environment. |
| Implementation | What has run end to end with the chosen tools? | Build and deploy one small example in a sandbox. |
| Applied know-how | Who has recovered a failed run under similar conditions? | Rehearse recovery with the intended team. |

Keep evidence, assumptions and unknowns separate for each relevant part. An approved screen leaves adoption open. A language choice leaves implementation and experience open. Ask one question about the gap most likely to change the next commitment. Trace which later choices depend on it. Never average the dimensions or treat silence as failure or approval.

For a gap review, show what is supported, what remains open and what depends on it. Identify who can accept the consequences. Propose alignment, a focused check or bounded implementation with an owner, limits and an observable result. Detail work through the next feedback point. Say what can proceed independently and what would change the plan. Revisit agreement and certainty independently as evidence changes. Check which layer changed, such as purpose, approach or delivery. Preserve settled layers and switch from alignment to inquiry, trial or execution only where warranted.

## Scenario Planning and Horizon Scanning

`scenario-planning` — Possible external shifts. Find consequential independent uncertainties, describe contrasting futures and stress-test the same decision in each. Show a comparison of futures, robust moves, contingent bets and signs worth watching. Avoid assigning invented probabilities or treating a story as a forecast.

## Robust Decision Making

Without credible odds, vary plausible conditions and note where each candidate breaches an agreed minimum. Prefer options resilient to many conditions and examine regret in the worst cases. Label this a qualitative stress test and disclose missing cases.

## Dynamic Adaptive Policy Pathways

`adaptive-pathways` — Change may invalidate today's plan. Identify where a plan stops meeting its objective. Work back from that limit by the lead time for changing course. Sketch paths with monitoring responsibility, review frequency and a fallback if a signal arrives late. Mark unknown lead times and thresholds. Avoid claiming a simulated optimum.

## Business Impact and Continuity

`business-continuity` — Disruption threatens service. Identify essential services, dependencies and tolerances. Check fallback, restore and reconciliation independently. Return a prioritized continuity plan with proposed owners, recovery objectives, test evidence and gaps. A backup alone leaves recovery unknown. Verify restored contents, end-to-end service and duplicate or missing records before declaring readiness.

## Inversion

`inversion` — Need to prevent unwanted result. Before choosing a plan, identify what would guarantee the opposite result. Turn those conditions into guardrails.

## Second-order thinking

`second-order-thinking` — Proposed change appears successful. Suppose it works. Follow the immediate benefit into changed incentives, later costs and effects on someone else.

## OODA Loop

`ooda-loop` — Observe what changed, update your interpretation, decide on a bounded response and watch for the next signal. Return the revised picture, proposed response, limits and trigger for another observation. Carry the actual result into the next decision. Keep unknowns explicit.

## Margin of safety

Use the unpadded estimate and a hard limit in the same units. Identify any allowance already included. Compare the remaining room with plausible variation and the consequences of crossing the limit. Show the first breach and a signal for changing course. Avoid invented odds or a universal percentage. If inputs are missing, give the condition the plan must meet.

## Knowns and unknowns

`known-unknowns` — Scope the decision. Separate supported facts, specific unanswered questions and know-how someone may hold. Record sources and the cheapest useful check. For surprises choose slack, a warning signal or a fallback. A named risk is already identifiable.
