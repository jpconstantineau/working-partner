# Working Partner

Skills and methods for humans and AI to think, plan, and work together.

## [Socratic Rubber Duck](skills/socratic-rubber-duck/SKILL.md)

Think through a problem with an agent that asks one question at a time.
It writes down the question first, challenges assumptions, and changes
approach when you're stuck. It keeps track of what you've ruled out and why.

Install it from GitHub with the [skills CLI](https://skills.sh/docs/cli)
in the project where you want to use it.

```sh
npx skills add jpconstantineau/working-partner --skill socratic-rubber-duck
```

Follow the prompts to select agents, or append `--agent codex claude-code`
to target Codex and Claude Code. To try a local checkout, run
`npx skills add . --skill socratic-rubber-duck` from this repository's root.

Try asking your agent something like this.

> Be my Socratic Rubber Duck. We keep missing Saturday pickup at the
> makerspace. I'm tempted to buy a second printer. Help me think it through.

Ask for the working note at any time. It covers the problem, evidence,
options, and next step. The note stays in chat unless you ask the agent
to save it. All thinking methods are bundled with the skill.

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
