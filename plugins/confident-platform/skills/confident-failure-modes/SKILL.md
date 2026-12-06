---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/failure-modes.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-failure-modes
description: >
  Use failure modes in the Confident AI web app to find out why an AI
  application is failing: generate them from traces, read a failure mode's
  write-up, accept or reject what was suggested, and set generation to run on
  its own. TRIGGER when the user asks how to use the Failure modes page, how
  to find out why their app is failing or what to fix first in Confident AI,
  how to generate failure modes, what a failure mode's document or a control
  on that page means, or how to schedule generation. DO NOT TRIGGER to change
  the user's code, send traces or set up evals; other Confident AI skills
  cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, failure-modes"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to find out why my AI app is failing in Confident AI."
  covers: "surface:failure-modes"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/failure-modes.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Failure modes

A failure mode is one recurring way an AI app goes wrong, written up as a document: what is happening, how bad it is, the traces that show it, a suggested fix, and an evaluator to keep watching it.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Finding out why the app is failing.
- Deciding what to fix next.
- Checking whether a known failure is still happening.

## Steps

### 1. Open the page

- **Failure modes**, in the side nav: The recurring ways the app fails, each with a write-up.

The list of failure modes is on the left, and the open one's document is on the right.

### 2. Generate

- **Generate from traces** (the top of the failure modes list): Starts a run that reads recent traces with issues and writes up new failure modes. The last word follows the generation settings: traces, spans or threads.

The run shows its progress in the list and adds failure modes as it writes them. If the project is missing what a run needs, a dialog says what.

### 3. Change what a run reads, if needed

- **Generation settings** (the gear next to Generate from traces): Chooses what a generation reads: traces, spans or threads, the period, how many with issues to analyse, and which failing evaluators count as an issue.

### 4. Read a failure mode

Pick one in the list. Its document gives its severity and status, what flagged it and when it was first and last seen, its narrower sub-patterns, a suggested fix, and how to monitor it.

### 5. Decide on what was suggested

- **Accept** (the bar above a suggested failure mode's document): Keeps a failure mode an analysis suggested, so it goes on being tracked.
- **Reject** (the bar above a suggested failure mode's document): Drops a failure mode an analysis suggested.

A failure mode an analysis suggested waits for review until someone decides. Sub-patterns are accepted or rejected the same way.

### 6. Start with the worst

- **Sort** (the failure modes list): Orders the list.
- **Filter** (the failure modes list): Narrows the list, for example by severity or status.

### 7. Keep it from changing

- **Lock document** (the toolbar above the document): Stops the document's severity and sub-patterns being changed. Reads Unlock document while locked.

### 8. Share it

- **Copy page** (the toolbar above the document): Copies the open failure mode's document as Markdown.

Pasted into a coding agent, the copied document is the brief for fixing the app.

### 9. Run it on a schedule

- **Schedule** (the gear next to Generate from traces): Opens the settings for running generation on its own each period, from the traces with issues in that period.
- **Generate on a schedule?** (the Schedule dialog): Turns scheduled generation on or off. The same dialog sets how often to run, how many traces with issues to analyse per run, and which failing evaluators count.

## Other controls

- **How to use failure modes** (the heading row of the failure modes list): Offers help with this page: ask Mister, copy a prompt for a coding agent, or copy the skill.
- **New failure mode** (the top of the failure modes list): Creates a failure mode by hand, without generating.
- **Search failure modes** (the failure modes list): Searches the list.
- **Regenerate document** (the ⋯ menu of a failure mode): Writes the failure mode's document again.
- **Delete** (the ⋯ menu of a failure mode): Deletes the failure mode.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
