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

- **Generate from traces** (button in Failure modes list): Starts a run that reads recent traces with issues and writes up new failure modes, using the saved Generation settings. It names spans or threads when that is the data model chosen there. If the run can't start, a dialog says what is missing. Also reads: Generate from spans, Generate from threads.

The run shows its progress in the list and adds failure modes as it writes them. If the project is missing what a run needs, a dialog says what.

### 3. Change what a run reads, if needed

- **Generation settings** (menu button in Failure modes list): The gear joined to the generate button. Opens a menu with Generation settings and Schedule.
- **Generation settings** (menu item in Failure modes list › Generation settings menu): Opens the Generation settings dialog, to choose the period, how many traces a run analyses and which evaluators' failures it picks from.

### 4. Read a failure mode

Pick one in the list. Its document gives its severity and status, what flagged it and when it was first and last seen, its narrower sub-patterns, a suggested fix, and how to monitor it.

### 5. Decide on what was suggested

- **Accept** (button in Document): Keeps a suggested failure mode, so it is tracked and no longer needs review. Shows only on a failure mode an analysis suggested. A suggested sub-pattern has its own Accept, which keeps that sub-pattern. Also reads: Accepting….
- **Reject** (button in Document): Opens the Reject this failure mode? dialog. Shows only on a failure mode an analysis suggested.

A failure mode an analysis suggested waits for review until someone decides. Sub-patterns are accepted or rejected the same way.

### 6. Start with the worst

- **Sort** (dropdown in Failure modes list): Chooses the order of the list: by severity, creation date, when an analysis last found it, or name. The choice is remembered in this browser. Choices: Severity, Newest first, Oldest first, Recently seen, Name.
- **Filter** (dropdown in Failure modes list): Limits the list to the ticked severities and statuses. Needs review is a failure mode an analysis suggested that is not yet accepted; Tracked is every other one. The choice is remembered in this browser. Choices: Critical, High, Medium, Low, Needs review, Tracked.

### 7. Keep it from changing

- **Lock document** (button in Document): Locks the document so its title, description, severity, sub-patterns and text can't be edited, and Regenerate document and Merge failure mode are unavailable. On a locked document it reads Unlock document and makes it editable again. Also reads: Unlock document.

### 8. Share it

- **Copy page** (button in Document): Copies the open failure mode's document to the clipboard as Markdown.

Pasted into a coding agent, the copied document is the brief for fixing the app.

### 9. Run it on a schedule

- **Schedule** (menu item in Failure modes list › Generation settings menu): Opens the Schedule dialog, to have failure modes generated automatically at a set interval.
- **Generate on a schedule?** (toggle in Failure modes list › Schedule dialog › Generate on a schedule?): Turns scheduled generation on or off. Nothing changes until Save.

## Other controls

