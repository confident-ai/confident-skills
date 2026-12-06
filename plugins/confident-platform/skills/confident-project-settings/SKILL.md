---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/project-settings.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-project-settings
description: >
  Use project settings in the Confident AI web app to set a project up for a
  team: add model provider credentials, choose the model that runs metrics and
  classifiers, create an API key and invite a teammate. TRIGGER when the user
  asks how to set up a project in Confident AI, how to add a model provider's
  API key or credentials, how to choose the evaluation model, how to create or
  find a project API key, how to invite a teammate to a project, or what a
  control on the Model Settings, API Keys or Team settings page means. DO NOT
  TRIGGER to change the user's code, send traces or set up evals; other
  Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, project-settings"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to set my project up in Confident AI with model credentials, an API key and a teammate."
  covers: "surface:settings-model-settings, surface:settings-api-keys, surface:settings-team"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/project-settings.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: Project settings

A project's settings hold what it needs before a team can work in it. Model credentials let the project call a model provider, an API key lets code send data to the project, and the team list decides who can open it.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Adding a model provider's API key or cloud credentials.
- Choosing the model that runs metrics and classifiers.
- Choosing the models for simulation, platform features, decisions or voice.
- Creating an API key for the SDK or the API.
- Rotating, deactivating or deleting a key.
- Checking whether a key is still valid or in use.
- Inviting someone to the project.
- Changing a member's role or removing them.
- Resending or deleting an invitation.

## Steps

### 1. Open project settings

- **Project settings**, in the side nav (the bottom of the column): The project's own settings.

A panel beside the side nav lists the settings pages.

### 2. Open the credentials

- **Model Settings**, in the project settings (the Evaluate section): Model provider credentials and the models the project evaluates, simulates and runs platform features with.
- **Credentials** (the tabs): Shows the provider credentials the project's models can use.

### 3. Decide whose credentials the project uses

- **Inherit from Organization** (the Credentials tab): Turns on or off using the organization's model API keys and cloud provider configs in place of the project's own.
- **Organization credentials** (the Credentials tab, beside Inherit from Organization): Opens the organization's credentials page.

While this is on, the project's own credentials are not listed and there is nothing more to add here. Switching it either way asks for confirmation and says the credentials will need entering again.

### 4. Add a credential

- **Add provider** (the Credentials tab): Opens a drawer that picks a model provider and saves a named credential for it.

Pick a provider in the drawer, then name the credential, enter its API key and save. A stored key is never shown again. A provider can hold several named credentials.

### 5. Choose the evaluation model

- **Large-Language Models** (the tabs): Shows the Evaluation Model, Platform Model and Simulation Model settings.
- **Evaluation Model** (the Large-Language Models tab): Sets the provider and model that run metrics and classifiers judged by an LLM, unless one picks its own model.
- **Override organization model** (a model setting): Turns on a model of the project's own for that setting. Turned off, the setting uses the organization's model.

A setting that says it is using the organization's model needs the override turned on before a provider and model can be picked for the project.

### 6. Create an API key

- **API Keys**, in the project settings (the Project section): The project's API keys.
- **Generate New API Key** (above the table): Opens the Generate API Key dialog, which creates a new key for the project.

The dialog asks for a name and an expiration. The key is shown once after it is created, so copy it before closing the dialog. A lost key is replaced by deleting it and generating another.

### 7. Invite a teammate

- **Team**, in the project settings (the Project section): The project's members, their roles and pending invitations.
- **Invite Team Member** (above the members table): Opens a dialog that invites someone to the project.

Enter one or more work emails and pick a role, which is Member unless changed. Each person is sent an email to join. The dialog says so if the plan has no seats left or a seat will be charged for.

### 8. Follow up on an invitation

- **Copy invitation link** (the ⋮ menu of an invitation): Copies the link the invited person uses to join.
- **Resend Invite** (the ⋮ menu of an invitation): Sends the invitation again.

The invitation waits under Invited Team Members until the person accepts, then they appear in the members table with their role.

## Other controls

- **Edit** (the ⋮ menu of a credential): Opens the credential for editing.
- **Delete** (the ⋮ menu of a credential): Deletes the credential.
- **Platform Model** (the Large-Language Models tab): Sets the provider and model for platform AI features, such as categorization, scenario generation and AI summaries.
- **Simulation Model** (the Large-Language Models tab): Sets the provider and model that simulate user turns in multi-turn evaluations and red teaming.
- **Voice Models** (the tabs): Shows the speech models used when simulating phone calls. The tab is locked or missing where voice isn't turned on.
- **Text-to-Speech (TTS)** (the Voice Models tab): Sets the model that speaks simulated user turns to a voice agent.
- **Speech-to-Text (STT)** (the Voice Models tab): Sets the model that transcribes what a voice agent says.
- **Speech-to-Speech (S2S)** (the Voice Models tab): Sets a real-time caller to use in place of the Speech-to-Text, simulation and Text-to-Speech chain.
- **Decision Models** (the tabs): Shows the Decision Model and Audio Decision Model settings.
- **Decision Model** (the Decision Models tab): Sets the model that answers JevEval questions, decision-mode evaluations and journey discovery with calibrated probabilities.
- **Audio Decision Model** (the Decision Models tab): Sets the model that listens to each event a voice evaluation flags in Hybrid mode and drops the ones it judges not real.
- **Deactivate** (the ⋮ menu of a valid key): Stops the key working without deleting it.
- **Activate** (the ⋮ menu of a deactivated key): Makes a deactivated key work again.
- **Rotate** (the ⋮ menu of a key): Opens the Rotate API Key dialog, which replaces the key's secret with a new one.
- **Delete** (the ⋮ menu of a key): Deletes the key.
- **Transfer Ownership** (the ⋮ menu of a member): Makes that member the project's owner.
- **Set as Manager** (the ⋮ menu of a member): Gives the member the Manager role.
- **Set as Member** (the ⋮ menu of a member): Gives the member the Member role.
- **Assign custom role** (the ⋮ menu of a member): Opens a dialog that gives the member one of the project's custom roles.
- **Remove from project** (the ⋮ menu of a member): Removes the member from the project. They stay in the organization.
- **Delete** (the ⋮ menu of an invitation): Deletes the invitation.

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
