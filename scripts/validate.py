#!/usr/bin/env python3
"""Validation locale du marketplace Ludomancien Skills.

Vérifie que :
  - marketplace.json parse et déclare les champs requis
  - chaque plugin.json parse et déclare les champs requis
  - chaque SKILL.md a un frontmatter YAML valide avec name + description
  - chaque skill listé sur disque appartient bien à son plugin
  - chaque agent (fichier .md dans agents/) a un frontmatter YAML valide
    avec name + description
  - les noms dans les frontmatters correspondent aux noms de fichiers/dossiers

Usage:
    python scripts/validate.py

Exit code 0 si tout est OK, 1 sinon.
"""

from __future__ import annotations

import json
import os
import py_compile
import re
import sys
import tempfile
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE_FILE = ROOT / ".claude-plugin" / "marketplace.json"
PLUGINS_DIR = ROOT / "plugins"

REQUIRED_MARKETPLACE_FIELDS = {"name", "owner", "plugins"}
REQUIRED_PLUGIN_FIELDS = {"name", "version", "description"}
REQUIRED_SKILL_FRONTMATTER = {"name", "description"}
REQUIRED_AGENT_FRONTMATTER = {"name", "description"}

# references/<name>.md or scripts/<name>.py cited from a SKILL.md, with
# whatever relative path prefix precedes it: "../../" (the convention for
# pointing at a plugin's shared references/, e.g. `../../references/x.md`)
# or a sibling skill's directory name (e.g.
# `urban-d100-encounters/references/x.md`, used by a deprecated skill
# pointing at the one that superseded it). The leading class covers both,
# since it's a superset of path characters (letters, digits, `-_./`).
FILE_REF_PATTERN = re.compile(
    r"[A-Za-z0-9_\-./]*(?:references|scripts)/[A-Za-z0-9_\-./]+\.(?:md|py)"
)

