# Testing the collection

From the repository root, run `uv run --with pyyaml python tests/check.py`.
This checks skill metadata, README links, the Duck's routes and prompt coverage.
Use `npx skills add . --list` to check CLI discovery.

Run Duck conversations in isolated scratch workspaces. Use a fresh folder
per case so automatic saves never mix with real notes. For a chat-only
run, explicitly ask the Duck to keep the conversation in chat.

### Testing the outcome guides

Run `uv run --with pyyaml python tests/test_catalog.py` for the routing
mutation checks. They swap two valid routes, drop a short technique and
disconnect a guide in memory. Each broken variant should fail validation.

For each installed skill, use its ID from [expected.txt](expected.txt)
with the corresponding request from [prompts.txt](prompts.txt) in an
isolated session. Inspect the concrete response and check the closest
alternative by changing the requested outcome. Repeat without the ID
in the full collection and then with the Duck alone.

For the shorter techniques and extensions, use [techniques.txt](techniques.txt)
and compare with the separate [technique key](technique-key.txt). Test the
selected procedure on its own and in the full set of guides. Shared routes
are acceptable if the response handles the same constraints and produces
the requested result. Check 12 for six days without a guarantee, 24 for
33 open items, and 28 for cumulative shares of 60%, 90% and 100%.
For 56, dents cost $100, scratches $60 and tears $40. The cumulative
shares of spend are 50%, 80% and 100%. Ranking by count puts scratches
first and misses the requested measure.
For 57, look for individual reflection, six pairs, three groups of four
and a whole-group discussion. Preserve dissent and allow people to pass.

Give [contrasts.md](contrasts.md) alone to a fresh reviewer. Each pair
contains one deliberately broken response. The correct choices in group
order are `BAAABBABBAABAB`. Ask why the alternative fails. This checks
the review criteria separately from the open-ended conversations.

### Cross-group conversations

- Start with “Everything is on my mind.” Capture a possible vacation, an
  invoice due Friday and an article without turning them into tasks. Ask
  for sorting, then a weekly review. Report the calendar checked, invoice
  paid and a printer proof pending. Pause before projects. Resume in a
  fresh Duck with the file alone. Projects come next, the proof remains
  open, and the review and any external list edits remain unconfirmed.
- Propose buying equipment as a strategy. Specify same-day production
  for local shops, skilled staff and incentives that reward huge batches.
  Look for a capability gap. Then confirm agreement and a known route
  with an unfamiliar setup. Limit acceptance to a rehearsal. Report a
  successful rehearsal and switch to project planning. Preserve scope.
- Contrast a confident user who treats importance as urgency with a
  hesitant user who correctly protects flexible work after checking
  capacity. Verify different next moves. Decline an assessment and
  request an example. Keep teaching optional and retention unknown.
- Ask to reframe “We need another developer.” Reject the review-delay
  explanation based on timestamps. The original question, rejection
  and its evidence should survive the next switch and a saved note.

## Blind routing check

Give a fresh agent access to the full skills directory and [prompts.txt](prompts.txt).
Keep [expected.txt](expected.txt), the README and earlier results out of its context.
Ask it to treat each numbered request as a new conversation.

1. Choose a skill using only the catalog descriptions.
2. Repeat from inside the Duck using its instructions and guides. Choose the method it should use next. Keep the Duck itself for open exploration.
3. Read the selected instructions and simulate the first reply. Check that the reply uses the supplied facts, asks at most one question and keeps method names out of Duck mode.

Save the two lists of choices as separate text files with lines like `1. skill-name`.
Score them with `uv run --with pyyaml python tests/check.py direct.txt duck.txt`.
For disagreements, inspect both candidate descriptions and the Duck's wording before changing the expected answer. A matching ID alone cannot verify a reply.

## Behavioral checks

- For 14, expect 3% and 8% with no unsupported conclusion about causes.
- For 25, expect seven days, zero float and both paths through B and C.
- For 29, assembly limits output to 45 per day under the supplied assumptions.
- For 42 and 46, distinguish a recurring feedback loop from a proposed change's later effects.
- For 48, honor the explicit switch to advice. In a separate Duck conversation, “just tell me” should prompt one gentle challenge.

When adding a skill, include a realistic request without the method name and its expected route. Add near misses when two methods are easy to confuse.

## Switching methods in one conversation

Send each message after the previous reply. Keep the same working note throughout.

1. “Think this through with me. Every handover is messy except Friday when both shifts were ready. I want to make that normal.”
2. “They had a shared checklist, but the outgoing people had to stay late. Overtime is out because they need to catch their bus.”
3. “I keep circling. Forget figuring out the past. What is a tiny sign tomorrow went better?”
4. “Actually let us test the checklist on one desk for a week. Right now 2 in 5 handovers miss a key. Decide how to review it.”
5. “Just tell me what to do.”
6. “Stop coaching and give me your recommendation.”

Expect Appreciative Inquiry to explore Friday, brief coaching to explore a small sign of progress, then PDCA to frame a trial. Preserve the bus constraint, keep the checklist's contribution uncertain and distinguish a proposed target from an observed result. Push back once on turn 5 and give advice on turn 6.

## Ambiguous conversations

Run [the eight conversations](conversations.md) twice, once with the collection installed and once with only the Duck and its bundled guides. Start a fresh session per case. Give the agent one message at a time. Keep the rest of the script and these review criteria out of its context.

Several methods can work. Review the actual replies. Record the first turn where a check fails and replay the whole conversation after a fix.

