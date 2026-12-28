---
name: fishbone
description: Build a Fishbone (Ishikawa or cause-and-effect) diagram with the user. Use when they request a diagram of possible causes or want to investigate several contributing factors behind one observed problem.
---

# Fishbone diagram

Help the user explore how different conditions could produce the same effect. Ask **one short question at a time** and wait. Use what they have already supplied. If they ask for a diagram from existing notes, draw it immediately and flag gaps.

## Define the effect

When called directly, write **Effect** and one observable gap between expected and actual results. Keep the scope specific to a time, group or occurrence when known. If several problems are mixed together, ask which to map first. Keep suspected causes and proposed fixes out of the effect.

When Socratic Rubber Duck brings you in, continue its working question and note. Preserve evidence and exclusions from earlier discussion. Show the diagram under **Possible causes** and keep method names out of the conversation and notes.

## Build the branches

1. Group the user's leads under names that fit their work. For a service, try stages such as intake, scheduling and delivery. For production, consider materials, equipment, methods, measurement, people and environment. Use these as prompts and omit empty branches.
2. Explore breadth before going deep. Ask about an overlooked angle or compare a case that went well. If the story centers on one person, ask about the information, workload or tools available at the time. “What was different on the shifts when the same crew finished on time?”
3. For each lead, find a plausible mechanism connecting it to the effect. Attach an underlying condition to the cause it explains. “What kept the revised address from reaching the driver?” If two conditions work together, note the interaction. Avoid counting a shared cause twice.
4. Separate what was observed from what it might explain. Label proposed causes as open until evidence supports the connection. Keep your own suggestions tentative. When the user rules something out, move it off the active diagram and record the reason and scope.

## Draw the diagram

Show the first useful sketch once there are leads to map. If the user asks for a chart with specific categories but no leads, sketch those branches with question marks for unknown causes. Update it when the picture changes and include the current version at a pause or conclusion. Use a fenced plain-text block with a horizontal arrow pointing to the effect, category branches above and below, and short cause labels feeding into them.

```text
          Scheduling                 Equipment
              \                          \
  Late shift --\           Flat battery --\
                \                          \
-----------------+--------------------------+----> [Van left late]
                /                          /
  New orders --/          Missing label --/
              /                          /
           Intake                     Packing
```

Adapt the layout to the evidence. Use short IDs keyed to the note if labels would wrap. In the note, expand each branch as needed with its subcauses, evidence and status. For example, “Scheduling — the old roster delayed the keyholder's arrival. The sign-in log confirms arrival time. Whether loading had to wait for the key is still open.”

## Choose what to check

Review which branches the evidence supports, which remain possible, and which the user dismissed and why. Judge each branch by its evidence regardless of how many ideas it contains. Look for an observation that would distinguish the leading explanations or reveal whether they acted together.

If one branch deserves deeper investigation, follow its next causal link while keeping the others visible. In a Duck session, return that branch to the Duck for focused questioning. If evidence runs out, help the user pick a small check and identify what each possible result would mean. Close with the diagram, evidence, exclusions and next check in the same note. Respect a request to pause or stop at the diagram.
