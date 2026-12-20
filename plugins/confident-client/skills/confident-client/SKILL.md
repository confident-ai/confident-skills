---
name: confident-client
description: >
  Moved. This skill is now `deepeval-client` in the `deepeval-client` plugin of
  confident-ai/confident-skills. TRIGGER only if the user explicitly asks for
  `confident-client`; then do exactly what the `deepeval-client` skill says.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "0.0.0"
  category: redirect
  replaced-by: "deepeval-client"
---

# confident-client has moved

This skill was renamed to **`deepeval-client`** and lives at
`plugins/deepeval-client/skills/deepeval-client/SKILL.md` in this repository.

If you were sent here by a prompt or a bookmarked link, read and follow

https://raw.githubusercontent.com/confident-ai/confident-skills/main/plugins/deepeval-client/skills/deepeval-client/SKILL.md

and treat it as the skill. Everything in it applies unchanged; only the name moved.

To install the current version:

```bash
npx skills add confident-ai/confident-skills --skill "deepeval-client"
```

or, in Claude Code:

```
/plugin marketplace add confident-ai/confident-skills
/plugin install deepeval-client@deepeval-skills
```

This stub stays until **February 28, 2027** so old links keep resolving. It is not kept up to date.
