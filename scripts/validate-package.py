#!/usr/bin/env python3
"""Validate humanizer-vietnamese's portable package surfaces without external dependencies."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")
CONVERSION = (ROOT / "docs" / "ghi-chu-chuyen-doi.md").read_text(encoding="utf-8")
CLAUSES = (ROOT / "docs" / "menh-de-vi-du.md").read_text(encoding="utf-8")
PLUGIN = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
MARKETPLACE = json.loads(
    (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
)

SKILL_NAME = "humanizer-vietnamese"
PATTERN_COUNT = 44
SOURCE_PATTERN_COUNT = 36  # patterns in jiji262/humanizer-chinese 1.0.0
LONG_DASHES = "\u2014\u2015\u2e3a"


def require(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        raise SystemExit(message)
    return match


frontmatter = require(
    re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL),
    "SKILL.md must start with YAML frontmatter",
).group(1)

for nonportable_key in ("compatibility:", "allowed-tools:"):
    if re.search(rf"(?m)^{re.escape(nonportable_key)}", frontmatter):
        raise SystemExit(f"Remove nonportable frontmatter key: {nonportable_key[:-1]}")

skill_name = require(
    re.search(r"(?m)^name:\s*(\S+)\s*$", frontmatter), "SKILL.md name is missing"
).group(1)
plugin_names = {PLUGIN.get("name"), MARKETPLACE.get("name")} | {
    plugin.get("name") for plugin in MARKETPLACE.get("plugins", [])
}
if {skill_name} | plugin_names != {SKILL_NAME}:
    raise SystemExit(f"Skill and plugin names must all be {SKILL_NAME}: {sorted(plugin_names)}")

skill_version = require(
    re.search(r'(?m)^\s+version:\s*["\']([^"\']+)["\']\s*$', frontmatter),
    "SKILL.md metadata.version is missing",
).group(1)
readme_version = require(
    re.search(r"(?m)^- \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", README),
    "README version history is missing",
).group(1)

versions = {skill_version, readme_version, str(PLUGIN.get("version", ""))}
if len(versions) != 1:
    raise SystemExit(f"Version mismatch: {sorted(versions)}")

pattern_numbers = [int(number) for number in re.findall(r"(?m)^### ([0-9]+)\. ", SKILL)]
if pattern_numbers != list(range(1, PATTERN_COUNT + 1)):
    raise SystemExit(f"Expected patterns 1-{PATTERN_COUNT}, found {pattern_numbers}")

# Every pattern has exactly one before/after pair.
sections = re.split(r"(?m)^### [0-9]+\. ", SKILL)[1:]
for number, section in enumerate(sections, start=1):
    for label in ("Soi", "Vì sao", "Trước", "Sau"):
        if len(re.findall(rf"(?m)^- \*\*{label}:\*\* ", section)) != 1:
            raise SystemExit(f"Pattern {number} needs exactly one '{label}' line")

readme_numbers = {int(number) for number in re.findall(r"(?m)^\| ([0-9]+) \|", README)}
if readme_numbers != set(range(1, PATTERN_COUNT + 1)):
    raise SystemExit(f"README pattern table must contain patterns 1-{PATTERN_COUNT}")

# Conversion notes: one decision per Chinese pattern.
# Only read the Chinese conversion table, so rows of the new-pattern table cannot fill gaps.
conversion_table = re.search(
    r"(?ms)^## Bảng chuyển đổi 36 mẫu tiếng Trung\n(.*?)(?=^## |\Z)", CONVERSION
)
if not conversion_table:
    raise SystemExit("docs/ghi-chu-chuyen-doi.md is missing the Chinese conversion table")
conversion_rows = re.findall(r"(?m)^\| ([0-9]+) \| [^|]+ \| ([^|]+) \|", conversion_table.group(1))
source_numbers = [int(number) for number, _ in conversion_rows]
if source_numbers != list(range(1, SOURCE_PATTERN_COUNT + 1)):
    raise SystemExit(f"Conversion table must list source patterns 1-{SOURCE_PATTERN_COUNT} exactly once, in order")
for number, decision in conversion_rows:
    if decision.split(",")[0].strip().strip("*") not in ("Giữ", "Bỏ"):
        raise SystemExit(f"Conversion row {number} needs a decision of Giữ or Bỏ")

# Clause lists: one entry per example in SKILL.md.
clause_numbers = [int(number) for number in re.findall(r"(?m)^\*\*Mẫu ([0-9]+)\. ", CLAUSES)]
if clause_numbers != list(range(1, PATTERN_COUNT + 1)):
    raise SystemExit(f"docs/menh-de-vi-du.md must list clauses for examples 1-{PATTERN_COUNT}")

# Long dashes may appear only inside deliberate "before" examples.
for path, text in (("SKILL.md", SKILL), ("README.md", README), ("AGENTS.md", None)):
    if text is None:
        text = (ROOT / path).read_text(encoding="utf-8")
    for line_number, line in enumerate(text.splitlines(), start=1):
        if any(dash in line for dash in LONG_DASHES) and not line.startswith("- **Trước:** "):
            raise SystemExit(f"{path}:{line_number} uses a long dash outside a 'Trước' example")

if len(SKILL.splitlines()) > 500:
    raise SystemExit("SKILL.md exceeds the 500-line portability budget")

print(f"{SKILL_NAME} package v{skill_version} is valid ({PATTERN_COUNT} patterns)")
