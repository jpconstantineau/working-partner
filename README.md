# Working Partner

Working Partner is a collection of skills that help you think through
problems, weigh options and make plans with an AI agent. Each skill
gives the agent instructions for a particular kind of work.

Start with the **Socratic Rubber Duck**. Describe the situation in your own
words. The Duck can listen, ask one question at a time, challenge
assumptions or help you start. You decide what to do next.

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

[Install companions, update or remove skills](docs/how-to/install-and-update.md) · [Troubleshoot setup](docs/how-to/troubleshoot.md)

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

### Set the pace

> I need to get this out in several messages. Just acknowledge each one
> until I say “ready”. Then show me the themes. Don't make a plan yet.

You can start with details before settling on a question. Later you
can ask for one small action, a diagram, a plain-text recap or quiet
company while you work. You don't need to explain why.

[Change how the Duck helps](docs/how-to/set-the-pace.md)

### Check what actually needs doing

> I have 90 minutes before pickup, including 20 for interruptions. Two
> jobs take 40 minutes each. Show what fits. Don’t schedule anything.

The Duck can show the ten-minute shortfall, distinguish a draft request
from an accepted handoff or help you put an old goal down. You can end
with a reference, a confirmed wait or a decision to stop.

[Plan and review work](docs/how-to/plan-and-review-work.md) · [Find a method by goal](skills/socratic-rubber-duck/references/user-goals.md)

### Save and resume a conversation

The Duck keeps your question, evidence, choices and next step together in
a [working note](docs/reference/working-notes.md). Ask “Resume our Saturday
pickup discussion” in the same workspace, or attach the latest note
in a new chat and ask to continue from “Pick up here”.

