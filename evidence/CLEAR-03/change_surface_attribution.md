# CLEAR-03 · PR 改动面归属说明（PR 正文自述与 diff 事实的对账）

> 目的：消除「PR 正文自述」与 `gh pr diff` 实际改动面之间的矛盾。本文件是**证据层**文件，
> 本身不改变任何候选代码，只是把「谁改了什么、为什么改」逐条落到可核对的 commit 上。

## 1. PR 正文口径修订（以本文件为准，覆盖旧正文表述）

旧正文写「本 PR 只含证据与裁定文档：`evidence/CLEAR-03/`（首次提交时点 26 份；**本轮实测 29 个文件**）—— **未改任何规范正文**，
未合并任何历史 PR，未改 main/下游仓/生产/名册/台账/CI 生效配置」。

**该表述与本 PR 的实际 diff 不一致，属事实错误，现予更正。** 实际改动面（`gh api pulls/18/files`
共 **55** 个文件，含本归属说明文件自身；计数以 `gh api repos/bog5d/grill-to-spec/pulls/18 --jq .changed_files`
与 `git diff --shortstat 1e704153..<head>` 双回读为准 —— **55**（较上一候选 `88a885f…`
新增 `evidence/CLEAR-03/tests/check_evidence_counts.py` 一个文件）由三类组成，逐类归属如下。

<!-- CLEAR-03-EVIDENCE-COUNT: 29 -->

> ★ **计数哨兵（机器可读）**：本文件用同一枚哨兵登记"证据集规模"（本轮实测 = 29），
> 证据层自检脚本 `tests/check_evidence_counts.py` 只认这枚哨兵 ⇒ 不会再把**历史 RUN 的旧计数**
> 误判为现状漂移（实测：旧版正则把 RUN C 的「证据产物 27 文件」当现状 ⇒ 假 FAIL）。
> ★ **PR 改动面计数 55 不硬编码 head SHA**：本 PR 每推一次新提交 head 就变 ⇒
> 任何"某轮 head = <SHA>"的硬编码必然陈旧（此前第 4/6/7/8 轮复核的同类缺陷根因；
> **第 12 轮独立复核后进一步收口：仓内一律不写 now-tense 的 head 绑定**，见 `report.md`「第 12 轮独立复核返修」段）。
> 计数口径固定为 `git diff --name-only 1e704153..HEAD` 的行数：**只要不新增/删除文件就恒为 55**，
> 由自检脚本判据 2 每次机械复算；head SHA 本身以
> `gh api repos/bog5d/grill-to-spec/pulls/18 -q .head.sha` 实时回读为准（**GitHub 侧**：PR#18 正文与需求 Issue#19 保留 now-tense 绑定，仓内只写历史语境）。


### 1.1 规范正文与配套脚本/测试（继承自本仓既有 PR 链，非本专项新写）

| 改动文件 | 来源 commit | 来源 PR | 说明 |
|---|---|---|---|
| `DMYZ.md` / `GCCSEG.md` / `HARNESS.md` / `README.md` / `SCP-v3.8.md` / `START_HERE.md` / `VERSION.md` / `docs/AI_CAPABILITY_ROUTING.md` / `docs/CONSTRUCTION_INSTRUCTION.md` / `docs/DMYZ_ENGINEERING.md` / `docs/ADOPTION.md` / `docs/BLACKBOX_SEALING.md` / `docs/GOAL_INVARIANT_INHERITANCE.md` / `docs/GOAL_LOCK_V1.md` / `docs/INCIDENT-20261207-ARCHITECTURE-GOAL-DRIFT.md` / `docs/ISSUE-14-RECONCILIATION.md` / `docs/MODEL_CAPABILITY_PRESERVATION.md` | `0ea322569ee7`（PR#16 集成） / `1bf4def2e05f`（PR#17 集成） / `4c68dc5c2883`（PR#15 冲突解为条款并集） | #16 / #17 / #15 | 这些是本仓**既有开放 PR 的内容**，本专项按任务书「继承裁定」要求把它们**集成到候选分支**做等价性验证，**不是新写规范**。 |
| `scripts/check_goal_invariants.py` / `scripts/check_goal_lock.py` | `0ea322569ee7` / `1bf4def2e05f` | #16 / #17 | 同上：随父 PR 集成。**`scripts/check_gccseg.py` 不在此列**（见 §1.3）。 |
| `tests/test_goal_lock.py` / `tests/test_check_gccseg.py` | `0ea322569ee7` / `1bf4def2e05f` | #16 / #17 | 同上：随父 PR 集成。 |
| `templates/ACCEPTANCE.md` | `58c57f6b`（PR#15）→ `0ea322569ee7`（PR#16 集成）→ `4c68dc5c2883`（PR#15 冲突解为条款并集，再次改写） | #15 / #16 | 随父 PR 集成，**但最终内容以 `4c68dc5` 为准**：实测 blob 链 main=`68e65ce2` → PR#15=`2d0f6ea0` → PR#16/17 集成=`19b917aa` → head=`f52b3d64`；`pulls/15/files` 与 `pulls/16/files` 均含该路径、`pulls/17/files` 不含 ⇒ **PR#15 与 PR#16 都改过它，且 `4c68dc5` 二次改写**，不可只记到 #16/#17。 |
| `templates/GOAL_LOCK_CONTRACT.md` | `1bf4def2e05f` | #17 | 同上：随父 PR 集成（`pulls/17/files` 含该路径）。 |
| `.github/workflows/scp-harness-gate.yml`（+5/−2） | `1bf4def2e05f` | #17 | 随父 PR 集成。**本专项未新增任何 CI 规则**，但该文件确实在本 PR 的改动面内 ⇒ 旧正文「未改 CI 生效配置」表述不成立，此处更正。 |

