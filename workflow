#!/usr/bin/env python3
"""Check this Mac or start a project guide. No packages or network required."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

TEMPLATE = Path(__file__).resolve().parent / "templates" / "project"
DEVELOPER = Path("/Applications/Xcode.app/Contents/Developer")


def output(*args, **kwargs):
    try:
        return subprocess.check_output(
            args, text=True, timeout=10, stderr=subprocess.DEVNULL, **kwargs
        ).strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def configured(name):
    # A config can contain credentials. Never print the JSON or failed commands.
    raw = output("codex", "mcp", "get", name, "--json")
    if not raw:
        return False
    try:
        config = json.loads(raw)
    except ValueError:
        return False
    if not isinstance(config, dict) or not config.get("enabled"):
        return False
    if not isinstance(config.get("transport"), dict):
        return False
    token = config["transport"].get("bearer_token_env_var")
    return not token or bool(os.environ.get(token))


def doctor():
    """Report the local baseline, leaving interactive connection tests to T3."""
    checks = [
        ("Git", output("git", "--version")),
        ("Git commit identity", output("git", "var", "GIT_AUTHOR_IDENT")),
        ("T3 Code", any(Path("/Applications").glob("T3 Code*.app"))),
        ("Codex CLI", output("codex", "--version")),
        ("Obsidian", Path("/Applications/Obsidian.app").exists()),
        ("Obsidian MCP configured with required token variable", configured("obsidian")),
        ("Xcode MCP configured", configured("xcode")),
        ("Xcode bridge", output("xcrun", "--find", "mcpbridge",
                                 env=dict(os.environ, DEVELOPER_DIR=str(DEVELOPER)))),
    ]
    for label, ok in checks:
        print(f"{'ok' if ok else 'check':>5}  {label}")
    print("System developer directory:", output("xcode-select", "-p") or "unset")
    print("Check sign-in and live access separately. See docs/setup.md.")
    return int(any(not ok for _, ok in checks))


def seed(root, project, apply, base, skip_decisions=False):
    if project.casefold() == "general" or not re.fullmatch(r"[\w-]+(?:[ .-][\w-]+)*", project):
        raise ValueError("Use the project's inbox name without a path, e.g. My App.")
    root = root.resolve(strict=True)
    if not (root / ".git").exists():
        raise ValueError("Choose the root of a Git checkout. Run git init there first if needed.")
    if apply:
        branch = output("git", "branch", "--show-current", cwd=root)
        default = output("git", "symbolic-ref", "--short", "refs/remotes/origin/HEAD",
                         cwd=root).removeprefix("origin/")
        if not branch or branch in {"main", "master", default, base}:
            raise ValueError("Switch to a separate review branch before applying.")
    decisions = ("the living spec for decisions and their rationale" if skip_decisions
                 else "[decisions](docs/decisions.md) and the current spec")
    files = []
    for source in sorted(TEMPLATE.rglob("*.md")):
        relative = source.relative_to(TEMPLATE)
        if skip_decisions and relative == Path("docs/decisions.md"):
            continue
        dest = root / relative
        if any((root / part).is_symlink() for part in relative.parents):
            raise ValueError(f"Refusing to write through a symlink for {relative}")
        if dest.parent.exists() and not dest.parent.is_dir():
            raise ValueError(f"Expected a directory at {dest.parent}")
        if dest.exists() or dest.is_symlink():
            print("keep  ", relative)
            continue
        files.append((source, dest))
    for source, dest in files:
        print("create" if apply else "would create", dest.relative_to(root))
        if apply:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("x", encoding="utf-8") as handle:
                text = source.read_text(encoding="utf-8").replace("{{project}}", project)
                handle.write(text.replace("{{decisions}}", decisions))
    if not apply:
        print("Preview only. Add --apply to create missing files.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor", help="check the local Mac setup")
    starter = commands.add_parser("seed", help="preview Markdown starters for a Git checkout")
    starter.add_argument("root", type=Path)
    starter.add_argument("project", help="inbox name without .md, e.g. 'My App'")
    starter.add_argument("--base", help="additional mainline branch to protect, e.g. develop")
    starter.add_argument("--skip-decisions", action="store_true",
                         help="use a living spec instead of creating docs/decisions.md")
    starter.add_argument("--apply", action="store_true", help="create missing files")
    args = parser.parse_args()
    if args.command == "doctor":
        return doctor()
    try:
        return seed(args.root, args.project, args.apply, args.base, args.skip_decisions)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