# A backticked token that looks like it could be a skill/agent name:
# lowercase alnum segments joined by at least one hyphen (`foo-bar`,
# `foo-bar-baz`...). Single words (`python`, `json`) never match.
SKILL_LIKE_BACKTICK_PATTERN = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+){1,})`")

# A line that structurally declares a tag list rather than prose, e.g.
# "- **Tags** : `rare`, `mots-rares`" or "Tags: `foo`". This is the ONLY
# context in which a backticked token gets the prefix-of-a-known-name
# exclusion below — a bare "list tag that happens to be a name fragment"
# is only distinguishable from "broken reference to that name" by this
# kind of structural signal, not by content alone.
TAG_LINE_PATTERN = re.compile(r"^\s*[-*]?\s*\*{0,2}tags?\*{0,2}\s*:", re.IGNORECASE)

# Skill names that are real but live in a *different* marketplace/repo, and
# are cited here deliberately (each SKILL.md that mentions one says so in
# prose: "shipped from the fantasy-vixens-skills marketplace", "a different
# repository from this plugin"). check_cross_skill_refs only knows about
# this marketplace, so without this allowlist these would warn forever.
EXTERNAL_SKILL_ALLOWLIST = {
    "erotica-fantasy-en",
    "erotica-fantasy-feminine",
    "erotica-fantasy-fr",
    "intimate-noir-prose",
    "midjourney-sensual-art",
}


def _display_path(path: Path) -> str:
    """Path relative to ROOT when possible, else the raw path (for tests
    that use a tempdir outside ROOT)."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


@dataclass
class Report:
    """Collecte les erreurs et warnings rencontrés pendant la validation."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    @property
    def ok(self) -> bool:
        return not self.errors


def parse_yaml_frontmatter(text: str) -> dict[str, str] | None:
    """Parse minimaliste du frontmatter YAML d'un SKILL.md.

    On évite de dépendre de PyYAML pour rester sans installation.
    Supporte :
      - paires `clé: valeur` sur une seule ligne
      - folded scalars `clé: >` et literal scalars `clé: |`
        (lignes suivantes indentées, jointes en un seul string)
    """
    if not text.startswith("---"):
        return None
    end_match = re.search(r"\n---\s*\n", text)
    if not end_match:
        return None
    block = text[3 : end_match.start()].strip("\n")
    lines = block.splitlines()
    result: dict[str, str] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in line:
            i += 1
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if value in (">", "|", ">-", "|-"):
            # multi-line folded ou literal scalar
            collected: list[str] = []
            i += 1
            while i < len(lines) and (
                lines[i].startswith(("  ", "\t")) or not lines[i].strip()
            ):
                collected.append(lines[i].strip())
                i += 1
            joiner = "\n" if value.startswith("|") else " "
            result[key] = joiner.join(c for c in collected if c)
            continue
        result[key] = value.strip('"').strip("'")
        i += 1
    return result


def _check_citations(
    text: str, bases: tuple[Path, ...], location: str, errors: list[str]
) -> None:
    """Report every references/<name>.md or scripts/<name>.py cited in
    `text` that resolves to nothing under any of `bases`, or only outside
    the plugin holding `bases[0]`: the install cache inserts a version
    directory under each plugin, so a path into a sibling plugin that
    works in the repo breaks once installed. Name the other plugin in
    prose instead."""
    plugin_root = _plugin_root(bases[0])
    for match in FILE_REF_PATTERN.finditer(text):
        ref = match.group(0)
        found = [
            path
            for path in (Path(os.path.normpath(str(base / ref))) for base in bases)
            if path.exists()
        ]
        if not found:
            errors.append(f"{location}: cites missing file '{ref}'")
        elif plugin_root and not any(
            path.is_relative_to(plugin_root) for path in found
        ):
            errors.append(
                f"{location}: cites '{ref}', outside its plugin "
                f"(breaks once installed)"
            )


def check_referenced_files(
    skill_dir: Path,
    skill_md_text: str,
    errors: list[str],
    location: str | None = None,
) -> None:
    """Every references/<name>.md or scripts/<name>.py cited in the
    SKILL.md text must actually exist, resolved either against skill_dir
    (the normal case, and also covers a leading ../.. pointing at the
    plugin's shared references/) or against skill_dir's parent (the
    skills/ directory) for a bare sibling-skill reference like
    `other-skill/references/x.md` — used by deprecated skills pointing at
    the skill that superseded them. A phantom citation matching neither
    is exactly the failure mode this check exists to make impossible.

    `location` overrides the file named in the message: callers that pass
    a directory holding something other than a SKILL.md (an agent file)
    must say so, or the error points at a path that doesn't exist."""
    _check_citations(
        skill_md_text,
        (skill_dir, skill_dir.parent),
        location or f"{_display_path(skill_dir)}/SKILL.md",
        errors,
    )


def _resolution_bases(doc_path: Path, stop_dir: Path) -> tuple[Path, ...]:
    """Directories a relative citation written inside `doc_path` may
    legitimately be resolved against: its own directory first, then each
    ancestor up to and including `stop_dir` (the plugin root).

    Reference docs are written from mixed vantage points — some cite a
    sibling as `references/x.md` (skill-root-relative, copied from how
    the SKILL.md says it), some walk up with `../../../references/x.md`
    (file-relative). Accepting any ancestor up to the plugin root covers
    both without demanding one house style. The cost is that a citation
    landing on a real file by the wrong route still passes; the benefit
    is that one landing on no file anywhere always fails, which is the
    defect this check exists for."""
    bases: list[Path] = [doc_path.parent]
    if stop_dir in doc_path.parents:
        for candidate in doc_path.parents:
            if candidate not in bases:
                bases.append(candidate)
            if candidate == stop_dir:
                break
    return tuple(bases)


def check_reference_docs(
    container_dir: Path, errors: list[str], stop_dir: Path
) -> None:
    """Apply the citation check to the CONTENT of every .md under
    `container_dir/references/`.

    check_referenced_files reads SKILL.md and agent files only. Reference
    docs are loaded at runtime exactly like the SKILL.md is, cite each
    other and the plugin's shared docs constantly, and were never read —
    a dead path inside one went unnoticed until a human found it. This
    closes that hole, for both a skill's references/ and a plugin's."""
    refs_dir = container_dir / "references"
    if not refs_dir.is_dir():
        return
    for doc in sorted(refs_dir.rglob("*.md")):
        _check_citations(
            doc.read_text(encoding="utf-8", errors="replace"),
            _resolution_bases(doc, stop_dir),
            _display_path(doc),
            errors,
        )


def _plugin_root(start: Path) -> Path | None:
    """Nearest ancestor holding a .claude-plugin/ directory, or None."""
    start = Path(os.path.normpath(str(start)))
    for candidate in (start, *start.parents):
        if (candidate / ".claude-plugin").is_dir():
            return candidate
    return None


def check_scripts_compile(plugin_dir: Path, errors: list[str]) -> None:
    """Every *.py shipped anywhere under a plugin must at least compile.
    Compiles to a throwaway temp file so this never leaves __pycache__
    droppings in the working tree."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        for i, py_file in enumerate(sorted(plugin_dir.rglob("*.py"))):
            cfile = str(Path(tmp_dir) / f"{i}.pyc")
            try:
                py_compile.compile(str(py_file), cfile=cfile, doraise=True)
            except py_compile.PyCompileError as exc:
                errors.append(
                    f"{_display_path(py_file)}: fails to compile: {exc.msg}"
                )


def check_description_length(
    desc: str, errors: list[str], warnings: list[str], location: str
) -> None:
    """<30 chars is suspiciously short (warning, unchanged). >1536 chars
    used to be a warning, but Claude Code's discovery mechanism silently
    truncates at that length, so a description this long is functionally
    broken, not merely a style nit — it's now an error."""
    length = len(desc)
    if length < 30:
        warnings.append(f"{location}: description suspiciously short")
    if length > 1536:
        errors.append(
            f"{location}: description >1536 chars ({length}), exceeds "
            f"Claude Code's truncation limit"
        )


LAST_VERIFIED_PATTERN = re.compile(r"^(\d{4})-(\d{2})$")
STALE_MONTHS_THRESHOLD = 6


def check_last_verified(
    value: str, warnings: list[str], location: str, today: date | None = None
) -> None:
    """`last-verified: YYYY-MM` is the freshness stamp required on skills
    pinned to a fast-moving third-party platform (Midjourney, DriveThruRPG
    pricing/policy...). If it's present and older than
    STALE_MONTHS_THRESHOLD months relative to `today`, warn ("stale
    platform knowledge") — never an error, since a stale stamp doesn't
    make the skill broken, just due for a human re-check.

    Parses defensively: anything that isn't a strict YYYY-MM (including an
    out-of-range month) is reported as a malformed-value warning rather
    than raising, so a typo in frontmatter can never crash the validator.
    """
    if today is None:
        today = date.today()
    match = LAST_VERIFIED_PATTERN.match(value.strip())
    if not match:
        warnings.append(f"{location}: malformed last-verified value '{value}'")
        return
    year, month = int(match.group(1)), int(match.group(2))
    if not (1 <= month <= 12):
        warnings.append(f"{location}: malformed last-verified value '{value}'")
        return
    months_ago = (today.year - year) * 12 + (today.month - month)
    if months_ago > STALE_MONTHS_THRESHOLD:
        warnings.append(
            f"{location}: stale platform knowledge (last-verified {value}, "
            f"{months_ago} months ago)"
        )


def check_cross_skill_refs(
    all_skill_names: set[str], skill_md_text: str, warnings: list[str]
) -> None:
    """A backticked, skill-shaped token (`foo-bar`) that matches no known
    skill/agent/plugin name is suspicious — likely a phantom reference to
    a skill that was renamed, never built, or only aspirational.

    Two deliberate exclusions to avoid false positives without weakening
    detection — both scoped tightly to the evidence that motivated them,
    not to "any backticked occurrence anywhere":
      - the token itself is a known name -> fine, real reference. This
        includes EXTERNAL_SKILL_ALLOWLIST entries: citing the full,
        correct name of a documented external skill is legitimate.
      - the token is a strict prefix of a *local* known name (e.g.
        `mots-rares` next to the real skill `mots-rares-jdr`) AND the
        occurrence is on a structural tag line (see TAG_LINE_PATTERN) ->
        it's a tag/fragment, not a broken reference. Both conditions are
        required: a prefix match alone is not enough (the same fragment
        used as prose, e.g. "the `mots-rares` skill", is not a tag and
        must still warn), and EXTERNAL_SKILL_ALLOWLIST names never feed
        this pool — a prefix of an external name that isn't itself a
        known local name is still a genuinely unknown reference.
    """
    # Local-only pool for the prefix exclusion. Even if a caller passes a
    # set that already includes external names (e.g. because main() also
    # unions EXTERNAL_SKILL_ALLOWLIST into all_skill_names for exact-match
    # purposes), external names are stripped back out here so they can
    # never make a broken reference look like a tag fragment.
    local_for_prefix = all_skill_names - EXTERNAL_SKILL_ALLOWLIST

    seen: set[str] = set()
    for line in skill_md_text.splitlines():
        is_tag_line = bool(TAG_LINE_PATTERN.match(line))
        for match in SKILL_LIKE_BACKTICK_PATTERN.finditer(line):
            token = match.group(1)
            if token in all_skill_names or token in seen:
                continue
            if is_tag_line and any(
                name.startswith(token + "-") for name in local_for_prefix
            ):
                continue
            seen.add(token)
            warnings.append(
                f"possible unknown skill/agent reference: `{token}`"
            )


def validate_marketplace(report: Report) -> dict | None:
    if not MARKETPLACE_FILE.exists():
        report.err(f"missing: {MARKETPLACE_FILE.relative_to(ROOT)}")
        return None
    try:
        data = json.loads(MARKETPLACE_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.err(f"invalid JSON in marketplace.json: {exc}")
        return None
    missing = REQUIRED_MARKETPLACE_FIELDS - data.keys()
    if missing:
        report.err(f"marketplace.json missing fields: {sorted(missing)}")
    if not isinstance(data.get("plugins"), list):
        report.err("marketplace.json: 'plugins' must be a list")
    return data


def validate_plugin(plugin_dir: Path, report: Report) -> dict | None:
    manifest = plugin_dir / ".claude-plugin" / "plugin.json"
    rel = plugin_dir.relative_to(ROOT)
    if not manifest.exists():
        report.err(f"missing plugin.json: {rel}")
        return None
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.err(f"invalid JSON in {rel}/plugin.json: {exc}")
        return None
    missing = REQUIRED_PLUGIN_FIELDS - data.keys()
    if missing:
        report.err(f"{rel}/plugin.json missing fields: {sorted(missing)}")
    if data.get("name") != plugin_dir.name:
        report.err(
            f"{rel}/plugin.json: name '{data.get('name')}' "
            f"doesn't match folder name '{plugin_dir.name}'"
        )
    return data


def validate_skill(
    skill_dir: Path, report: Report, all_skill_names: set[str]
) -> None:
    skill_md = skill_dir / "SKILL.md"
    rel = skill_dir.relative_to(ROOT)
    if not skill_md.exists():
        report.err(f"missing SKILL.md: {rel}")
        return
    text = skill_md.read_text(encoding="utf-8")

    check_referenced_files(skill_dir, text, report.errors)
    before = len(report.warnings)
    check_cross_skill_refs(all_skill_names, text, report.warnings)
    for i in range(before, len(report.warnings)):
        report.warnings[i] = f"{rel}/SKILL.md: {report.warnings[i]}"

    fm = parse_yaml_frontmatter(text)
    if fm is None:
        report.err(f"{rel}/SKILL.md: no valid YAML frontmatter")
        return
    missing = REQUIRED_SKILL_FRONTMATTER - fm.keys()
    if missing:
        report.err(f"{rel}/SKILL.md frontmatter missing: {sorted(missing)}")
        return
    if fm["name"] != skill_dir.name:
        report.err(
            f"{rel}/SKILL.md: frontmatter name '{fm['name']}' "
            f"doesn't match folder name '{skill_dir.name}'"
        )
    check_description_length(
        fm.get("description", ""),
        report.errors,
        report.warnings,
        f"{rel}/SKILL.md",
    )
    last_verified = fm.get("last-verified")
    if last_verified:
        check_last_verified(last_verified, report.warnings, f"{rel}/SKILL.md")


def validate_agent(
    agent_file: Path, report: Report, all_skill_names: set[str]
) -> None:
    """Valide un fichier d'agent (markdown avec frontmatter YAML).

    Les agents sont des fichiers .md plats dans <plugin>/agents/, pas
    des dossiers. Le nom de l'agent (frontmatter `name`) doit
    correspondre au nom du fichier sans l'extension.
    """
    rel = agent_file.relative_to(ROOT)
    if agent_file.suffix != ".md":
        report.warn(f"{rel}: agent file is not markdown")
        return
    text = agent_file.read_text(encoding="utf-8")

    check_referenced_files(agent_file.parent, text, report.errors, str(rel))

    before = len(report.warnings)
    check_cross_skill_refs(all_skill_names, text, report.warnings)
    for i in range(before, len(report.warnings)):
        report.warnings[i] = f"{rel}: {report.warnings[i]}"

    fm = parse_yaml_frontmatter(text)
    if fm is None:
        report.err(f"{rel}: no valid YAML frontmatter")
        return
    missing = REQUIRED_AGENT_FRONTMATTER - fm.keys()
    if missing:
        report.err(f"{rel} frontmatter missing: {sorted(missing)}")
        return
    expected_name = agent_file.stem
    if fm["name"] != expected_name:
        report.err(
            f"{rel}: frontmatter name '{fm['name']}' "
            f"doesn't match file name '{expected_name}'"
        )
    check_description_length(
        fm.get("description", ""), report.errors, report.warnings, str(rel)
    )


def main() -> int:
    report = Report()
    marketplace = validate_marketplace(report)
    if marketplace is None:
        _print_report(report)
        return 1

    declared_plugins = {p["name"] for p in marketplace.get("plugins", [])}
    found_plugins = {p.name for p in PLUGINS_DIR.iterdir() if p.is_dir()}

    only_declared = declared_plugins - found_plugins
    only_found = found_plugins - declared_plugins
    for name in sorted(only_declared):
        report.err(f"plugin declared in marketplace.json but missing on disk: {name}")
    for name in sorted(only_found):
        report.warn(f"plugin on disk but not declared in marketplace.json: {name}")

    # Collected up front so check_cross_skill_refs can tell a real
    # cross-skill/agent/plugin reference from a phantom one, no matter
    # which plugin the citing SKILL.md lives in.
    all_skill_names: set[str] = set(declared_plugins) | set(found_plugins)
    all_skill_names |= EXTERNAL_SKILL_ALLOWLIST
    for plugin_dir in sorted(PLUGINS_DIR.iterdir()):
        if not plugin_dir.is_dir():
            continue
        skills_root = plugin_dir / "skills"
        if skills_root.exists():
            all_skill_names |= {
                d.name for d in skills_root.iterdir() if d.is_dir()
            }
        agents_root = plugin_dir / "agents"
        if agents_root.exists():
            all_skill_names |= {
                f.stem for f in agents_root.iterdir() if f.is_file()
            }

    for plugin_dir in sorted(PLUGINS_DIR.iterdir()):
        if not plugin_dir.is_dir():
            continue
        validate_plugin(plugin_dir, report)
        check_scripts_compile(plugin_dir, report.errors)
        check_reference_docs(plugin_dir, report.errors, plugin_dir)
        skills_root = plugin_dir / "skills"
        if not skills_root.exists():
            report.warn(f"{plugin_dir.relative_to(ROOT)}: no skills/ folder")
        else:
            for skill_dir in sorted(skills_root.iterdir()):
                if skill_dir.is_dir():
                    validate_skill(skill_dir, report, all_skill_names)
                    check_reference_docs(skill_dir, report.errors, plugin_dir)
        agents_root = plugin_dir / "agents"
        if agents_root.exists():
            for agent_file in sorted(agents_root.iterdir()):
                if agent_file.is_file():
                    validate_agent(agent_file, report, all_skill_names)

    _print_report(report)
    return 0 if report.ok else 1


def _print_report(report: Report) -> None:
    for warning in report.warnings:
        print(f"WARN  {warning}")
    for error in report.errors:
        print(f"ERROR {error}")
    if report.ok:
        print(
            f"OK    {len(report.warnings)} warning(s), no errors. "
            f"Marketplace valid."
        )


if __name__ == "__main__":
    sys.exit(main())
