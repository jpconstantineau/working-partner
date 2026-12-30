# Troubleshoot Working Partner

## The Duck is missing

1. Open a terminal in the folder your agent is using. Run `npx skills list`.
   If `npx` is unavailable, [check the prerequisites](install-and-update.md#install-in-a-project).
2. Look for `socratic-rubber-duck` and your agent. If you only ran
   `npx skills add . --list`, you previewed a collection. To install it,
   [choose an installation command](install-and-update.md#install-in-a-project)
   and specify your agent.
3. Open a fresh chat in that project. In Codex try
   “$socratic-rubber-duck Keep this in chat only. Help me decide whether
   to move our pickup time.” Look for a working question and one focused
   follow-up. If the skill is listed but unavailable, check your agent's
   skill settings and project access.

## I can't find my note

Ask “What file did you last save and verify?” Check that workspace and
any custom path you supplied. If the agent couldn't write or you chose
chat only, ask for the Markdown in the original chat. Paste it into the
new one. If neither copy is available, give a short recap of the question,
decisions and remaining uncertainty.

## Two notes disagree

Choose the copy to update before asking for changes. A numbered suffix
only tells you the original filename was taken. If you need a comparison,
identify both files and say which one to leave untouched.

> Compare these notes. Update only `planning/pickup.md`. Keep the
> conflicting headcounts open until I confirm which Saturday each covers.

Check the updated decision and **Pick up here** before continuing.

## The conversation is going in circles

State what you can't answer and what you can offer instead.

> I don't have last week's timestamps. We have monthly totals. What
> can we learn from those?

If you want a recommendation, [ask for advice explicitly](../explanation/coaching-and-advice.md).

## The answer uses the wrong approach

Describe the result you need now. For example, “We chose the venue.
Keep the budget fixed and help me plan setup.” To pick a particular
method, [compare nearby choices](choose-a-skill.md#compare-similar-methods).
