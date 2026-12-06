---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/project-settings.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-project-settings
description: >
  Use project settings in the Confident AI web app to manage a project itself:
  name and describe it, create API keys, decide who has access and with which
  role, set model credentials and the models that run metrics and classifiers,
  watch usage and retention, connect outside tools, export data, read the
  audit log, and delete the project. TRIGGER when the user asks how to use
  project settings, which settings page holds a setting, what a project
  settings page is for, how to rename a project or find its ID, how to create
  or rotate an API key, how to invite a teammate or make a custom role, how to
  add model provider credentials or choose the evaluation model, how to see
  usage or change data retention and limits, how to connect Slack, GitHub or
  another tool, how to export data or read audit logs, how to delete a
  project, or what a control on a project settings page means in Confident AI.
  DO NOT TRIGGER to change the user's code, send traces or set up evals; other
  Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, project-settings"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use project settings in Confident AI."
  covers: "surface:settings-general, surface:settings-api-keys, surface:settings-team, surface:settings-roles-and-permissions, surface:settings-model-settings, surface:settings-data-usage, surface:settings-integrations, surface:settings-exports, surface:settings-audit-logs, surface:settings-danger-zone"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/project-settings.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Project settings

Project settings hold everything about one project that isn't its data: its identity, its API keys, its team and their roles, the models it runs on, what it keeps and what it costs, and the outside tools it connects to. Each of these has its own page, listed in a panel beside the side nav.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Renaming the project or copying its ID.
- Changing how long a thread or trace waits before it is evaluated.
- Connecting a coding agent to the project over MCP.
- Creating an API key for the SDK or the API.
- Rotating, deactivating or deleting a key.
- Checking whether a key is still valid or in use.
- Inviting someone to the project.
- Changing a member's role or removing them.
- Resending or deleting an invitation.
- Creating a role with its own set of permissions.
- Defining a policy that roles can share.
- Editing or deleting a custom role or policy.
- Adding a model provider's API key or cloud credentials.
- Choosing the model that runs metrics and classifiers.
- Choosing the models for simulation, platform features, decisions or voice.
- Seeing how much trace storage and how many evaluations the project used.
- Changing how long traces, test runs, datasets or prompts are kept.
- Capping the project's storage or evaluations for a billing cycle.
- Sending test run, comment or alert notifications to a chat tool, email or PagerDuty.
- Opening tickets in Linear or Jira from traces.
- Connecting GitHub or GitLab to gate pull requests on evaluation results.
- Exporting traces, threads, annotations or test runs on a schedule.
- Setting up where exports are uploaded.
- Forwarding traces in OTLP format to another collector.
- Finding out who did something in the project, and when.
- Checking for failed API calls or changes.
- Exporting the log as a CSV file.
- Deleting the project.

## Steps

### 1. Open project settings

- **Project settings**, in the side nav (the bottom of the column): The project's own settings.

A panel beside the side nav lists the settings pages under three headings: Project, Evaluate and Miscellaneous. It stays in place on every settings page.

### 2. Name and describe the project

- **General**, in the project settings (the Project section): The project's name, ID, use case description, idle times and data region.
- **Project Name**: The project's name, which is unique within the organization.
- **Project ID**: Shows the project's ID, which identifies it in the API, with a button to copy it.
- **Use Case Description**: Describes what the AI app is for, which simulations and evaluations use to understand it.
- **Save** (the bottom of the form): Saves the changes to the form.

The page is one form, so nothing changes until it is saved.

### 3. Manage API keys

- **API Keys**, in the project settings (the Project section): The project's API keys.
- **Generate New API Key** (above the table): Opens the Generate API Key dialog, which creates a new key for the project.
- **Rotate** (the ⋮ menu of a key): Opens the Rotate API Key dialog, which replaces the key's secret with a new one.

An API key lets code send data to the project. The dialog asks for a name and an expiration, and the key is shown only once after it is created.

### 4. Decide who has access

- **Team**, in the project settings (the Project section): The project's members, their roles and pending invitations.
- **Invite Team Member** (above the members table): Opens a dialog that invites someone to the project.
- **Roles & Permissions**, in the project settings (the Project section): Custom roles and the policies they are made of.
- **New Role** (above the roles table): Opens the Add New Role dialog, which creates a custom role from policies.

An invitation waits under Invited Team Members until the person accepts. A member's row has a menu that changes their role, including to a custom one.

### 5. Set the models the project runs on

- **Model Settings**, in the project settings (the Evaluate section): Model provider credentials and the models the project evaluates, simulates and runs platform features with.
- **Credentials** (the tabs): Shows the provider credentials the project's models can use.
- **Add provider** (the Credentials tab): Opens a drawer that picks a model provider and saves a named credential for it.
- **Large-Language Models** (the tabs): Shows the Evaluation Model, Platform Model and Simulation Model settings.
- **Evaluation Model** (the Large-Language Models tab): Sets the provider and model that run metrics and classifiers judged by an LLM, unless one picks its own model.

