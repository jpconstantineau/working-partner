# Working note reference

A Duck working note is a Markdown summary you can read and edit.

| Question | Default behavior |
| --- | --- |
| Where is it? | In the active workspace under `duck-notes/<topic>.md`, unless you specify a path. |
| When is it saved? | When the working question is clear and after meaningful changes, if the agent can write. |
| What if that name exists? | A new conversation uses a free name such as `saturday-pickup-2.md`. A resumed conversation continues the selected note. |
| How do I check a save? | Open the file the Duck identifies. A constrained reply may defer the path. Ask for it separately. |
| What if saving fails? | The Duck keeps the latest summary in chat and can provide copyable Markdown. |
| Who can read it? | Anyone with access to the file or a copy. A new default folder in a Git project gets a local ignore rule. Existing folders and custom paths may have different rules. Ignoring a file in Git doesn't prevent sharing or backups. |

## Management notes

The Duck keeps the manager's question, decisions and restart point in
neutral terms. It omits identifying details, allegations, private
disclosures and simulated dialogue from its entries and filenames.
Existing text you supplied may still contain sensitive information.
Review the file before sharing it.

[Comparing management habits](../how-to/manage-and-develop-people.md#look-for-habits-in-your-own-management)
requires an explicit request and specific examples. Source notes stay
unchanged. In chat-only mode, paste anonymized examples instead.

## Optional working preferences

`duck-notes/preferences.md` is reserved for preferences you explicitly
ask to save. It stays separate from the topic note and is excluded from
topic searches. Ask to use it in a later conversation. The current request
takes precedence over a project preference, which takes precedence over a
general preference. Other projects' preferences don't apply.

The same workspace access and Git precautions apply. A Git ignore rule
doesn't restrict local readers. Check for other users before saving in a
shared folder. [Manage your preferences](../how-to/work-together.md#use-a-preference-again).

## Typical sections

| Heading | What belongs there |
| --- | --- |
| Working question | The outcome, limits and what counts as success |
| Evidence | Observations, estimates, corrections and remaining doubts |
| Options and decisions | Choices, reasons, rejected alternatives and conditions for reconsideration |
| In progress | Started work and the point where it stopped |
| Completed | Reported actions and results, including support work |
| Waiting for | Dependencies and outcomes that remain open |
| Parked ideas | Tangents worth revisiting, without an implied commitment |
| Pick up here | The next question or action, who agreed to it and what remains unconfirmed |

The Duck can omit empty sections. You can add your own entries. A
correction to a number should update the conclusions that used it.
If sources disagree, keep the uncertainty visible until it is resolved.

When you ask to send fragments in several messages, the Duck should wait
for your finish signal before saving. Specify any exclusions before
sharing and review the resulting file. A smaller visible list leaves
other items in the note. Asking to draft reusable ideas keeps them
together unless you explicitly request separate files.

## Optional project details

For a review, a note can show why the outcome matters, what is actionable,
who accepted a request and which details are only supporting material.
Fixed events, deadlines, preferences and proposed blocks can all appear
separately. If a reminder survives completion, the note can record both
facts. Changing the note does not dismiss the reminder.

A pause can include a return condition. A retired goal can retain the
lesson without a new task. These details fit inside the same note.
[Plan and review work](../how-to/plan-and-review-work.md) gives examples.

[See a restart example](../how-to/set-the-pace.md#pick-up-after-a-break).

[Save and resume](../how-to/save-and-resume.md) · [Work in chat only](../how-to/work-without-saving.md) · [Agent instructions](../../skills/socratic-rubber-duck/references/working-notes.md)
