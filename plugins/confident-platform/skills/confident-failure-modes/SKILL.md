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
  ask: "Show me how to use the Failure modes page in Confident AI."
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

- **Generate from traces** (button in Failure modes list): Also reads: Generate from spans, Generate from threads.

The run shows its progress in the list and adds failure modes as it writes them. If the project is missing what a run needs, a dialog says what.

### 3. Change what a run reads, if needed

- **Generation settings** (menu button in Failure modes list)
- **Generation settings** (menu item in Failure modes list › Generation settings menu): Opens Generation settings dialog.

### 4. Read a failure mode

Pick one in the list. Its document gives its severity and status, what flagged it and when it was first and last seen, its narrower sub-patterns, a suggested fix, and how to monitor it.

### 5. Decide on what was suggested

- **Accept** (button in Document): Also reads: Accepting….
- **Reject** (button in Document)

A failure mode an analysis suggested waits for review until someone decides. Sub-patterns are accepted or rejected the same way.

### 6. Start with the worst

- **Sort** (dropdown in Failure modes list): Choices: Severity, Newest first, Oldest first, Recently seen, Name.
- **Filter** (dropdown in Failure modes list): Choices: Critical, High, Medium, Low, Needs review, Tracked.

### 7. Keep it from changing

- **Lock document** (button in Document): Also reads: Unlock document.

### 8. Share it

- **Copy page** (button in Document)

Pasted into a coding agent, the copied document is the brief for fixing the app.

### 9. Run it on a schedule

- **Schedule** (menu item in Failure modes list › Generation settings menu): Opens Schedule dialog.
- **Generate on a schedule?** (toggle in Failure modes list › Schedule dialog › Generate on a schedule?)

## Other controls

In Failure modes list:
- **Assistant skill button** (embedded)
- **New failure mode** (button)
- **Search failure modes** (search)
- **More actions** (menu button)
In Failure modes list › More actions menu:
- **Regenerate document** (menu item)
- **Delete** (menu item): Opens Delete this failure mode? dialog.
In Failure modes list:
- **Close** (button)
- **Open settings** (button)
- **New evaluator** (button)
- **Go to evaluators** (button)
- **Go to model settings** (button)
In Failure modes list › Generation settings dialog:
- **Cancel** (button)
In Failure modes list › Generation settings dialog › Which period to look at?:
- **Which period to look at?** (date picker)
In Failure modes list › Generation settings dialog › How many traces to analyse?:
- **How many traces to analyse?** (input)
In Failure modes list › Generation settings dialog › Which traces to pick from?:
- **Which traces to pick from?** (dropdown)
In Failure modes list › Generation settings dialog › Additional Configs (folded until opened):
- **Data model** (selector): What the evaluators ran on: each trace, span or thread. Choices: Trace, Span, Thread.
- **Sampling** (selector): How traces with issues are picked from the period. Choices: Latest, Random.
In Failure modes list › Generation settings dialog:
- **Save** (button)
In Failure modes list › Delete this failure mode? dialog:
- **Delete** (button)
In Failure modes list › New failure mode dialog:
- **Name** (input): A short label for the pattern of failure.
- **Description** (text area): How to recognize this failure mode when reviewing an output.
- **Severity** (dropdown): How much damage this failure does when it happens. Choices: Critical, High, Medium, Low.
- **Delete** (button)
- **Name** (input)
- **Description** (text area)
- **Add sub mode** (button)
- **Cancel** (button)
- **Create** (button): Also reads: Save.
In Failure modes list › Schedule dialog:
- **Cancel** (button)
In Failure modes list › Schedule dialog › How often to run?:
- **Schedule settings editor** (embedded)
In Failure modes list › Schedule dialog › How many traces to analyse per run?:
- **How many traces to analyse per run?** (input)
In Failure modes list › Schedule dialog › Which traces to pick from?:
- **Which traces to pick from?** (dropdown)
In Failure modes list › Schedule dialog › Additional Configs (folded until opened):
- **Sampling** (selector): How traces with issues are picked for each run. Choices: Latest, Random.
In Failure modes list › Schedule dialog:
- **Save** (button)
In Document:
- **More actions** (menu button)
In Document › More actions menu:
- **Regenerate document** (menu item)
- **Merge failure mode** (menu item): Opens Merge failure mode dialog.
- **Delete** (menu item): Opens Delete this failure mode? dialog.
In Document:
- **Title** (editable text)
- **Description** (editable text)
- **Add** (button)
- **a sub-pattern's name** (editable text with no words on it)
- **Sub-pattern actions** (menu button)
In Document › Sub-pattern actions menu:
- **Delete** (menu item): Opens Remove this sub-pattern? dialog.
In Document:
- **Describe how this variant differs** (editable text)
- **Dismiss** (button)
In Document › Reject this sub-pattern? dialog:
- **Reject** (button)
In Document › Remove this sub-pattern? dialog:
- **Remove** (button)
In Document › Properties:
- **Severity** (dropdown): Choices: Critical, High, Medium, Low.
In Document › Activity:
- **{…} signals** (button)
- **{…} annotations** (button)
In Document › Monitoring:
- **Review & update** (button): Also reads: Go to evaluator, Create evaluator.
- **the other action on a suggestion** (button with no words on it)
- **Older suggestion** (button)
- **Newer suggestion** (button)
In Document › Suggested fix:
- **Suggested fix** (editable text)
In Document:
- **a section's text** (editable text with no words on it)
- **Expand diagram** (button)
- **Pan up** (button)
- **Zoom in** (button)
- **Pan left** (button)
- **Reset view** (button)
- **Pan right** (button)
- **Pan down** (button)
- **Zoom out** (button)
In Document › Evidence:
- **the Evidence section's text** (editable text with no words on it)
- **an evidence item's heading, which folds and unfolds its excerpts** (button with no words on it)
- **View trace** (button): Also reads: View span, View thread, View turn in thread.
- **View more** (button): Also reads: Show less, Loading.
In Document › Sources:
- **a source card** (button with no words on it)
In Document › Hotspots:
- **a hotspot row** (button with no words on it)
In Document › Merge failure mode dialog:
- **Failure mode to merge** (dropdown): Its annotations and sub modes move to "￼", then it is deleted.
- **Merge** (button)
In Document › Reject this failure mode? dialog:
- **Reject** (button)
In Document › Annotations drawer:
- **Edit** (button): Opens New failure mode dialog.
- **All** (button): Shows when failureMode.failureSubModes.length > 0.
- **table** (table)
In Document › Flagged by drawer:
- **an evidence item's heading, which folds and unfolds its excerpts** (button)
- **View span** (button): Also reads: View trace, View thread, View turn in thread.
- **View more** (button): Also reads: Show less, Loading.
- **Load more** (button): Shows when occurrences.length > 0 && total !== undefined && occurrences.length < total.
In Empty page › No failure modes yet:
- **New Failure Mode** (button): Opens New failure mode dialog.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
