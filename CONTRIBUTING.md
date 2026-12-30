# Contribute to Working Partner

[Working Partner](README.md) · [Method catalog](METHODS.md) · [Testing the collection](tests/README.md)

Start with a real request and the result a reader should recognize.
Search the [examples](EXAMPLES.md) for the closest existing task. If the
same instructions already produce that result, improve the example or
clarify the existing skill's description.

## Choose where the change belongs

| What you're adding | Where it goes |
| --- | --- |
| A task people will request directly | An installable companion with a short version in a Duck guide |
| A brief technique useful during another task | A guide entry and a catalog row marked **In the guide** |
| Another way to reach an existing skill | A guide entry and a catalog row pointing to that companion |
| Help for a person using Working Partner | A [user-facing page](#write-for-the-reader) linked from the relevant task |

Work from a local checkout. You'll need [Node.js and npx](docs/how-to/install-and-update.md#install-in-a-project)
for discovery and [uv](https://docs.astral.sh/uv/getting-started/installation/)
for the Python checks. Run commands from the repository root.

## Worked example — add a meeting recap skill

Suppose a reader has minutes and wants a list of decisions and open actions.
A debrief asks what the team learned. This task extracts what the meeting
record actually says. The example below is a proposed addition.

### 1. Define the companion

Create `skills/meeting-recap/SKILL.md` from the [template](skills/SKILL.md.template).
Keep the example's name and description for this exercise. For another
skill, use a unique description that says when to use it. Match the
folder name exactly, using up to 64 lowercase letters, digits and single
hyphens between words. Keep the description within 1,024 characters.

Write the instructions so the skill works on its own. For this example,
distinguish agreed decisions from suggestions, pair each action with its
recorded owner and date, and mark missing information unknown. In a Duck
conversation, carry the result into the same note and keep the method
name private. Put optional resources inside the skill directory and link
them where the agent needs them. See the [Agent Skills specification](https://agentskills.io/specification).

### 2. Give the Duck a fallback

Append this section to the [communication guide](skills/socratic-rubber-duck/references/communication.md).

```markdown
## Meeting recap

`meeting-recap` — For supplied minutes, separate decisions from proposals.
List each action with its recorded owner and due date. Mark gaps unknown.
```

A reader who installed only the Duck should still get a useful recap.
Backticks around lowercase identifiers in guide sections signal companion
routes to the checker. Reserve them for skill names.

### 3. Connect the catalog and the examples

- In [METHODS.md](METHODS.md#communication-and-influence), append the
  following row to the **Communication and influence** table. Keep rows
  in the same order as guide headings. Link a source or implementation
  in the first column and list companions in the order they appear in
  the guide.
- In the [README's list of companions](README.md#choose-by-outcome),
  add the skill link to the same group.
- In [EXAMPLES.md](EXAMPLES.md#communication-and-influence), add the
  skill link and a realistic request. A skill only needs one example
  even if several guides use it.

Here's the catalog row for this example.

```markdown
| [Meeting recap](skills/SKILL.md.template) | Extract decisions and actions from minutes | [`meeting-recap`](skills/meeting-recap/SKILL.md) |
```

### 4. Add a routing case

Use the next unused number in [prompts.txt](tests/prompts.txt) and
[expected.txt](tests/expected.txt). Replace N with the same integer in
both files. Keep method names out of the request.

```text
N. From these minutes, list decisions and actions with owners and deadlines. We approved the move. Jo will get a quote. Friday was suggested.
```

```text
N. meeting-recap
```

Check the answer. The move is approved, Jo owns the quote and no deadline
was agreed. Then change the request to “What should we do differently
next time?” to check the boundary with reflection. Record useful checks
in [tests/README.md](tests/README.md#behavioral-checks).

## Add a short technique or outcome group

For a guide-only technique, add a level-two heading and instructions
without a companion identifier. Add the matching **In the guide** row.
Pair a new [technique request](tests/techniques.txt) with its
[key](tests/technique-key.txt) using the same number. Use the guide
filename stem and exact heading, for example `learning / Retrieval practice`.

For a new outcome group, give the guide title, [Duck index](skills/socratic-rubber-duck/SKILL.md#choose-by-the-outcome)
link and catalog section the same name. Add the group to the README,
examples and [skill finder](docs/how-to/choose-a-skill.md#find-a-starting-point).
Update the expected group count in [tests/check.py](tests/check.py),
add a [contrast](tests/contrasts.md) and update the answer key in
[tests/README.md](tests/README.md#testing-the-outcome-guides).

## Maintain the productivity indexes

Keep the pinned source revision, identifiers and goal associations in
the [goal map](skills/socratic-rubber-duck/references/user-goals.md) and
[practice crosswalk](skills/socratic-rubber-duck/references/method-crosswalk.md)
in sync. Link each route to a bundled heading containing the named
companion. Update the phase and practice counts when changing the source
inventory. Supporting pages are listed in `SUPPORT_GUIDES` in
[check.py](tests/check.py). They sit outside the 16 outcome groups.

Pair each new [conversation](tests/productivity-conversations.md) with
a [review row](tests/README.md#productivity-conversations). Include a
case where the right response ends without assigning more work.

## Write for the reader

Use a [tutorial](docs/tutorials/first-conversation.md) to teach through
one exercise, a [how-to](docs/how-to/save-and-resume.md) for a real task,
a [reference](docs/reference/working-notes.md) for lookup or an
[explanation](docs/explanation/how-working-partner-works.md) for why
something works. Keep agent instructions in the skill folder.

Use plain language. Match commands, permissions and file behavior to
the supported version. Show what success looks like and how to recover
when a required file or permission is missing. Link the page from a
place where a reader would need it. Use descriptive headings and
relative Markdown links. Check changed external sources separately.

## Verify the change

```sh
uv run --with pyyaml python tests/check.py
uv run --with pyyaml python tests/test_catalog.py
npx skills add . --list
git diff --check
```

Check that the collection reports its counts, the tests pass and the CLI
lists the intended skill. Previewing the list doesn't install anything.
For documentation changes, follow the links from the README and try the
task in a practice folder. For routing changes, test a direct request,
the full collection and the Duck alone using the [blind routing check](tests/README.md#blind-routing-check).
Keep scratch notes out of the change. In your review summary, describe
what you tried, the result and anything still unverified.
