---
name: confident-agent-handler
description: >
  Moved. This skill is now `deepeval-agent-handler` in the `deepeval-eval-setup` plugin of
  confident-ai/confident-skills. TRIGGER only if the user explicitly asks for
  `confident-agent-handler`; then do exactly what the `deepeval-agent-handler` skill says.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "0.0.0"
  category: redirect
  replaced-by: "deepeval-agent-handler"
---

# confident-agent-handler has moved

This skill was renamed to **`deepeval-agent-handler`** and lives at
`plugins/deepeval-eval-setup/skills/deepeval-agent-handler/SKILL.md` in this repository.

If you were sent here by a prompt or a bookmarked link, read and follow

https://raw.githubusercontent.com/confident-ai/confident-skills/main/plugins/deepeval-eval-setup/skills/deepeval-agent-handler/SKILL.md

and treat it as the skill. Everything in it applies unchanged; only the name moved.

To install the current version:

```bash
npx skills add confident-ai/confident-skills --skill "deepeval-agent-handler"
```

or, in Claude Code:

```
/plugin marketplace add confident-ai/confident-skills
/plugin install deepeval-eval-setup@deepeval-skills
```

This stub stays until **February 28, 2027** so old links keep resolving. It is not kept up to date.
