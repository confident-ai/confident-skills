---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/prompts.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-prompts
description: >
  Use the Prompt page in the Confident AI web app to keep an AI application's
  prompts and their history: find or create a prompt, open it, edit its
  messages and settings, commit changes on a branch, try it out, give commits
  versions and labels, merge branches through pull requests, and read what
  each commit changed. TRIGGER when the user asks how to use the Prompt page,
  what a prompt is in Confident AI, how to find, create, open or delete a
  prompt, how to edit a prompt or its variables, model settings or tools, how
  commits, branches, pull requests, versions or labels work for prompts, how
  to see what changed between commits, or what a control on the Prompt or
  Prompt editor page means. DO NOT TRIGGER to change the user's code, send
  traces or set up evals; other Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, prompts"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use the Prompt page in Confident AI."
  covers: "surface:prompts, surface:prompt"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/prompts.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Prompts

A prompt is the text or messages an AI app sends to its model, kept in Confident AI under an alias that code pulls it by. Its changes are saved as commits on branches, and a branch reaches main through a pull request.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Finding a prompt by its alias.
- Creating a prompt.
- Deleting prompts that are no longer used.
- Editing a prompt and committing the change.
- Working on a branch and merging it through a pull request.
- Giving a commit a version and labels, or comparing commits.

## Steps

### 1. Open the page

- **Test**, in the side nav: Testing before release: test runs, datasets and CI/CD; regressions, experiments and the arena to compare; and the resources tests draw on, which are prompts, AI connections, voice connections, the knowledge base, personas, journeys, MCP servers and the toolbox.

The page is called Prompt, and it is in the Test panel of the side nav, under Resources. It is a table of the project's prompts, each with its alias, its type and how many commits it has.

### 2. Find a prompt

- **Search by alias** (the toolbar above the table): Searches the prompts by alias.
- **All types** (the toolbar above the table): Narrows the table to messages prompts or text prompts.

### 3. Create or delete one

- **Create new prompt** (the toolbar above the table): Opens the Create Prompt dialog, which asks for the new prompt's details. When there are no prompts yet it sits under the empty table instead.
- **Delete prompt(s)** (the toolbar above the table): Deletes the prompts whose rows are checked, after a confirmation. The number follows how many rows are checked.

### 4. Open a prompt

- **Alias** (the row above the editor): The name code uses to pull the prompt. It can be copied or changed.
- **Branch** (the row above the editor): Chooses the branch being edited. The editor loads that branch's latest commit.
- **Branch actions** (a branch's row in the Branch menu): Opens a menu to create a branch from main, open a pull request, rename the branch or delete it.
- **Commit** (the row above the editor): Chooses which commit on the branch the editor shows.

Clicking a prompt's row opens it in the Prompt editor, on main. A new branch is made from main's row in the menu, and the editor switches to it once it is created.

### 5. Edit it

- **Add Message** (under the last message of a messages prompt): Adds a message to the prompt.
- **Variables** (the panel right of the editor): Shows the variables the prompt uses and sets how they are written, such as in curly braces.
- **Output Type** (the panel right of the editor): Sets what the prompt should produce: text, JSON or a schema.
- **Model Settings** (the panel right of the editor): Ties a model and its parameters to the prompt.
- **Tools** (the panel right of the editor): Chooses which tools from the Toolbox the prompt can call.

The messages or text are edited in place. The settings in the panel on the right are committed along with them.

### 6. Commit your edits

- **Commit changes** (the toolbar above the editor): Opens a dialog to save the edits as a new commit on the branch.
- **Discard** (the toolbar above the editor): Throws away uncommitted edits and goes back to the shown commit.

Both stay disabled until something has changed. The dialog asks for a commit message and previews what will be committed. A commit made on main goes straight in.

### 7. Try it out

- **Try in Arena** (the top right of the Prompt editor): Opens the Arena with this prompt loaded.
- **Eval actions** (the side nav panel): The evaluations that run on this prompt when something happens to it, and their results.

### 8. Version and label a commit

- **Create new version** (the row above the editor, on main): Gives the shown commit a version number.
- **Add label** (the version badge above the editor, on main): Opens a dialog to set the version's labels. The badge shows the labels once there are any.

Versions and labels exist only on main.

### 9. Merge a branch through a pull request

- **New Pull Request** (the row above the editor on a branch other than main, and the Pull requests page): Opens a dialog to propose merging a branch into main. Above the editor it reads View Pull Request when the branch already has an open one.
- **Pull requests** (the side nav panel): Lists the prompt's pull requests, with a search and a status filter. Clicking one opens it.
- **Merge Pull Request** (the bottom of an open pull request): Merges the pull request's branch into main, after a confirmation.
- **Close** (the bottom of an open pull request): Closes the pull request without merging, after a confirmation.

Only a branch other than main can have a pull request. The dialog asks for the source branch, a title and a description, and says whether evaluations will run on the pull request. Creating it opens the pull request's page.

### 10. Read its history

- **Commit history** (the side nav panel): Lists the prompt's commits. Picking one shows its content, or what it changed with Diff View on.
- **Search by version, label, or commit message** (the top of the Commit history page): Searches the commits. The branch menu beside it narrows them to one branch.
- **Diff View** (the Commit history page, above the commits): Switches between a commit's full content and what it changed from the commit before.
- **Prompt editor** (the side nav panel): The page where the prompt is edited and committed.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
