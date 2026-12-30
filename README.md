# Working Partner

Working Partner is a collection of skills that help you think through
problems, weigh options and make plans with an AI agent. Each skill
gives the agent instructions for a particular kind of work.

Start with the **Socratic Rubber Duck**. Describe the situation in your own
words. The Duck asks one question at a time, challenges assumptions and
keeps track of what you've learned. You decide what to do next.

Suppose orders keep missing Saturday pickup. Before you spend money on
another printer, the Duck might ask when the last order finished printing.
The answer could change what you try next.

[How much should you think it through?](docs/explanation/how-much-to-explore.md)
See how the Duck handles a returnable purchase, a commitment you can't
undo and a request for a straight answer.

[Install the Duck](#install) · [Try your first conversation](docs/tutorials/first-conversation.md) · [Choose by outcome](#choose-by-outcome)

## Install

You'll need an agent that supports skills, such as Codex or Claude Code,
and [Node.js](https://nodejs.org/en/download) with `npx`. The
[skills CLI](https://github.com/vercel-labs/skills#quick-start) requires
Node.js 22.20 or later. Open a terminal in the project where you'll use
the Duck. An empty practice folder works too.

**For your first conversation, install just the Duck.** It includes all
the guides it needs to choose an approach as you talk.

```sh
npx skills add jpconstantineau/working-partner --skill socratic-rubber-duck
```

Choose your agent and project installation if prompted. Run
`npx skills list` in the same folder. Look for `socratic-rubber-duck` and
your agent's name. If your agent is missing, repeat the install command
with `--agent codex` or `--agent claude-code` as appropriate.

<details>
<summary>Install selected companions or the full collection</summary>

Companions give the Duck more detailed instructions for specific tasks.
You can also call them directly. Pick the [skills you want](#choose-by-outcome)
and list their names after `--skill`. This example adds two companions
for investigating a recurring problem.

```sh
npx skills add jpconstantineau/working-partner --skill socratic-rubber-duck five-whys fishbone
```

Use this command to install the entire collection.

```sh
npx skills add jpconstantineau/working-partner --skill '*'
```

To target both agents, append `--agent codex claude-code`. For a local
checkout, replace `jpconstantineau/working-partner` with its path.

</details>

<details>
<summary>Update or remove the Duck</summary>

Run these commands from the project folder as needed.

| Task | Command |
| --- | --- |
| Check for an update | `npx skills check socratic-rubber-duck --project` |
| Update the Duck | `npx skills update socratic-rubber-duck --project` |
| Remove the Duck from the project | `npx skills remove socratic-rubber-duck` |

Use an installed companion's name in place of `socratic-rubber-duck` to
manage it separately. Run `npx skills list` to see what remains installed.

</details>

## [Socratic Rubber Duck](skills/socratic-rubber-duck/SKILL.md)

Open a new chat with your agent in the folder where you installed the Duck.

> **Before you start** — If your agent can write files, the Duck
> automatically saves a working note in `duck-notes/`. In a Git project,
> it keeps the note in chat if it can't confirm that Git will ignore the
> default file. To skip saving in any workspace,
> include “Keep this in chat only” in your first message. Anyone with
> access to the folder, its synced copies or backups may see saved notes.

Try this short example in chat only.

> Be my Socratic Rubber Duck. Keep this in chat only. We keep missing
> Saturday pickup at the makerspace. I'm tempted to buy a second printer.
> Help me think it through.

Look for a **Working question** about getting orders ready on time and
one question about what happened. To practice the whole conversation,
including a pause and a fresh start, follow
[Your first conversation](docs/tutorials/first-conversation.md).

### Save and resume a conversation

The Duck gives you the path to `duck-notes/<topic>.md` on first save
and updates the same Markdown file as you work. The note captures the
question, evidence, choices, reasons and where to pick up.

- **Same workspace** — Ask “Resume our Saturday pickup discussion” or give
  the exact file path. The Duck checks with you if several notes match.
- **Different agent or device** — Attach the latest Markdown file or paste
  its contents into a fresh chat. The receiving agent can read it without
  installing a skill. To use the full Duck workflow, install the Duck there too.

> Continue from “Pick up here” in the attached working note. Help me
> think it through one question at a time. This Saturday, nine of ten
> orders were ready by noon. The last one was still printing.

To choose a location, say “Use `planning/pickup.md` for our notes.”
If the agent can't write files, ask for the Markdown in chat. When creating
a new `duck-notes/` folder in a Git project, the Duck adds a local ignore
rule to help keep notes out of commits. Git ignore rules don't prevent
file sharing, syncing or backups.

### Choose by outcome

The Duck reads the guide for what you need now. Each guide works on
its own and points to optional skills for deeper work. Follow a group
link to see the short techniques, or call a skill directly in Codex
with `$` followed by its name.

Browse the [method catalog and sources](METHODS.md) or [example requests](EXAMPLES.md).
For example, use `$gtd-mind-sweep` to uncover loose ends, `$gtd-capture`
to sort them, or `$gtd-weekly-review` to reconcile existing commitments.
You can start anywhere and keep one working note.

| Outcome guide | What you can do | Installable skills |
| --- | --- | --- |
| [Personal productivity](skills/socratic-rubber-duck/references/productivity.md) | Unload thoughts, sort lists, check direction, protect time or review commitments | [`gtd-capture`](skills/gtd-capture/SKILL.md), [`gtd-mind-sweep`](skills/gtd-mind-sweep/SKILL.md), [`gtd-horizons-of-focus`](skills/gtd-horizons-of-focus/SKILL.md), [`gtd-natural-planning-model`](skills/gtd-natural-planning-model/SKILL.md), [`gtd-weekly-review`](skills/gtd-weekly-review/SKILL.md), [`roles-weekly-planning`](skills/roles-weekly-planning/SKILL.md), [`eisenhower-matrix`](skills/eisenhower-matrix/SKILL.md), [`zen-to-done`](skills/zen-to-done/SKILL.md), [`bullet-journal`](skills/bullet-journal/SKILL.md), [`para`](skills/para/SKILL.md), [`woop`](skills/woop/SKILL.md) |
| [Strategic thinking](skills/socratic-rubber-duck/references/strategy.md) | Choose a market, an advantage, capabilities or organizational alignment | [`strategy-choice-cascade`](skills/strategy-choice-cascade/SKILL.md), [`capability-assessment`](skills/capability-assessment/SKILL.md), [`swot-analysis`](skills/swot-analysis/SKILL.md), [`tows-matrix`](skills/tows-matrix/SKILL.md), [`mckinsey-7s`](skills/mckinsey-7s/SKILL.md), [`five-forces`](skills/five-forces/SKILL.md), [`blue-ocean-strategy`](skills/blue-ocean-strategy/SKILL.md), [`business-model-canvas`](skills/business-model-canvas/SKILL.md), [`jobs-to-be-done`](skills/jobs-to-be-done/SKILL.md), [`balanced-scorecard`](skills/balanced-scorecard/SKILL.md), [`okrs`](skills/okrs/SKILL.md), [`integrative-thinking`](skills/integrative-thinking/SKILL.md), [`stacey-matrix`](skills/stacey-matrix/SKILL.md), [`cynefin`](skills/cynefin/SKILL.md), [`force-field-analysis`](skills/force-field-analysis/SKILL.md) |
| [Better judgment and critical thinking](skills/socratic-rubber-duck/references/judgment.md) | Challenge a claim or strategy, compare certainty with evidence or record a forecast | [`socratic-questioning`](skills/socratic-questioning/SKILL.md), [`strategy-red-team`](skills/strategy-red-team/SKILL.md), [`ladder-of-inference`](skills/ladder-of-inference/SKILL.md), [`confidence-calibration`](skills/confidence-calibration/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`decision-journal`](skills/decision-journal/SKILL.md), [`first-principles`](skills/first-principles/SKILL.md), [`expert-consulting`](skills/expert-consulting/SKILL.md) |
| [Problem framing and discovery](skills/socratic-rubber-duck/references/framing.md) | Clarify a question or boundary, investigate demand, connect needs to fixes or revisit an interpretation | [`double-diamond`](skills/double-diamond/SKILL.md), [`design-thinking`](skills/design-thinking/SKILL.md), [`how-might-we`](skills/how-might-we/SKILL.md), [`issue-tree`](skills/issue-tree/SKILL.md), [`jobs-to-be-done`](skills/jobs-to-be-done/SKILL.md), [`mom-test`](skills/mom-test/SKILL.md), [`opportunity-solution-tree`](skills/opportunity-solution-tree/SKILL.md), [`kano-model`](skills/kano-model/SKILL.md), [`journey-mapping`](skills/journey-mapping/SKILL.md), [`sipoc`](skills/sipoc/SKILL.md), [`soft-systems`](skills/soft-systems/SKILL.md), [`problem-reframing`](skills/problem-reframing/SKILL.md), [`organizational-four-frames`](skills/organizational-four-frames/SKILL.md), [`principled-negotiation`](skills/principled-negotiation/SKILL.md), [`humble-inquiry`](skills/humble-inquiry/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`sfbc`](skills/sfbc/SKILL.md), [`double-loop-learning`](skills/double-loop-learning/SKILL.md) |
| [Diagnosis and systems thinking](skills/socratic-rubber-duck/references/diagnosis.md) | Explain a failure, assess competing causes or follow a reinforcing pattern | [`five-whys`](skills/five-whys/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`is-is-not`](skills/is-is-not/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md), [`timeline-barrier-analysis`](skills/timeline-barrier-analysis/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`systems-thinking`](skills/systems-thinking/SKILL.md) |
| [Creativity and innovation](skills/socratic-rubber-duck/references/options.md) | Break fixation, generate alternatives, include quieter voices or try an idea before investing | [`divergent-convergent-thinking`](skills/divergent-convergent-thinking/SKILL.md), [`design-thinking`](skills/design-thinking/SKILL.md), [`pretotyping`](skills/pretotyping/SKILL.md), [`brainstorming`](skills/brainstorming/SKILL.md), [`scamper`](skills/scamper/SKILL.md), [`lateral-thinking`](skills/lateral-thinking/SKILL.md), [`reverse-brainstorming`](skills/reverse-brainstorming/SKILL.md), [`crazy-eights`](skills/crazy-eights/SKILL.md), [`six-thinking-hats`](skills/six-thinking-hats/SKILL.md), [`triz`](skills/triz/SKILL.md) |
| [Decision-making and trade-offs](skills/socratic-rubber-duck/references/decisions.md) | Identify unmet needs or weigh options, trade-offs, costs, probabilities and stopping rules | [`issue-tree`](skills/issue-tree/SKILL.md), [`weighted-decision-matrix`](skills/weighted-decision-matrix/SKILL.md), [`pugh-matrix`](skills/pugh-matrix/SKILL.md), [`impact-effort-matrix`](skills/impact-effort-matrix/SKILL.md), [`opportunity-scoring`](skills/opportunity-scoring/SKILL.md), [`cost-benefit-analysis`](skills/cost-benefit-analysis/SKILL.md), [`decision-tree`](skills/decision-tree/SKILL.md), [`integrative-thinking`](skills/integrative-thinking/SKILL.md) |
| [Risk, uncertainty and resilience](skills/socratic-rubber-duck/references/risk.md) | Separate uncertainty from disagreement, anticipate failure or plan recovery | [`pre-mortem`](skills/pre-mortem/SKILL.md), [`fmea`](skills/fmea/SKILL.md), [`threat-modeling`](skills/threat-modeling/SKILL.md), [`cynefin`](skills/cynefin/SKILL.md), [`stacey-layered-implementation`](skills/stacey-layered-implementation/SKILL.md), [`stacey-matrix`](skills/stacey-matrix/SKILL.md), [`scenario-planning`](skills/scenario-planning/SKILL.md), [`adaptive-pathways`](skills/adaptive-pathways/SKILL.md), [`business-continuity`](skills/business-continuity/SKILL.md), [`inversion`](skills/inversion/SKILL.md), [`second-order-thinking`](skills/second-order-thinking/SKILL.md), [`ooda-loop`](skills/ooda-loop/SKILL.md) |
| [Planning and execution](skills/socratic-rubber-duck/references/action.md) | Turn a choice into a project, schedule, ownership, flow, habit cue or measurable outcomes | [`gtd-natural-planning-model`](skills/gtd-natural-planning-model/SKILL.md), [`work-breakdown-structure`](skills/work-breakdown-structure/SKILL.md), [`critical-path-method`](skills/critical-path-method/SKILL.md), [`raci`](skills/raci/SKILL.md), [`scrum`](skills/scrum/SKILL.md), [`agile-planning`](skills/agile-planning/SKILL.md), [`kanban`](skills/kanban/SKILL.md), [`okrs`](skills/okrs/SKILL.md), [`woop`](skills/woop/SKILL.md) |
| [Process improvement](skills/socratic-rubber-duck/references/improvement.md) | Improve repeatable work, quality and throughput or design a trial | [`lean-thinking`](skills/lean-thinking/SKILL.md), [`value-stream-mapping`](skills/value-stream-mapping/SKILL.md), [`theory-of-constraints`](skills/theory-of-constraints/SKILL.md), [`six-sigma-dmaic`](skills/six-sigma-dmaic/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`kaizen`](skills/kaizen/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`five-whys`](skills/five-whys/SKILL.md), [`sipoc`](skills/sipoc/SKILL.md), [`poka-yoke`](skills/poka-yoke/SKILL.md) |
| [Human relationships and collaboration](skills/socratic-rubber-duck/references/relationships.md) | Invite candor, understand stakeholders, negotiate or give feedback | [`humble-inquiry`](skills/humble-inquiry/SKILL.md), [`process-consultation`](skills/process-consultation/SKILL.md), [`principled-negotiation`](skills/principled-negotiation/SKILL.md), [`nonviolent-communication`](skills/nonviolent-communication/SKILL.md), [`sbi-feedback`](skills/sbi-feedback/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`stakeholder-mapping`](skills/stakeholder-mapping/SKILL.md) |
| [Personal growth and learning](skills/socratic-rubber-duck/references/learning.md) | Choose a coaching step, build skill, support motivation or test learning | [`grow-model`](skills/grow-model/SKILL.md), [`sfbc`](skills/sfbc/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`woop`](skills/woop/SKILL.md), [`deliberate-practice`](skills/deliberate-practice/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`experiential-learning`](skills/experiential-learning/SKILL.md) |
| [Communication and influence](skills/socratic-rubber-duck/references/communication.md) | Draft an argument, presentation, request, handoff or visual explanation | [`pyramid-principle`](skills/pyramid-principle/SKILL.md), [`toulmin`](skills/toulmin/SKILL.md), [`sbar`](skills/sbar/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`sbi-feedback`](skills/sbi-feedback/SKILL.md), [`nonviolent-communication`](skills/nonviolent-communication/SKILL.md), [`data-storytelling`](skills/data-storytelling/SKILL.md) |
| [Reflection and sensemaking](skills/socratic-rubber-duck/references/reflection.md) | Debrief experience, reconcile changing accounts, challenge rules, review a prediction or preserve a decision | [`what-so-what-now-what`](skills/what-so-what-now-what/SKILL.md), [`orid`](skills/orid/SKILL.md), [`after-action-review`](skills/after-action-review/SKILL.md), [`scrum`](skills/scrum/SKILL.md), [`timeline-barrier-analysis`](skills/timeline-barrier-analysis/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`experiential-learning`](skills/experiential-learning/SKILL.md), [`double-loop-learning`](skills/double-loop-learning/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`systems-thinking`](skills/systems-thinking/SKILL.md), [`decision-journal`](skills/decision-journal/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md) |
| [Documentation](skills/socratic-rubber-duck/references/documentation.md) | Plan, write or review documentation and choose or apply standards | [`plan-documentation`](skills/plan-documentation/SKILL.md), [`write-documentation`](skills/write-documentation/SKILL.md), [`review-documentation`](skills/review-documentation/SKILL.md), [`choose-documentation-standards`](skills/choose-documentation-standards/SKILL.md), [`iso-24495-1`](skills/iso-24495-1/SKILL.md), [`asd-ste100`](skills/asd-ste100/SKILL.md), [`iec-ieee-82079-1`](skills/iec-ieee-82079-1/SKILL.md), [`iso-iec-ieee-26514`](skills/iso-iec-ieee-26514/SKILL.md) |

### Documentation

Start with what the reader needs to do, learn, look up or understand.
Use `$plan-documentation` for an outline, `$write-documentation` for the
text or `$review-documentation` for findings. Each works on its own.

> Write a one-page return guide for volunteers. New volunteers need to
> practice one return. Experienced volunteers need to look up exceptions.
> Use the wording on our form.

Use `$choose-documentation-standards` to compare options. Project rules
and named standards take precedence over the plain language default.
See [one task written four ways](skills/choose-documentation-standards/references/comparison.md)
or [try the individual skills](EXAMPLES.md#documentation).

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
   relevant guide with a short fallback. Update [the catalog](METHODS.md) and [examples](EXAMPLES.md). Add a prompt and answer to the
   [collection tests](tests/README.md), then check routing across all skills.

Keep any optional `scripts/`, `references/`, and `assets/` inside the skill's
folder. See the [Agent Skills specification](https://agentskills.io/specification)
for the full format.

Once pushed to the default branch, the skill is available through
`npx skills add jpconstantineau/working-partner`. Append `--list` to preview
the collection.
