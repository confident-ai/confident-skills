> [!WARNING]
> **The Confident AI skills are now the DeepEval skills.** Every plugin and skill in this repository was renamed from `confident-*` to `deepeval-*`, and the marketplace from `confident-skills` to `deepeval-skills`. The old names will be removed on **February 28, 2027**.
>
> **You lose no functionality by moving.** Every skill, reference and template is here under its new name with the same content. Only the install commands and the skill names change. See [how to migrate](#-the-confident-ai-skills-have-moved-to-deepeval-) below.

<img src="assets/deepeval-skills-banner-radial-4s.svg" alt="DeepEval Skills: a moonlit observatory atrium where glowing trails from distant towers meet at one lit doorway, with roses in the foreground" width="100%" />

# DeepEval Skills: Agent Skills for Confident AI

DeepEval Skills helps coding agents onboard users to Confident AI, instrument
AI applications, export OpenTelemetry traces, migrate from Langfuse, set up
evals, and work with the Confident AI API. Install the plugins in Claude Code,
Cursor, or Codex to give your agent the setup instructions, reference material,
and templates for each task.

## Get started

New to Confident AI? Add the onboarding skill to Claude Code, Codex, Cursor, or
any other coding agent:

```bash
npx skills add confident-ai/confident-skills --skill "deepeval-onboard"
```

Then ask your agent, from your AI app's folder, to onboard you to Confident AI.
It signs you in through the browser, saves your API key to `.env.local` without
reading it, adds tracing, runs your app on 7 to 10 inputs, and opens your
traces once they arrive.

Prefer a prompt? Paste this into your agent instead. Nothing to install first:

```text
Onboard me to Confident AI. Read and follow https://raw.githubusercontent.com/confident-ai/confident-skills/main/plugins/deepeval-onboard/skills/deepeval-onboard/SKILL.md
```

## 📦 The Confident AI skills have moved to `deepeval-*`

The marketplace is now `deepeval-skills` and each plugin and skill carries the
`deepeval-` prefix. The old `confident-*` names will be removed on
**February 28, 2027**, so please reinstall before then.

**No functionality is lost.** Each skill moved over as it is, with its
references and templates, and your `CONFIDENT_*` environment variables and the
`confident-trace` and `confident-ai` SDKs are unchanged. Your agent keeps
working once it has the new names:

| | Before | Now |
| --- | --- | --- |
| Marketplace | `confident-skills` | `deepeval-skills` |
| Onboarding | `confident-onboard` | `deepeval-onboard` |
| Tracing | `confident-trace` plugin, `confident-tracing` skill | `deepeval-trace` |
| OpenTelemetry | `confident-otel` | `deepeval-trace-otel` |
| Langfuse migration | `confident-migrate-langfuse` | `deepeval-migrate-langfuse` |
| Eval setup | `confident-eval-setup` | `deepeval-eval-setup` |
| Agent handler | `confident-agent-handler` | `deepeval-agent-handler` |
| Platform SDK | `confident-client` | `deepeval-client` |
| Web app guides | `confident-platform`, `confident-failure-modes`, `confident-ai-connections` | `deepeval-platform`, `deepeval-failure-modes`, `deepeval-ai-connections` |

In short, replace `confident-` with `deepeval-` in your install commands:

```
/plugin marketplace add confident-ai/confident-skills
/plugin install deepeval-trace@deepeval-skills
```

```bash
npx skills add confident-ai/confident-skills --skill "deepeval-trace"
```

If a plugin is still installed under its old name, uninstall it first:
`/plugin uninstall confident-trace@confident-skills`, then
`/plugin marketplace remove confident-skills`. Static copies made with
`npx skills add` keep working as they are.

Each old skill path keeps a short stub until the removal date, so a pasted
prompt or bookmark that points at a `confident-*` SKILL.md still lands on the
right skill. The repository address `confident-ai/confident-skills` does not
change.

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
| [`deepeval-onboard`](plugins/deepeval-onboard) | `deepeval-onboard` | Sign in, save a key, add tracing, and confirm your first traces. |
| [`deepeval-trace`](plugins/deepeval-trace) | `deepeval-trace`, `deepeval-trace-otel`, `deepeval-migrate-langfuse` | Instrument AI applications, configure trace export, and migrate from Langfuse. |
| [`deepeval-eval-setup`](plugins/deepeval-eval-setup) | `deepeval-eval-setup`, `deepeval-agent-handler` | Connect your app, with or without an endpoint, and upload a dataset so Confident AI can evaluate it. Needs the Confident AI MCP server. |
| [`deepeval-client`](plugins/deepeval-client) | `deepeval-client` | Work with the Confident AI platform through its SDK. |
| [`deepeval-platform`](plugins/deepeval-platform) | `deepeval-failure-modes` | Learn how to use the Confident AI web app, one page at a time. |

## Install

### Claude Code

```
/plugin marketplace add confident-ai/confident-skills
/plugin install deepeval-onboard@deepeval-skills
/plugin install deepeval-trace@deepeval-skills
/plugin install deepeval-eval-setup@deepeval-skills
/plugin install deepeval-client@deepeval-skills
/plugin install deepeval-platform@deepeval-skills
```

### Codex

```bash
codex plugin marketplace add confident-ai/confident-skills
```

Then run `/plugins` in Codex and install `deepeval-onboard`,
`deepeval-trace`, `deepeval-eval-setup`, `deepeval-client`, or
`deepeval-platform`.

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
cp -r confident-skills/plugins/deepeval-trace ~/.cursor/plugins/local/
```

## Repository

| Directory | Contents |
| --- | --- |
| `plugins/` | Installable plugins, agent manifests, skills, references, and templates. |
| `skills/` | A pointer to the platform skills, which live in `plugins/deepeval-platform/`. |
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
