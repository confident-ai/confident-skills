---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/test-runs.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-test-runs
description: >
  Use test runs in the Confident AI web app to read an evaluation's results:
  see what passed and failed and why, open the failing test cases, and compare
  the run against an earlier one to find regressions. TRIGGER when the user
  asks how to read a test run in Confident AI, why a test run or a test case
  failed, what a control on the Test runs, Test run or Regressions page means,
  how to compare two test runs, or whether a change made their app worse. DO
  NOT TRIGGER to change the user's code, send traces or set up evals; other
  Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, test-runs"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to read a test run in Confident AI and compare it against an earlier one."
  covers: "surface:test-runs, surface:test-run, surface:regressions"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/test-runs.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Test runs

A test run is one evaluation of an AI app over a set of test cases, each scored by metrics and classifiers. Reading one means going from its summary down to the test cases that failed, and comparing two runs shows which test cases got worse or better between them.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Starting an evaluation without code.
- Finding a past test run.
- Seeing how scores move from run to run.
- Finding out why a test run failed.
- Reading the test cases behind a score.
- Rerunning, sharing or filing a ticket for a run.
- Checking whether a change made the app worse.
- Finding the test cases that regressed or improved between two runs.
- Checking whether a score change is more than noise.

## Steps

### 1. Open the page

- **Test**, in the side nav: Testing before release: test runs, datasets and CI/CD; regressions, experiments and the arena to compare; and the resources tests draw on, which are prompts, AI connections, voice connections, the knowledge base, personas, journeys, MCP servers and the toolbox.

Test opens on Test runs, with two charts above a table of every run.

### 2. Find the run

- **Search test runs** (the bar under the tabs): Searches runs by identifier, ID or test file, and adds filters such as dataset or test result.

Clicking a run in the table opens it on its summary.

### 3. Read the summary

- **Overview** (the side panel of an open test run): The run's summary page.
- **Diagnosis** (the Overview tab): A card listing the issues found in the failing test cases, each with the cases behind it.
- **Failures** (the Overview tab): A card listing the metrics that failed and the evidence for each.

The pass rate and cost are at the top. Start with the diagnosis, which groups the failing test cases by what went wrong.

### 4. Open the failing test cases

- **Test cases** (the side panel of an open test run): The table of every test case in the run.
- **Failed** (the top left of Test cases): Shows only failed test cases. All and Passed sit beside it.
- **SELECT FILTERS** (above the table on Test cases): Opens the filter rows that narrow the table, for example by a metric's score.

Clicking a test case opens it in a drawer, with what the app was given, what it answered, and how each metric and classifier scored it.

### 5. Read the written summary

- **Eval Insights** (the top of Test cases): A written summary of the run's results. Clicking it opens the full insights in a drawer.

### 6. Pick the two runs to compare

- **Select First Test Run** (the top left of the page): Picks the base run. Once picked, it shows that run's name.
- **Select Test Run to Compare Against** (the top of the page, right of the first run): Picks the run to compare with the base run. Once picked, it shows that run's name.
- **Search for Test Run ID...** (either test run dropdown): Searches the runs on offer.

Regressions is in the Test panel of the side nav, under Compare. The first run is the earlier one, and the second is the run being checked against it.

### 7. See what got worse

- **Regressions** (the tabs under the two runs): Shows only the pairs that did worse in the second run.
- **Improvements** (the tabs under the two runs): Shows only the pairs that did better in the second run.
- **All test cases** (the tabs under the two runs): Shows every matched pair of test cases.

Each row is one test case from the first run beside its match in the second, with the scores from both.

### 8. Fix the pairing, if rows look mismatched

- **Match by** (the toolbar above the pairs): Chooses how test cases from the two runs are paired: by input, name or, for conversations, scenario.
- **Parameters** (the toolbar above the pairs): Chooses which parts of each test case are shown, such as input, actual output or retrieval context.

### 9. Check the change is more than noise

- **Significance** (the tabs under the two runs): Shows, for each metric, whether its score change between the runs is statistically significant.

### 10. Keep the good run as the baseline

- **Mark as official** (the top right of Overview): Marks the run as the official baseline that other runs are compared against. Reads Official run once set, and clicking again unsets it.

This is on the run's own page, not on Regressions.

## Other controls

- **Evaluate** (the top right of the page): Opens the Start an Evaluation dialog, which runs a dataset through a prompt or connection and scores the result.
- **Default View** (the row under the heading, beside the date range): Switches between saved views, each a named set of filters. Default View shows every run in the date range.
- **Create View** (beside the view dropdown, once the filters have changed): Saves the current filters as a named view.
- **All** (the tabs above the charts): Shows single-turn and multi-turn test runs together.
- **Single-Turn** (the tabs above the charts): Shows only test runs whose test cases are one input and one output.
- **Multi-Turn** (the tabs above the charts): Shows only test runs whose test cases are whole conversations.
- **Test Run Performance** (the left chart above the table): Plots each metric's score across the runs on the current page of the table.
- **Evaluators breakdown** (the right chart above the table): Breaks scores down by a dimension such as identifier, dataset or a hyperparameter. Clicking a slice filters the table to it.
- **Create experiment** (the toolbar above the table): Opens the Create Experiment dialog for the ticked runs, to compare them side by side. The number is how many runs are ticked.
- **Delete test runs** (the toolbar above the table): Deletes the ticked runs.
- **Columns** (the toolbar above the table): Chooses which columns the table shows, including one per metric or classifier. The number is how many are showing.
- **Rerun** (the top right of Overview, and above the table on Test cases): Opens the Start an Evaluation dialog filled in from this run.
- **Queue for Annotation** (the top right of Overview): Opens a dialog that adds the run's test cases to annotation queues.
- **Triage** (the top right of Overview): Files a ticket about the run in a connected Linear, GitHub or Jira, and lists the latest tickets.
- **Share** (the top right of Overview, beside the Private or Public switch): Copies a link to the run. The switch beside it decides whether people outside the project can open the link.
- **Fix all in code** (the heading of the Diagnosis card): Offers a prompt for a coding agent to fix every diagnosed issue.
- **Topics** (the Overview tab): A card grouping the run's test cases by what they are about.
- **Add to dataset** (the toolbar on Test cases): Adds the selected, filtered or all test cases to a dataset as goldens.
- **Add to queue** (the toolbar on Test cases): Adds the selected, filtered or all test cases to annotation queues.
- **Download all** (the toolbar on Test cases): Downloads the test cases as a file. On some runs it reads Download and offers selected, filtered or all.
- **Columns** (above the table on Test cases): Chooses which columns the table shows. The number is how many are showing.
- **view test run** (right of the second run): Opens the second run in a new tab.
- **SELECT FILTERS** (under the tabs): Opens the filter rows that narrow the pairs.
- **Load more** (the bottom of the pairs): Loads the next pairs.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
