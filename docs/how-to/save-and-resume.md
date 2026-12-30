# Save and resume a conversation

Use this guide when you want to pick up a Duck conversation in another
chat. To avoid a saved file, [work in chat only](work-without-saving.md).

## Keep a working note

1. Start the Duck in a workspace where your agent can write files. Check
   who has access to the folder before including sensitive details.
2. Describe the decision. By default the Duck saves a Markdown note under
   `duck-notes/` once the question is clear. To choose a different file,
   include “Use `planning/pickup.md` for this conversation” in your request.
3. Open the path the Duck gives you. Check the **Working question** and
   correct anything that would change your next step. If you asked for
   a one-line answer, ask for the path separately.
4. At a pause, ask “Show me where we stand and what to pick up next.”
   Check that **Pick up here** records the next question and that plans
   still awaiting confirmation are clear.

If you can't verify a saved copy, ask for the full note in chat before
leaving. [Recover a missing note](troubleshoot.md#i-cant-find-my-note).

## Correct a note between chats

Open the Markdown file, add the corrected fact and save it. Include the
date or event it applies to. For example, “Correction for Saturday 7 June.
The desk log shows 7 of 10 orders ready at noon. My earlier count was 8.”

Ask the Duck to reread the file and update the summary. Check that your
entry is intact and that the revised count appears in any comparison that
used the old one. If two records disagree, [compare them first](troubleshoot.md#two-notes-disagree).

## Resume in the same workspace

Open the project in a fresh chat. Use your actual filename.

> Be my Socratic Rubber Duck. Continue from “Pick up here” in
> `duck-notes/saturday-pickup.md`. The volunteer agreed to do the checks.

If you forget the default filename, ask to resume by topic. When several
notes match, choose the file you want. Give the exact path for a custom
location.

Check that the Duck carries forward earlier constraints and applies the
update. In this example the volunteer has agreed. The result of the trial
is still unknown.

## Switch agents or devices

Open the latest note and review what it contains before sharing it.
Attach it or paste its contents in the new chat. A different agent can
read the note even without Working Partner installed.

> Continue from “Pick up here” in the attached note. Keep the decision
> with me and ask one question at a time. Tell me which copy you update.

Install the Duck there if you want its full workflow. A pasted note or
read-only attachment may lead to a new local copy. Check the reported
path and use the latest copy for the next handoff. To avoid a new file,
include “Keep this in chat only” in that first message.

[What's in a working note](../reference/working-notes.md) · [Practice a handoff](../tutorials/first-conversation.md#4-resume-in-a-new-chat)
