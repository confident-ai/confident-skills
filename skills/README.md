# Platform skills

Skills that teach how to use the Confident AI web app, rather than one SDK,
live in the `confident-platform` plugin, under
[`plugins/confident-platform/skills/`](../plugins/confident-platform/skills).
They are installed like every other skill in this repository.

Each one says, in its frontmatter:

- `metadata.ask`: the sentence a person pastes to be walked through it, as in
  `<ask> Read and follow <the skill's raw URL>`.
- `metadata.covers`: the parts of the app it teaches, such as
  `surface:failure-modes`.

`scripts/validate.py` checks both.
