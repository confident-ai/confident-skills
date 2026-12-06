---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/evaluators.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-evaluators
description: >
  Use evaluators in the Confident AI web app to create a metric or a
  classifier, try it on real traces, save it, and put it in a collection so it
  can run. TRIGGER when the user asks how to create a metric or a classifier
  in Confident AI, how to write or change an evaluator's definition, how to
  test an evaluator before relying on it, how to add an evaluator to a
  collection, or what a control on the Evaluators page or an evaluator's page
  means. DO NOT TRIGGER to change the user's code, send traces or set up
  evals; other Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, evaluators"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to create an evaluator in Confident AI, test it and add it to a collection."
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

The library lists the built-in metrics along with the metrics and classifiers made in the project.

### 2. Start a new evaluator

- **New evaluator** (the top right of the page): Opens the New evaluator dialog, which asks whether it gives a score or a label and then opens the page that defines it.
- **Add prompt** (the cards across the top): Starts a new metric that scores with a prompt you write.
- **Add classifier** (the cards across the top): Starts a new classifier, which sorts into labels you define.

Any of these opens the same dialog. A card opens it with that card's choice already made.

### 3. Choose what it outputs and name it

- **Create** (the bottom of the New evaluator dialog): Creates the metric or classifier under the name given and opens its page, where it is defined.

The dialog asks what the evaluator should output: a score makes a metric and a label makes a classifier, and this cannot be switched afterwards. A metric also asks for its eval method, unless a card already chose it. Then it asks for a name, which can be changed later.

### 4. Write the definition

The evaluator's page lists its definition on the left as steps to fill in: what a metric reads and how it scores, or the labels a classifier chooses between. A new metric says it is not ready yet until every step is finished. Changes are kept as a draft as they are made.

### 5. Try it on a sample

- **Playground** (the menu at the top of the right panel): Shows the panel that tries the evaluator on recent data, one trace, span or thread at a time.
- **Run eval** (the bottom of the Playground panel): Runs the evaluator, with any unsaved changes, on the sample shown and gives its result and reasoning.

The panel on the right opens here by default and loads a recent trace, span or thread from the project. While the definition is unfinished the run is disabled and says why.

### 6. Improve it from the result

- **Improve with AI** (the bottom of the Playground panel): Asks Mister to help improve the evaluator from the sample shown and its result.

If the result or its reasoning is wrong, change the definition and run the sample again, or ask for help here. Among metrics, only G-Eval ones offer this.

### 7. Save it

- **Save as new version** (the bar at the bottom): Saves the changed definition as a new version. Changes are kept as a draft until then.

The button is disabled while nothing has changed or a step is unfinished.

### 8. Check it against labeled data, if needed

- **Validations** (the menu at the top of the right panel): Shows the panel that runs the evaluator on labeled validation sets and lists past runs.
- **Validate** (the Validations panel): Opens the Validate dialog, to pick a validation set or traces and a version to run on them.

### 9. Put it in a collection

- **Evaluators** (the trail above the title): Goes back to the evaluator library.
- **Your evaluators** (the categories on the left): Shows the metrics and classifiers made in this project or its organization.
- **Add to collection** (the bar that shows once rows are ticked): Opens a dialog to add the ticked evaluators to a collection that exists.
- **Create collection** (the bar that shows once rows are ticked): Opens the collection creator with the ticked evaluators in it.

Back in the library, tick the evaluator's row and a bar appears with these. A collection is either single-turn or multi-turn, so ticked metrics must all be one kind. A new collection needs at least one metric; classifiers on their own can only join a collection that exists.

### 10. Set how it runs there

- **Collections** (the Evaluators panel beside the side nav): Lists the project's collections. Clicking one opens it.
- **Threshold** (a metric's row, once clicked open): Sets the score the metric must reach to pass in this collection. The same row holds its evaluation mode, model, reason, strict mode, flaky flag and sample rate. Every change saves as it is made.
- **Turn off** (the switch at the right of an evaluator's row): Stops the evaluator running in this collection without removing it. Reads Turn on while it is off.

The evaluator now runs wherever the collection is run: in an evaluation, by an evaluation rule on incoming traces, or in a test run.

## Other controls

- **Learn more** (under the page's heading): Opens the docs on evaluators.
- **Add code evaluator** (the cards across the top): Starts a new metric that scores with code you write.
- **Add G-Eval** (the cards across the top): Starts a new G-Eval metric. The cards beside it do the same for JevEval and DAG.
- **Search evaluators by name, description, label or algorithm...**: Searches the library.
- **Type** (the filters under the search): Shows only evaluators that give a score, or only those that give a label.
- **Turns** (the filters under the search): Shows only single-turn or only multi-turn metrics.
- **Algorithm** (the filters under the search): Shows only metrics built on the chosen algorithms.
- **Modality** (the filters under the search): Shows only metrics for text, image or audio.
- **Required data** (the filters under the search): Shows only metrics that need the chosen fields, such as Input or Expected Output.
- **Used in** (the filters under the search): Shows only classifiers that the chosen workflows run, or those in no workflow.
- **Clear all** (the end of the filters): Removes the search and every filter.
- **All evaluators** (the categories on the left): Shows the whole library.
- **Default** (the categories on the left): Shows the built-in metrics, grouped by what they are for.
- **Versions** (the right of a row for one of your evaluators): Opens that evaluator's saved versions.
- **Delete** (the bin at the right of a row, and the bar that shows once rows are ticked): Deletes the evaluator, or every ticked evaluator, after a confirmation.
- **Clear** (the bar that shows once rows are ticked): Unticks every row.
- **Untitled evaluator** (the title of a new evaluator): The evaluator's name. Click it to type one; on a saved evaluator, clicking the title renames it.
- **Add a description** (under the title): The evaluator's description. Click it to write or change it.
- **What should it output?** (the first step of the definition): Chooses a score, which makes a metric, or a label, which makes a classifier. It can be switched until the evaluator is created, and not after.
- **Create** (the bar at the bottom of a new evaluator): Creates the evaluator and opens its page.
- **Cancel** (the bar at the bottom of a new evaluator): Leaves without creating and goes back to the library.
- **Versions** (under the title): Opens the evaluator's saved versions.
- **Used in** (under the title): Lists the workflows and collections that run this evaluator. Each one opens it.
- **Discard draft** (the bar at the bottom): Throws the unsaved changes away and goes back to the last saved version.
- **Create collection** (the plus beside the Collections heading): Opens the collection creator, to name the collection and pick its evaluators.
- **New collection** (the middle of the page, while the project has no collections): Opens the collection creator.
- **Delete** (the ⋯ menu of a collection in the Collections list): Deletes the collection, after a confirmation. The evaluation rules that run it stop, and its evaluators stay in the library.
- **The collection's name** (the title of the page): Clicking it renames the collection.
- **Add evaluators** (under the list of evaluators): Opens a dialog to pick more metrics and classifiers for the collection.
- **Configure parameters** (the ⋯ menu of a metric's row): Opens a dialog to set the parameters the metric takes. Only metrics with parameters show it.
- **Edit evaluator** (the ⋯ menu of a classifier's row): Opens the classifier's own page.
- **Remove** (the ⋯ menu of an evaluator's row): Takes the evaluator out of the collection. It stays in the library.
- **Additional Configs** (under the list of evaluators): Unfolds the collection's own settings: its sample rate and transformers.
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
