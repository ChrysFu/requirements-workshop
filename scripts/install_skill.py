#!/usr/bin/env python3
"""Install Requirements Workshop using the cross-client Agent Skills layout."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE = (
    REPO_ROOT
    / "plugins"
    / "requirements-workshop"
    / "skills"
    / "requirements-workshop"
)
SKILL_NAME = "requirements-workshop"


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install Requirements Workshop into an Agent Skills directory."
    )
    parser.add_argument(
        "--scope",
        choices=("user", "project"),
        default="user",
        help="Install under ~/.agents/skills or a project's .agents/skills.",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path.cwd(),
        help="Project root used with --scope project (default: current directory).",
    )
    parser.add_argument(
        "--target",
        type=Path,
        help="Explicit destination directory; overrides --scope and --project-root.",
    )
    return parser.parse_args(argv)


def destination_for(args: argparse.Namespace) -> Path:
    if args.target is not None:
        return args.target.expanduser().resolve()
    if args.scope == "project":
        root = args.project_root.expanduser().resolve()
    else:
        root = Path.home()
    return root / ".agents" / "skills" / SKILL_NAME


def install(destination: Path) -> None:
    if not SOURCE.is_dir():
        raise RuntimeError(f"source Skill is missing: {SOURCE}")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(
            f"destination already exists; preserved without changes: {destination}"
        )

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, destination)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    destination = destination_for(args)
    try:
        install(destination)
    except (FileExistsError, RuntimeError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Installed {SKILL_NAME} to {destination}")
    print("Start a new agent session so the Skill can be discovered.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