A project can use the organization's credentials and models in place of its own. A stored provider key is never shown again.

### 6. Watch usage, retention and limits

- **Data Usage**, in the project settings (the Project section): How much the project has used, how long data is kept, usage limits and cost.
- **Overview** (the tabs): Shows the project's usage over a period: a summary, trace and span storage, and how many metrics and classifiers ran.
- **Retention** (the tabs): Shows how long the project keeps each kind of data. Cleanup runs daily at midnight UTC.
- **Usage Limits** (the tabs): Shows the caps on what the project may use in a billing cycle.
- **Cost Insights** (the tabs): Shows what the project's usage cost: total spending, its breakdown, and its share of the organization's total.

### 7. Connect outside tools

- **Integrations**, in the project settings (the Miscellaneous section): Connections to Slack, Discord, Microsoft Teams, email, PagerDuty, Linear, Jira, GitHub and GitLab.
- **Slack** (the Notifications cards): Opens the Slack page, which connects a workspace and picks the channel notifications go to.
- **GitHub** (the Git cards): Opens the GitHub page, which connects repositories to gate pull requests on evaluation results, open issues from traces, scan pull requests for vulnerabilities and let failure mode documents read the code.

The page is a set of cards under Notifications, Project Management and Git. Each card says whether its tool is connected and opens that tool's own page.

### 8. Get data out

- **Exports**, in the project settings (the Miscellaneous section): Scheduled exports, the destinations they upload to, and trace forwarding.
- **Add schedule** (the bottom of a schedules tab): Opens the editor for a new export schedule: what to export, to which destination, and how often. Each schedule in the list has a switch that turns it on or off.
- **Add destination** (the bottom of the Export Destinations tab): Opens the Add Export Destination dialog, which sets up a place to upload exports.
- **Forwarding** (the tabs): Lists the connectors that continuously forward traces in OTLP format to an external collector.

### 9. See who did what

- **Audit Logs**, in the project settings (the Project section): A log of the actions performed in the project.
- **Search audit logs...** (above the log): Searches the log.
- **Save as CSV** (above the log): Opens the Export Audit Logs dialog, which prepares a CSV file of the log for the time range and search shown.

The log covers the last 30 days. Dragging across its chart narrows the time range.

### 10. Delete the project

- **Danger Zone**, in the project settings (the Project section): Deleting the project.
- **Delete Project**: Asks for the project's name to confirm, then deletes the project for good.

## Other controls

