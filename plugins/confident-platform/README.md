# confident-platform

How-to guides for the Confident AI web app, one per workflow: where each control is, what it is called and the order to use them in.

**Every file under `skills/` is generated. Do not edit them here.** They are rendered in the confident-cloud repo from its description of the app's pages, and copied here by a script that overwrites this folder.

To change one:

1. In confident-cloud, edit the workflow in `packages/shared/src/semantic-layer/semantics/` or the page in `packages/shared/src/semantic-layer/surfaces/`.
2. Run `pnpm --filter @confident/backend semantic-layer:generate`.
3. Run `node scripts/export-platform-skills.mjs`, which copies the result here.
4. Commit both repos.

Each skill's first lines name the file it is rendered from.
