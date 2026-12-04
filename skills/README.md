# Platform skills

Skills that teach how to use the Confident AI web app, rather than one SDK,
live in the `confident-platform` plugin, under
[`plugins/confident-platform/skills/`](../plugins/confident-platform/skills).
They are installed like every other skill in this repository.

They are generated, not written here. Each one is rendered from the web app's
own description of its pages and controls, so a button's name in a skill is
the name the app shows. Do not edit a `SKILL.md` in that plugin by hand: the
next export overwrites it.

Each one says, in its frontmatter:

- `metadata.ask`: the sentence a person pastes to be walked through it, as in
  `<ask> Read and follow <the skill's raw URL>`.
- `metadata.covers`: the parts of the app it teaches, such as
  `surface:failure-modes`.
- `metadata.generated`: that it is generated.

`scripts/validate.py` checks all three.
