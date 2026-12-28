# Working Partner

Skills and methods for humans and AI to think, plan, and work together.

The CLI ignores the template. Until you add the first `SKILL.md`, it reports
`No valid skills found`.

## Add a skill

1. Create a folder under `skills/`, such as `skills/meeting-recap/`.
2. Copy [the template](skills/SKILL.md.template) into the folder as `SKILL.md`.
3. Set `name` to match the folder name. Use lowercase letters and digits, with
   single hyphens between words. Describe when to use the skill and replace
   the example steps with instructions for the agent.
4. From the repository root, check that the [skills CLI](https://skills.sh/docs/cli)
   lists the skill without installing it.

   ```sh
   npx skills add . --list
   ```

Keep any optional `scripts/`, `references/`, and `assets/` inside the skill's
folder. See the [Agent Skills specification](https://agentskills.io/specification)
for the full format.

## Install from GitHub

Once a skill is pushed to the default branch, run this in the project where
you want to use it and follow the prompts to select your agents.

```sh
npx skills add jpconstantineau/working-partner
```

To preview available skills, append `--list`. To install one skill for specific
agents, replace `meeting-recap` with a name from that list.

```sh
npx skills add jpconstantineau/working-partner --skill meeting-recap --agent codex claude-code
```