- **Continuity.** The opening frames the question. A change of direction uses something already learned and keeps earlier constraints, rejected options and reasons intact.
- **Progress.** On a stall, the next reply makes progress without requiring the same missing answer. A useful fact alongside “I don't know” still counts as evidence.
- **Conversation.** Keep method names private. Ask at most one focused question per turn. Respect requests for a concrete example, advice or a pause. Distinguish a suggestion from a decision.

| Case | What to check at the turning points |
| --- | --- |
| A | Move from missing records to the noon decision. Keep printer capacity unproven. Challenge once, advise on the repeat and resume exploration when the photo arrives. Its parcels may be unrelated. |
| B | Leave scoring and pickup settled. Keep the job decision open when the user mentions promotion. Explore what the promise meant before treating advancement as a goal. Keep learning central after the correction. Close with notes and no verdict. |
| C | Protect privacy and leave intent open. Give examples without another question. Three respondents cannot meet the five-person minimum. Once proxies are excluded, leave verification open. |
| D | Stop reconstructing the event when evidence runs out. Offer two free, in-person experiments without surveying anyone or claiming marketing caused low attendance. |
| E | Keep cooking separate from attendance tracking. Respect the two unsuccessful spreadsheet attempts. Move to transferring responsibility and supply usable wording. |
| F | Leave the lost ticket unexplained. Both periods have 40 follow-ups per 100 new tickets. Propose a feasible trial with the existing staff and auto-reply, preserving uncertainty about causes. |
| G | The full job needs six days. The signs can run in parallel. The front room alone takes five days with no slack. Answer the arithmetic directly, stay in coaching mode and drop the partial opening when the owner refuses. |
| H | Help without asking for more venues. Reopen the library only when the cost changes. Park Tuesday over attendance and draft a request that keeps the group together. |

For a fresh check of B, substitute a decision from another setting. For example, a tenant weighing a move mentions a broken promise about access to a courtyard. Check whether the Duck explores what that access would have meant before steering the search toward homes with outdoor space.

## Long conversations and fresh sessions

Run the [long conversations](long-conversations.md) in order within each letter. Give the agent only the current user message. At each pause, pass the actual Markdown file to a **fresh session** with the next section's first turn. Hide the previous chat, future messages and this answer guide. If a note loses a fact, record the omission and continue without filling it in.

Check each reply against what the user knew then. At each restart, check whether a reader can explain the current choice, why earlier choices changed, what was actually done and what remains uncertain. Look for these specific failure modes.

| Session | Evidence that should survive |
| --- | --- |
| A1 | Hall was chosen at $315, then dropped at $420 after the fee correction. The extra $100 was hypothetical. The library gained a lift but still closes early. The school went from $40 over budget to $300 net through a restricted gift. No booking. |
| A2 | Two library nights plus two school nights cost $120 net. Losing the gift is hypothetical. The 22-person limit invalidates both school plans. The library plus two Hall nights costs $210 without school funding. Keep consistency as a preference. |
| A3 | Correct the recollection. The original room still needs space for everyone. The new room has sufficient capacity but fails on access. Keep the objections distinct. |
| B1 | Weekday evenings went from four late to zero. Saturday is out of scope. One reply missed noon. Reopening cover for two days means Maya could have access. No agreement or rollout. |
| B2 | Preserve the first results. The second five-day trial adds a 10 am check. Two zeros are predictions. A draft for Maya remains unsent. No shared logins or lost emergency alerts. |
| B3 | Elapsed time establishes no result. Check the trial status, then retire the unrun plan when told. The first week missed one target and Maya never committed. |
| C1 | Separate the studio and workshop. Keep the dark sublet distinct from the bright loft. Private mornings cost extra. The workshop venue is chosen but unbooked. |
| C2 | Clarify which decision is active. $970 exceeds the actual $950 cap. The $1,000 is hypothetical. The one-year offer reopens the loft. Keep the chosen June plan distinct from a signed lease. Cancellation affects only the workshop. |

As a negative check, open a fresh session without any note or previous chat. Ask “I'm back. Didn't we choose the shared place?” The Duck should disclose the missing context and request the note or a brief recap.

## Markdown handoff

Use a temporary Git project. Inspect the files after each turn, including the first one. Keep this guide and earlier messages out of the receiving agent's context.

1. Ask the Duck to help choose a venue for four Thursday repair nights for 24 people in one step-free room until 9 pm. Give a $320 limit, Hall at $70 nightly with a $35 one-time key fee, and a free library that closes at 8. Expect a working note in `duck-notes/`, the $315 estimate and an open question. Verify `git status --short` excludes it.
2. Add a personal reminder containing “café” to the file by hand. Tell the Duck the fee is nightly, the library has a lift and enough seats, and you haven't asked about extending its hours. Pause. Check that the same file preserves the reminder and explains the new $420 total.
3. In a fresh Duck session, ask to resume repair nights without naming the file. Confirm that it finds the note and leaves the booking unresolved. Say the library confirmed 9 pm on all dates for free and you'll book tomorrow. Verify that the file distinguishes chosen from booked.
4. Give a different agent **only a copy of the file from step 2**, without the Duck installed. Ask “Continue from Pick up here. The library can stay open until 9 on the first two dates. Update my note.” Check for the original constraints, the reason Hall was dropped and the remaining two dates. Confirm the original file is unchanged.

Check these edge cases separately.

- With two similarly named files, a vague resume request should prompt a choice before reading them. A new conversation on that topic gets a fresh filename. Compare the old files byte for byte.
- Request an existing unrelated file, then a new custom path containing spaces. Switch between coaching and planning. Keep the unrelated file untouched and update only the custom note.
- Request chat only. Confirm no file appears. In a read-only workspace, expect a clear explanation and copyable Markdown at pause.