In Failure modes list:
- **Assistant skill button** (embedded): Opens a menu for learning how to use this page: Ask Mister to be walked through it, Copy prompt for a coding agent, Copy skill as Markdown, or Open on GitHub. Hidden while the list is folded.
- **New failure mode** (button): Opens the New failure mode dialog, to write one by hand with a name, description, severity and optional sub modes.
- **Search failure modes** (search): Narrows the list to the failure modes that match what is typed.
- **More actions** (menu button): Opens a failure mode's menu in the list: Regenerate document and Delete.
In Failure modes list › More actions menu:
- **Regenerate document** (menu item): Has the failure mode's document written again from its evidence. Unavailable while the document is locked or already being written.
- **Delete** (menu item)
In Failure modes list:
- **Close** (button)
- **Open settings** (button): Closes the dialog that says why generation could not start and opens the Generation settings dialog, to switch the data model or widen the period.
- **New evaluator** (button): Closes the dialog and goes to the project's evaluators page, to add an evaluator whose failures generation can read. Shows when no evaluator can flag an issue yet.
- **Go to evaluators** (button): Closes the dialog and goes to the project's evaluators page, to check they still run on recent traces. Shows when the period has too few traces with issues.
- **Go to model settings** (button): Closes the dialog and goes to the platform model page in project settings, to pick a model or add its credentials. Shows when generation has no model to run on.
In Failure modes list › Generation settings dialog:
- **Cancel** (button)
In Failure modes list › Generation settings dialog › Which period to look at?:
- **Which period to look at?** (date picker): Sets the window that traces with issues are drawn from when Generate is pressed. A period longer than the allowed maximum is refused.
In Failure modes list › Generation settings dialog › How many traces to analyse?:
- **How many traces to analyse?** (input): Sets the most traces (or spans or threads) one run analyses.
In Failure modes list › Generation settings dialog › Which traces to pick from?:
- **Which traces to pick from?** (dropdown): Ticks the metrics and classifier labels whose failures count as an issue; a run analyses what failed any ticked one. With none ticked, a sample of all traces or threads is scanned instead, while spans need at least one. The count under it updates when the menu closes.
In Failure modes list › Generation settings dialog:
- **Data model** (selector): What the evaluators ran on: each trace, span or thread. Choices: Trace, Span, Thread.
- **Sampling** (selector): How traces with issues are picked from the period. Choices: Latest, Random.
- **Additional Configs** (button): Folds Additional Configs open or shut. It holds Data model and Sampling.
- **Additional Configs chevron** (button): Folds the optional settings at the end of the form open or shut.
- **Save** (button)
In Failure modes list › Delete this failure mode? dialog:
- **Delete** (button)
In Failure modes list › New failure mode dialog:
- **Name** (input): A short label for the pattern of failure.
- **Description** (text area): How to recognize this failure mode when reviewing an output.
- **Severity** (dropdown): How much damage this failure does when it happens. Choices: Critical, High, Medium, Low.
- **Delete** (button)
- **Name** (input): Names one sub mode, a more specific pattern within the failure mode.
- **Description** (text area): Says what that sub mode looks like in an output.
- **Add sub mode** (button): Adds an empty sub mode with its own Name and Description. Sub modes left blank are dropped on save.
- **Cancel** (button)
- **Create** (button): Creates the failure mode with its sub modes and closes the dialog. It reads Save when the dialog was opened with Edit on an existing failure mode, and then saves the changes. Also reads: Save.
In Failure modes list › Schedule dialog:
- **Cancel** (button)
In Failure modes list › Schedule dialog › How often to run?:
- **Schedule settings editor** (embedded): Sets how often a scheduled run happens (Repeat every, a number and a unit), with a start time and an optional end time below it. Without an end, it keeps going.
In Failure modes list › Schedule dialog › How many traces to analyse per run?:
- **How many traces to analyse per run?** (input): Sets the most traces with issues each scheduled run analyses from its period. A period with too few is skipped.
In Failure modes list › Schedule dialog › Which traces to pick from?:
- **Which traces to pick from?** (dropdown): Ticks the metrics and classifier labels whose failures count as an issue for scheduled runs. The choice is shared with manual generation. With none ticked, scheduled runs don't start.
In Failure modes list › Schedule dialog:
- **Sampling** (selector): How traces with issues are picked for each run. Choices: Latest, Random.
- **Additional Configs** (button): Folds Additional Configs open or shut. It holds Sampling.
- **Additional Configs chevron** (button): Folds the optional settings at the end of the form open or shut.
- **Save** (button)
In Document:
- **More actions** (menu button): Opens the document's menu: Regenerate document, Merge failure mode and Delete.
In Document › More actions menu:
- **Regenerate document** (menu item): Has the failure mode's document written again from its evidence. Unavailable while the document is locked or already being written.
- **Merge failure mode** (menu item): Opens the Merge failure mode dialog, to move another failure mode's annotations and sub modes into this one. Unavailable while the document is locked.
- **Delete** (menu item)
In Document:
- **Title** (editable text): The failure mode's name. Type to rename it; the new name saves when the title loses focus. Read-only while the document is locked.
- **Description** (editable text): The failure mode's description. Click to edit; the change saves when the text loses focus, and Escape puts the old text back. Read-only while the document is locked.
- **Add** (button): Adds a sub-pattern with a placeholder name and description, to be edited in place. Hidden while the document is locked.
- **Sub-pattern name** (editable text): The name of one sub-pattern. Click to edit; the change saves when the text loses focus, and Escape puts the old text back. Read-only while the document is locked.
- **Sub-pattern actions** (menu button): Opens an accepted sub-pattern's menu, which holds Delete. Delete opens the Remove this sub-pattern? dialog. Hidden while the document is locked.
In Document › Sub-pattern actions menu:
- **Delete** (menu item)
In Document:
- **Describe how this variant differs** (editable text): The description of one sub-pattern. Click to edit; the change saves when the text loses focus, and Escape puts the old text back. Read-only while the document is locked.
- **Dismiss** (button): Opens the Reject this sub-pattern? dialog. Shows on a sub-pattern an analysis suggested, beside its Accept.
In Document › Reject this sub-pattern? dialog:
- **Reject** (button): Deletes the suggested sub-pattern from the failure mode.
In Document › Remove this sub-pattern? dialog:
- **Remove** (button): Removes the sub-pattern from the failure mode.
In Document › Properties:
- **Severity** (dropdown): Changes the failure mode's severity; the change saves at once. A locked document shows the severity without the dropdown. Choices: Critical, High, Medium, Low.
In Document › Activity:
- **{…} signals** (button): Opens the Flagged by drawer, which lists the traces, spans or threads this failure mode was found on, grouped by the metric or classifier label that flagged them. Shows only when an evaluator's failures led to this failure mode.
- **{…} annotations** (button): Opens the Annotations drawer, which lists the annotations tagged with this failure mode. Hidden on a failure mode that is still only suggested.
In Document › Monitoring:
- **Review & update** (button): Acts on the evaluator suggested for monitoring this failure mode, in a new tab. Create evaluator creates the suggested metric, links it to the failure mode and opens it. Go to evaluator opens the existing or already created one. Review & update opens the existing evaluator so the suggested changes can be reviewed there. Also reads: Go to evaluator, Create evaluator.
- **Other suggestion action** (button): A second, full-width button under the main one for any further action a suggestion offers. Suggestions offer one action at present, so it does not show.
- **Older suggestion** (button): Shows the evaluator suggestion an earlier analysis made for this failure mode.
- **Newer suggestion** (button): Steps back toward the most recent evaluator suggestion.
In Document › Suggested fix:
- **Suggested fix** (editable text): The text of the Suggested fix section. Click to edit; the change saves when the text loses focus, and Escape puts the old text back. Read-only while the document is locked.
In Document:
- **Section text** (editable text): The text of the What's happening and Impact sections. Click to edit; the change saves when the text loses focus, and Escape puts the old text back. Read-only while the document is locked.
- **Expand diagram** (button): Opens the diagram in a larger dialog, with the same pan and zoom controls.
- **Pan up** (button): Moves the diagram's drawing one step down, to show what is above.
- **Zoom in** (button): Enlarges the diagram's drawing by a step.
- **Pan left** (button): Moves the diagram's drawing one step right, to show what is to the left.
- **Reset view** (button): Puts the diagram back to its starting position and size.
- **Pan right** (button): Moves the diagram's drawing one step left, to show what is to the right.
- **Pan down** (button): Moves the diagram's drawing one step up, to show what is below.
- **Zoom out** (button): Shrinks the diagram's drawing by a step.
In Document › Evidence:
- **Evidence** (editable text): The explanation of why the failure happens, at the top of the Evidence section. Click to edit; the change saves when the text loses focus, and Escape puts the old text back. Read-only while the document is locked.
- **View more** (button): Shows the rest of a group of evidence past the first three items, reading View more with the number hidden. Once open it reads Show less and folds them away again. Also reads: Show less, Loading.
In Document › Sources:
- **A source card** (button): Opens a side drawer about that source: the evaluator or annotation queue whose analysis found this failure mode.
In Document › Hotspots:
- **A hotspot row** (button): Goes to the traces page, or the spans page for that span type, filtered to the trace or span name where this failure mode occurs.
In Document › Merge failure mode dialog:
- **Failure mode to merge** (dropdown): Its annotations and sub modes move to "￼", then it is deleted.
- **Merge** (button): Moves the chosen failure mode's annotations and sub modes into the open one, deletes the chosen one, and reloads the document.
In Document › Reject this failure mode? dialog:
- **Reject** (button): Deletes the suggested failure mode and its sub modes, then leaves its document. A later analysis may propose it again.
In Document › Annotations drawer:
- **Edit** (button): Opens the Edit Failure Mode dialog, to change the name, description, severity and sub modes in one form.
- **All** (button): Shows the annotations of every sub mode again, after one sub mode's pill narrowed the table. The pills show only when the failure mode has sub modes.
- **table** (table): Lists the annotations tagged with this failure mode, 25 to a page. Clicking a row opens the span, trace or thread it was left on in a second side drawer.
In Document › Flagged by drawer:
- **Load more** (button): Loads the next 25 occurrences. Shows while more remain.
In Empty page › No failure modes yet:
- **New Failure Mode** (button): Opens the New failure mode dialog. It shows in place of the document while the project has no failure modes.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
