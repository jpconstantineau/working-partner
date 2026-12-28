# Working Partner

Skills and methods for humans and AI to think, plan, and work together.

## Install

Run the [skills CLI](https://skills.sh/docs/cli) in the project where you
want to use the skills. Install both to let the Duck draw on the full
planning guide.

```sh
npx skills add jpconstantineau/working-partner --skill socratic-rubber-duck gtd-natural-planning-model
```

Keep just one name after `--skill` to install it on its own. Follow the
prompts to select agents, or append `--agent codex claude-code` to target
Codex and Claude Code. To install from a local checkout, replace
`jpconstantineau/working-partner` with the path to that checkout.

## [Socratic Rubber Duck](skills/socratic-rubber-duck/SKILL.md)

Think through a problem with an agent that asks one question at a time.
It writes down the question first, challenges assumptions, and changes
approach when you're stuck. It keeps track of what you've ruled out and why.

> Be my Socratic Rubber Duck. We keep missing Saturday pickup at the
> makerspace. I'm tempted to buy a second printer. Help me think it through.

Ask for the working note at any time. It covers the problem, evidence,
options, and next step. The note stays in chat unless you ask the agent
to save it. The Duck includes a short planning guide for use on its own.

## [GTD Natural Planning Model](skills/gtd-natural-planning-model/SKILL.md)

Use this skill directly when you have a project in mind. It follows
[David Allen's Natural Planning Model](https://gettingthingsdone.com/2024/11/the-natural-planning-model/)
to clarify why the project matters, picture success, brainstorm ideas,
organize the work and identify concrete next actions.

> Use the GTD Natural Planning Model to help me plan our first repair café.
> We have a room and three volunteers, but I'm unsure where to start.

In Codex, you can call it by typing `$gtd-natural-planning-model`.
If you're already talking to the Duck, say what you've decided to pursue
and where you're stuck. The Duck can use the planning skill without
asking you to repeat yourself or naming the method.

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

Keep any optional `scripts/`, `references/`, and `assets/` inside the skill's
folder. See the [Agent Skills specification](https://agentskills.io/specification)
for the full format.

Once pushed to the default branch, the skill is available through
`npx skills add jpconstantineau/working-partner`. Append `--list` to preview
the collection.
