# Install, update or remove skills

[Working Partner](../../README.md) · [Choose a skill](choose-a-skill.md) · [Troubleshooting](troubleshoot.md)

## Install in a project

Use an agent that supports skills, such as Codex or Claude Code. Open a
terminal in the folder you'll open in that agent. Check your tools.

```sh
node --version
npx --version
```

The [skills CLI](https://github.com/vercel-labs/skills#quick-start) requires
Node.js 22.20 or later. If either command is missing, [install Node.js](https://nodejs.org/en/download)
with npm and reopen the terminal.

**Choose one command.** The Duck includes the guides for every outcome.
Install companions for more detailed instructions or to use a skill directly.

**Start with the Duck alone**

```sh
npx skills add jpconstantineau/working-partner --skill socratic-rubber-duck
```

**Include selected companions** — This example adds two approaches to investigating a problem.

```sh
npx skills add jpconstantineau/working-partner --skill socratic-rubber-duck five-whys fishbone
```

**Install the full collection**

```sh
npx skills add jpconstantineau/working-partner --skill '*'
```

Choose the project scope and your agent if prompted. To select agents
explicitly, append `--agent codex`, `--agent claude-code` or
`--agent codex claude-code`. To install from a checkout, substitute its
path for `jpconstantineau/working-partner`. Use `.` for the current folder.

## Check the installation

Run `npx skills list` in the project folder. Look for the skill names you
selected and the agent you use. To check just Codex, run
`npx skills list --agent codex`. If a skill is missing,
[check the folder and agent](troubleshoot.md#the-duck-is-missing).

Open a new chat in that folder and [try your first conversation](../tutorials/first-conversation.md).

## Add a companion later

Find the name in the [catalog](../../METHODS.md). A row marked **In the guide**
already comes with the Duck. For an installable skill, give its exact name.
For example, to add documentation review, run

```sh
npx skills add jpconstantineau/working-partner --skill review-documentation
```

Run `npx skills list` again. You can use the new companion on its own.

## Update a project skill

For an installation from GitHub, check for updates first. Review any local
edits the CLI reports before replacing your copy.

```sh
npx skills check socratic-rubber-duck --project
```

If you want the update, run

```sh
npx skills update socratic-rubber-duck --project
```

Repeat the check to see whether an update is still pending. Replace
`socratic-rubber-duck` with the name of another installed skill to update
it separately.

## Remove a project skill

This command targets the Duck across agents in the project. To limit
removal to one agent, append its flag, such as `--agent codex`.

```sh
npx skills remove socratic-rubber-duck
```

Check `npx skills list` again. Other companions can remain installed.
Your [working notes](../reference/working-notes.md) live separately in
your workspace. Check those files directly if you're managing saved data.
