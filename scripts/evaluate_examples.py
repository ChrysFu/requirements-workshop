#!/usr/bin/env python3
"""Validate example transcripts against the Requirements Workshop protocol."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
ROUND_HEADING = re.compile(r"^## 第 (\d+) 轮/共 (\d+) 轮：.+$", re.MULTILINE)
QUESTION = re.compile(r"^\d+\.\s+\S", re.MULTILINE)
REQUIRED_CONFIRMATION_LABELS = (
    "Confirmed requirements:",
    "Excluded scope:",
    "Acceptance criteria:",
    "Open questions:",
)


@dataclass(frozen=True)
class Round:
    number: int
    total: int
    body: str


def split_rounds(text: str) -> list[Round]:
    matches = list(ROUND_HEADING.finditer(text))
    rounds: list[Round] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        rounds.append(Round(int(match.group(1)), int(match.group(2)), text[match.end() : end]))
    return rounds


def evaluate(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rounds = split_rounds(text)
    errors: list[str] = []

    if not rounds:
        return ["contains no numbered workshop rounds"]

    totals = {item.total for item in rounds}
    if len(totals) != 1:
        errors.append("uses an inconsistent total across round headings")
    else:
        expected_total = totals.pop()
        expected_numbers = list(range(1, expected_total + 1))
        actual_numbers = [item.number for item in rounds]
        if actual_numbers != expected_numbers:
            errors.append(
                f"round sequence is {actual_numbers}, expected {expected_numbers}"
            )

    for item in rounds:
        if not QUESTION.search(item.body):
            errors.append(f"round {item.number} contains no numbered question")
        if "其他（请说明）" not in item.body:
            errors.append(f"round {item.number} has no custom option")
        if "可直接回复：" not in item.body:
            errors.append(f"round {item.number} has no compact reply instruction")
        if item.number > 1 and "Confirmed so far:" not in item.body:
            errors.append(f"round {item.number} is missing 'Confirmed so far:'")

    # Earlier drafts and later comparison tables are not the final decision.
    sections = re.split(r"^##[ \t]+Confirmation[ \t]*$", rounds[-1].body, flags=re.MULTILINE)
    if len(sections) == 1:
        errors.append("has no final Confirmation section")
        return errors
    confirmation = re.split(r"^#{1,2}[ \t]+", sections[-1], maxsplit=1, flags=re.MULTILINE)[0]
    if "基本需求已确认完毕。" not in confirmation:
        errors.append("has no basic-requirements-complete signal")
    if "请确认是否还有需要补充的需求？" not in confirmation:
        errors.append("has no additions prompt")
    for label in REQUIRED_CONFIRMATION_LABELS:
        if label not in confirmation:
            errors.append(f"final confirmation is missing '{label}'")

    return errors


def default_examples() -> list[Path]:
    return sorted((REPO_ROOT / "examples").glob("*.md"))


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate Requirements Workshop Markdown examples."
    )
    parser.add_argument("paths", nargs="*", type=Path, help="Example Markdown files")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    paths = args.paths or default_examples()
    if not paths:
        print("ERROR: no example Markdown files found")
        return 2

    failures = 0
    for path in paths:
        if not path.is_file():
            print(f"FAIL {path}: file does not exist")
            failures += 1
            continue
        errors = evaluate(path)
        if errors:
            failures += 1
            for error in errors:
                print(f"FAIL {path}: {error}")
        else:
            print(f"PASS {path}")

    if failures:
        print(f"{failures} example(s) failed")
        return 1
    print(f"{len(paths)} example(s) passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
