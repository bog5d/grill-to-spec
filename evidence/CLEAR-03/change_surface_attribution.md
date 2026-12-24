# CLEAR-03 · PR 改动面归属说明（PR 正文自述与 diff 事实的对账）

> 目的：消除「PR 正文自述」与 `gh pr diff` 实际改动面之间的矛盾。本文件是**证据层**文件，
> 本身不改变任何候选代码，只是把「谁改了什么、为什么改」逐条落到可核对的 commit 上。

## 1. PR 正文口径修订（以本文件为准，覆盖旧正文表述）

旧正文写「本 PR 只含证据与裁定文档：`evidence/CLEAR-03/`（首次提交时点 26 份；**本轮实测 29 个文件**）—— **未改任何规范正文**，
未合并任何历史 PR，未改 main/下游仓/生产/名册/台账/CI 生效配置」。

**该表述与本 PR 的实际 diff 不一致，属事实错误，现予更正。** 实际改动面（`gh api pulls/18/files`
共 **54** 个文件，含本归属说明文件自身；计数以 `gh api repos/bog5d/grill-to-spec/pulls/18 --jq .changed_files`
与 `git diff --shortstat 1e704153..<head>` 双回读为准 —— **54**（较上一候选的 55 少 1 个：受保护路径
`.github/workflows/scp-harness-gate.yml` 已由本轮**隔离**还原为基线内容、移出本 PR 改动面，见 §4）
由三类组成，逐类归属如下。

<!-- CLEAR-03-EVIDENCE-COUNT: 29 -->

> ★ **计数哨兵（机器可读）**：本文件用同一枚哨兵登记"证据集规模"（本轮实测 = 29），
> 证据层自检脚本 `tests/check_evidence_counts.py` 只认这枚哨兵 ⇒ 不会再把**历史 RUN 的旧计数**
> 误判为现状漂移（实测：旧版正则把 RUN C 的「证据产物 27 文件」当现状 ⇒ 假 FAIL）。
> ★ **PR 改动面计数 54 不硬编码 head SHA**：本 PR 每推一次新提交 head 就变 ⇒
> 任何"某轮 head = <SHA>"的硬编码必然陈旧（此前第 4/6/7/8 轮复核的同类缺陷根因；
> **第 12 轮独立复核后进一步收口：仓内一律不写 now-tense 的 head 绑定**，见 `report.md`「第 12 轮独立复核返修」段）。
> 计数口径固定为 `git diff --name-only 1e704153..HEAD` 的行数：**只要不新增/删除文件就恒为 54**，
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
| ~~`.github/workflows/scp-harness-gate.yml`（+5/−2）~~ | `1bf4def2e05f` | #17 | **已由本轮隔离移出本 PR 的改动面**：该路径属安全门禁的受保护前缀 `.github/`，未获 Owner 授权 ⇒ 不得随本 PR 进主线；本专项未新增任何 CI 规则。该 CI 挂接改动仍留在 **PR#17** 的原授权门，见 `inheritance.md` G2 与本文件 §4。 |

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

## 4. 受保护路径隔离（2026-12-24 司仓执行）

**隔离对象**：`.github/workflows/scp-harness-gate.yml`（继承自 PR#17 集成提交 `1bf4def2e05f`；属仓库安全门禁的受保护前缀 `.github/`）。

**为什么隔离**：安全门禁 `cangjie-gm/tools/repository_safety_gate.py` 对整面候选实跑判 `PROTECTED_PATH`（exit=2，见 `security_gate.log` RUN A）⇒ 该 CI 改动未获 Owner 授权前**不得**随本 PR 进入 main（缺口 G2）。按 Dot 在 R08 的指示「优先实施司仓已提出的隔离方案，待真实新 SHA 回读」，把该受保护路径改动**移出本 PR 的改动面**，使其回到 PR#17 的原授权门（PR#17 仍持有该改动，见 `inheritance.md` G2 行与 `inventory.md` 的 PR#17 行）。

**怎么隔离（可机械复跑）**：把该文件还原为基线版本（`git show <base>:.github/workflows/scp-harness-gate.yml` 写回），即在本 PR 分支上**不做任何 CI 规则改动**。⇒ 改动面由 55 → **54** 个文件；`.github/` 命中数 = 0（实测 `git diff --name-only 1e704153..HEAD | grep -c '^\.github/'` = 0）。
★ **同源断言更正（2026-12-24 第 13 轮独立复核坐实）**：PR 正文与 `report.md` / `inheritance.md` / `security_gate.log` 曾写「PR head 与历史候选 `96af2f63e7af…` 之间**只差** `evidence/CLEAR-03/**` 的追加」—— 隔离提交改了 `.github/workflows/scp-harness-gate.yml`（还原为基线内容）后该断言**不再成立**：实测 `git diff --name-only 96af2f63e7af..HEAD` = 30 个路径 = 29 个 `evidence/CLEAR-03/` 文件 + 1 个 `.github/workflows/scp-harness-gate.yml`。

**隔离后实测（同一门禁、同一把尺）**：

* 代码候选面：RUN K（与 RUN A 同尺）→ 25 paths、`protected_touches` = []、status PASS、exit=0（原 RUN A 为 26 paths / PROTECTED_PATH / exit=2）。
* 证据层：RUN M（与 RUN C–J 同尺）→ 29 files、status PASS、exit=0；第 15 轮返修后的同尺复跑续为 **RUN N** → 29 files、status PASS、exit=0（原始输出见 `security_gate.log` 的 RUN N 段）。
* **段头计数（2026-12-24 第 13 轮复核后实测）**：被复核候选 `dcb6512c…` 的 `security_gate.log` 实测 **12 个** `===== RUN <字母>` 段头（RUN A–I、K、L），且**没有任何 `RUN J` 段头**（第 12 轮返修的实跑段被误标为 `RUN L`，造成两个 `RUN L` 段头）⇒ 本轮把该段按其正文口径（“RUN J 相对 RUN I”）改标为 `RUN J`，并对改写后的内容复跑一次门禁续为 **RUN M** ⇒ 该轮段头 **13 个**、字母唯一（A–M），可复跑命令 `grep -c '^===== RUN ' evidence/CLEAR-03/security_gate.log`（★ 该计数为**第 13 轮当时**的口径；第 15 轮返修后再复跑续为 **RUN N** ⇒ 当前段头 **14 个**、字母唯一（A–N））。
* CI 四步等价实跑（基线 workflow 的 4 个 step 在候选树上）：unittest `-p test_check_gccseg.py` → Ran 14 tests OK；valid fixture → exit 0；V3.8 正例 → exit 0；V3.8 负例 → exit 1（按预期失败）。

★ **诚实边界**：隔离只解决「本 PR 不得携带未授权的受保护路径改动」这一条；PR#17 的 CI 挂接改动仍需 Owner 授权（G2 未因隔离而关闭，只是回归 PR#17 的原授权门）。基线 workflow 的测试发现模式为 `-p test_check_gccseg.py`，故 `tests/test_goal_lock.py` 的单测不再被 CI 触发（缺口 G7 的间接覆盖随之失去，见 `inheritance.md` 的 G7 行）。
