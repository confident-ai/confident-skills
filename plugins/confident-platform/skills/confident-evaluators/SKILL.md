---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/evaluators.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-evaluators
description: >
  Use the Evaluators page in the Confident AI web app to manage the metrics
  and classifiers a project can run: browse and filter the library, create an
  evaluator, open one to read or change its definition, try it on real data,
  check it against labeled data, and group evaluators into collections.
  TRIGGER when the user asks how to use the Evaluators page, what an
  evaluator, a metric, a classifier or a collection is in Confident AI, how to
  find, create, edit, test, validate or delete an evaluator, how to put
  evaluators in a collection or change how one runs there, or what a control
  on the Evaluators page, an evaluator's page or the Collections page means.
  DO NOT TRIGGER to change the user's code, send traces or set up evals; other
  Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, evaluators"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use the Evaluators page in Confident AI."
  covers: "surface:evaluators, surface:evaluator, surface:collections"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/evaluators.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Evaluators

An evaluator is either a metric, which gives a score, or a classifier, which gives a label. It runs once it is in a collection, the group of evaluators that an evaluation, an evaluation rule or a test run runs together.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Finding a metric or classifier to run.
- Creating a new evaluator.
- Putting evaluators into a collection.
- Defining a new metric or classifier.
- Changing how an evaluator scores or labels.
- Trying an evaluator on real data before relying on it.
- Choosing which metrics and classifiers run together.
- Changing an evaluator's threshold or model inside one collection.
- Creating or deleting a collection.

## Steps

### 1. Open the page

- **Evaluators**, in the side nav: The evaluator library and its collections: what scores or labels traces, spans and threads, and the groups of evaluators that evaluation rules run.

The library lists the built-in metrics along with the metrics and classifiers made in the project. Cards across the top create an evaluator, and the categories are on the left.

### 2. Browse the library

- **All evaluators** (the categories on the left): Shows the whole library.
- **Your evaluators** (the categories on the left): Shows the metrics and classifiers made in this project or its organization.
- **Default** (the categories on the left): Shows the built-in metrics, grouped by what they are for.

### 3. Find an evaluator

- **Search evaluators by name, description, label or algorithm...**: Searches the library.
- **Type** (the filters under the search): Shows only evaluators that give a score, or only those that give a label.
- **Turns** (the filters under the search): Shows only single-turn or only multi-turn metrics.
- **Algorithm** (the filters under the search): Shows only metrics built on the chosen algorithms.
- **Modality** (the filters under the search): Shows only metrics for text, image or audio.
- **Required data** (the filters under the search): Shows only metrics that need the chosen fields, such as Input or Expected Output.
- **Used in** (the filters under the search): Shows only classifiers that the chosen workflows run, or those in no workflow.
- **Clear all** (the end of the filters): Removes the search and every filter.

### 4. Create one

- **New evaluator** (the top right of the page): Opens the New evaluator dialog, which asks whether it gives a score or a label and then opens the page that defines it.
- **Add prompt** (the cards across the top): Starts a new metric that scores with a prompt you write.
- **Add classifier** (the cards across the top): Starts a new classifier, which sorts into labels you define.
- **Add code evaluator** (the cards across the top): Starts a new metric that scores with code you write.
- **Add G-Eval** (the cards across the top): Starts a new G-Eval metric. The cards beside it do the same for JevEval and DAG.
- **Create** (the bottom of the New evaluator dialog): Creates the metric or classifier under the name given and opens its page, where it is defined.

Any of these opens the same dialog, and a card opens it with that card's choice already made. A score makes a metric and a label makes a classifier, and this cannot be switched afterwards. The name can be changed later.

### 5. Open an evaluator

- **Versions** (under the title): Opens the evaluator's saved versions.
- **Used in** (under the title): Lists the workflows and collections that run this evaluator. Each one opens it.
- **Evaluators** (the trail above the title): Goes back to the evaluator library.

Clicking a row in the library opens that evaluator's page. Its definition is on the left as a list of steps, and a panel on the right tries it on data. Built-in metrics show their definition but cannot be changed.

### 6. Edit its definition

- **Untitled evaluator** (the title of a new evaluator): The evaluator's name. Click it to type one; on a saved evaluator, clicking the title renames it.
- **Add a description** (under the title): The evaluator's description. Click it to write or change it.
- **Save as new version** (the bar at the bottom): Saves the changed definition as a new version. Changes are kept as a draft until then.
- **Discard draft** (the bar at the bottom): Throws the unsaved changes away and goes back to the last saved version.