### 1.2 本专项自身新增（仅证据层 + 本专项自撰的 1 个 commit）

| 改动 | commit | 说明 |
|---|---|---|
| `evidence/CLEAR-03/**`（**本轮实测 29 个文件**；首次提交时点为 26 份原始证据 + 后续逐轮修订新增说明文件与自检脚本） | `be9bb3867a14` 及本 PR 后续 evidence 修订 commit | 本专项唯一自撰内容：存量盘点、继承裁定、下游引用取证、测试日志、安全门禁日志、计数自检脚本。 |

### 1.3 本专项自撰的 1 个非证据改动

| 改动 | commit | 说明 |
|---|---|---|
| `SPEC_LIFECYCLE.md`（+14/−0） | `96af2f63e7af` | 集成后发现 `SPEC_LIFECYCLE.md` 引用了随父 PR 一并集成、但入口文档未指向的伴随检查器 ⇒ 本专项补了这条**指针缺口**。 |
| `scripts/check_gccseg.py`（+8/−1） | `96af2f63e7af` | 同上：让 `check_gccseg.py` 自身也指向伴随检查器（docstring 扩写为多行含原句）。 |

★ **归属更正（2026-12-24 司仓，经独立复核席坐实）**：本专项上一版归属表把 `SPEC_LIFECYCLE.md` 与
`scripts/check_gccseg.py` 列为「继承自 PR#15/#16/#17」，**该归属错误**。实测（`git rev-parse <sha>:<path>`）：
`SPEC_LIFECYCLE.md` 的 blob 在 `1e704153`(main) / `58c57f6b` / `c465ff3d` / `24490114` / `4c68dc5`
五个提交上**均等于 main 的 `2dabe1b8`**，直到 `96af2f63` 才变为 `5a9dbc0f`；
`scripts/check_gccseg.py` 同理（`af715407` → `57de1b4e`）。
且 `gh api pulls/15|16|17/files` 中**不含** `SPEC_LIFECYCLE.md`（PR#16 只含 `tests/test_check_gccseg.py`）。
⇒ 这两个文件是**本专项自撰**，不是父 PR 继承。

## 2. 「未合并 / 未生效」口径（这部分原文成立，继续有效）

- 本 PR **未合并任何 PR**（`gh api pulls/18/merged` = false）。
- 本 PR **未改动 `main`**（`main` head 仍为 `1e7041534d2d4d258ea859ba6bd8c5664e29137a`）。
- 本 PR **未改动下游仓 / 生产 / 名册 / 台账**。
- 集成进来的 PR#15/#16/#17 内容**仍是候选，未生效**：任务书 forbidden_scope 明确「禁止合并 PR」
  「禁止把未合并的规范候选冒充现行规范」。

## 3. 事实速查（复核可原样复跑）

```bash
# 本 PR 全部改动文件（权威）
gh api repos/bog5d/grill-to-spec/pulls/18/files --paginate -q '.[] | "\(.status) +\(.additions)/-\(.deletions) \(.filename)"'

# 本 PR 全部提交及其作者时间（用于区分「父 PR 集成提交」与「本专项自撰提交」）
gh api repos/bog5d/grill-to-spec/pulls/18/commits --paginate \
  -q '.[] | "\(.sha) \(.commit.author.date) \(.commit.message|split("\n")[0])"'

# main 仍是基线（未生效）
gh api repos/bog5d/grill-to-spec/commits/main -q .sha
```
