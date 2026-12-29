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
| [Better judgment and critical thinking](skills/socratic-rubber-duck/references/judgment.md) | Challenge a claim, compare certainty with evidence or record a forecast | [`socratic-questioning`](skills/socratic-questioning/SKILL.md), [`ladder-of-inference`](skills/ladder-of-inference/SKILL.md), [`confidence-calibration`](skills/confidence-calibration/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`decision-journal`](skills/decision-journal/SKILL.md), [`first-principles`](skills/first-principles/SKILL.md), [`expert-consulting`](skills/expert-consulting/SKILL.md) |
| [Problem framing and discovery](skills/socratic-rubber-duck/references/framing.md) | Find the right question, customer need, boundary or alternative interpretation of an event | [`double-diamond`](skills/double-diamond/SKILL.md), [`design-thinking`](skills/design-thinking/SKILL.md), [`how-might-we`](skills/how-might-we/SKILL.md), [`issue-tree`](skills/issue-tree/SKILL.md), [`jobs-to-be-done`](skills/jobs-to-be-done/SKILL.md), [`journey-mapping`](skills/journey-mapping/SKILL.md), [`sipoc`](skills/sipoc/SKILL.md), [`soft-systems`](skills/soft-systems/SKILL.md), [`problem-reframing`](skills/problem-reframing/SKILL.md), [`organizational-four-frames`](skills/organizational-four-frames/SKILL.md), [`principled-negotiation`](skills/principled-negotiation/SKILL.md), [`humble-inquiry`](skills/humble-inquiry/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`sfbc`](skills/sfbc/SKILL.md), [`double-loop-learning`](skills/double-loop-learning/SKILL.md) |
| [Diagnosis and systems thinking](skills/socratic-rubber-duck/references/diagnosis.md) | Explain a failure, assess competing causes or follow a reinforcing pattern | [`five-whys`](skills/five-whys/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`is-is-not`](skills/is-is-not/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md), [`timeline-barrier-analysis`](skills/timeline-barrier-analysis/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`systems-thinking`](skills/systems-thinking/SKILL.md) |
| [Creativity and innovation](skills/socratic-rubber-duck/references/options.md) | Break fixation, generate alternatives, include quieter voices or prototype | [`divergent-convergent-thinking`](skills/divergent-convergent-thinking/SKILL.md), [`design-thinking`](skills/design-thinking/SKILL.md), [`brainstorming`](skills/brainstorming/SKILL.md), [`scamper`](skills/scamper/SKILL.md), [`lateral-thinking`](skills/lateral-thinking/SKILL.md), [`reverse-brainstorming`](skills/reverse-brainstorming/SKILL.md), [`crazy-eights`](skills/crazy-eights/SKILL.md), [`six-thinking-hats`](skills/six-thinking-hats/SKILL.md), [`triz`](skills/triz/SKILL.md) |
| [Decision-making and trade-offs](skills/socratic-rubber-duck/references/decisions.md) | Weigh options, trade-offs, costs, probabilities and stopping rules | [`issue-tree`](skills/issue-tree/SKILL.md), [`weighted-decision-matrix`](skills/weighted-decision-matrix/SKILL.md), [`pugh-matrix`](skills/pugh-matrix/SKILL.md), [`impact-effort-matrix`](skills/impact-effort-matrix/SKILL.md), [`cost-benefit-analysis`](skills/cost-benefit-analysis/SKILL.md), [`decision-tree`](skills/decision-tree/SKILL.md), [`integrative-thinking`](skills/integrative-thinking/SKILL.md) |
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
