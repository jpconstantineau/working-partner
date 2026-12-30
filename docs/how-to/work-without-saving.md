# Work in chat only

To keep the Duck from writing a working note, include the instruction
in your **first message**. It applies to the Duck's note. Your chat
service may still retain the conversation.

> Be my Socratic Rubber Duck. Keep this in chat only. I'm deciding
> whether to take on another project. Help me think about capacity.

You can still ask for a draft, a summary or a different approach. The
instruction stays in effect across turns. The Duck should skip reading
and writing both topic notes and saved preferences until you opt back in.

For a strict guarantee, use a workspace without access to your notes
and disable file writes in your host. Chat instructions alone rely on
the model following them. You can check the file activity in hosts that
show tool calls.

## Stop saving during a conversation

> Stop saving notes now. Leave the existing file unchanged and keep the
> rest of this conversation in chat.

Earlier files, backups and synced copies remain where they were.
Check the [working note reference](../reference/working-notes.md) for
the default location and the limits of Git ignore rules.

## Continue without a file

1. Before leaving, ask “Give me a short Markdown note in chat with the
   decision, evidence, open options and where to pick up.”
2. Review the text and remove details you don't want to carry forward.
3. In the new chat, send the following instruction and the note together.

> Keep this in chat only. Be my Socratic Rubber Duck. Continue from
> “Pick up here” in the text below. Since then, the deadline has moved
> to Friday.

Check that the reply uses the new deadline. If you want a file in a
later session, [choose where to save it](save-and-resume.md).