[Save, edit or transfer a note](docs/how-to/save-and-resume.md) · [Work in chat only](docs/how-to/work-without-saving.md) · [Find a missing note](docs/how-to/troubleshoot.md#i-cant-find-my-note)

### Work together

> My colleague wants a full comparison before we try a tool. I thought
> we were only trying it for an hour. Help me find out where we disagree.

The Duck can help you check what each person understood, find a missing
handoff or draft a proposed agreement. You can also ask for a shorter
reply, a sketch or time to think. Saving those preferences for later
requires an explicit request and uses a separate file.

[Try a working agreement](docs/how-to/work-together.md) · [Set or remove preferences](docs/how-to/work-together.md#use-a-preference-again)

### Choose by outcome

Describe what you want to accomplish. The Duck can switch approaches as
you go. If you know the skill you want, you can call it directly in
Codex with `$` followed by its installed name.

| What you need | Start here |
| --- | --- |
| “Everything is on my mind.” | [Clear your head](EXAMPLES.md#personal-productivity) |
| “I know what to do but I can't get started.” | [Try one small action](docs/how-to/set-the-pace.md#take-one-step-or-work-quietly) |
| “We keep having the same problem.” | [Compare ways to investigate](docs/how-to/choose-a-skill.md#compare-similar-methods) |
| “I can't decide between two options.” | [Weigh trade-offs](EXAMPLES.md#decision-making-and-trade-offs) |
| “We've decided. How do we get started?” | [Plan the work](EXAMPLES.md#planning-and-execution) |
| “I need to have a difficult conversation.” | [Prepare a question or request](EXAMPLES.md#human-relationships-and-collaboration) |
| “We agree on the goal but can't get started together.” | [Compare what each person needs](docs/how-to/work-together.md) |
| “People get stuck following our instructions.” | [Improve documentation](EXAMPLES.md#documentation) |
| “Everyone trained, but we still use the old spreadsheet.” | [Lead a change and check adoption](docs/how-to/lead-a-change.md) |
| “My direct report missed another deadline. How should I handle it?” | [Manage and develop people](docs/how-to/manage-and-develop-people.md) |

[Find a skill by situation](docs/how-to/choose-a-skill.md) · [Example requests](EXAMPLES.md) · [Method catalog and sources](METHODS.md)

<details>
<summary>Browse all outcome guides and installable companions</summary>

The links below open the instructions the agent uses. Each guide comes
with the Duck. Companions add detail and can also work independently.

| Outcome guide | What you can do | Installable skills |
| --- | --- | --- |
| [Personal productivity](skills/socratic-rubber-duck/references/productivity.md) | Unload thoughts, sort lists, check direction, protect time or review commitments | [`gtd-capture`](skills/gtd-capture/SKILL.md), [`gtd-mind-sweep`](skills/gtd-mind-sweep/SKILL.md), [`gtd-horizons-of-focus`](skills/gtd-horizons-of-focus/SKILL.md), [`gtd-natural-planning-model`](skills/gtd-natural-planning-model/SKILL.md), [`gtd-weekly-review`](skills/gtd-weekly-review/SKILL.md), [`roles-weekly-planning`](skills/roles-weekly-planning/SKILL.md), [`eisenhower-matrix`](skills/eisenhower-matrix/SKILL.md), [`zen-to-done`](skills/zen-to-done/SKILL.md), [`bullet-journal`](skills/bullet-journal/SKILL.md), [`para`](skills/para/SKILL.md), [`woop`](skills/woop/SKILL.md), [`micro-stepping`](skills/micro-stepping/SKILL.md), [`energy-aware-planning`](skills/energy-aware-planning/SKILL.md), [`focus-companion`](skills/focus-companion/SKILL.md), [`flexible-habit-tracking`](skills/flexible-habit-tracking/SKILL.md), [`alpen-daily-planning`](skills/alpen-daily-planning/SKILL.md), [`time-blocking`](skills/time-blocking/SKILL.md), [`ivy-lee-method`](skills/ivy-lee-method/SKILL.md), [`autofocus`](skills/autofocus/SKILL.md), [`values-to-action`](skills/values-to-action/SKILL.md), [`pomodoro-technique`](skills/pomodoro-technique/SKILL.md), [`waiting-for-review`](skills/waiting-for-review/SKILL.md), [`project-coverage-review`](skills/project-coverage-review/SKILL.md) |
| [Strategic thinking](skills/socratic-rubber-duck/references/strategy.md) | Choose a market, an advantage, capabilities or organizational alignment | [`strategy-choice-cascade`](skills/strategy-choice-cascade/SKILL.md), [`capability-assessment`](skills/capability-assessment/SKILL.md), [`swot-analysis`](skills/swot-analysis/SKILL.md), [`tows-matrix`](skills/tows-matrix/SKILL.md), [`mckinsey-7s`](skills/mckinsey-7s/SKILL.md), [`five-forces`](skills/five-forces/SKILL.md), [`blue-ocean-strategy`](skills/blue-ocean-strategy/SKILL.md), [`business-model-canvas`](skills/business-model-canvas/SKILL.md), [`jobs-to-be-done`](skills/jobs-to-be-done/SKILL.md), [`balanced-scorecard`](skills/balanced-scorecard/SKILL.md), [`okrs`](skills/okrs/SKILL.md), [`integrative-thinking`](skills/integrative-thinking/SKILL.md), [`stacey-matrix`](skills/stacey-matrix/SKILL.md), [`cynefin`](skills/cynefin/SKILL.md), [`force-field-analysis`](skills/force-field-analysis/SKILL.md), [`ansoff-matrix`](skills/ansoff-matrix/SKILL.md) |
| [Better judgment and critical thinking](skills/socratic-rubber-duck/references/judgment.md) | Challenge a claim or strategy, compare certainty with evidence or record a forecast | [`socratic-questioning`](skills/socratic-questioning/SKILL.md), [`strategy-red-team`](skills/strategy-red-team/SKILL.md), [`ladder-of-inference`](skills/ladder-of-inference/SKILL.md), [`confidence-calibration`](skills/confidence-calibration/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`decision-journal`](skills/decision-journal/SKILL.md), [`first-principles`](skills/first-principles/SKILL.md), [`expert-consulting`](skills/expert-consulting/SKILL.md) |
| [Problem framing and discovery](skills/socratic-rubber-duck/references/framing.md) | Clarify a question or boundary, investigate demand, connect needs to fixes or revisit an interpretation | [`double-diamond`](skills/double-diamond/SKILL.md), [`design-thinking`](skills/design-thinking/SKILL.md), [`how-might-we`](skills/how-might-we/SKILL.md), [`issue-tree`](skills/issue-tree/SKILL.md), [`jobs-to-be-done`](skills/jobs-to-be-done/SKILL.md), [`mom-test`](skills/mom-test/SKILL.md), [`opportunity-solution-tree`](skills/opportunity-solution-tree/SKILL.md), [`kano-model`](skills/kano-model/SKILL.md), [`journey-mapping`](skills/journey-mapping/SKILL.md), [`sipoc`](skills/sipoc/SKILL.md), [`soft-systems`](skills/soft-systems/SKILL.md), [`problem-reframing`](skills/problem-reframing/SKILL.md), [`organizational-four-frames`](skills/organizational-four-frames/SKILL.md), [`principled-negotiation`](skills/principled-negotiation/SKILL.md), [`humble-inquiry`](skills/humble-inquiry/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`sfbc`](skills/sfbc/SKILL.md), [`double-loop-learning`](skills/double-loop-learning/SKILL.md), [`affinity-mapping`](skills/affinity-mapping/SKILL.md) |
| [Diagnosis and systems thinking](skills/socratic-rubber-duck/references/diagnosis.md) | Explain a failure, assess competing causes or follow a reinforcing pattern | [`five-whys`](skills/five-whys/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`is-is-not`](skills/is-is-not/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`hypothesis-driven-problem-solving`](skills/hypothesis-driven-problem-solving/SKILL.md), [`timeline-barrier-analysis`](skills/timeline-barrier-analysis/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`systems-thinking`](skills/systems-thinking/SKILL.md) |
| [Creativity and innovation](skills/socratic-rubber-duck/references/options.md) | Break fixation, generate alternatives, include quieter voices or try an idea before investing | [`divergent-convergent-thinking`](skills/divergent-convergent-thinking/SKILL.md), [`design-thinking`](skills/design-thinking/SKILL.md), [`pretotyping`](skills/pretotyping/SKILL.md), [`brainstorming`](skills/brainstorming/SKILL.md), [`scamper`](skills/scamper/SKILL.md), [`lateral-thinking`](skills/lateral-thinking/SKILL.md), [`reverse-brainstorming`](skills/reverse-brainstorming/SKILL.md), [`crazy-eights`](skills/crazy-eights/SKILL.md), [`six-thinking-hats`](skills/six-thinking-hats/SKILL.md), [`triz`](skills/triz/SKILL.md), [`mind-mapping`](skills/mind-mapping/SKILL.md) |
| [Decision-making and trade-offs](skills/socratic-rubber-duck/references/decisions.md) | Identify unmet needs or weigh options, trade-offs, costs, probabilities and stopping rules | [`issue-tree`](skills/issue-tree/SKILL.md), [`weighted-decision-matrix`](skills/weighted-decision-matrix/SKILL.md), [`pugh-matrix`](skills/pugh-matrix/SKILL.md), [`impact-effort-matrix`](skills/impact-effort-matrix/SKILL.md), [`opportunity-scoring`](skills/opportunity-scoring/SKILL.md), [`cost-benefit-analysis`](skills/cost-benefit-analysis/SKILL.md), [`decision-tree`](skills/decision-tree/SKILL.md), [`integrative-thinking`](skills/integrative-thinking/SKILL.md), [`custom-2x2-matrix`](skills/custom-2x2-matrix/SKILL.md), [`descartes-square`](skills/descartes-square/SKILL.md), [`moscow-prioritization`](skills/moscow-prioritization/SKILL.md) |
| [Risk, uncertainty and resilience](skills/socratic-rubber-duck/references/risk.md) | Separate uncertainty from disagreement, anticipate failure or plan recovery | [`pre-mortem`](skills/pre-mortem/SKILL.md), [`fmea`](skills/fmea/SKILL.md), [`threat-modeling`](skills/threat-modeling/SKILL.md), [`cynefin`](skills/cynefin/SKILL.md), [`stacey-layered-implementation`](skills/stacey-layered-implementation/SKILL.md), [`stacey-matrix`](skills/stacey-matrix/SKILL.md), [`scenario-planning`](skills/scenario-planning/SKILL.md), [`adaptive-pathways`](skills/adaptive-pathways/SKILL.md), [`business-continuity`](skills/business-continuity/SKILL.md), [`inversion`](skills/inversion/SKILL.md), [`second-order-thinking`](skills/second-order-thinking/SKILL.md), [`ooda-loop`](skills/ooda-loop/SKILL.md), [`known-unknowns`](skills/known-unknowns/SKILL.md) |
| [Planning and execution](skills/socratic-rubber-duck/references/action.md) | Turn a choice into a project, schedule, ownership, flow, habit cue or measurable outcomes | [`gtd-natural-planning-model`](skills/gtd-natural-planning-model/SKILL.md), [`work-breakdown-structure`](skills/work-breakdown-structure/SKILL.md), [`critical-path-method`](skills/critical-path-method/SKILL.md), [`raci`](skills/raci/SKILL.md), [`scrum`](skills/scrum/SKILL.md), [`agile-planning`](skills/agile-planning/SKILL.md), [`kanban`](skills/kanban/SKILL.md), [`okrs`](skills/okrs/SKILL.md), [`woop`](skills/woop/SKILL.md), [`backward-planning`](skills/backward-planning/SKILL.md), [`rapid-planning-method`](skills/rapid-planning-method/SKILL.md), [`twelve-week-year`](skills/twelve-week-year/SKILL.md) |
| [Process improvement](skills/socratic-rubber-duck/references/improvement.md) | Improve repeatable work, quality and throughput or design a trial | [`lean-thinking`](skills/lean-thinking/SKILL.md), [`value-stream-mapping`](skills/value-stream-mapping/SKILL.md), [`theory-of-constraints`](skills/theory-of-constraints/SKILL.md), [`six-sigma-dmaic`](skills/six-sigma-dmaic/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`kaizen`](skills/kaizen/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`five-whys`](skills/five-whys/SKILL.md), [`sipoc`](skills/sipoc/SKILL.md), [`poka-yoke`](skills/poka-yoke/SKILL.md) |
| [Human relationships and collaboration](skills/socratic-rubber-duck/references/relationships.md) | Invite candor, understand stakeholders, negotiate or give feedback | [`humble-inquiry`](skills/humble-inquiry/SKILL.md), [`process-consultation`](skills/process-consultation/SKILL.md), [`principled-negotiation`](skills/principled-negotiation/SKILL.md), [`nonviolent-communication`](skills/nonviolent-communication/SKILL.md), [`sbi-feedback`](skills/sbi-feedback/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`stakeholder-mapping`](skills/stakeholder-mapping/SKILL.md), [`johari-window`](skills/johari-window/SKILL.md), [`working-preferences`](skills/working-preferences/SKILL.md), [`team-contributions`](skills/team-contributions/SKILL.md), [`conflict-modes`](skills/conflict-modes/SKILL.md), [`working-agreements`](skills/working-agreements/SKILL.md) |
| [Personal growth and learning](skills/socratic-rubber-duck/references/learning.md) | Choose a coaching step, build skill, support motivation or test learning | [`grow-model`](skills/grow-model/SKILL.md), [`sfbc`](skills/sfbc/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`woop`](skills/woop/SKILL.md), [`deliberate-practice`](skills/deliberate-practice/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`experiential-learning`](skills/experiential-learning/SKILL.md), [`skill-will-matrix`](skills/skill-will-matrix/SKILL.md), [`situational-leadership`](skills/situational-leadership/SKILL.md) |
| [Communication and influence](skills/socratic-rubber-duck/references/communication.md) | Draft an argument, presentation, request, handoff or visual explanation | [`pyramid-principle`](skills/pyramid-principle/SKILL.md), [`toulmin`](skills/toulmin/SKILL.md), [`sbar`](skills/sbar/SKILL.md), [`knowledge-calibration`](skills/knowledge-calibration/SKILL.md), [`sbi-feedback`](skills/sbi-feedback/SKILL.md), [`nonviolent-communication`](skills/nonviolent-communication/SKILL.md), [`data-storytelling`](skills/data-storytelling/SKILL.md), [`communication-preferences`](skills/communication-preferences/SKILL.md) |
| [Reflection and sensemaking](skills/socratic-rubber-duck/references/reflection.md) | Debrief experience, reconcile changing accounts, challenge rules, review a prediction or preserve a decision | [`what-so-what-now-what`](skills/what-so-what-now-what/SKILL.md), [`orid`](skills/orid/SKILL.md), [`after-action-review`](skills/after-action-review/SKILL.md), [`scrum`](skills/scrum/SKILL.md), [`timeline-barrier-analysis`](skills/timeline-barrier-analysis/SKILL.md), [`fishbone`](skills/fishbone/SKILL.md), [`pdca`](skills/pdca/SKILL.md), [`experiential-learning`](skills/experiential-learning/SKILL.md), [`double-loop-learning`](skills/double-loop-learning/SKILL.md), [`abductive-reasoning`](skills/abductive-reasoning/SKILL.md), [`systems-thinking`](skills/systems-thinking/SKILL.md), [`decision-journal`](skills/decision-journal/SKILL.md), [`appreciative-inquiry`](skills/appreciative-inquiry/SKILL.md), [`done-list`](skills/done-list/SKILL.md) |
| [Documentation](skills/socratic-rubber-duck/references/documentation.md) | Plan, write or review documentation and choose or apply standards | [`plan-documentation`](skills/plan-documentation/SKILL.md), [`write-documentation`](skills/write-documentation/SKILL.md), [`review-documentation`](skills/review-documentation/SKILL.md), [`choose-documentation-standards`](skills/choose-documentation-standards/SKILL.md), [`iso-24495-1`](skills/iso-24495-1/SKILL.md), [`asd-ste100`](skills/asd-ste100/SKILL.md), [`iec-ieee-82079-1`](skills/iec-ieee-82079-1/SKILL.md), [`iso-iec-ieee-26514`](skills/iso-iec-ieee-26514/SKILL.md), [`progressive-summarization`](skills/progressive-summarization/SKILL.md), [`atomic-notes`](skills/atomic-notes/SKILL.md), [`building-a-second-brain`](skills/building-a-second-brain/SKILL.md) |
| [Leading change and adoption](skills/socratic-rubber-duck/references/change-management.md) | Understand the impact, involve people, try a change and check continued use | [`change-impact-assessment`](skills/change-impact-assessment/SKILL.md), [`adkar`](skills/adkar/SKILL.md), [`adaptive-leadership`](skills/adaptive-leadership/SKILL.md), [`change-saturation`](skills/change-saturation/SKILL.md), [`bridges-transition-model`](skills/bridges-transition-model/SKILL.md), [`scarf-model`](skills/scarf-model/SKILL.md), [`immunity-to-change`](skills/immunity-to-change/SKILL.md), [`switch-framework`](skills/switch-framework/SKILL.md), [`diffusion-of-innovations`](skills/diffusion-of-innovations/SKILL.md), [`kotter-change-model`](skills/kotter-change-model/SKILL.md), [`lean-change-management`](skills/lean-change-management/SKILL.md), [`change-adoption-review`](skills/change-adoption-review/SKILL.md) |
| [People management and leadership](skills/socratic-rubber-duck/references/people-management.md) | Investigate a missed expectation, coach, delegate, mediate or manage up | [`performance-diagnosis`](skills/performance-diagnosis/SKILL.md), [`difficult-conversations`](skills/difficult-conversations/SKILL.md), [`performance-management`](skills/performance-management/SKILL.md), [`performance-review-calibration`](skills/performance-review-calibration/SKILL.md), [`team-capacity`](skills/team-capacity/SKILL.md), [`conversation-rehearsal`](skills/conversation-rehearsal/SKILL.md), [`one-on-one`](skills/one-on-one/SKILL.md), [`delegation-levels`](skills/delegation-levels/SKILL.md), [`career-development`](skills/career-development/SKILL.md), [`receiving-feedback`](skills/receiving-feedback/SKILL.md), [`accountability`](skills/accountability/SKILL.md), [`stay-conversations`](skills/stay-conversations/SKILL.md), [`managing-up`](skills/managing-up/SKILL.md), [`conflict-mediation`](skills/conflict-mediation/SKILL.md), [`trust-repair`](skills/trust-repair/SKILL.md), [`leadership-transition`](skills/leadership-transition/SKILL.md) |

</details>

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

## Understand the Duck

- [How Working Partner works](docs/explanation/how-working-partner-works.md) explains why the Duck asks one question at a time and how it changes methods.
- [Coaching and advice](docs/explanation/coaching-and-advice.md) shows how to ask for a direct answer or recommendation.
- [Terminology](docs/reference/terminology.md) explains the difference between a skill, a guide and a method.

## Add a skill

Follow the [contributor guide](CONTRIBUTING.md) to add a companion,
write a short version for the Duck and check the new route. See
[Testing the collection](tests/README.md) for conversation and handoff checks.
