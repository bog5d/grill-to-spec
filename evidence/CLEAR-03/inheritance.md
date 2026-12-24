# CLEAR-03 · 继承矩阵与真实交付缺口清单（inheritance）

- 基线：`1e7041534d2d4d258ea859ba6bd8c5664e29137a`（`origin/main` HEAD）
- 候选（集成后代码候选）：`96af2f63e7af7dae24be257585dfbcf4023714a1`（PR#18 内集成提交）
- 承载本证据集的提交：历史代码候选 `96af2f63e7af…` 的后继（★ **历史语境更正**：原文写「只追加 evidence/CLEAR-03/**，不改候选代码」—— 受保护路径隔离提交把 `.github/workflows/scp-harness-gate.yml` 还原为基线内容后该断言**不再成立**；实测 `git diff --name-only 96af2f63e7af..HEAD` = 30 个路径 = 29 个 `evidence/CLEAR-03/` 文件 + 1 个 `.github/workflows/scp-harness-gate.yml`）；PR head 以 `gh api repos/bog5d/grill-to-spec/pulls/18 -q .head.sha` 回读为准（now-tense 的 head 绑定只保留在 PR#18 正文与需求 Issue#19）。
- 候选分支 `feat/CLEAR-03` 已推送为 PR#18，**未合入 main**（main head 仍为 `1e704153…`）。
- 集成 diff：`git diff --numstat` 见 `raw/diff_summary.txt`（26 files changed, **989 insertions(+), 4 deletions(-)**；全量 patch SHA-256 `ddeceac2dca521b3d2c7c56f7ecaf404d8f86f95651b0ac3242c581edffff03b`，可复核命令 `git diff 1e7041534d2d4d258ea859ba6bd8c5664e29137a 96af2f63e7af7dae24be257585dfbcf4023714a1 | shasum -a 256`）

## 1. 祖先 / 依赖关系裁定（谁是谁的父）

```
main 1e704153
 ├─ PR#16 feat/goal-invariant-inheritance-20261207  (base = main 1e704153)   ← 父
 │    └─ PR#17 feat/six-layer-goal-lock-v1            (base = PR#16 head)     ← 子
 └─ PR#15 dmyz-v4-1-capability-preservation (base = main 28b2db7, 落后 16 提交)
      └─ 吸收 PR#12 的三份执行文档（blob 逐字节相同），DMYZ.md 升级为 V4.2
PR#12 docs/dmyz-v4-unified-engineering  ──被 PR#15 取代──▶  （不单独合入）
```

结论：**PR#16 是父，PR#17 是子（必须先合父再改基），PR#15 与 PR#16 无祖先关系（可并列），PR#12 被 PR#15 取代**。

## 2. 继承矩阵（每行均有等价性证据）

| 资产 | 被谁继承 | 等价性证据 | 处置 |
|---|---|---|---|
| PR#12 `docs/AI_CAPABILITY_ROUTING.md` | PR#15 head `58c57f6b` | blob `e3c2fd00bf857124d61014fd315066f64f4c59ab` 两边**完全相同**（`raw/blob_compare_pr12_pr15.txt`） | 不重复合入；随 PR#15 一次进入 |
| PR#12 `docs/CONSTRUCTION_INSTRUCTION.md` | PR#15 head `58c57f6b` | blob `dbcec9fbe3f3ceacc3898c905b975c9489d84f09` 两边**完全相同** | 同上 |
| PR#12 `docs/DMYZ_ENGINEERING.md` | PR#15 head `58c57f6b` | blob `f51761ed6ec7add0a9bb22a75f3c102c6d2225cd` 两边**完全相同** | 同上 |
| PR#12 `DMYZ.md`（V4.0 入口） | PR#15 `DMYZ.md`（V4.2 入口） | blob `f11d318e…` → `4216d852…`，**不等价**：V4.0 的「角色—最少加载规则」6 行对照表被压缩为角色要点段落 | 判 C（被取代）；**缺口 G1 已在第 17 轮按 Dot R16 裁定做最小直接继承补入**（见 §5.1），PR#12 仍不单独合入 |
| PR#16 目标不变量与能力继承硬门 | 候选 `0ea3225`（merge commit，父 `1e704153` + `c465ff3d`） | 12 files changed, 226 insertions(+), 1 deletion(-)；新增 `docs/GOAL_INVARIANT_INHERITANCE.md`、`docs/INCIDENT-20261207-ARCHITECTURE-GOAL-DRIFT.md`、`scripts/check_goal_invariants.py`；`tests/test_check_gccseg.py` +51 行 | 已集成（候选，未生效） |
| PR#17 六层目标锁定 + 十二项契约 | 候选 `1bf4def`（merge commit，父 `0ea3225` + `24490114`） | 11 files changed, 383 insertions(+), 3 deletions(-)；新增 `docs/GOAL_LOCK_V1.md`、`scripts/check_goal_lock.py`、`templates/GOAL_LOCK_CONTRACT.md`、`tests/test_goal_lock.py` | 已集成（候选，未生效）；CI 改动见缺口 G2 |
| PR#15 DMYZ 统一入口 + 模型能力保留 | 候选 `4c68dc5`（merge commit，父 `1bf4def` + `58c57f6b`） | 14 files changed, 359 insertions(+), 0 deletions(-)；4 处冲突按**条款并集**解决，未删任一侧条款 | 已集成（候选，未生效） |
| 冲突解决（3 文件） | 候选 `4c68dc5` | 全量 diff 仅 **3** 行删除，逐行核对均为「同句改写/换行」：`HARNESS.md` 实施约束段（正文保留于第 38 行，−1）、CI 触发路径与测试发现模式**放宽**（`-p test_check_gccseg.py` → `-p 'test_*.py'`）（workflow −2）。★ **`check_gccseg.py` 的 docstring 删除不在本提交**：实测 `git diff --numstat 1e704153 4c68dc5` 只含 workflow(5/2)、HARNESS.md(12/1) 两处删除；`check_gccseg.py` 的 −1 发生在 `96af2f63`（+8/−1），属本专项自撰的指针补齐（见 §1.3 归属表） | 无历史条款删减 |
| PR#10 黑盒封存 | main `1e704153` | `docs/BLACKBOX_SEALING.md` blob `62a3eeb9…` 在 main 与 PR#10 head 相同 | 已在发行线（A），候选在其上做**增量**（+2 行可选调用边界） |
| PR#13 交付闭环 | main `1e704153` | `docs/DELIVERY_CLOSURE.md` blob `0e2831fd…` 同 | 已在发行线（A） |
| PR#7 v3.8 目标对齐 | main `1e704153` | `GCCSEG.md`/`HARNESS.md`/`scripts/check_gccseg.py`/反例 fixture blob 同 main | 已在发行线（A）；候选在其上**追加**补充章节，未改既有分母 |
| `policy/model-capability-no-degradation-20261201` 分支 | 候选 `docs/MODEL_CAPABILITY_PRESERVATION.md`（七项中央原则） | 该分支 `docs/MODEL_CAPABILITY.md`、`templates/DMYZ_V4.1.md` 在 main 与 PR#15 中**均不存在**（`git rev-parse` MISSING）；独立监理实读结论：七原则、安全分层、裸模型对照与停止**同向** | **C（被完整继承）**：第 17 轮按 Dot R16 裁定保守保留候选侧现有表述，竞争分支**保持原样、不删除、不合并**；证据语义保留句补入候选侧（见 §5.2） |
| `policy/cross-device-agent-dispatch-20261108` 分支 / PR#11 | 无继承方 | 内容不在 main | 判 B：留待后续专项（不混入本轮） |

## 3. 真实交付缺口清单

| 编号 | 缺口（事实） | 影响 | 最小解法 | 所需授权对象 |
|---|---|---|---|---|
| G1 | PR#12 的 `DMYZ.md` V4.0「角色—最少加载规则」6 行对照表，在 PR#15 的 V4.2 版被压缩为要点段落（blob `f11d318e…`→`4216d852…`） | 角色→最少加载规则的映射不再逐字可查 | **第 17 轮已按 Dot R16 裁定完成最小直接继承**：在候选 `DMYZ.md` 新增「角色与最少加载的规则」小节（见 §5.1），未删改候选既有段落，未引入 V4.0 已被取代的旧机制 | 已闭合（不需 Owner 再判文字取舍） |
| G2 | PR#17 含 `.github/workflows/scp-harness-gate.yml` 改动（触发路径放宽 + 测试发现模式放宽），属仓库安全门禁的**受保护路径** | 隔离前合入本 PR 会被安全门禁判 `PROTECTED_PATH`（实测退出码 2，见 `security_gate.log` RUN A） | **本轮已隔离**：该文件在本 PR 改动面内被还原为基线内容（改动面计数 55 → 54，实测 `.github/` 命中数 = 0，同尺复跑 exit=0、`protected_touches` = []，见 `security_gate.log` RUN K）⇒ G2 对本 PR 不再构成阻塞；CI 挂接改动的授权仍留在 **PR#17** 的原授权门 | Owner（仅对 PR#17 的 CI 挂接） |
| G3 | 下游司仓 `AGENTS.md` 只引用 main 的 `SCP-v3.8.md`/`HARNESS.md`/`BLACKBOX_SEALING.md`（第 7–8 行），**零处**引用新合入条款（`GOAL_LOCK_V1`/`GOAL_INVARIANT_INHERITANCE`/`MODEL_CAPABILITY_PRESERVATION`/`DMYZ`） | 下游权威入口尚未实际引用新条款 | 先由授权席把候选合入 main，再由下游席（唯一写者=cangjie-gm）在 `AGENTS.md` 增加引用行号并回读；本席只读不改下游仓 | Owner（合入）+ cangjie-gm 写者 |
| G4 | 无 PR 分支 `policy/model-capability-no-degradation-20261201` 与 PR#15 主题重复但内容不同，且与 main 分叉（ahead 9 / behind 16） | 两套模型能力候选并存，未来会重复建设 | **第 17 轮已按 Dot R16 裁定完成最小语义继承（判 C）**：候选 `docs/MODEL_CAPABILITY_PRESERVATION.md` 七项中央原则原样保留，仅补一条四要素证据语义保留句；竞争分支 `docs/MODEL_CAPABILITY.md` 与 `templates/DMYZ_V4.1.md` 保持原样、不删除、不合并（见 §5.2） | 已闭合（保守保留，不另立专项） |
| G5 | PR#15/#16/#17 均未获独立语义评审、未合入 main；PR#17 仍以 PR#16 分支为 base | 新规范**尚未生效**，下游无法按“现行规范”引用 | 顺序：PR#16 独立评审→合入 main→PR#17 改基 main→复验→PR#15 独立评审→合入→回读 | Dot（独立评审）+ Owner（合入） |
| G6 | ~~本席候选分支尚未推送远端~~ **已闭环**：司仓运行时已推送 `feat/CLEAR-03` 并开出 PR#18，候选可按 SHA 在 GitHub 取证 | —（本轮由司仓运行时闭环） | 已完成 |
| G7 | `scripts/check_goal_invariants.py` 与 `scripts/check_goal_lock.py` 被 `README.md:67/71`、`SPEC_LIFECYCLE.md:53/54/60`、`docs/GOAL_INVARIANT_INHERITANCE.md:16`、`docs/GOAL_LOCK_V1.md:23` 引用为**规范检查器**，但 CI workflow 只直接调用 `scripts/check_gccseg.py` ⇒ 这两个 CLI **未被 CI 门禁直接调用**；**本轮隔离后**基线 CI 的发现模式为 `-p test_check_gccseg.py`，`tests/test_goal_lock.py` 不再被 CI 触发 ⇒ 连间接覆盖也一并失去（隔离前为 `-p 'test_*.py'` 间接覆盖） | 规范正文声明的检查器不在 CI 门禁里 ⇒ 声明与门禁不一致 | 把两个 CLI 加进 `.github/workflows/scp-harness-gate.yml` 的 step —— 但该文件属受保护路径（G2），**须 Owner 授权后由授权席执行**；本专项与司仓均未擅自改 CI | Owner |

## 4. 集成动作的可复核 diff（摘要）

| 集成提交 | 内容 | 增删行 | patch SHA-256（可复核命令见下） |
|---|---|---|---|
| `0ea322569ee7c092b5022bd426d348f76ad24c33` | 继承 PR#16（父） | 12 files, +226 / -1 | `9b1fcdddde1e50c0cee07e126a9d63abaf35b14278b18d3d52289abb71c7127a` |
| `1bf4def2e05f048d5062d494cedd86333d2550ea` | 继承 PR#17（子） | 11 files, +383 / -3 | `75f6548e67f70e23d3b69c5cf020372e2062a368a1a978a4f80244d2a7c2307c` |
| `4c68dc5c28830eb1d04c7dc411f2c65f1e231951` | 继承 PR#15，4 处冲突按条款并集解决 | 14 files, +359 / -0 | `849fb98151a861069bfb4db6cfb7ece0b377975b7e803cf3604f160633d4cba8` |
| `96af2f63e7af7dae24be257585dfbcf4023714a1` | 补齐入口引用缺口（SPEC_LIFECYCLE.md、check_gccseg.py 指向伴随检查器） | 2 files, +22 / -1 | `858bbc9432acafe170b2103a909a79ac57b49eff65a85506ce3a993bb14331eb` |
| **合计（基线→候选）** | — | **26 files, +989 / -4** | `ddeceac2dca521b3d2c7c56f7ecaf404d8f86f95651b0ac3242c581edffff03b` |

★ **口径更正（本轮）**：上表各行哈希的**可复核命令**是
`git diff <commit>^1 <commit> | shasum -a 256`（合计行为 `git diff 1e7041534d2d4d258ea859ba6bd8c5664e29137a 96af2f63e7af7dae24be257585dfbcf4023714a1 | shasum -a 256`）。
此前登记的哈希取自 `git show <commit> | shasum -a 256` —— **merge commit 的默认 `git show` 不含 patch**（只输出提交头），故那组值**不是 patch 的哈希**，无法用「patch SHA-256」复核 ⇒ 本轮逐条重算并改为本文件 §4 表内 5 行（4 个集成提交 + 合计行）的可复核口径。

完整逐行增删：`raw/diff_summary.txt`。

## 5. 第 17 轮最小继承登记（按独立监理 Dot R16 裁定收口；只做 G1 / G4 两件实质事）

### 5.1 G1 · 最小直接继承（PR#12 `DMYZ.md` §1 六行对照表 → 候选 `DMYZ.md` 第 13–24 行）

- **被继承方**：PR#12 的 `DMYZ.md`（未合并分支 `docs/dmyz-v4-unified-engineering`；head SHA 见 `raw/pr12.json` 的 `head.sha` 字段）。
- **继承方**：本 PR 候选分支的 `DMYZ.md` 第 13–24 行「角色与最少加载的规则」（候选 head 以 `gh api repos/bog5d/grill-to-spec/pulls/18 -q .head.sha` 实时回读为准，仓内不写死）。
- **逐行对照（等价性证据）**：

| 原表行（PR#12 `DMYZ.md`） | 候选 `DMYZ.md` 对应行 | 等价性判定 |
|---|---|---|
| 第 9 行 Planner | 第 17 行 Planner | 角色名、最少加载项（`README.md`、`START_HERE.md`、`SCP-v3.8.md`）、实际行动三项逐项对应；规则文件名均为候选仓内真实存在的文件 |
| 第 10 行 指令作者 | 第 18 行 指令作者 | 同上（`docs/CONSTRUCTION_INSTRUCTION.md` 在候选仓内存在） |
| 第 11 行 Executor | 第 19 行 Executor | 同上（`SCP-v3.8.md`、`HARNESS.md` 在候选仓内存在） |
| 第 12 行 Dispatcher | 第 20 行 Dispatcher | 同上（`docs/AI_CAPABILITY_ROUTING.md` 在候选仓内存在） |
| 第 13 行 Reviewer | 第 21 行 Reviewer | 同上（`SCP-v3.8.md` 在候选仓内存在） |
| 第 14 行 当前角色不变 | 第 22 行 当前角色不变 | 同上（仅必要上下文；不自动开新任务、不改仓、不扩大权限） |

- **逐字保留的语义**（PR#12 `DMYZ.md` 第 16 行 → 候选 `DMYZ.md` 第 24 行，逐字一致）：

  > 只输入“DMYZ”而当前AI没有该别名或可访问入口时，不能假装知道其内容；由已安装的快捷短语展开全文或按可访问权威入口恢复。快捷版应能在远端暂不可读时约束基本行为，但不可用来编造未读规则或事实。

- **处置：C（被完整继承）+ 本段最小补入。**
- **约束核验（可复核）**：
  1. 只新增一个小节：候选 `DMYZ.md` 改动为 **13 行新增 / 0 行删除**（`git diff --numstat DMYZ.md` = `13	0`）；
  2. 候选既有段落零删除零改写（V4.2 的散文式「角色执行与既有 V4.0 机制」四条原样保留）；
  3. 未引入 PR#12 中已被 V4.2 取代的旧机制（V4.0 的旧任务分级、旧入口均未倒灌）；
  4. 表内规则文件名均为候选仓内真实存在的文件（`README.md`、`START_HERE.md`、`SCP-v3.8.md`、`HARNESS.md`、`docs/CONSTRUCTION_INSTRUCTION.md`、`docs/AI_CAPABILITY_ROUTING.md`）。

### 5.2 G4 · 最小语义继承（竞争分支 → 候选 `docs/MODEL_CAPABILITY_PRESERVATION.md`）

- **被继承方**：分支 `policy/model-capability-no-degradation-20261201` 的 `docs/MODEL_CAPABILITY.md` 与 `templates/DMYZ_V4.1.md`（该分支内容不在 main 与 PR#15 中）。
- **继承方**：候选 `docs/MODEL_CAPABILITY_PRESERVATION.md`。
- **等价性证据**：七项中央原则（能力增强 / 约束分层 / 模型自主权 / 裸模型对照 / 业务质量优先 / 兼容模型演进 / 收益与停止）逐项存在于候选文档第 7–13 行；安全分层见第 8 行及「确定性规则与认知任务的边界」段（第 17–19 行）；裸模型对照与停止见第 10、13 行及「业务对照与停止 Gate」段（第 23 行）；独立监理实读裁定为**同向**。
- **本轮动作（保守保留，不新建专项）**：
  1. 候选 `docs/MODEL_CAPABILITY_PRESERVATION.md` 既有表述**零删除零改写**（`git diff --numstat` = `2	0`，2 行新增 = 1 个空行 + 1 句）；
  2. 仅在第 25 行补一条四要素证据语义保留说明：「原始输出 / 评价者（须非作者）/ 评价时间 / 反例（失败案例）」，并与该文档第 27 行起的「验收状态分开记录」段同向（缺层写 UNKNOWN/BLOCKED），**不新增门槛**；
  3. 竞争分支 `docs/MODEL_CAPABILITY.md` 与 `templates/DMYZ_V4.1.md` **保持原样、不删除、不合并**（本轮未触碰该分支）。
- **处置：C（被完整继承）。**
