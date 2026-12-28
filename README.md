# Working Partner

Skills and methods for humans and AI to think, plan, and work together.

## Install

Run the [skills CLI](https://skills.sh/docs/cli) in the project where you
want to use the skills. Install the Duck with its companion skills to
give it access to the full coaching, diagnostic and planning guides.

```sh
npx skills add jpconstantineau/working-partner --skill '*'
```

Replace `'*'` with one or more skill names to install a subset. For example,
`--skill socratic-rubber-duck appreciative-inquiry` installs that pair. Follow the
prompts to select agents, or append `--agent codex claude-code` to target
Codex and Claude Code. To install from a local checkout, replace
`jpconstantineau/working-partner` with the path to that checkout.

## [Socratic Rubber Duck](skills/socratic-rubber-duck/SKILL.md)

Think through a problem with an agent that asks one question at a time.
It writes down the question first, challenges assumptions, and changes
approach when you're stuck. It keeps track of what you've ruled out and why.

> Be my Socratic Rubber Duck. We keep missing Saturday pickup at the
> makerspace. I'm tempted to buy a second printer. Help me think it through.

### Save and resume a conversation

If the agent can write files, the Duck automatically saves a Markdown
note in `duck-notes/<topic>.md` in your current workspace. It gives you
the path on first save and updates the same file as you work. The note
captures the question, evidence, choices, reasons and where to pick up.

- **Same workspace** — Ask “Resume our repair nights discussion” or give
  the exact file path. The Duck checks with you if several notes match.
- **Different agent or device** — Attach the latest Markdown file or paste
  its contents into a fresh chat. The receiving agent can read it without
  installing a skill. To use the full Duck workflow, install the Duck there too.

> Continue from “Pick up here” in the attached working note. Help me
> think it through one question at a time. The library can now stay
> open until 9 on the first two Thursdays.

To choose a location, say “Use `planning/repair.md` for our notes.”
To avoid saving, say “Keep this in chat only” at the start. If the agent
can't write files, ask for the Markdown in chat. When creating a new
`duck-notes/` folder in a Git project, the Duck adds a local ignore rule
to help keep notes out of commits. Anyone with access to the folder can
still read them.

### How the Duck chooses a method

On its own, the Duck uses shorter guides for coaching, diagnosis
and planning. With the other skills installed, it can draw on them without
naming the method or asking you to repeat yourself.

The Duck also includes guides for [breaking down a problem](skills/socratic-rubber-duck/references/diagnosis.md),
[brainstorming alternatives](skills/socratic-rubber-duck/references/options.md),
[weighing strategic choices](skills/socratic-rubber-duck/references/strategy.md)
and [organizing the work](skills/socratic-rubber-duck/references/action.md).
These come with the Duck and need no separate installation.

## [Appreciative Inquiry](skills/appreciative-inquiry/SKILL.md)

Use `$appreciative-inquiry` to study a high point, imagine it becoming
routine and design a practice that the people involved can sustain.

> Our best volunteer night ran smoothly even with a full house.
> How could we make that experience normal without burning anyone out?

## [Humble Inquiry](skills/humble-inquiry/SKILL.md)

Use `$humble-inquiry` in Codex to explore a sensitive interaction or
prepare a question that gives someone room to disagree. The skill draws
on [Edgar and Peter Schein's work](https://ideas.bkconnection.com/edgar-schein-and-peter-schein-humble-leadership-series).

> I manage the team. Nobody spoke up when I presented the new schedule.
> Help me ask how it landed without putting anyone on the spot.

The Duck can use this approach to separate what you observed from what
you inferred and consider how your role might affect the answers you hear.

## [Solution-Focused Brief Coaching (SFBC)](skills/sfbc/SKILL.md)

Use `$sfbc` in Codex to explore what a small improvement would look like
and what has already helped. The agent can use [scaling questions](https://www.solutionsacademy.com/blog/how-to-make-standard-coaching-questions-dance-in-the-moment)
to make a small difference easier to describe.

> I'm tired of picking apart why writing is so hard. Last Thursday I got
> a paragraph down before breakfast. Help me figure out what I could repeat.

The Duck can use SFBC when you want to regain momentum. You can finish
with something to notice next time or choose an experiment to try.

## [GROW Model](skills/grow-model/SKILL.md)

Use `$grow-model` in Codex for coaching on a personal or professional goal.
The [GROW Model](https://www.performanceconsultants.com/resources/the-grow-model/)
guides you through your goal, current reality, options and willingness to act.

> I want to speak up more in team meetings. I often have something to
> contribute, but the conversation moves on before I say it. Coach me
> through what I could try next time.

The Duck can use GROW to help you choose a step you want to take. If
that step becomes a project with several moving parts, the Duck can
switch to the GTD Natural Planning Model and keep your earlier decisions.

## [Issue Trees (MECE)](skills/issue-tree/SKILL.md)

Use `$issue-tree` in Codex to break down a broad question or check an
existing breakdown. The agent draws a [logic tree](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/how-to-master-the-seven-step-problem-solving-process)
in chat and checks whether its branches are mutually exclusive and
collectively exhaustive (MECE). Each case should fit exactly once.

> We finished 200 fewer repairs last quarter. Can you help me work out
> which part of the program accounts for the drop?

Once you know where to look, the Duck can map possible causes with
Fishbone or trace one explanation with Five Whys. It keeps the other
branches in your notes.

## [Systems Thinking](skills/systems-thinking/SKILL.md)

Use `$systems-thinking` in Codex to explore a pattern over time, especially
when a fix wears off or one team's improvement creates work for another.

> Our help desk closes tickets faster since we started rewarding same-day
> closure. Customers wait longer for a fix and the queue is growing again.
> Help me understand what's going on.

The agent maps how decisions affect each other, marks uncertain links
and looks for delayed effects. It helps you pick a [place to intervene](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/)
and check whether the change improves the overall outcome.

## [Fishbone (Ishikawa) diagram](skills/fishbone/SKILL.md)

Use a [Fishbone diagram](https://asq.org/quality-resources/fishbone) when
several factors could explain one outcome. In Codex, call it directly
with `$fishbone`.

> Six deliveries missed noon yesterday. We changed the loading schedule,
> the address labels and the routes. Help me map the possible causes.

The agent draws a diagram in chat, groups related causes, and records
what the evidence supports or rules out. Once a branch looks promising,
the Duck can use Five Whys to trace it further while keeping the other
possibilities in your notes.

## [Five Whys](skills/five-whys/SKILL.md)

Use [Five Whys](https://asq.org/quality-resources/five-whys) to trace a
specific failure back to the conditions that made it possible. In Codex,
call it directly with `$five-whys`.

> Walk me through the 5 Whys. Yesterday's pottery class started 20 minutes
> late even though the room and instructors were ready.

The agent follows one lead at a time, separates observations from guesses,
and records why you ruled out an explanation. It can stop before five
questions or go further. You leave with a change to test or a specific
way to check what happened.

## [GTD Natural Planning Model](skills/gtd-natural-planning-model/SKILL.md)

Use this skill directly when you have a project in mind. It follows
[David Allen's Natural Planning Model](https://gettingthingsdone.com/2024/11/the-natural-planning-model/)
to clarify why the project matters, picture success, brainstorm ideas,
organize the work and identify concrete next actions.

> Use the GTD Natural Planning Model to help me plan our first repair café.
> We have a room and three volunteers, but I'm unsure where to start.

In Codex, you can call it by typing `$gtd-natural-planning-model`.

## More methods

Each method works independently. In Codex type `$` followed by the linked
folder name, or give the Duck the situation in your own words.

### Clarify and diagnose

| Skill | Example request |
| --- | --- |
| [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md) | We suspect checkout delays cost us renewals. What evidence would change our rollout decision? |
| [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md) | These three clues fit two stories. Which explanation accounts for all of them? |
| [`cynefin`](skills/cynefin/SKILL.md) | Can we predict this change with expertise or do we need to learn by trying? |
| [`socratic-questioning`](skills/socratic-questioning/SKILL.md) | I think nobody will pay unless we add live chat. Help me challenge that belief. |
| [`process-consultation`](skills/process-consultation/SKILL.md) | Our committee debates every proposal twice. Help us see how our meetings produce that pattern. |
| [`expert-consulting`](skills/expert-consulting/SKILL.md) | Please stop coaching and recommend a practical sign-off process for our small editorial team. |
| [`gtd-capture`](skills/gtd-capture/SKILL.md) | I have a brain dump of errands, promises and ideas. Help me turn it into usable lists. |
| [`eisenhower-matrix`](skills/eisenhower-matrix/SKILL.md) | Everything is being called urgent. Which deadlines are real and what important work should I protect? |

### Generate and test options

| Skill | Example request |
| --- | --- |
| [`how-might-we`](skills/how-might-we/SKILL.md) | Our brief says “build a chatbot.” Can we turn that into a useful design question? |
| [`brainstorming`](skills/brainstorming/SKILL.md) | Let’s collect ways to welcome new hires. Save any ranking for later. |
| [`reverse-brainstorming`](skills/reverse-brainstorming/SKILL.md) | We’re out of ideas. Can we invent the worst onboarding experience and flip it around? |
| [`scamper`](skills/scamper/SKILL.md) | Walk me through different ways to modify our existing registration form. |
| [`crazy-eights`](skills/crazy-eights/SKILL.md) | I keep polishing one layout. Lead me through eight rough sketches in eight minutes. |
| [`first-principles`](skills/first-principles/SKILL.md) | What would we actually have to preserve if we designed billing from scratch? |
| [`lateral-thinking`](skills/lateral-thinking/SKILL.md) | All our queue fixes sound alike. What can we borrow from a completely different field? |
| [`design-thinking`](skills/design-thinking/SKILL.md) | Customers skip our form and email a photo. Help me learn what to prototype and test with them. |
| [`double-diamond`](skills/double-diamond/SKILL.md) | We need to choose the right problem first, then explore and test competing solutions. |
| [`divergent-convergent-thinking`](skills/divergent-convergent-thinking/SKILL.md) | Help us expand beyond our two venue ideas, then narrow the list to three. |
| [`inversion`](skills/inversion/SKILL.md) | Before we make a plan, what would guarantee we lose our volunteers’ trust? |
| [`pre-mortem`](skills/pre-mortem/SKILL.md) | Assume our September launch failed. What warning signs could we watch for now? |
| [`second-order-thinking`](skills/second-order-thinking/SKILL.md) | Suppose free returns boost sales. What happens next to buying habits and operations? |
| [`six-thinking-hats`](skills/six-thinking-hats/SKILL.md) | Our debate keeps mixing risks, gut feelings and facts. Can we all examine one perspective at a time? |

### Compare strategies and choices

| Skill | Example request |
| --- | --- |
| [`swot-analysis`](skills/swot-analysis/SKILL.md) | Where do we stand as a small publisher entering this market? Separate our capabilities from outside conditions. |
| [`tows-matrix`](skills/tows-matrix/SKILL.md) | We have our SWOT. Help us turn those findings into moves we could test. |
| [`blue-ocean-strategy`](skills/blue-ocean-strategy/SKILL.md) | All the classes in town offer the same things. How could we attract people who skip them entirely? |
| [`force-field-analysis`](skills/force-field-analysis/SKILL.md) | Everyone supports the new handoff on paper. What’s pushing adoption forward and holding it back? |
| [`impact-effort-matrix`](skills/impact-effort-matrix/SKILL.md) | Which backlog items could save the most staff time for the least setup work? |
| [`weighted-decision-matrix`](skills/weighted-decision-matrix/SKILL.md) | Can we score these venues with cost twice as important as travel time and see if the ranking holds? |
| [`pugh-matrix`](skills/pugh-matrix/SKILL.md) | Compare each design to our current one as better, similar or worse. We lack numbers. |

### Plan and improve

| Skill | Example request |
| --- | --- |
| [`work-breakdown-structure`](skills/work-breakdown-structure/SKILL.md) | We need a complete hierarchy of deliverables for the move before we estimate anything. |
| [`critical-path-method`](skills/critical-path-method/SKILL.md) | A takes two days. B and C take three and four after A. D takes one after both. Which slips delay delivery? |
| [`raci`](skills/raci/SKILL.md) | Who should do the work, sign off, give input and get updates for each event handoff? |
| [`agile-planning`](skills/agile-planning/SKILL.md) | Our requirements keep changing. How little could we ship to learn what to build next? |
| [`scrum`](skills/scrum/SKILL.md) | We’re in Sprint Planning. Help us agree on a Sprint Goal and what will count as Done. |
| [`value-stream-mapping`](skills/value-stream-mapping/SKILL.md) | Trace one claim from filing to payment and show active minutes versus days spent waiting. |
| [`lean-thinking`](skills/lean-thinking/SKILL.md) | We produce reports in batches that nobody requests. How could real demand drive what we make? |
| [`theory-of-constraints`](skills/theory-of-constraints/SKILL.md) | Would another packing station let us ship more orders, or is a different step limiting total output? |
| [`six-sigma-dmaic`](skills/six-sigma-dmaic/SKILL.md) | Error counts vary across shifts. Help us compare rates and keep a verified improvement in place. |
| [`pdca`](skills/pdca/SKILL.md) | We want to try a checklist for a week. Help us decide in advance how to judge the trial. |
| [`kaizen`](skills/kaizen/SKILL.md) | How can our crews routinely surface and fix small annoyances between shifts? |

## Add a skill

1. Create a folder under `skills/`, such as `skills/meeting-recap/`.
2. Copy [the template](skills/SKILL.md.template) into the folder as `SKILL.md`.
3. Set `name` to match the folder name. Use lowercase letters and digits, with
   single hyphens between words. Describe when to use the skill and replace
   the example steps with instructions for the agent.
4. From the repository root, check that the CLI lists the skill without
   installing it.

   ```sh
   npx skills add . --list
   ```

5. Link the new method in this README and include it in the Duck's
   relevant guide with a short fallback. Add a prompt and answer to the
   [collection tests](tests/README.md), then check routing across all skills.

Keep any optional `scripts/`, `references/`, and `assets/` inside the skill's
folder. See the [Agent Skills specification](https://agentskills.io/specification)
for the full format.

Once pushed to the default branch, the skill is available through
`npx skills add jpconstantineau/working-partner`. Append `--list` to preview
the collection.
