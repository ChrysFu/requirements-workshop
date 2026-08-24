# Installation and compatibility

Requirements Workshop is one portable Agent Skill distributed through a Codex plugin. The source of truth is:

```text
plugins/requirements-workshop/skills/requirements-workshop/
```

That directory contains `SKILL.md` and its progressively loaded `references/`. The Codex manifest and marketplace metadata wrap the same directory; there is no separate prompt fork.

## Codex plugin installation

This is the primary and fully tested distribution path:

```sh
git clone https://github.com/ChrysFu/requirements-workshop.git
cd requirements-workshop
codex plugin marketplace add "$PWD"
codex plugin add requirements-workshop@requirements-workshop-marketplace
```

Start a new Codex task after installation.

## Generic Agent Skills installation

The Agent Skills specification defines the contents of a Skill but does not require every client to use the same discovery directory. `.agents/skills/` is the cross-client convention recommended by its client implementation guide.

Clone this repository, then install at user scope:

```sh
python3 scripts/install_skill.py --scope user
```

This copies the Skill to:

```text
~/.agents/skills/requirements-workshop/
```

Install into a specific project instead:

```sh
python3 scripts/install_skill.py --scope project --project-root /path/to/project
```

Or choose an explicit client-specific destination:

```sh
python3 scripts/install_skill.py --target /path/to/client/skills/requirements-workshop
```

The installer intentionally refuses to overwrite an existing directory. This protects local edits and avoids silently replacing a user-installed version. Remove or relocate the old installation yourself after reviewing it, then run the installer again.

## Compatibility matrix

| Client type | Core workflow | Install route | Known differences |
|---|---|---|---|
| Codex Desktop / CLI | Full | Codex marketplace commands above | Explicit invocation is `$requirements-workshop:requirements-workshop`; plugin metadata and natural-language activation are available. |
| Agent Skills client scanning `.agents/skills/` | Expected full conversational workflow | `install_skill.py --scope user` or `--scope project` | Skill namespace, UI presentation, and automatic activation depend on the client. |
| Claude Code and compatible clients | Core workflow is portable | Use `.agents/skills/` when supported, or pass the client's documented Skill directory with `--target` | Codex marketplace metadata is ignored; invocation syntax may differ. |
| Cursor and other IDE agents with Agent Skills support | Core workflow is portable | Prefer `.agents/skills/` or the client's documented directory | Multi-turn context retention and Skill discovery behavior are client-owned. |
| Agents without `SKILL.md` support | Manual adaptation only | None | Copying the file is not enough; activation, context persistence, and confirmation gating must be reimplemented. |

"Expected" means the files conform to the open Agent Skills format. This repository continuously tests Codex installation; it does not claim end-to-end certification for every third-party client release.

## Portable metadata

The Skill declares:

- `name` and activation-oriented `description`;
- MIT `license`;
- author, semantic version, and conversational compatibility requirements in `metadata`.

The open Agent Skills format also defines an optional top-level `compatibility` field. The current Codex Skill validator does not accept that field, so this project records the same information as `metadata.compatibility`, which both schemas permit, and keeps the detailed matrix in this document.

No `allowed-tools` restriction is declared because the discovery conversation itself needs no tool, while the user's original downstream task may legitimately require tools chosen by the host agent.

## Validation

From the repository root:

```sh
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 scripts/evaluate_examples.py
```

The first command checks metadata, marketplace resolution, installation behavior, protocol rules, and negative cases. The second prints a direct transcript-by-transcript protocol report.