The steps say what a metric reads and how it scores, or the labels a classifier chooses between. A new metric says it is not ready yet until every step is finished. Saving is disabled while nothing has changed or a step is unfinished.

### 7. Try it on a sample

- **Playground** (the menu at the top of the right panel): Shows the panel that tries the evaluator on recent data, one trace, span or thread at a time.
- **Run eval** (the bottom of the Playground panel): Runs the evaluator, with any unsaved changes, on the sample shown and gives its result and reasoning.
- **Improve with AI** (the bottom of the Playground panel): Asks Mister to help improve the evaluator from the sample shown and its result.

The panel on the right opens here by default and loads a recent trace, span or thread from the project. While the definition is unfinished the run is disabled and says why. Among metrics, only G-Eval ones offer help improving.

### 8. Check it against labeled data

- **Validations** (the menu at the top of the right panel): Shows the panel that runs the evaluator on labeled validation sets and lists past runs.
- **Validate** (the Validations panel): Opens the Validate dialog, to pick a validation set or traces and a version to run on them.

### 9. Group evaluators into a collection

- **Add to collection** (the bar that shows once rows are ticked): Opens a dialog to add the ticked evaluators to a collection that exists.
- **Create collection** (the bar that shows once rows are ticked): Opens the collection creator with the ticked evaluators in it.
- **Delete** (the bin at the right of a row, and the bar that shows once rows are ticked): Deletes the evaluator, or every ticked evaluator, after a confirmation.
- **Clear** (the bar that shows once rows are ticked): Unticks every row.

Tick rows in the library and a bar appears with these. A collection is either single-turn or multi-turn, so ticked metrics must all be one kind. A new collection needs at least one metric; classifiers on their own can only join a collection that exists.

### 10. Set how a collection runs

- **Collections** (the Evaluators panel beside the side nav): Lists the project's collections. Clicking one opens it.
- **Add evaluators** (under the list of evaluators): Opens a dialog to pick more metrics and classifiers for the collection.
- **Threshold** (a metric's row, once clicked open): Sets the score the metric must reach to pass in this collection. The same row holds its evaluation mode, model, reason, strict mode, flaky flag and sample rate. Every change saves as it is made.
- **Turn off** (the switch at the right of an evaluator's row): Stops the evaluator running in this collection without removing it. Reads Turn on while it is off.
- **Remove** (the ⋯ menu of an evaluator's row): Takes the evaluator out of the collection. It stays in the library.
- **Additional Configs** (under the list of evaluators): Unfolds the collection's own settings: its sample rate and transformers.

An evaluator runs wherever its collection is run: in an evaluation, by an evaluation rule on incoming traces, or in a test run.

## Other controls

- **Learn more** (under the page's heading): Opens the docs on evaluators.
- **Versions** (the right of a row for one of your evaluators): Opens that evaluator's saved versions.
- **What should it output?** (the first step of the definition): Chooses a score, which makes a metric, or a label, which makes a classifier. It can be switched until the evaluator is created, and not after.
- **Create** (the bar at the bottom of a new evaluator): Creates the evaluator and opens its page.
- **Cancel** (the bar at the bottom of a new evaluator): Leaves without creating and goes back to the library.
- **Create collection** (the plus beside the Collections heading): Opens the collection creator, to name the collection and pick its evaluators.
- **New collection** (the middle of the page, while the project has no collections): Opens the collection creator.
- **Delete** (the ⋯ menu of a collection in the Collections list): Deletes the collection, after a confirmation. The evaluation rules that run it stop, and its evaluators stay in the library.
- **The collection's name** (the title of the page): Clicking it renames the collection.
- **Configure parameters** (the ⋯ menu of a metric's row): Opens a dialog to set the parameters the metric takes. Only metrics with parameters show it.
- **Edit evaluator** (the ⋯ menu of a classifier's row): Opens the classifier's own page.
- **Sample rate** (Additional Configs): Sets the chance, from 0 to 1, that the collection runs on each trace, thread or span.
- **Input transformer** (Additional Configs, on a single-turn collection): Picks a transformer applied to test case inputs before evaluation.
- **Output transformer** (Additional Configs, on a single-turn collection): Picks a transformer applied to actual outputs before evaluation.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
