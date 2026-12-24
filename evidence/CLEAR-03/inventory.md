# CLEAR-03 · 存量资产完整盘点与逐项裁定（inventory）

- 事件 ID：`bog5d/cangjie-gm#497:CLEAR-03@2026-12-23`（权威载体 #497；#498 已 closed，不再作为事件载体）
- 责任仓（唯一写者）：`bog5d/grill-to-spec`｜本席工作树（仓内相对定位）：`gm-wt/clear-03`（分支 `feat/CLEAR-03`）
- 基线 SHA：`1e7041534d2d4d258ea859ba6bd8c5664e29137a`（= `origin/main` HEAD，`ls-remote` 与 API 双回读一致）
- 候选 SHA（集成后代码候选）：`96af2f63e7af7dae24be257585dfbcf4023714a1`（集成提交，PR#18 内）
- **本证据集与代码候选的关系（★ 第 15 轮独立复核 finding1 的改写；历史语境）**：承载本证据集（`evidence/CLEAR-03/**`）的提交是历史代码候选 `96af2f63e7af…` 的**后继**。
- ★ **历史语境 · 已作废的旧断言**：本段原文写「只追加 evidence/CLEAR-03/**，不改任何候选代码」。
- ★ **历史语境 · 已作废的旧断言（续）**：原文并要求 `git diff --name-only 96af2f63e7af..<head>` 的结果「应全部落在 evidence/CLEAR-03/ 之下」。
- ★ **该旧断言在受保护路径隔离之后不再成立**（隔离提交把 `.github/workflows/scp-harness-gate.yml` 还原为基线内容）⇒ 本文件不再以现在时复述它。
- ★ **实测口径（机械可复跑，非断言）**：`git diff --name-only 96af2f63e7af7dae24be257585dfbcf4023714a1..<PR head>` = **30 个路径** = **29 个 `evidence/CLEAR-03/` 文件** + **1 个 `.github/workflows/scp-harness-gate.yml`**（= 隔离动作本身）。
- ★ **实测口径（机械可复跑，非断言）**：`git diff --name-only 1e7041534d2d4d258ea859ba6bd8c5664e29137a..<PR head>` = **54 个文件**，其中 `.github/` 命中数 = **0**（隔离后本 PR 不再触碰受保护路径）。
- ★ **head 回读口径（不内嵌自身 commit 的 SHA，避免自指失真）**：PR head 用下列命令实时回读，**签署新鲜度以该值为准**；仓内一律不写死 now-tense 的 head SHA（自指哈希不可计算，且司仓代提交后 head 必然前移）：
  ```bash
  gh api repos/bog5d/grill-to-spec/pulls/18 -q .head.sha
  ```
- 候选分支 `feat/CLEAR-03` **已推送为 PR#18**，**未合入 main**（`main` head 仍为 `1e704153…`）。
- 快照时间：2026-12-23｜事实源：`gh api` 原始返回落盘于 `evidence/CLEAR-03/raw/`（`prs_all.json` / `branches_all.json` / `issues_all.json` / `pr12..17.json` / `pr*_files.json` / `merged_ancestry.txt` / `merged_content_presence.txt` / `releases_tags.txt`）
- 裁定口径：A=已正式交付｜B=有价值且未交付（本轮已排动作）｜C=被更新版本完整继承｜D=待验证/冲突/缺授权｜E=无继续维护价值（本仓无 E 资产，见 §4）

## 0. 远端事实快照（2026-12-23 重新拉取）

| 项 | 值 | 证据 |
|---|---|---|
| PR 总数（open+closed，快照时点 2026-12-23） | **16** | `raw/prs_all.json`（实测长度 16，编号 #1–#13、#15–#17；**不含 #14**，#14 是 issue 不是 PR） |
| 另：快照后由本专项新开的 PR | +1（本 PR #18 自身） | `gh api repos/bog5d/grill-to-spec/pulls/18` ⇒ 快照后新增，故「快照时点 16 + 本 PR 1 = 现状 17」 |
| open PR（快照时点） | 6（#9 #11 #12 #15 #16 #17） | `raw/prs_all.json` |
| 分支总数（快照时点 `raw/branches_all.json` 实测） | **18** | `raw/branches_all.json`（实测长度 18；**含 `main`**，**不含** `feat/CLEAR-03` —— 该分支是快照之后才推送的） |
| 开放 issue | 1（#14 `DMYZ V4.1 配套治理：模型能力增强与工程反降级`） | `raw/issue14.json` |
| GitHub Releases / Tags | 0 / 0 | `raw/releases_tags.txt` |
| 发行线定义 | 本仓无发布物；正式发行线 = `main` 分支 + `VERSION.md` 索引 | `raw/releases_tags.txt`、仓库根 `ls` |

## 1. PR 逐项裁定（快照时点 16/16 全覆盖；PR#18 为快照后本专项新开，另列于本节末）

| 资产 | 远端 | 状态 | head SHA | base（祖先关系） | 发行线归属 | 是否被后续完整继承 | 裁定 | 依据 / 阻塞点 / 最小解法 / 所需授权 |
|---|---|---|---|---|---|---|---|---|
| PR#1 `docs: WP-D 少问/升级纪律` | https://github.com/bog5d/grill-to-spec/pull/1 | closed·已合并 2026-09-28 | `64b43251cd758d7bc01f96750afe6dcb1eeb1ecb` | main（当时 HEAD） | main 发行线 | 是（`docs/ESCALATION.md` blob `a11462a7…` 与 main 逐字节相同） | **A** | 已正式交付：`raw/merged_content_presence.txt` PR#1 行 `SAME docs/ESCALATION.md` |
| PR#2 `feat: project roadmap lifecycle layer` | .../pull/2 | closed·已合并 | `1ae1bf7bb7b653066e3e66080b383065562d5bdf` | main | main | 是（PR#2 merge_commit `32f9ec7f…` 是 main 祖先；其 4 个产物文件 blob **全部 ≠ main**（`README.md`=`60d64e0b…` / `SPEC_LIFECYCLE.md`=`8701e71c…` / `START_HERE.md`=`c6caa65a…` / `templates/PROJECT_ROADMAP.md`=`02b34848…`）⇒ **PR#2 分支头本身没有任一产物与 main 同**；其中 `SPEC_LIFECYCLE.md` 由后继 PR#3 演进后与 main 同，其余 3 个分别由 PR#7（`templates/PROJECT_ROADMAP.md`）与 PR#10（`README.md`、`START_HERE.md`）演进后同 ⇒ 继承链成立） | **A** | `raw/merged_ancestry.txt` PR#2 行 `ancestor_of_main=yes`；`raw/merged_content_presence.txt` PR#2 段（4 行 DIFFERS）；`raw/pr2_blob_evolution.txt`（逐文件 × PR#2/#3/#7/#10 复算） |
| PR#3 `feat: add project roadmap lifecycle layer` | .../pull/3 | closed·已合并 | `4e74f0544b1d5b26de5e0f9085a73e76c49cb545` | main | main | 是（`PROJECT_ROADMAP.md` blob `0251637e…` 与 main 同） | **A** | 同上 |
| PR#4 `docs(lifecycle): close roadmap handoff gap` | .../pull/4 | closed·已合并 | `445b1c537b9249ad962814331a33a10f93ef1b6e` | main | main | 是（`HANDOFF.md` blob `2d17b67e…` 与 main 同） | **A** | 同上 |
| PR#5 `method: close lifecycle gap at Converge` | .../pull/5 | closed·已合并 | `cffaea469c412d7327e1d2d28cd04164b7765f40` | main | main | 是（`CONVERGE.md` blob `9617d228…` 与 main 同） | **A** | 同上 |
| PR#6 `feat: SCP v3.7 Harness 原生 GCCSEG 规范与机器契约` | .../pull/6 | closed·已合并 | `ca35abdaaa60c6c83c81c76be50cfe102791c8e0` | main | main | 是（PR#6 merge_commit `e5917e07…` 是 main 祖先；`SCP-v3.7.md` blob `7f990bdd…` 与 main 同、`examples/gccseg/valid.json` blob `d99160e7…` 与 main 同；**`contracts/gccseg.schema.json` blob `05ce75c3…` ≠ main `96a9c87c…`**，**由后继 PR#7 演进后**与 main 同 ⇒ 继承链成立） | **A** | `raw/merged_ancestry.txt` PR#6 行 `ancestor_of_main=yes`；`raw/merged_content_presence.txt` PR#6 行 `DIFFERS contracts/gccseg.schema.json`（⇒ 同 main 的是 PR#7，不是 PR#6） |
| PR#7 `SCP v3.8｜Goal-first 验收、防目标漂移和集团级反面案例` | .../pull/7 | closed·已合并 | `40316b00f6991691f3bb4f4197cfa9c9fac9f28e` | main | main | 是（`GCCSEG.md`/`HARNESS.md`/`scripts/check_gccseg.py`/反例 fixture 与 main 同） | **A** | 同上 |
| PR#8 `CI：可复用 GCCSEG Gate 固定 SCP v3.8 发布版本` | .../pull/8 | closed·已合并 | `68812faacdbb7a8284e8a4ed159b40163cae65c4` | main | main | 是（两个 workflow blob 与 main 同；`merge_commit d14327c6…` 是 main 祖先） | **A** | `raw/merged_ancestry.txt` PR#8 行 `ancestor_of_main=yes` |
| PR#9 `docs: 独立监工 V0.3（20分钟可视化巡检＋自动续工｜待评审）` | .../pull/9 | **open**（未合并） | `4304552d4c0e79f223546775833d699d7500a4a6` | main | 无（不在发行线） | 否 | **D** | 阻塞点：PR 自述「待评审」，无独立语义签署、无 Owner 合入授权；最小解法：派独立 Reviewer 对 `docs/independent-supervisor-v0.1-20261015` 出具语义裁定，再由授权席决定合入或封存；所需授权：Owner/司仓派工 |
| PR#10 `docs(scp): enforce future-only black-box module sealing` | .../pull/10 | closed·已合并 | `8c3d289252664285f11b2cced30dcfaa1caa6a12` | main | main | 是（`docs/BLACKBOX_SEALING.md` blob 与 main 同） | **A** | `raw/merged_ancestry.txt` PR#10 `ancestor_of_main=yes` |
| PR#11 `docs(scp-v3.8): 澄清跨机多Agent委派与接棒` | .../pull/11 | **open**（未合并） | `d5025fb3e82f232e1c3190da0211ed7c9f019509` | main | 无 | 否（内容未被任何已合并 PR 吸收） | **B** | 有价值未交付；本轮动作：不并入本专项候选（避免把跨机委派条款混入「中央规范合入」范围、且其独立评审未做）；交由司仓另派独立评审+合入；负责人：司仓派工席 |
| PR#12 `docs: DMYZ V4.0 统一工程入口、施工指令与AI能力分级` | .../pull/12 | **open**（未合并） | `e8b22bbcb23a38782a6880d24962d5f9a79b3c6a` | main | 无 | **是（主体）**：`docs/AI_CAPABILITY_ROUTING.md` `e3c2fd00…`、`docs/CONSTRUCTION_INSTRUCTION.md` `dbcec9fb…`、`docs/DMYZ_ENGINEERING.md` `f51761ed…` 在 PR#15 head 中 blob **逐字节相同**；`DMYZ.md` 由 PR#15 的 V4.2 版取代（blob `f11d318e…`→`4216d852…`） | **C** | 等价性证据见 `raw/blob_compare_pr12_pr15.txt`；**未等价部分登记为缺口 G1**（DMYZ V4.0「角色—最少加载规则」对照表未逐字保留，见 `inheritance.md`） |
| PR#13 `docs: SCP v3.8 补充｜风险分级、测试后自动合并与可用交付` | .../pull/13 | closed·已合并 2026-11-29 | `edda7be151291dcefa172852f4cc5d41628800ab` | main（`28b2db7b…`） | main 发行线（`VERSION.md` 第 3 行登记为 v3.8 delivery supplement） | 是（`docs/DELIVERY_CLOSURE.md` blob `0e2831fd…` 与 main 同） | **A** | `raw/merged_ancestry.txt` PR#13 `ancestor_of_main=yes` |
| PR#15 `docs: DMYZ V4.1 model capability preservation` | .../pull/15 | **open**（未合并） | `58c57f6bbee5f3b144f291dee6ee68fef619df12` | main（`28b2db7b…`，落后基线 16 个提交） | 无 | 否（下游未合并） | **D** | 阻塞点：①base 落后于基线 main；②PR 自述「independent semantic review / merge / post-merge readback 未完成」；③无合入授权；④其 `DMYZ.md` 为 **V4.2 候选**，正文自述「候选未合并前不宣称正式生效」。最小解法：以本席候选 `96af2f6` 为合入单元，经独立语义评审后由授权席合入 main 并回读；所需授权：Owner（合入）+ Dot（独立评审） |
| PR#16 `P0: 目标不变量与既有能力继承硬门 V1.0` | .../pull/16 | **open**（未合并） | `c465ff3dce4405dc72905d924958a40951d28d3f` | main（= 基线 `1e704153…`） | 无 | 否 | **D** | **本专项的父资产**（PR#17 以本 PR head 为 base）。阻塞点：未合并、未独立语义评审；最小解法：先合入本 PR，再把 PR#17 改基到 main 复验（本席候选已按此顺序集成）；所需授权：Owner 合入 + Dot 评审 |
| PR#17 `六层目标锁定 V1.0 + 十二项开发契约（继承 PR #16）` | .../pull/17 | **open**（未合并） | `2449011430b62249254c2e202d97bc17341fed2d` | **`feat/goal-invariant-inheritance-20261207`（PR#16 head）** | 无 | 否 | **D** | **子资产**，PR#16 的子；阻塞点：①父未合入；②其 `.github/workflows/scp-harness-gate.yml` 改动属仓库受保护路径（安全门禁 `PROTECTED_PATH`，见 `security_gate.log`），需 Owner 明确授权；③独立评审缺。最小解法：PR#16 先入 main → 本 PR 改基 main → 复跑 CI 与独立评审 → 授权合入 |

| PR#18 `中央开发规范：存量资产盘点与继承裁定证据（送 Dot 独立监理）` | .../pull/18 | **open**（未合并） | 见 `gh api repos/bog5d/grill-to-spec/pulls/18 -q .head.sha` | main（= 基线 `1e704153…`） | 无 | — | **B** | **本专项自身交付 PR**：盘点 + 继承裁定 + 集成验证 + 证据集。★ **阻塞点更正（2026-12-24，第 13 轮独立复核坐实）**：原文写「改动面含集成自 PR#15/#16/#17 的规范正文与 **CI workflow**，其中 CI 改动属受保护路径需 Owner 授权」—— 该表述**已过时**：受保护路径 `.github/workflows/scp-harness-gate.yml` 已由隔离提交**还原为基线内容并移出本 PR 改动面**（实测 `git diff --name-only 1e704153..HEAD` = 54 个文件，`.github/` 命中数 = **0**；同尺门禁复跑 `protected_touches` = []、status PASS、exit=0，见 `security_gate.log` 的 RUN K 段）⇒ **本 PR 不再触碰受保护路径**，PR#17 的 CI 挂接改动仍留在 PR#17 的原授权门。**现行阻塞点**：①缺 Dot 独立签署；②缺合并授权条目。最小解法：Dot 按 PR#18 当前 head 签署 → Owner 出授权 → 合入。所需授权：Dot + Owner |

## 2. 分支逐项裁定（快照时点 18/18 全覆盖，含无 PR 分支；`feat/CLEAR-03` 为快照后新增，另列于本节末）

| 分支 | 远端 | head SHA | 归属 | 是否被完整继承 | 裁定 | 依据 |
|---|---|---|---|---|---|---|
| `main` | .../tree/main | `1e7041534d2d4d258ea859ba6bd8c5664e29137a` | 正式发行线 | — | **A** | `raw/branches_all.json`；本仓唯一发行线（0 releases / 0 tags） |
| `wp-d-ask-less-escalation` | .../tree/wp-d-ask-less-escalation | `64b43251cd758d7bc01f96750afe6dcb1eeb1ecb` | PR#1 已合并分支 | 是（`docs/ESCALATION.md` blob 同 main） | **C** | `raw/merged_content_presence.txt` |
| `feat/project-lifecycle-roadmap-20260928` | ... | `1ae1bf7bb7b653066e3e66080b383065562d5bdf` | PR#2 已合并分支 | 是（**分支头产物 blob 4/4 全部 DIFFERS main**：`README.md` / `SPEC_LIFECYCLE.md` / `START_HERE.md` / `templates/PROJECT_ROADMAP.md` ⇒ 该分支**头**的产物不等于 main；其**功能**由后继 PR#3/#7/#10 演进后进入发行线 ⇒ 按**祖先关系**判「已被继承」，不按分支头 blob 全等） | **C** | `raw/merged_content_presence.txt` PR#2 段（4 行 DIFFERS）；`raw/merged_ancestry.txt` PR#2 行 `ancestor_of_main=yes` |
| `feat/project-roadmap-lifecycle` | ... | `4e74f0544b1d5b26de5e0f9085a73e76c49cb545` | PR#3 已合并分支 | 是（`PROJECT_ROADMAP.md` blob 同 main） | **C** | 同上 |
| `fix/lifecycle-roadmap-contract` | ... | `445b1c537b9249ad962814331a33a10f93ef1b6e` | PR#4 已合并分支 | 是（`HANDOFF.md` blob 同 main） | **C** | 同上 |
| `feat/lifecycle-roadmap-v02` | ... | `cffaea469c412d7327e1d2d28cd04164b7765f40` | PR#5 已合并分支 | 是（`CONVERGE.md` blob 同 main） | **C** | 同上 |
| `feat/scp-v3-7-harness` | ... | `ca35abdaaa60c6c83c81c76be50cfe102791c8e0` | PR#6 已合并分支 | 是（**分支头产物 blob 9 个 DIFFERS main** ⇒ 该分支**头**的产物不等于 main；其**功能**由后继 PR#7/#8 演进后进入发行线 ⇒ 按**祖先关系**判「已被继承」，不按分支头 blob 全等） | **C** | `raw/merged_content_presence.txt` PR#6 段（9 行 DIFFERS）；`raw/merged_ancestry.txt` PR#6 行 `ancestor_of_main=yes` |
| `feat/scp-v3-8-goal-alignment-incident` | ... | `40316b00f6991691f3bb4f4197cfa9c9fac9f28e` | PR#7 已合并分支 | 是（`GCCSEG.md`/`HARNESS.md`/`check_gccseg.py` blob 同 main） | **C** | 同上 |
| `fix/v38-reusable-gate-pin` | ... | `68812faacdbb7a8284e8a4ed159b40163cae65c4` | PR#8 已合并分支 | 是（workflow blob 同 main；merge_commit 在 main 祖先链） | **C** | `raw/merged_ancestry.txt` |
| `docs/blackbox-seal-future-only-20261108` | ... | `8c3d289252664285f11b2cced30dcfaa1caa6a12` | PR#10 已合并分支 | 是（`docs/BLACKBOX_SEALING.md` blob 同 main） | **C** | `raw/merged_ancestry.txt` |
| `docs/delivery-closure-risk-tiered` | ... | `edda7be151291dcefa172852f4cc5d41628800ab` | PR#13 已合并分支 | 是（`docs/DELIVERY_CLOSURE.md` blob 同 main） | **C** | `raw/merged_ancestry.txt` |
| `docs/dmyz-v4-unified-engineering` | ... | `e8b22bbcb23a38782a6880d24962d5f9a79b3c6a` | PR#12 未合并分支 | 是（3 个执行文档被 PR#15 逐字节继承；`DMYZ.md` 被 V4.2 取代，缺口 G1） | **C** | `raw/blob_compare_pr12_pr15.txt` |
| `dmyz-v4-1-capability-preservation` | ... | `58c57f6bbee5f3b144f291dee6ee68fef619df12` | PR#15 未合并分支 | 否（未入任何发行线） | **D** | 本席已把它作为候选合入单元集成进 `96af2f6`；生效仍需 Owner 合入 + Dot 评审 |
| `feat/goal-invariant-inheritance-20261207` | ... | `c465ff3dce4405dc72905d924958a40951d28d3f` | PR#16 未合并分支（**父**） | 否 | **D** | 同上；本席候选中为第一个集成提交 `0ea3225` |
| `feat/six-layer-goal-lock-v1` | ... | `2449011430b62249254c2e202d97bc17341fed2d` | PR#17 未合并分支（**子**，base=父分支） | 否 | **D** | 本席候选中为第二个集成提交 `1bf4def`；CI 改动需 Owner 授权（缺口 G2） |
| `policy/cross-device-agent-dispatch-20261108` | ... | `d5025fb3e82f232e1c3190da0211ed7c9f019509` | PR#11 未合并分支 | 否 | **B** | 与 PR#11 同源，纳入后续清偿动作（不在本专项候选范围） |
| `policy/model-capability-no-degradation-20261201` | ... | `178d384af98de791af76e5056116f21c759a758f` | **无 PR 的独立分支**（V4.2/模型能力候选另一支） | 否（与 PR#15 主题重叠但文件不同：`docs/MODEL_CAPABILITY.md` vs `docs/MODEL_CAPABILITY_PRESERVATION.md`；与 main 已分叉 ahead 9 / behind 16） | **D** | 阻塞点：无 PR、无独立评审、与 PR#15 取舍未裁定；最小解法：Owner 裁定「以 PR#15 为主、此分支仅取差异」并建立 PR 后再合入，或明确封存；所需授权：Owner |
| `docs/independent-supervisor-v0.1-20261015` | ... | `4304552d4c0e79f223546775833d699d7500a4a6` | PR#9 未合并分支 | 否 | **D** | 同 PR#9 |
| `feat/CLEAR-03`（本席候选分支，**已推送为 PR#18**） | 远端 | 代码候选 `96af2f63e7af7dae24be257585dfbcf4023714a1`；**远端分支 head 以 `gh api repos/bog5d/grill-to-spec/branches/feat/CLEAR-03 -q .commit.sha` 回读为准**（随本轮修订推进） | 本轮集成候选 | — | **B** | 有价值未交付：已完成继承裁定 + 集成 + 测试 + 安全门禁；待独立评审与授权合入 main |

## 3. Issue 逐项裁定（1/1）

| 资产 | 远端 | 状态 | 裁定 | 依据 / 阻塞点 / 最小解法 |
|---|---|---|---|---|
| Issue #14 `DMYZ V4.1 配套治理：模型能力增强与工程反降级` | .../issues/14 | open（2026-12-01 建） | **B** | 有价值未交付的治理跟踪项，绑定 PR#15；本轮动作：随 PR#15 候选（`96af2f6`）完成独立评审与合入后回读并关闭；负责人：司仓派工席 + Dot |

## 4. 四类漏项补查（§2 要求）

| 漏项类别 | 本仓核查结果 | 证据 |
|---|---|---|
| 无 PR 的独立开发分支 | **快照时点 1 条**：`policy/model-capability-no-degradation-20261201`（已在 §2 裁定为 D）。**另加快照后推送的 `feat/CLEAR-03`（本席候选，裁定 B）—— 该分支不在 `raw/branches_all.json` 的 18 条快照内**（快照早于推送）。故「快照时点 1 条 + 快照后 1 条 = 当前 2 条」，当前远端实测 19 条分支。 | `raw/branches_all.json`（快照 18 条）+ 远端实时回读 |
| 已关闭但未交付的历史任务 | PR#9「待评审」仍 open（非 closed）；closed 且未交付者：0 条（closed 的 10 条均已合并并落在 main） | `raw/prs_all.json`、`raw/merged_content_presence.txt` |
| 已合并但未进入正式发行线的代码 | 0 条：已合并的 10 条（PR#1–8、#10、#13）其 merge_commit **均为 main 祖先**（`ancestor_of_main=yes`）⇒ 其产物已进入发行线。★ **口径更正**：逐文件 blob 层面**并非每条都有 SAME 行** —— 实测 SAME 行数 PR#1=2 / PR#2=**0** / PR#3=2 / PR#4=1 / PR#5=1 / PR#6=2 / PR#7=10 / PR#8=2 / PR#10=5 / PR#13=3；PR#2 的 4 个产物文件 blob **全部 DIFFERS**，PR#6 有 9 个 DIFFERS。★ **PR#2 四产物的逐文件演进实测**（`git rev-parse <PR head>:<file>` 逐条复算）：`SPEC_LIFECYCLE.md` PR#2=`8701e71c` → PR#3=`2dabe1b8`=main（**PR#3 起对齐**）；`templates/PROJECT_ROADMAP.md` PR#2=`02b34848` → PR#3=`6c1d08d8` → PR#7=`a4f7da77`=main（**PR#7 起对齐**）；`README.md` PR#2=`60d64e0b` → PR#3=`a61eda29` → PR#7=`c49259c0` → PR#10=`539dabb1`=main（**PR#10 起对齐**）；`START_HERE.md` PR#2=`c6caa65a` → PR#3=`ff47e09d` → PR#7=`a4616390` → PR#10=`f142b66d`=main（**PR#10 起对齐**）⇒ PR#2 的四个产物**分别**由 PR#3（1 个）、PR#7（1 个）、PR#10（2 个）演进后与 main 同，**非全部由 PR#3/PR#7 达成**。⇒ **判定「已进入发行线」用祖先关系（merge_commit 是 main 祖先），不用 blob 全等**；blob 全等只适用于未被后续演进的文件 | `raw/merged_ancestry.txt`（ancestor_of_main=yes，10/10）、`raw/merged_content_presence.txt`（逐文件 SAME/DIFFERS 行）、`raw/pr2_blob_evolution.txt`（PR#2 四产物 × PR#2/#3/#7/#10 逐条 blob 复算） |
| 已部署但无真实业务使用证据的功能 | 0 条：本仓无部署物（releases=0、tags=0、根目录无构建产物），发行线=main+VERSION.md 索引 | `raw/releases_tags.txt` |

## 5. 覆盖率自检

- 目标清单（任务书点名 4 条：PR#12/#15/#16/#17）：**4/4 有裁定行**，均带远端链接 + SHA。
- §2 补查四类漏项：PR **16/16**（快照时点 `raw/prs_all.json` 实测长度 16；PR#18 为快照后新开，另列 §1 末行）、分支 **18/18**（快照时点 `raw/branches_all.json` 实测长度 18，**含 main**；`feat/CLEAR-03` 为快照后推送，另列 §2 末行）、issue 1/1 全部有裁定行 → **覆盖率 37/37 = 100%**（16 PR + 18 分支 + 1 issue = **35** 项快照资产，加 PR#18 与 `feat/CLEAR-03` 两行 = 37 行裁定）。
- 无 E（无继续维护价值）资产：本仓 19 条分支中 17 条为已合并分支或正在推进的候选分支，均有可执行路径；按规则**不删仓、不删分支**，仅给封存建议（见 §2 `policy/model-capability-no-degradation-20261201` 行）。
