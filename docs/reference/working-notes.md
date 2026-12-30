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

## Typical sections

| Heading | What belongs there |
| --- | --- |
| Working question | The outcome, limits and what counts as success |
| Evidence | Observations, estimates, corrections and remaining doubts |
| Options and decisions | Choices, reasons, rejected alternatives and conditions for reconsideration |
| Pick up here | The next question or action, who agreed to it and what remains unconfirmed |

The Duck can omit empty sections. You can add your own entries. A
correction to a number should update the conclusions that used it.
If sources disagree, keep the uncertainty visible until it is resolved.

[Save and resume](../how-to/save-and-resume.md) · [Work in chat only](../how-to/work-without-saving.md) · [Agent instructions](../../skills/socratic-rubber-duck/references/working-notes.md)
