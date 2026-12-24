"""Verify the Requirements Workshop interaction contract.

This intentionally uses only the Python standard library so anyone cloning the
plugin can confirm that the documented discussion protocol remains intact.
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).parents[1]
PLUGIN_ROOT = REPO_ROOT / "plugins" / "requirements-workshop"
SKILL_PATH = PLUGIN_ROOT / "skills" / "requirements-workshop" / "SKILL.md"
MANIFEST_PATH = PLUGIN_ROOT / ".codex-plugin" / "plugin.json"
MARKETPLACE_PATH = REPO_ROOT / ".agents" / "plugins" / "marketplace.json"
README_PATH = REPO_ROOT / "README.md"
EVALUATOR_PATH = REPO_ROOT / "scripts" / "evaluate_examples.py"
INSTALLER_PATH = REPO_ROOT / "scripts" / "install_skill.py"


class RequirementsWorkshopProtocolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill = SKILL_PATH.read_text(encoding="utf-8")

    def test_requires_numbered_rounds_and_compact_replies(self) -> None:
        self.assertIn("第 x 轮/共 y 轮", self.skill)
        self.assertIn("1B, 2D", self.skill)
        self.assertIn("1E: <custom answer>", self.skill)

    def test_requires_option_and_confirmation_protocol(self) -> None:
        self.assertIn("其他（请说明）", self.skill)
        self.assertIn("Confirmed so far", self.skill)
        self.assertIn("基本需求已确认完毕。请确认是否还有需要补充的需求？", self.skill)

    def test_prevents_implementation_before_confirmation(self) -> None:
        self.assertIn("Do not begin implementation until", self.skill)

    def test_returns_to_the_authorized_task_without_a_prd(self) -> None:
        self.assertIn("start the originally requested planning or implementation output", self.skill)
        self.assertIn("Generate a PRD only when the user explicitly requests one", self.skill)
        self.assertIn("PRD-[product-name].md", self.skill)

    def test_prioritizes_material_unknowns_and_tracks_assumptions(self) -> None:
        self.assertIn("impact x uncertainty", self.skill.lower())
        self.assertIn("assumption", self.skill.lower())
        self.assertIn("conflict", self.skill.lower())

    def test_confirmation_snapshot_is_explicit_and_optional(self) -> None:
        self.assertIn("confirmation snapshot", self.skill.lower())
        self.assertIn("only when the user explicitly requests", self.skill)
        self.assertIn("references/confirmation-snapshot.md", self.skill)


class RepositoryStructureTests(unittest.TestCase):
    def test_plugin_manifest_has_release_metadata(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(manifest["author"]["name"], "Cherys")
        self.assertNotEqual(manifest["interface"]["developerName"], "Local developer")
        self.assertEqual(manifest["license"], "MIT")
        self.assertEqual(manifest["version"], "0.5.0")
        self.assertEqual(manifest["repository"], "https://github.com/ChrysFu/requirements-workshop")
        self.assertIn("requirements-engineering", manifest["keywords"])

    def test_skill_uses_portable_agent_skills_metadata(self) -> None:
        skill = SKILL_PATH.read_text(encoding="utf-8")

        self.assertIn("license: MIT", skill)
        self.assertIn("compatibility:", skill)
        self.assertIn('version: "0.5.0"', skill)

    def test_marketplace_entry_resolves_to_plugin(self) -> None:
        marketplace = json.loads(MARKETPLACE_PATH.read_text(encoding="utf-8"))
        entry = next(item for item in marketplace["plugins"] if item["name"] == "requirements-workshop")
        relative_path = entry["source"]["path"].removeprefix("./")

        self.assertEqual(entry["policy"]["installation"], "AVAILABLE")
        self.assertEqual(entry["policy"]["authentication"], "ON_INSTALL")
        self.assertEqual((REPO_ROOT / relative_path).resolve(), PLUGIN_ROOT.resolve())
        self.assertTrue(MANIFEST_PATH.is_file())

    def test_repository_has_license_and_ci(self) -> None:
        self.assertTrue((REPO_ROOT / "LICENSE").is_file())
        self.assertTrue((REPO_ROOT / ".github" / "workflows" / "ci.yml").is_file())

    def test_readme_installation_is_portable(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")

        self.assertIn('codex plugin marketplace add "$PWD"', readme)
        self.assertIn(
            "codex plugin add requirements-workshop@requirements-workshop-marketplace",
            readme,
        )
        self.assertIn("https://github.com/ChrysFu/requirements-workshop.git", readme)
        self.assertNotIn("ChrysFu-FndVent", readme)
        self.assertNotIn("/Users/", readme)

    def test_repository_does_not_name_an_external_prd_skill(self) -> None:
        text_files = (
            README_PATH,
            SKILL_PATH,
            *sorted((REPO_ROOT / "docs").glob("*.md")),
            *sorted((REPO_ROOT / "examples").glob("*.md")),
        )

        for path in text_files:
            with self.subTest(path=path.relative_to(REPO_ROOT)):
                self.assertNotIn("create-prd", path.read_text(encoding="utf-8"))

    def test_examples_and_evidence_docs_exist(self) -> None:
        for relative_path in (
            "examples/new-app.md",
            "examples/existing-feature.md",
            "examples/external-integration.md",
            "docs/direct-coding-vs-workshop.md",
            "docs/text-to-app-agent-workflow.md",
            "docs/metrics.md",
            "docs/research-2026-08.md",
            "docs/compatibility.md",
            "plugins/requirements-workshop/skills/requirements-workshop/references/coverage-model.md",
            "plugins/requirements-workshop/skills/requirements-workshop/references/confirmation-snapshot.md",
        ):
            with self.subTest(relative_path=relative_path):
                self.assertTrue((REPO_ROOT / relative_path).is_file())


class ExampleEvaluatorTests(unittest.TestCase):
    def run_evaluator(self, *paths: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(EVALUATOR_PATH), *(str(path) for path in paths)],
            cwd=REPO_ROOT,
            capture_output=True,
            check=False,
            text=True,
        )

    def test_complete_examples_pass_protocol_evaluation(self) -> None:
        result = self.run_evaluator()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("3 example(s) passed", result.stdout)

    def test_draft_criteria_cannot_replace_final_criteria(self) -> None:
        source = (REPO_ROOT / "examples/new-app.md").read_text(encoding="utf-8")
        broken = source.replace("Acceptance criteria:", "Draft:", 1)
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "draft.md"
            path.write_text("- Acceptance criteria: draft only\n" + broken, encoding="utf-8")
            result = self.run_evaluator(path)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("final confirmation is missing 'Acceptance criteria:'", result.stdout)

    def test_missing_running_confirmation_is_rejected(self) -> None:
        source = (REPO_ROOT / "examples" / "new-app.md").read_text(encoding="utf-8")
        broken = source.replace("Confirmed so far:", "Progress:", 1)

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "broken.md"
            path.write_text(broken, encoding="utf-8")
            result = self.run_evaluator(path)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing 'Confirmed so far:'", result.stdout)

    def test_inconsistent_round_total_is_rejected(self) -> None:
        source = (REPO_ROOT / "examples" / "existing-feature.md").read_text(encoding="utf-8")
        broken = source.replace("第 3 轮/共 4 轮", "第 3 轮/共 5 轮", 1)

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "broken.md"
            path.write_text(broken, encoding="utf-8")
            result = self.run_evaluator(path)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("inconsistent total", result.stdout)


class PortableInstallerTests(unittest.TestCase):
    def run_installer(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(INSTALLER_PATH), *arguments],
            cwd=REPO_ROOT,
            capture_output=True,
            check=False,
            text=True,
        )

    def test_installs_skill_and_references_to_explicit_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "requirements-workshop"
            result = self.run_installer("--target", str(target))

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((target / "SKILL.md").is_file())
            self.assertTrue((target / "references" / "coverage-model.md").is_file())
            self.assertTrue(
                (target / "references" / "confirmation-snapshot.md").is_file()
            )

    def test_refuses_to_overwrite_existing_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "requirements-workshop"
            target.mkdir()
            marker = target / "user-file.txt"
            marker.write_text("preserve", encoding="utf-8")
            result = self.run_installer("--target", str(target))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("already exists", result.stderr)
            self.assertEqual(marker.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()