- **Connect MCP** (the MCP Server setting): Opens the MCP setup dialog, which gives a coding agent access to prompts, datasets, traces and evals. It shows only where the deployment has an MCP server.
- **Thread Idle Time**: The seconds of silence after which a thread counts as finished and can be evaluated. Workflows can override it per rule.
- **Trace Idle Time**: The seconds without a new span after which a trace counts as finished and can be evaluated. Workflows can override it per rule.
- **Project Data Region**: Shows the data region the project is stored in. It can't be changed here, and it doesn't show on self-hosted deployments.
- **Go to organization settings.** (under Project Data Region): Opens the organization's general settings, where the data region is set.
- **Cancel** (the bottom of the form): Puts the form back to what was last saved.
- **Deactivate** (the ⋮ menu of a valid key): Stops the key working without deleting it.
- **Activate** (the ⋮ menu of a deactivated key): Makes a deactivated key work again.
- **Delete** (the ⋮ menu of a key): Deletes the key.
- **Transfer Ownership** (the ⋮ menu of a member): Makes that member the project's owner.
- **Set as Manager** (the ⋮ menu of a member): Gives the member the Manager role.
- **Set as Member** (the ⋮ menu of a member): Gives the member the Member role.
- **Assign custom role** (the ⋮ menu of a member): Opens a dialog that gives the member one of the project's custom roles.
- **Remove from project** (the ⋮ menu of a member): Removes the member from the project. They stay in the organization.
- **Copy invitation link** (the ⋮ menu of an invitation): Copies the link the invited person uses to join.
- **Resend Invite** (the ⋮ menu of an invitation): Sends the invitation again.
- **Delete** (the ⋮ menu of an invitation): Deletes the invitation.
- **Edit Role** (the ⋮ menu of a role): Opens the role for editing.
- **Delete Role** (the ⋮ menu of a role): Deletes the role.
- **New Policy** (above the policies table, under Custom Policies): Opens the Add New Policy dialog, which creates a policy from a set of permissions.
- **Edit Policy** (the ⋮ menu of a policy): Opens the policy for editing.
- **Delete Policy** (the ⋮ menu of a policy): Deletes the policy.
- **Inherit from Organization** (the Credentials tab): Turns on or off using the organization's model API keys and cloud provider configs in place of the project's own.
- **Organization credentials** (the Credentials tab, beside Inherit from Organization): Opens the organization's credentials page.
- **Edit** (the ⋮ menu of a credential): Opens the credential for editing.
- **Delete** (the ⋮ menu of a credential): Deletes the credential.
- **Platform Model** (the Large-Language Models tab): Sets the provider and model for platform AI features, such as categorization, scenario generation and AI summaries.
- **Simulation Model** (the Large-Language Models tab): Sets the provider and model that simulate user turns in multi-turn evaluations and red teaming.
- **Override organization model** (a model setting): Turns on a model of the project's own for that setting. Turned off, the setting uses the organization's model.
- **Voice Models** (the tabs): Shows the speech models used when simulating phone calls. The tab is locked or missing where voice isn't turned on.
- **Text-to-Speech (TTS)** (the Voice Models tab): Sets the model that speaks simulated user turns to a voice agent.
- **Speech-to-Text (STT)** (the Voice Models tab): Sets the model that transcribes what a voice agent says.
- **Speech-to-Speech (S2S)** (the Voice Models tab): Sets a real-time caller to use in place of the Speech-to-Text, simulation and Text-to-Speech chain.
- **Decision Models** (the tabs): Shows the Decision Model and Audio Decision Model settings.
- **Decision Model** (the Decision Models tab): Sets the model that answers JevEval questions, decision-mode evaluations and journey discovery with calibrated probabilities.
- **Audio Decision Model** (the Decision Models tab): Sets the model that listens to each event a voice evaluation flags in Hybrid mode and drops the ones it judges not real.
- **Select period** (the top of the Overview tab): Chooses the period the usage covers, from the last 7 days to the last 6 months.
- **View pricing details** (the Summary of the Overview tab): Opens the pricing page.
- **Inhert from organization** (the Retention tab): Turns on or off taking the retention policies from the organization. Turned off, the project's own periods show below it.
- **Traces & Spans** (the Retention tab): Sets how long traces and spans are kept before they are permanently deleted.
- **Test runs** (the Retention tab): Sets how long test runs are kept, with their test cases and scores.
- **Datasets** (the Retention tab): Sets how long a dataset with no activity is kept.
- **Prompts** (the Retention tab): Sets how long a prompt with no activity is kept.
- **Trace Storage (GB-months)** (the Usage Limits tab): Caps trace and span storage per billing cycle. Once reached, new traces are rejected until the next cycle. Left blank, there is no cap.
- **Evaluations** (the Usage Limits tab): Caps metric runs and classifier runs per billing cycle, each with its own number. Once one is reached, those stop running until the next cycle.
- **Discord** (the Notifications cards): Opens the Discord page, which connects a server and channel for notifications.
- **Microsoft Teams** (the Notifications cards): Opens the Microsoft Teams page, which sends notifications to a channel through a webhook.
- **Email** (the Notifications cards): Opens the Email page, which picks the project members emailed about test runs, alerts and reports. Some deployments hide it.
- **PagerDuty** (the Notifications cards): Opens the PagerDuty page, which sends notifications to PagerDuty through a routing key.
- **Linear** (the Project Management cards): Opens the Linear page, which connects a Linear team so tickets can be opened from a trace.
- **Jira** (the Project Management cards): Opens the Jira page, which connects a Jira site and project so issues can be opened from a trace.
- **GitLab** (the Git cards): Opens the GitLab page, which gates merge requests on evaluation results. Some deployments hide it.
- **Integrations** (above the heading of a tool's page): Goes back to the cards.
- **Disconnect** (a connected tool's page): Disconnects the tool from the project.
- **Notify on Test Run Complete** (a notification tool's page): Turns on or off a notification each time a test run completes.
- **Notify on Comment** (the Slack and Discord pages): Turns on or off a notification whenever a comment is posted on a trace, span, thread or test case.
- **Notify on Alert** (a notification tool's page): Turns on or off a notification whenever an alert is triggered for the project.
- **Alert Severities** (a notification tool's page): Chooses which alert severities are delivered to that tool. With none selected, it gets no alert notifications.
- **Trace Schedules** (the tabs): Lists the schedules that export traces.
- **Thread Schedules** (the tabs): Lists the schedules that export threads.
- **Annotation Schedules** (the tabs): Lists the schedules that export annotations.
- **Test Run Schedules** (the tabs): Lists the schedules that export test runs.
- **Export Destinations** (the tabs): Lists the places scheduled exports are uploaded to.
- **Add connector** (the bottom of the Forwarding tab): Opens the editor for a new forwarding connector. Each connector in the list has a switch that turns it on or off.
- **Download CSV** (the notice of a finished export, above the log): Downloads the CSV file once an export is ready.
- **Set up Audit Logs**: Shows in place of the log when the organization's plan doesn't include audit logs, and leads to upgrading.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
