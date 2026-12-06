---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/test-runs.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-test-runs
description: >
  Use the Test runs page in the Confident AI web app to work with evaluations
  of an AI application: start one, search and filter past runs, chart scores
  from run to run, open a run to read its overview and its test cases, rerun
  or share it, and compare two runs for regressions. TRIGGER when the user
  asks how to use the Test runs page, how to start an evaluation or find a
  past test run in Confident AI, what the charts above the runs show, how to
  read a test run's overview or its test cases, how to rerun, share or mark a
  run as official, how to compare two test runs, or what a control on the Test
  runs, Test run or Regressions page means. DO NOT TRIGGER to change the
  user's code, send traces or set up evals; other Confident AI skills cover
  those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, test-runs"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use the Test runs page in Confident AI."
  covers: "surface:test-runs, surface:test-run, surface:regressions"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/test-runs.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Test runs

A test run is one evaluation of an AI app over a set of test cases, each scored by metrics and classifiers. The Test runs page lists every run, opening one shows its summary and its test cases, and the Regressions page sets two runs side by side.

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

### 2. Start an evaluation

- **Evaluate** (the top right of the page): Opens the Start an Evaluation dialog, which runs a dataset through a prompt or connection and scores the result.

### 3. Search and filter the runs

- **All** (the tabs above the charts): Shows single-turn and multi-turn test runs together.
- **Single-Turn** (the tabs above the charts): Shows only test runs whose test cases are one input and one output.
- **Multi-Turn** (the tabs above the charts): Shows only test runs whose test cases are whole conversations.
- **Search test runs** (the bar under the tabs): Searches runs by identifier, ID or test file, and adds filters such as dataset or test result.
- **Default View** (the row under the heading, beside the date range): Switches between saved views, each a named set of filters. Default View shows every run in the date range.
- **Create View** (beside the view dropdown, once the filters have changed): Saves the current filters as a named view.

The date range beside the view dropdown sets the period.

### 4. Read the charts and the table

- **Test Run Performance** (the left chart above the table): Plots each metric's score across the runs on the current page of the table.
- **Evaluators breakdown** (the right chart above the table): Breaks scores down by a dimension such as identifier, dataset or a hyperparameter. Clicking a slice filters the table to it.
- **Columns** (the toolbar above the table): Chooses which columns the table shows, including one per metric or classifier. The number is how many are showing.

### 5. Open a run

- **Overview** (the side panel of an open test run): The run's summary page.
- **Test cases** (the side panel of an open test run): The table of every test case in the run.

Click a run in the table. It opens on its overview, and the side panel switches between its two tabs.

### 6. Read the overview

- **Diagnosis** (the Overview tab): A card listing the issues found in the failing test cases, each with the cases behind it.
- **Fix all in code** (the heading of the Diagnosis card): Offers a prompt for a coding agent to fix every diagnosed issue.
- **Failures** (the Overview tab): A card listing the metrics that failed and the evidence for each.
- **Topics** (the Overview tab): A card grouping the run's test cases by what they are about.

The pass rate and cost are at the top, above the cards and the score charts.

### 7. Read the test cases

- **Eval Insights** (the top of Test cases): A written summary of the run's results. Clicking it opens the full insights in a drawer.
- **Failed** (the top left of Test cases): Shows only failed test cases. All and Passed sit beside it.
- **SELECT FILTERS** (above the table on Test cases): Opens the filter rows that narrow the table, for example by a metric's score.
- **Columns** (above the table on Test cases): Chooses which columns the table shows. The number is how many are showing.

Clicking a test case opens it in a drawer, with what the app was given, what it answered, and how each metric and classifier scored it.

### 8. Work on the run

- **Mark as official** (the top right of Overview): Marks the run as the official baseline that other runs are compared against. Reads Official run once set, and clicking again unsets it.
- **Rerun** (the top right of Overview, and above the table on Test cases): Opens the Start an Evaluation dialog filled in from this run.
- **Share** (the top right of Overview, beside the Private or Public switch): Copies a link to the run. The switch beside it decides whether people outside the project can open the link.
- **Triage** (the top right of Overview): Files a ticket about the run in a connected Linear, GitHub or Jira, and lists the latest tickets.
- **Add to dataset** (the toolbar on Test cases): Adds the selected, filtered or all test cases to a dataset as goldens.
- **Add to queue** (the toolbar on Test cases): Adds the selected, filtered or all test cases to annotation queues.
- **Download all** (the toolbar on Test cases): Downloads the test cases as a file. On some runs it reads Download and offers selected, filtered or all.

### 9. Pick two runs to compare

- **Select First Test Run** (the top left of the page): Picks the base run. Once picked, it shows that run's name.
- **Select Test Run to Compare Against** (the top of the page, right of the first run): Picks the run to compare with the base run. Once picked, it shows that run's name.
- **Search for Test Run ID...** (either test run dropdown): Searches the runs on offer.

Regressions is in the Test panel of the side nav, under Compare. The first run is the base, and the second is the run set against it.

### 10. Read the comparison

- **All test cases** (the tabs under the two runs): Shows every matched pair of test cases.
- **Regressions** (the tabs under the two runs): Shows only the pairs that did worse in the second run.
- **Improvements** (the tabs under the two runs): Shows only the pairs that did better in the second run.
- **Significance** (the tabs under the two runs): Shows, for each metric, whether its score change between the runs is statistically significant.
- **Match by** (the toolbar above the pairs): Chooses how test cases from the two runs are paired: by input, name or, for conversations, scenario.
- **Parameters** (the toolbar above the pairs): Chooses which parts of each test case are shown, such as input, actual output or retrieval context.

Each row is one test case from the first run beside its match in the second, with the scores from both.

## Other controls

- **Create experiment** (the toolbar above the table): Opens the Create Experiment dialog for the ticked runs, to compare them side by side. The number is how many runs are ticked.
- **Delete test runs** (the toolbar above the table): Deletes the ticked runs.
- **Queue for Annotation** (the top right of Overview): Opens a dialog that adds the run's test cases to annotation queues.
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
