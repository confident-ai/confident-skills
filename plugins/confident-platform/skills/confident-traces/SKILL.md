---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/traces.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-traces
description: >
  Use the Traces page in the Confident AI web app to see every run of an AI
  application: pick a period and environment, chart status or latency, search
  and filter the list, act on many traces at once, and open a trace to move
  between its spans, read their input, output and evaluator results, and
  annotate, evaluate or share it. TRIGGER when the user asks how to use the
  Traces page, how to filter or search traces in Confident AI, what the chart
  above the list shows, how to save a set of filters, how to export traces or
  add them to a dataset or an annotation queue, how to read a trace and its
  spans, or what a control on the Traces page or in a trace means. DO NOT
  TRIGGER to change the user's code, send traces or set up evals; other
  Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, traces"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use the Traces page in Confident AI."
  covers: "surface:traces, surface:trace"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/traces.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Traces

A trace is the record of one run of an AI app, made of spans: the model calls, tool calls, retrievals and agent steps it took. The Traces page lists every trace the app has sent, and opening one shows what each span received, returned and how it was evaluated.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Finding a trace by its name, input, output or id.
- Seeing how many traces errored or ran slowly over a period.
- Sending a set of traces to a dataset, an annotation queue or an evaluation.
- Reading what one run of the app did, step by step.
- Finding the span that failed or took longest.
- Annotating, evaluating or sharing one trace.

## Steps

### 1. Open the page

- **Observe**, in the side nav: What the app did in production: traces, spans, threads and users; signals and drift to monitor it; alerts, workflows and model costs to configure it; and the project's dashboards.

Traces is one of the pages under it. A chart sits above a table of traces, with the newest at the top.

### 2. Pick the period and environment

- **All environments** (the top of the page, next to the date range): Picks the environment whose traces are shown. It reads the chosen environment's name once one is picked.

The date range beside it sets the period. Both narrow the chart and the table together.

### 3. Read the chart and the table

- **Status** (the measure picker at the top left of the chart): Charts how many traces succeeded and errored over time.
- **Latency** (the measure picker at the top left of the chart): Charts trace latency over time, with p50, p95 and p99.
- **Columns** (the toolbar above the table): Chooses which columns the table shows, from the default, annotation, evaluator and metadata columns. The button also shows how many are on.

Clicking a point on the latency chart opens that trace.

### 4. Search and filter the list

- **Search traces** (the search bar above the chart, labelled Traces): Searches traces by uuid, name, input or output, and adds filters such as status, latency, tags, metadata, metric scores and classifier labels.
- **Add span condition** (under the search bar): Adds a second search bar that keeps only traces holding a span that matches its filters.
- **Save filters** (under the search bar, after the saved views): Opens a dialog that saves the current filters as a named view. Saved views sit beside it as pills; clicking one applies its filters.
- **Clear** (the right end of the search bar): Removes the search text and every filter.

Filters on the trace and a span condition apply together, so the list can be narrowed to traces of one kind that also hold one kind of step, such as a tool call that errored.

### 5. Act on many traces at once

- **Evaluate** (the toolbar above the table): Opens a dialog that runs metrics and classifiers on the selected traces, or on every trace the filters match.
- **More actions** (the toolbar above the table): Opens the menu of bulk actions. Each one applies to the selected traces or to every trace the filters match.
- **Export** (the More actions menu): Exports the traces to a file.
- **Add to dataset** (the More actions menu): Opens a dialog that adds the traces to a dataset as goldens.
- **Add to queue** (the More actions menu): Opens a dialog that adds the traces to annotation queues.
- **Flag for review** (the More actions menu): Marks the traces as needing a person's review. Unflag for review, below it, takes the mark off.

### 6. Open a trace

Click a row. The trace opens in a side drawer over the table, with its spans on the left and its details on the right.

### 7. Move between its spans

- **Tree** (the view tabs at the top): Shows the spans as a tree, parent above child. This is the view a trace opens in.
- **Timeline** (the view tabs at the top): Shows the spans as bars along a time axis, so overlaps and waits are visible.
- **Graph** (the view tabs at the top): Shows the spans as a graph, with the latency bottlenecks and the spans with the most failing evaluators listed beside it.
- **Trajectory** (the view tabs at the top): Shows the path the run took through its spans.
- **Search by name...** (the top of the span tree): Searches the spans by name. The arrow keys beside it step to the previous and next span.

Click a span on the left and the right side switches from the trace to that span.

### 8. Read a trace or a span

- **I/O** (the tabs under the trace's header): Shows the input, the output and the metadata of the trace or the selected span.
- **Evaluators** (the tabs under the trace's header): Lists the result of each metric and classifier that ran on it, with the reason.
- **Annotations** (the tabs under the trace's header): Lists the annotations people left on it.

The tabs show whichever is picked on the left, the whole trace or one span. An errored span shows its error message with its input and output, as the app raised it.

### 9. Work on the trace

- **Where did it go wrong?** (the actions at the top right of the details): Opens the assistant and asks it that question about this trace.
- **More** (the actions at the top right of the details): Opens the menu holding Annotate, Evaluate, Triage and Flag for review.
- **Annotate** (the More menu): Opens the annotation form for the trace. Reads Edit annotation once it has one.
- **Evaluate** (the More menu): Opens a dialog that runs metrics and classifiers on the trace.
- **Triage** (the More menu): Files a ticket about the trace in Linear, GitHub or Jira, and lists the tickets already filed.
- **Flag for review** (the More menu): Marks the trace as needing a person's review. Reads Unflag for review once it is flagged.

### 10. Share it or keep it

- **Share** (beside the trace's name): Copies a link to the trace.
- **Private** (the switch beside the trace's name): Makes the trace public, so anyone with its link can read it, or private again. Its tooltip reads Public while it is on.
- **Add to...** (the actions at the top right of the details): Opens a menu with Dataset(s) and Annotation queue(s). Each opens a dialog that adds the trace there.

## Other controls

- **Setup Workflows** (the top right of the page): Goes to the Workflows page, where the app's agents are tracked. Reads Set Up Tracing, and opens the tracing setup steps, while the project has no traces.
- **Remove span condition** (the span search bar): Takes the span search bar and its filters away.
- **Configure** (a signal card between the chart and the table): Opens the classifier behind that card. The cards show what changed lately for Issues, Sentiment, Topics and Use Cases.
- **Add to validation set** (the More actions menu): Opens a dialog that adds the traces to a validation set.
- **Transcribe** (the actions at the top right of the details): Opens a dialog that transcribes the trace's audio. It shows only on traces with caller audio.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
