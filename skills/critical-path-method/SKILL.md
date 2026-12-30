---
name: critical-path-method
description: "Calculate earliest finish, critical paths and float from task dependencies, including PERT three-point estimates. Use to test which slips affect a deadline."
---

# Critical Path Method

Include preparation, handoffs and transition times once. Distinguish work from elapsed waiting and respect unavailable hours. For one fixed appointment, count back through the buffer and prerequisites, then verify by running forward. Report a shortfall instead of silently consuming a required buffer.

Use the details already given. In conversation, ask one focused question at a time and wait. When the Duck calls, continue its working note, keep the method unnamed and preserve the user’s decisions.

## Validate the network

List activities, durations in a common unit and immediate predecessors. Check for missing tasks and cycles. State assumptions about calendars, resource availability and dependency types. For simple finish-to-start links with no lag, use elapsed time starting at zero.

## Calculate the schedule

1. Work forward in dependency order. Earliest start is the largest predecessor finish, or zero for roots. Add duration for earliest finish.
2. Use the largest terminal finish as the project finish. Work backward. Latest finish is the smallest successor latest start, or project finish for terminal activities. Subtract duration for latest start.
3. Total float equals latest start minus earliest start. Trace every continuous zero-float path from start to finish. Report ties.

Show the activity table, earliest finish and slack against any requested deadline separately. Recalculate a proposed slip and check for a new controlling path. Flag shared resources that prevent parallel work. With missing durations give conditional paths or request the estimate that matters.

## When durations vary

For uncertain durations, elicit optimistic, most likely and pessimistic estimates in common units with reasons. Check their order. A conventional PERT estimate is (optimistic + 4 × most likely + pessimistic) / 6. Recompute paths under plausible ranges and shared delays. An expected path length cannot guarantee completion. Never report simulated odds without an actual model and run.
