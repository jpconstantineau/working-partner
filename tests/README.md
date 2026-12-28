# Testing the collection

From the repository root, run `uv run --with pyyaml python tests/check.py`.
This checks skill metadata, README links, the Duck's routes and prompt coverage.
Use `npx skills add . --list` to check CLI discovery.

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
