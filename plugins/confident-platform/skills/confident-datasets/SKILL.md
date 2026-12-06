---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/datasets.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-datasets
description: >
  Use datasets in the Confident AI web app to build a set of goldens and
  evaluate an AI application on it: create a dataset, add goldens by hand,
  from a file, from traces or by generating them, save a version, and start or
  schedule an evaluation. TRIGGER when the user asks how to create a dataset
  in Confident AI, how to add, import or generate goldens, what a control on
  the Datasets or Dataset page means, how to version a dataset, or how to run
  or schedule an evaluation on a dataset. DO NOT TRIGGER to change the user's
  code, send traces or set up evals; other Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, datasets"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to build a dataset of goldens and run an evaluation on it in Confident AI."
  covers: "surface:datasets, surface:dataset"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/datasets.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Datasets

A dataset is a named set of goldens, and a golden is one input to try on an AI app, with whatever is expected of the answer. An evaluation runs the app on every golden and scores each result with metrics and classifiers.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Creating a dataset.
- Finding a dataset by its alias.
- Deleting datasets.
- Adding, editing or importing goldens.
- Running an evaluation on a dataset.
- Generating goldens or scheduling evaluations.

## Steps

### 1. Open the page

- **Test**, in the side nav: Testing before release: test runs, datasets and CI/CD; regressions, experiments and the arena to compare; and the resources tests draw on, which are prompts, AI connections, voice connections, the knowledge base, personas, journeys, MCP servers and the toolbox.

Datasets is in the Test panel of the side nav, under Test runs.

### 2. Create the dataset

- **Create Dataset** (the toolbar above the table): Opens the Create Dataset dialog. While the project has no datasets it sits under the empty table's message instead.

The dialog asks for an alias, which must be unique in the project, and whether each golden is a single interaction or a whole conversation. Creating it opens the new dataset in the Dataset editor.

### 3. Add a golden by hand

- **Create** (the toolbar above the goldens table): Opens the editor for a new golden.

### 4. Import goldens from a file

- **Import** (the toolbar above the goldens table): Opens the Upload Goldens dialog, which imports goldens from a CSV file.

### 5. Take goldens from traces, or generate them

- **More actions** (the ⋮ button at the right of the toolbar): Opens the menu of actions on the dataset and on the ticked goldens.
- **Add traces** (the More actions menu): Opens a drawer for picking traces to turn into goldens. Reads Add threads on a multi-turn dataset.
- **Generate goldens** (the More actions menu): Opens a submenu of ways to generate new goldens for the dataset.

### 6. Check the goldens

- **Search goldens** (the bar above the goldens table): Searches the text in goldens and adds filters.
- **Mark as finalized** (the More actions menu): Marks the selected or filtered goldens as finalized. Mark as unfinalized, under it, undoes that.

Goldens are edited in place in the table.

### 7. Save a version

- **New version** (beside the Version dropdown): Saves the dataset as a new version and switches to it.
- **Version** (above the goldens table): Picks which version of the dataset the table shows.

A version keeps the goldens as they are now, so a later evaluation can be run on the same set.

### 8. Run the evaluation

- **Evaluate** (the top right of Dataset editor): Opens the Start an Evaluation dialog for this dataset.

The dialog comes filled in with this dataset and the version on show. It asks what produces the answers, a prompt or a connection to the app, and which metrics and classifiers score them. Once started, the result is a test run.

### 9. Run it on a schedule

- **Automations** (the side panel of an open dataset): The dataset's scheduled evaluations.
- **Add Schedule** (the Automations tab): Opens the Create Schedule dialog, which sets an evaluation of this dataset to run on its own.

## Other controls

- **Search by alias** (the toolbar above the table): Searches datasets by alias.
- **All types** (the toolbar above the table, beside the search): Narrows the table to Single-turn or Multi-turn datasets.
- **Delete Datasets** (the toolbar above the table): Deletes the ticked datasets for good, after a confirmation. The number is how many are ticked.
- **Dataset editor** (the side panel of an open dataset): The table of the dataset's goldens.
- **Generation** (the side panel of an open dataset): The dataset's golden generation configs.
- **Save filters** (under the search bar, after the saved views): Saves the current filters as a named view. Saved views sit beside it as pills.
- **Columns** (the toolbar above the goldens table): Chooses which columns the table shows. The number is how many are showing.
- **New custom column** (the More actions menu): Opens a dialog that adds a column of your own to every golden.
- **Download dataset** (the More actions menu): Downloads the dataset as a file.
- **Duplicate** (the More actions menu): Copies the whole dataset, or only the ticked goldens, into a new dataset.
- **Delete goldens** (the More actions menu): Deletes the ticked goldens for good, after a confirmation.
- **Add config** (the Generation tab): Adds a generation config. Each config in the list has a Generate button that generates goldens from it.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
