"""Check the marketplace files, plugin manifests, and skill folders."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = {
    "confident-onboard",
    "confident-trace",
    "confident-client",
    "confident-eval-setup",
    "confident-platform",
}
# Its skills teach the web app itself. They are generated from the app's own
# description of its pages, so each says so, along with what to ask for and
# which surfaces of the app it covers.
PLATFORM_PLUGIN = "confident-platform"
COVERS_ENTRY = re.compile(r"^surface:[a-z0-9]+(-[a-z0-9]+)*$")
MARKETPLACES = [
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
]
MANIFESTS = [".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json"]
BANNED_WORD = "deep" + "eval"

errors = []


def load(path):
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"{path.relative_to(ROOT)}: {e}")
        return None


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def frontmatter(text):
    """The keys of a SKILL.md's frontmatter: plain values, `>` folded text, and
    one level under `metadata:`. Returns None when there is no frontmatter."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None
    fields = {}
    key = None
    for line in lines[1:end]:
        if not line.strip():
            continue
        indented = line[0] in " \t"
        if not indented:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            fields[key] = {} if key == "metadata" else ("" if value in (">", "|") else unquote(value))
        elif isinstance(fields.get(key), dict):
            name, _, value = line.strip().partition(":")
            fields[key][name.strip()] = unquote(value)
        elif key is not None:
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields


def check_platform_skill(path):
    rel = path.relative_to(ROOT)
    fields = frontmatter(path.read_text())
    if fields is None:
        errors.append(f"{rel}: has no frontmatter")
        return
    folder = path.parent.name
    if fields.get("name") != folder:
        errors.append(f"{rel}: name is {fields.get('name')}, expected {folder}")
    if not fields.get("description"):
        errors.append(f"{rel}: has no description")
    metadata = fields.get("metadata")
    if not isinstance(metadata, dict):
        errors.append(f"{rel}: has no metadata")
        return
    if not metadata.get("ask"):
        errors.append(f"{rel}: metadata.ask is missing; it is the sentence a person pastes to use the skill")
    if not metadata.get("generated"):
        errors.append(f"{rel}: metadata.generated is missing; platform skills are generated, not written here")
    covers = [entry.strip() for entry in metadata.get("covers", "").split(",") if entry.strip()]
    if not covers:
        errors.append(f"{rel}: metadata.covers is missing; list what it teaches, such as surface:failure-modes")
    for entry in covers:
        if not COVERS_ENTRY.match(entry):
            errors.append(f"{rel}: metadata.covers entry '{entry}' is not surface:<id>")


def source_path(source):
    if isinstance(source, str):
        return source
    if isinstance(source, dict) and source.get("source") == "local":
        return source.get("path")
    return None


for rel in MARKETPLACES:
    data = load(ROOT / rel)
    if data is None:
        continue
    names = {p.get("name") for p in data.get("plugins", [])}
    if names != PLUGINS:
        errors.append(f"{rel}: lists {sorted(names)}, expected {sorted(PLUGINS)}")
    for plugin in data.get("plugins", []):
        path = source_path(plugin.get("source"))
        if path is None:
            errors.append(f"{rel}: {plugin.get('name')} has no local source")
            continue
        folder = (ROOT / path).resolve()
        if not folder.is_dir():
            errors.append(f"{rel}: {plugin.get('name')} source {path} does not exist")
        elif not list(folder.glob("skills/*/SKILL.md")):
            errors.append(f"{rel}: {plugin.get('name')} has no skills/*/SKILL.md")

for name in sorted(PLUGINS):
    for rel in MANIFESTS:
        path = ROOT / "plugins" / name / rel
        data = load(path)
        if data is not None and data.get("name") != name:
            errors.append(f"{path.relative_to(ROOT)}: name is {data.get('name')}, expected {name}")

for path in sorted((ROOT / "plugins" / PLATFORM_PLUGIN).glob("skills/*/SKILL.md")):
    check_platform_skill(path)

for path in ROOT.rglob("*"):
    if ".git" in path.parts or not path.is_file():
        continue
    try:
        text = path.read_text()
    except (UnicodeDecodeError, OSError):
        continue
    if BANNED_WORD in text.lower():
        errors.append(f"{path.relative_to(ROOT)}: mentions a separate product")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("All marketplaces and plugins are valid.")
