<a id="readme-top"></a>

<div align="center">

# Requirements Workshop

**Turn ambiguous requests into user-confirmed delivery boundaries before an agent starts building.**

<img src="assets/readme/requirements-workshop-banner.svg" alt="Requirements Workshop: clarify, confirm, then build" width="100%" />

[![CI](https://img.shields.io/github/actions/workflow/status/ChrysFu/requirements-workshop/ci.yml?branch=main&style=flat)](https://github.com/ChrysFu/requirements-workshop/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/ChrysFu/requirements-workshop?style=flat)](https://github.com/ChrysFu/requirements-workshop/releases)
[![License](https://img.shields.io/github/license/ChrysFu/requirements-workshop?style=flat)](LICENSE)
[![Language](https://img.shields.io/github/languages/top/ChrysFu/requirements-workshop?style=flat)](https://github.com/ChrysFu/requirements-workshop/search?l=Python)
[![Stars](https://img.shields.io/github/stars/ChrysFu/requirements-workshop?style=flat)](https://github.com/ChrysFu/requirements-workshop/stargazers)

</div>

<div align="right"><a href="#简体中文">简体中文</a> | <a href="#english">English</a></div>

---

<a id="简体中文"></a>

## 简体中文

<details>
<summary>目录</summary>

- [为什么需要它](#zh-why)
- [0.5 版本改进](#zh-features)
- [工作方式](#zh-workflow)
- [安装](#zh-installation)
- [调用与回答](#zh-usage)
- [可选输出](#zh-outputs)
- [示例与调研](#zh-evidence)
- [验证](#zh-validation)
- [兼容性](#zh-compatibility)
- [许可证](#zh-license)

</details>

<a id="zh-why"></a>

### 为什么需要它

`Requirements Workshop` 是一个通过 Codex 插件分发、同时符合通用 Agent Skills 格式的 Skill。它在规划或实现前，通过短而自适应的多轮问题，确认会实质影响交付的用户、目标、范围、数据、权限、集成、约束和验收标准。

它针对一个常见问题：**实现假设悄悄变成产品决定**。Skill 将已确认决定、排除项、假设、风险和开放问题分开记录，并在开始工作前要求用户明确确认。

适合以下场景：

- 从模糊想法定义新产品、应用、工作流或 Skill；
- 修改已有功能，同时避免范围扩散到无关模块；
- 确定外部集成的账号、权限、刷新、失败和合规边界；
- 将模糊的成功描述转换为可观察的验收标准。

<a id="zh-features"></a>

### 0.5 版本改进

| 能力 | 行为 |
|---|---|
| 高价值问题排序 | 按 `影响 × 不确定性` 排序相关未知项；低价值未知项记录为明确假设或风险，不占用问答轮次。 |
| 自适应深度 | 多数讨论使用 3-5 轮；范围已经明确的任务可在 1-2 轮完成，但最终批准门不会省略。 |
| 决策完整性 | `Confirmed so far` 现在明确区分已确认决定、排除项、假设、冲突、风险与开放问题。 |
| 简洁交互 | 保留题号、`A/B/C...` 选项、明确的多选支持、自定义输入，以及 `1B，2D` 形式的快速回复。 |
| 可选决策记录 | 用户明确要求后，才会生成精简的需求确认快照。 |
| 跨 Agent 安装 | 标准 Agent Skills 元数据和安全安装器支持通用 `.agents/skills/` 目录。 |
| 可执行质量检查 | 自动检查示例中的轮次顺序、累计确认、回答提示和最终确认问题。 |

<a id="zh-workflow"></a>

### 工作方式

```text
模糊请求
  -> 只扫描相关需求维度
  -> 按影响 × 不确定性排序关键未知项
  -> 用简洁回复完成自适应聚焦问答
  -> 维护 Confirmed so far、假设与冲突记录
  -> 汇总范围、排除项、验收标准和风险
  -> 询问补充并获得明确确认
  -> 回到用户原先授权的任务
```

每批问题使用 `第 x 轮/共 y 轮：主题`。达到预计轮数不代表可以开始实现，流程必须先询问：

```text
基本需求已确认完毕。请确认是否还有需要补充的需求？
```

完整的覆盖模型见 [`coverage-model.md`](plugins/requirements-workshop/skills/requirements-workshop/references/coverage-model.md)。

<a id="zh-installation"></a>

### 安装

#### Codex 插件，推荐方式

```sh
git clone https://github.com/ChrysFu/requirements-workshop.git
cd requirements-workshop
codex plugin marketplace add "$PWD"
codex plugin add requirements-workshop@requirements-workshop-marketplace
```

安装后新建一个 Codex 任务，使 Skill 被加载。

#### 通用 Agent Skills 客户端

安装到跨客户端用户目录：

```sh
python3 scripts/install_skill.py --scope user
```

或只安装到一个项目：

```sh
python3 scripts/install_skill.py --scope project --project-root /path/to/project
```

安装器会将规范 Skill 和 references 复制到 `.agents/skills/requirements-workshop`，并拒绝覆盖已有目录。指定客户端目录和平台差异见[安装与兼容性说明](docs/compatibility.md)。

<a id="zh-usage"></a>

### 调用与回答

Codex 显式调用：

```text
$requirements-workshop:requirements-workshop 帮我梳理一个 AI 求职工作台的需求。
```

自然语言调用：

```text
使用 requirements-workshop，在实现前帮我梳理一个 YouTube 内容索引 Skill 的需求。
```

无需复制问题，直接回复：

```text
1B，2D，3A
1E：我希望按频道分别设置刷新频率。
2BC
```

允许组合选择时，问题会明确标记 `可多选`；每组选择始终保留自定义输入。

**有一道题没听懂时**，可以直接回复：“1A，2B，第 3 题的‘历史回填’是什么意思？”下一条回复会先换成日常说法，结合你的场景举例：

> 比如今天启用插件，以后的新对话都会自动整理。第 3 题问的是：上个月的旧对话也要一起整理吗？

前两题的答案会保留。即使到了最后一轮，也会沿用原轮次和题号，只追问尚未确定的选择。

<a id="zh-outputs"></a>

### 可选输出

默认输出是经过确认的对话，而不是文件。

| 输出 | 生成条件 | 用途 |
|---|---|---|
| 需求确认快照 | 需求确认后，用户明确要求 | 带编号的精简决策记录，包含范围、排除项、验收标准、假设、风险和开放问题 |
| PRD | 需求确认后，用户明确要求 PRD | 包含摘要、联系人、背景、目标、市场细分、价值主张、解决方案和发布计划的完整产品文档 |

两类文件都不会自动生成。确认快照不会替代 PRD，明确要求 PRD 后也不会重新开启泛泛的需求访谈。

<a id="zh-evidence"></a>

### 示例与调研

| 场景 | 完整对话 | 最终确认边界 |
|---|---|---|
| 新应用 | [AI 求职工作台](examples/new-app.md) | 用户、来源、存储、AI 确认点、验收标准和排除项 |
| 已有功能 | [知识库共享](examples/existing-feature.md) | 邀请对象、角色、验证、撤销和迁移 |
| 外部集成 | [YouTube 内容索引](examples/external-integration.md) | 登录前后能力、刷新、去重、失败与合规边界 |

0.5 版本基于 8 个活跃项目的一手资料调研：GitHub Spec Kit、OpenSpec、BMAD、Superpowers、Agent OS、Claude Code Spec Workflow、Anthropic Skills 和 Agent Skills 规范。查看[项目对比、来源链接与采纳决策](docs/research-2026-08.md)。该内容属于仓库级对比调研，不是效率基准测试。

<a id="zh-validation"></a>

### 验证

**维护约定：** 每次修改 Skill 时，同步更新本 README 的中英文说明和相关示例。核对文档与实际行为后，将 Skill 和 README 一起提交到 GitHub。

```sh
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 scripts/evaluate_examples.py
```

示例校验器仅从最后一轮后的 Confirmation 章节读取确认字段，避免把讨论草稿当成最终决定。标准库测试覆盖交互协议、负向用例、跨 Agent 安装器、元数据、Marketplace 解析、文档证据和完整示例。CI 在 Python 3.11 与 3.12 上执行。项目的[指标手册](docs/metrics.md)在不向 Skill 加入分析代码的前提下定义采用指标。

<a id="zh-compatibility"></a>

### 兼容性

Codex Marketplace 是持续执行端到端验证的主要安装方式。核心目录符合开放 Agent Skills 格式，可安装到兼容客户端的 `.agents/skills/`。Skill 命名空间、自动触发和上下文保留由宿主客户端决定，详见[兼容性矩阵](docs/compatibility.md)。

Codex 当前没有公开的插件清单字段可定义全局快捷键或自定义 `/` 命令，因此本项目使用 Skill 标识和自然语言触发。

版本历史见 [CHANGELOG.md](CHANGELOG.md)。

<a id="zh-license"></a>

### 许可证

Copyright (c) 2026 Cherys。项目采用 [MIT License](LICENSE)。

<p align="right"><a href="#readme-top">返回顶部</a></p>

---

<a id="english"></a>

## English

<details>
<summary>Table of Contents</summary>

- [Why it exists](#en-why)
- [What changed in 0.5](#en-features)
- [How it works](#en-workflow)
- [Installation](#en-installation)
- [Invocation and replies](#en-usage)
- [Optional outputs](#en-outputs)
- [Examples and research](#en-evidence)
- [Validation](#en-validation)
- [Compatibility](#en-compatibility)
- [License](#en-license)

</details>

<a id="en-why"></a>

### Why it exists

`Requirements Workshop` is a portable Agent Skill distributed as a Codex plugin. Before planning or implementation, it uses short, adaptive question rounds to confirm the user, outcome, scope, data, permissions, integrations, constraints, and acceptance criteria that can materially change delivery.

It addresses a common failure mode: **implementation assumptions quietly becoming product decisions**. The Skill keeps confirmed decisions, exclusions, assumptions, risks, and open questions separate, then requires an explicit user confirmation before work begins.

Use it to:

- define a new product, application, workflow, or Skill from a broad idea;
- change an existing feature without expanding into unrelated modules;
- establish account, permission, refresh, failure, and compliance boundaries for an integration;
- turn vague success language into observable acceptance criteria.

<a id="en-features"></a>

### What changed in 0.5

| Capability | Behavior |
|---|---|
| Material-question ranking | Relevant unknowns are ranked by `impact x uncertainty`; low-value unknowns become declared assumptions or risks instead of consuming a round. |
| Adaptive depth | Most workshops use 3-5 rounds; already narrow requests can finish in 1-2 without removing the final approval gate. |
| Decision integrity | `Confirmed so far` now distinguishes confirmed decisions, exclusions, assumptions, conflicts, risks, and open questions. |
| Compact interaction | Questions keep numbered `A/B/C...` choices, explicit multi-select support, custom answers, and replies such as `1B, 2D`. |
| Optional decision record | A compact confirmation snapshot can be created after confirmation, but only when the user explicitly asks. |
| Cross-agent installation | Standard Agent Skills metadata and a safe installer support the shared `.agents/skills/` convention. |
| Executable quality checks | Example transcripts are evaluated for round order, cumulative confirmation, reply instructions, and the final confirmation prompt. |

<a id="en-workflow"></a>

### How it works

```text
Ambiguous request
  -> scan only relevant requirement dimensions
  -> rank material unknowns by impact x uncertainty
  -> run adaptive focused rounds with compact replies
  -> maintain Confirmed so far + assumptions + conflicts
  -> summarize scope, exclusions, acceptance, and risks
  -> ask for additions and explicit confirmation
  -> return to the originally authorized task
```

Every question batch uses `第 x 轮/共 y 轮：topic`. Reaching the estimated total never authorizes implementation. The flow first says:

```text
基本需求已确认完毕。请确认是否还有需要补充的需求？
```

The coverage model is documented in [`coverage-model.md`](plugins/requirements-workshop/skills/requirements-workshop/references/coverage-model.md).

<a id="en-installation"></a>

### Installation

#### Codex plugin, recommended

```sh
git clone https://github.com/ChrysFu/requirements-workshop.git
cd requirements-workshop
codex plugin marketplace add "$PWD"
codex plugin add requirements-workshop@requirements-workshop-marketplace
```

Start a new Codex task after installation so the Skill is loaded.

#### Generic Agent Skills client

Install to the cross-client user directory:

```sh
python3 scripts/install_skill.py --scope user
```

Or install for one project:

```sh
python3 scripts/install_skill.py --scope project --project-root /path/to/project
```

The installer copies the canonical Skill and references to `.agents/skills/requirements-workshop` and refuses to overwrite an existing directory. See [installation and compatibility](docs/compatibility.md) for explicit destinations and client differences.

<a id="en-usage"></a>

### Invocation and replies

Explicit Codex invocation:

```text
$requirements-workshop:requirements-workshop Help me define an AI job-search workbench.
```

Natural-language invocation:

```text
Use requirements-workshop to clarify a YouTube indexing Skill before implementation.
```

Reply without repeating the questions:

```text
1B, 2D, 3A
1E: Use a separate refresh schedule for each channel.
2BC
```

The Skill marks a question `可多选` when combined choices such as `2BC` are valid. Every option list ends with a custom answer.

**If a question is unclear**, reply with something like “1A, 2B. What does ‘historical backfill’ mean in question 3?” The next reply starts with a plain-language example from your situation:

> Suppose you enable the plugin today. It will organize new conversations automatically. Question 3 asks whether to include last month’s conversations too.

Your first two answers carry over. Even in the final round, the workshop keeps the round and question numbers and asks only about the unresolved choice.

<a id="en-outputs"></a>

### Optional outputs

The default output is the confirmed conversation, not a file.

| Output | Created when | Purpose |
|---|---|---|
| Confirmation snapshot | The user explicitly requests it after confirmation | Compact decision record with IDs, included/excluded scope, acceptance criteria, assumptions, risks, and open questions |
| PRD | The user explicitly requests a PRD after confirmation | Broader product document with Summary, Contacts, Background, Objective, Market Segment(s), Value Proposition(s), Solution, and Release |

Neither file is generated automatically. A snapshot does not replace a PRD, and a PRD request does not restart generic discovery.

<a id="en-evidence"></a>

### Examples and research

| Scenario | Complete transcript | Confirmed boundary |
|---|---|---|
| New application | [AI job-search workbench](examples/new-app.md) | Users, sources, storage, AI consent, acceptance, exclusions |
| Existing feature | [Knowledge-base sharing](examples/existing-feature.md) | Invitees, roles, verification, revocation, migration |
| External integration | [YouTube indexing](examples/external-integration.md) | Connected/disconnected access, refresh, deduplication, failures, compliance |

Version 0.5 draws on a source-linked review of eight active projects: GitHub Spec Kit, OpenSpec, BMAD, Superpowers, Agent OS, Claude Code Spec Workflow, Anthropic Skills, and the Agent Skills specification. Read the [landscape review and adoption decisions](docs/research-2026-08.md). It is a comparative repository review, not a productivity benchmark.

<a id="en-validation"></a>

### Validation

**Maintenance policy:** Update both language sections of this README and any affected examples with every Skill change. Verify the documented behavior, then commit the Skill and README together on GitHub.

```sh
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 scripts/evaluate_examples.py
```

The example validator checks confirmation fields only in the final Confirmation section after the last round, so earlier drafts cannot satisfy them. The standard-library suite checks the interaction contract, negative cases, portable installer, metadata, marketplace resolution, documentation evidence, and complete example transcripts. CI runs on Python 3.11 and 3.12. The [measurement plan](docs/metrics.md) defines adoption metrics without adding analytics to the Skill.

<a id="en-compatibility"></a>

### Compatibility

Codex marketplace installation is the continuously tested path. The core folder follows the open Agent Skills format and can be installed into `.agents/skills/` for compatible clients. Host-specific namespaces, automatic activation, and context retention remain client behavior; see the [compatibility matrix](docs/compatibility.md).

Codex currently exposes no documented plugin manifest field for a global keybinding or custom `/` command, so this project uses the Skill identifier and natural-language activation.

See [CHANGELOG.md](CHANGELOG.md) for version history.

<a id="en-license"></a>

### License

Copyright (c) 2026 Cherys. Released under the [MIT License](LICENSE).

<p align="right"><a href="#readme-top">Back to top</a></p>
