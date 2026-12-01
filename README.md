<img src="assets/confident-skills-banner-radial-4s.svg" alt="Confident Skills: a moonlit observatory atrium where glowing trails from distant towers meet at one lit doorway, with roses in the foreground" width="100%" />

# `confident-skills`: Agent Skills for Confident AI

Confident Skills helps coding agents onboard users to Confident AI, instrument
AI applications, export OpenTelemetry traces, migrate from Langfuse, set up
evals, and work with the Confident AI API. Install the plugins in Claude Code,
Cursor, or Codex to give your agent the setup instructions, reference material,
and templates for each task.

## Get started

New to Confident AI? Add the onboarding skill to Claude Code, Codex, Cursor, or
any other coding agent:

```bash
npx skills add confident-ai/confident-skills --skill "confident-onboard"
```

Then ask your agent, from your AI app's folder, to onboard you to Confident AI.
It signs you in through the browser, saves your API key to `.env.local` without
reading it, adds tracing, runs your app on 7 to 10 inputs, and opens your
traces once they arrive.

Prefer a prompt? Paste this into your agent instead. Nothing to install first:

```text
Onboard me to Confident AI. Read and follow https://raw.githubusercontent.com/confident-ai/confident-skills/main/plugins/confident-onboard/skills/confident-onboard/SKILL.md
```

## What it does

- **Onboarding:** sign in, choose or create a project, save the key, add
  tracing, and see your first traces, all from your coding agent.
- **AI tracing:** add the
  [`confident-trace`](https://github.com/confident-ai/confident-trace) SDK to
  your application, using supported integrations and custom spans.
- **OpenTelemetry setup:** configure your application's OpenTelemetry SDK to
  send traces to Confident AI over OTLP/HTTP.
- **Langfuse migration:** move tracing from Langfuse SDK v1, v2, v3, or v4 to
  `confident-trace`, or export the spans Langfuse already emits to Confident AI.
- **Eval setup:** connect your app to Confident AI as an AI connection,
  verify it with a ping, and upload a dataset ready to evaluate, all through
  the Confident AI MCP server.
- **Agent handler:** connect an app with no HTTP endpoint through the
  Confident Agent's handler mode: write the handler that calls your pipeline,
  run the agent beside it, and verify the connection with a ping.
- **Platform management:** use the `confident-ai` SDK to manage organizations,
  projects, members, roles, governance policies, and API keys.
- **Using the web app:** learn how to find out why your AI app is failing with
  failure modes, and what each control on the page does.

## Plugins

Every plugin supports Claude Code, Cursor, and Codex. Install the ones your
project needs.

| Plugin | Included skills | Purpose |
| --- | --- | --- |
| [`confident-onboard`](plugins/confident-onboard) | `confident-onboard` | Sign in, save a key, add tracing, and confirm your first traces. |
| [`confident-trace`](plugins/confident-trace) | `confident-tracing`, `confident-otel`, `confident-migrate-langfuse` | Instrument AI applications, configure trace export, and migrate from Langfuse. |
| [`confident-eval-setup`](plugins/confident-eval-setup) | `confident-eval-setup`, `confident-agent-handler` | Connect your app, with or without an endpoint, and upload a dataset so Confident AI can evaluate it. Needs the Confident AI MCP server. |
| [`confident-client`](plugins/confident-client) | `confident-client` | Work with the Confident AI platform through its SDK. |
| [`confident-platform`](plugins/confident-platform) | `confident-failure-modes` | Learn how to use the Confident AI web app, one page at a time. |

## Install

### Claude Code

```
/plugin marketplace add confident-ai/confident-skills
/plugin install confident-onboard@confident-skills
/plugin install confident-trace@confident-skills
/plugin install confident-eval-setup@confident-skills
/plugin install confident-client@confident-skills
/plugin install confident-platform@confident-skills
```

### Codex

```bash
codex plugin marketplace add confident-ai/confident-skills
```

Then run `/plugins` in Codex and install `confident-onboard`,
`confident-trace`, `confident-eval-setup`, `confident-client`, or
`confident-platform`.

### Cursor

Cursor has no command to add a marketplace from GitHub. Use one of these:

- **Teams and Enterprise:** an admin opens Dashboard, then Plugins & MCPs,
  then Team Marketplaces. Choose Add Marketplace, then Import from Repo, and
  paste `https://github.com/confident-ai/confident-skills`. Team members
  install the plugins from Customize in the sidebar.
- **Local:** copy a plugin folder into `~/.cursor/plugins/local/`, then run
  Developer: Reload Window.

```bash
git clone https://github.com/confident-ai/confident-skills
cp -r confident-skills/plugins/confident-trace ~/.cursor/plugins/local/
```

## Repository

| Directory | Contents |
| --- | --- |
| `plugins/` | Installable plugins, agent manifests, skills, references, and templates. |
| `skills/` | A pointer to the platform skills, which live in `plugins/confident-platform/`. |
| `.claude-plugin/` | Claude Code marketplace manifest. |
| `.cursor-plugin/` | Cursor marketplace manifest. |
| `.agents/plugins/` | Codex marketplace manifest. |
| `scripts/` | Marketplace and plugin validation. |

Validate the marketplace manifests and plugin structure:

```sh
python3 scripts/validate.py
```

## License

[Apache License 2.0](LICENSE).
