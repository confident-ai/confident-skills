---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/annotation-queues.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-annotation-queues
description: >
  Use the Annotation queues page in the Confident AI web app to have people
  review an AI application's output: find or create a queue, fill it with
  traces, spans or threads, step through its items and annotate them, assign
  items to people, and see how far each annotator has got. TRIGGER when the
  user asks how to use the Annotation queues page, what an annotation queue is
  for, how to create or find a queue, how to add traces, spans, threads or
  test cases to one, how to move between items and annotate, defer or submit
  them, how to assign queued items or check annotators' progress, or what a
  control on the Queues, Queue annotator or Queue details page means in
  Confident AI. DO NOT TRIGGER to change the user's code, send traces or set
  up evals; other Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, annotation-queues"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use annotation queues in Confident AI."
  covers: "surface:annotation-queues, surface:annotation-queue, surface:annotation-queue-details"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/annotation-queues.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Annotation queues

An annotation queue is a list of traces, spans, threads or test cases waiting for a person's judgment. Each item is annotated with the queue's annotation form, and its status shows whether it is pending, a draft, deferred or completed.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Finding a queue to annotate or manage.
- Creating a queue for people to review items in.
- Deleting queues that are no longer needed.
- Annotating the items in a queue.
- Jumping to a particular item, or to the ones assigned to you.
- Adding items to a queue or removing one from it.
- Renaming a queue, or setting its form and tags.
- Assigning queued items to people, or changing their status.
- Sending queued items to a dataset, an evaluation or a CSV file.

## Steps

### 1. Open the page

- **Annotate**, in the side nav: People's judgment of the app's output: annotation queues, validation sets, history, alignment and Analyze, with the forms and fields annotators fill in.

Queues is the first page of the Annotate section. Its table lists the project's queues with their type, tags and progress.

### 2. Find a queue

- **Search by name** (the toolbar above the table): Searches the queues by name.
- **All types** (the toolbar above the table): Narrows the table to trace, span, thread or test case queues.
- **Columns** (the toolbar above the table): Chooses which columns the table shows. The button also shows how many are on.

Clicking a row opens that queue's annotator.

### 3. Create a queue

- **Create Queue** (the toolbar above the table): Opens a dialog to name a new queue and pick whether it holds traces, spans, threads or test cases.
- **Select annotation form...** (the page of a queue that has no form): Picks the annotation form the queue's items are annotated with.

The dialog also asks for a form, and starts on the project's default annotation form. Creating the queue opens its annotator, which is empty. The form picker shows in place of the annotation panel only when the queue has no form, and a picked form cannot be changed.

### 4. Fill the queue

- **Find Items to Annotate** (the page of an empty queue): Opens the list of traces, spans or threads to add to the queue. A queue of test cases opens the traces page instead.
- **Add traces** (the bar above the item): Opens a drawer listing the project's traces, spans or threads to check and add to the queue. The last word follows the queue's type.

The first button shows only while the queue is empty, and the second stays in the bar above the item. Check rows in the drawer and add them. A dialog then says how many of the checked rows are already in the queue. A test case queue has no add button in its bar.

### 5. Move between items

- **All items** (the bar above the item): Chooses which items to step through: All items, Pending, Draft, Deferred, Completed or Assigned to me.
- **Item 1** (the bar above the item): The strip of squares, one per item and coloured by status. Clicking a square jumps to that item.

### 6. Read and annotate an item

- **View more details** (the header of the item): Opens the item's full trace, span or thread in a side drawer. Reads View test case in a test case queue.
- **Auto annotate** (the annotation panel): Has AI fill in the form's selected fields for this item, as a draft to review.
- **Failure mode** (the annotation panel): Opens a dialog to tag the annotation with failure modes and their sub modes.

The item is on the left and the form's fields are on the right. Answers are saved as a draft while they are typed, and the bar at the bottom says when the draft is saved.

### 7. Submit or defer

- **Submit & next** (the bar at the bottom): Saves the annotation and moves to the next item.
- **Submit** (the bar at the bottom): Saves the annotation and stays on the item.
- **Defer** (the bar at the bottom): Marks the item deferred, to come back to later.
- **Discard draft** (the bar at the bottom): Throws away the unsubmitted answers saved for this item.

A submitted item becomes Completed. Deferring moves on to the next item. The submit buttons stay disabled until something is filled in and no required field is left empty.

### 8. Manage the queued items

- **Queue details** (the side nav panel of an open queue): Opens the queue's details: its name, form and tags, the table of queued items and the annotators.
- **Queued Items** (the tabs): Shows the table of items in the queue, with each one's status, assignee and annotations.
- **Filter queued items** (the Queued Items tab): Narrows the table by properties such as status, assignee or an annotation's answer.
- **More actions** (the toolbar of the Queued Items tab): Opens a menu of actions on the checked or filtered items: Add to dataset, Evaluate and Export as CSV, then Assign, Unassign, Mark and Remove for the checked ones.
- **Assign** (the More actions menu): Opens a dialog to assign the checked items to a project member. The row also shows how many are checked.

Check rows before opening the menu to act on just those. Each person finds the items assigned to them under Assigned to me in the annotator.

### 9. See each annotator's progress

- **Annotators** (the tabs): Shows a table of annotators with how many annotations each has made and how many assigned items remain.

The queue's row on the Queues page shows its overall progress too.

### 10. Delete queues

- **Delete queue** (the toolbar above the table): Deletes the checked queues after a confirmation. It is the bin icon, and stays disabled until a row is checked.

## Other controls

- **Queue annotator** (the side nav panel of an open queue): Opens this page.
- **Where did it go wrong?** (the header of the item): Opens Mister with this item as context and asks it that question.
- **Export CSV** (the top of the annotation panel): Downloads the current item and its annotations as a CSV file.
- **Remove from queue** (the top of the annotation panel): Takes the current item out of the queue after a confirmation. The underlying data is kept.
- **Name** (the top of the page): The queue's name. It can be edited in place and copied.
- **Form** (the top of the page): The annotation form the queue's items are annotated with. It is locked once chosen.
- **Tags** (the top of the page): Adds or removes the queue's tags.
- **Add traces** (the toolbar of the Queued Items tab): Opens a drawer listing the project's traces, spans or threads to check and add to the queue. The last word follows the queue's type.
- **Columns** (the toolbar of the Queued Items tab): Chooses which columns the table shows, including one per field of the queue's form.
- **Unassign** (the More actions menu): Clears the assignee of the checked items.
- **Mark** (the More actions menu): Sets the status of the checked items to In progress, Deferred or Complete.
- **Remove** (the More actions menu): Takes the checked items out of the queue. The underlying data is kept.
- **Add ingestion task** (the Ingestion Tasks list): Opens the editor for a task that keeps adding matching traces, spans or threads to this queue. The list has no tab of its own and is reached from a workflow that feeds the queue.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
