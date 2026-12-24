# CLEAR-03 · 施工报告（7 项固定一级分母，逐项 PASS/FAIL/UNKNOWN/BLOCKED）

- 事件 ID：`bog5d/cangjie-gm#497:CLEAR-03@2026-12-23`（权威载体 #497；#498 已 closed，不再作为事件载体）
- 专项：03/10 中央开发规范｜责任仓：`bog5d/grill-to-spec`（唯一写者）｜租约 owner：`her-m2-clear-03`
- 基线 SHA：`1e7041534d2d4d258ea859ba6bd8c5664e29137a`（`origin/main` HEAD，`ls-remote` + API 双回读）
- 候选 SHA（代码候选，历史）：`96af2f63e7af7dae24be257585dfbcf4023714a1`（PR#18 内集成提交）
- 承载本证据集的提交：历史代码候选 `96af2f63e7af7dae24be257585dfbcf4023714a1` 的后继（★ **历史语境更正**：原文写「只追加 `evidence/CLEAR-03/**`」—— 受保护路径隔离提交把 `.github/workflows/scp-harness-gate.yml` 还原为基线内容后该断言**不再成立**；实测 `git diff --name-only 96af2f63e7af..HEAD` = 30 个路径 = 29 个 `evidence/CLEAR-03/` 文件 + 1 个 `.github/workflows/scp-harness-gate.yml`；`git diff --name-only 1e704153..HEAD` = 54 个文件，其中 `.github/` 命中数 = **0**）。
- ★ **仓内一律不写 now-tense 的 head 绑定**（第 12 轮独立复核坐实的机制级缺陷）：仓内文件无法绑定「包含自身的那个 commit 的 SHA」（自指哈希不可计算），且司仓代提交后 head 必然前移 ⇒ 仓内任何「当前 head = <SHA>」写法**立即变陈旧**。⇒ 本仓证据层的 head 一律用**历史语境**表述（轮次 + 被复核候选 SHA + 「已被后续提交取代」），now-tense 的 head 绑定**只保留在 PR#18 正文与需求 Issue#19**（GitHub 侧，由司仓在代提交后即时改绑）；自检脚本判据 1i 实跑拦截（命中数必须 = 0）。
- 候选分支 `feat/CLEAR-03` 已推送为 PR#18，**未合入 main**（main head 仍为 `1e704153…`）。
- 证据提交 SHA：`evidence/CLEAR-03/**`（见本文件末尾「证据索引」）

<!-- CLEAR-03-EVIDENCE-COUNT: 29 -->

> ★ **计数哨兵（机器可读）**：本文件用同一枚哨兵登记"证据集规模"，
> 证据层自检脚本 `tests/check_evidence_counts.py` 只认这枚哨兵（不再从散文正则猜数字）⇒
> 不会再把**历史 RUN 的旧计数**误判为现状漂移。改动本文件里的文件数时，
> 必须同步改哨兵 + 重跑门禁（见 `security_gate.log` 的维护纪律段）。

> 声明：本轮**没有合并任何 PR、没有改动 main、没有改下游仓、没有改生产/名册/台账**。
> **更正（旧正文口径不成立）**：本 PR 的改动面**不只** evidence/CLEAR-03/。规范正文与配套脚本/测试
> 均在本 PR 改动面内 —— 它们来自本仓既有开放 PR #15/#16/#17 的**集成**；受保护路径
> `.github/workflows/scp-harness-gate.yml` 的 CI 挂接改动**已由本轮隔离移出本 PR 改动面**（还原为基线内容，仍随 PR#17 走原授权门，见 `inheritance.md` G2 与 `change_surface_attribution.md` §4）
> （commit `0ea322569ee7` / `1bf4def2e05f` / `4c68dc5c2883`），本专项按继承裁定要求集成以做等价性验证，
> **不是新写规范**；本专项自撰的非证据改动只有 1 处（`96af2f63e7af`：补齐入口文档指向伴随检查器的指针缺口）。
> 逐文件归属见 `evidence/CLEAR-03/change_surface_attribution.md`。
> 任务书 forbidden_scope 明确「禁止合并 PR」「禁止把未合并的规范候选冒充现行规范」，故本席把 PR#12/#15/#16/#17 裁定为「候选集成 + 未生效」，正式合入需授权席执行。

## 逐项状态（分母固定 10/15/20/15/15/10/15 = 100）

| # | 一级分母 | 状态 | 事实与证据 |
|---|---|---|---|
| 1 | 存量资产完整盘点（10） | **PASS** | 目标清单 PR#12/#15/#16/#17 全有裁定行；补查 PR **17/17**（快照时点 `raw/prs_all.json` 实测 16 + 本 PR#18）、分支 **19/19**（快照时点 `raw/branches_all.json` 实测 18 + `feat/CLEAR-03`）、issue **1/1**（#14，非 PR）—— 覆盖率 **37/37 = 100%**（算式与 `inventory.md` §5 逐字一致：**35** 项快照资产 16 PR + 18 分支 + 1 issue，加 PR#18 与 `feat/CLEAR-03` 两行 = **37** 行裁定）。→ `inventory.md`；事实源 `raw/prs_all.json`、`raw/branches_all.json`、`raw/issues_all.json`、`raw/blob_compare_pr12_pr15.txt`、`raw/merged_content_presence.txt` |
| 2 | 代码集成与能力继承（15） | **PASS** | 继承矩阵每行有等价性证据（blob 逐字节比对 / 增删行 / patch SHA-256）；4 处冲突按**条款并集**解决，全量 diff 仅 4 行删除且逐行核对为同句改写或放宽，**无历史条款删减**。→ `inheritance.md`、`raw/diff_summary.txt`（26 files, +989/-4；patch sha256 `ddeceac2…`） |
| 3 | 真实测试与安全验证（20） | **PASS（含 1 项 BLOCKED 子项，见下）** | ★ **CI 覆盖口径（与同文件 G7 完全一致）**：当前候选 workflow 的**实际**测试发现模式为 `-p test_check_gccseg.py`（实测 `git show <候选>:.github/workflows/scp-harness-gate.yml` 第 28 行）⇒ **CI 只触发** `tests/test_check_gccseg.py`（本轮实跑 **Ran 14 tests OK, exit=0**，原始输出见 `tests/ci_equivalent.log` 第 2 段）；`tests/test_goal_lock.py` **不再被 CI 触发**（隔离前被 `-p 'test_*.py'` 间接覆盖，隔离后连间接覆盖也失去）；`scripts/check_goal_invariants.py` / `scripts/check_goal_lock.py` 两个 CLI **未被 CI 门禁直接调用**。本地全量 `python3.11 -m unittest discover -s tests -p 'test_*.py' -v` → **Ran 37 tests OK, exit=0**，基线 main `1e704153` 同法 → **Ran 7 tests OK, exit=0**（无新增失败）—— ★ 该 37 例是**本地全量自测**，**不得**表述为 CI 覆盖；三个伴随检查器实跑输出见 `tests/checkers_candidate_branch.log`（★ 其中 `check_goal_invariants.py` 与 `check_goal_lock.py` **只跑了 `--help`**（exit=0）—— 二者无 baseline/candidate 入参形态的门禁调用形态，故本席只能确认其 CLI 可加载，**不可把 `--help` 说成「结构门禁实跑」**，且其结构门禁效果**当前不受 CI 覆盖**）。安全门禁（`cangjie-gm/tools/repository_safety_gate.py`）**14 次实跑**（RUN A–N，逐次原始输出见 `security_gate.log`）：**RUN A exit=2 [PROTECTED_PATH]**（**隔离前**的实跑：唯一阻塞＝PR#17 的 `.github/workflows/scp-harness-gate.yml` 属受保护路径；测**代码候选面** 26 paths —— 同一 blocker 已由本轮隔离消除，同尺复跑见 RUN K）、**RUN B exit=0**（除 CI 外的 25 个路径全 PASS；测**代码候选面**）、**RUN C exit=0**（证据层 **27** 文件全 PASS —— 2026-12-24 司仓在**该次实跑当场**的证据集上重跑，原 24 更正为 27；**该 27 只是 RUN C 实跑当场的历史规模，不代表最新规模**。最新规模见本行末「本轮证据集规模 = 29 个文件」）、**RUN D exit=0**（2026-12-24 司仓按第八轮独立复核坐实的「计数陈旧」缺陷**实跑重生成**：证据集新增 `raw/pr2_blob_evolution.txt` 后 `git ls-tree -r --name-only HEAD evidence/CLEAR-03/` 实测 **28** 个文件，门禁实跑 `staged_files=28`／`index_files=70` 逐字一致；相对 RUN C 仅 staged_files 27→28、index_files 69→70，`status PASS`／`reasons []`／`head_files 42`／`out_of_scope []`／`protected_touches []`／`secret_hits []`／`conflicts 0` **逐字不变** ⇒ 新增证据文件未引入越界/受保护触碰/凭据/冲突）、**RUN E exit=0**（2026-12-24 司仓：新增自检脚本 `tests/check_evidence_counts.py` 后证据集 28→29，再次**实跑**门禁：`staged_files=29`／`index_files=71`，相对 RUN D 仅 +1 文件、其余字段逐字不变）、**RUN F exit=0**（2026-12-24 司仓：第十轮复核返修——证据层正文与自检脚本有改动、文件集合不变，对**改动后的内容**再实跑一次门禁：`staged_files=29`／`index_files=71`，相对 RUN E 逐字段**逐字不变** ⇒ 新增正文与判据 1h 未引入越界/受保护触碰/凭据/冲突）、**RUN G exit=0**（2026-12-24 司仓：第十一轮复核返修——`report.md` / `security_gate.log` / `tests/check_evidence_counts.py` 正文与新判据 1i/1j 有改动、文件集合不变（仍 29 个），对**改动后的内容**再实跑一次门禁：`staged_files=29`／`index_files=71`，相对 RUN F 逐字段**逐字不变**）、**RUN H exit=0**（2026-12-24 司仓：对第十一轮返修「措辞收口」后的**最终内容**再实跑一次门禁（NOTE F/G/H 的口径措辞与行号校正，未增删文件、未新增路径/凭据）：`staged_files=29`／`index_files=71`，相对 RUN G 逐字段**逐字不变**）、**RUN I exit=0**（2026-12-24 司仓：对判据 1k 收紧（补 `最新实跑 = RUN <字母>` 形态）与计数口径同步后的内容再实跑一次门禁：`staged_files=29`／`index_files=71`，相对 RUN H 逐字段**逐字不变**）、**RUN J exit=0**（2026-12-24 司仓：第 12 轮独立复核 FAIL 后的返修——`security_gate.log` / `report.md` / `change_surface_attribution.md` / `inventory.md` / `downstream_references.md` 的 now-tense head 绑定全部改历史语境 + 自检脚本判据 1i 收口（仓内一律禁用 now-tense 的 SHA 绑定措辞，命中数必须 = 0）+ 新增判据 1l（Issue#19 软校验）；文件集合未变（仍 29 个）、未新增路径/凭据 ⇒ 对**改动后的最终内容**再实跑一次同款门禁：`staged_files=29`／`index_files=71`，相对 RUN I 逐字段**逐字不变** ⇒ 本轮证据层的最终门禁结论为 PASS）、**RUN L exit=0**（2026-12-24 司仓：受保护路径隔离后的证据层重绑内容再实跑：`staged_files=29`／`index_files=71`，相对 RUN J 逐字段**逐字不变**）、**RUN M exit=0**（2026-12-24 席：第 13 轮独立复核 FAIL 坐实的 5 条 findings 消解后的**最终内容**再实跑一次同款门禁：`staged_files=29`／`index_files=71`，相对 RUN L 逐字段**逐字不变** ⇒ 证据层最终门禁结论 = PASS）。、**RUN N exit=0**（2026-12-24 席：第 15 轮独立复核 FAIL 坐实的 4 条 findings 消解 + 同类断言穷举改写后的**最终内容**再实跑一次同款门禁：`staged_files=29`／`index_files=71`，相对 RUN M 逐字段**逐字不变** ⇒ 证据层最终门禁结论 = PASS）★ **口径区分**：RUN A/B/K 测**代码候选面**（26/25/25 paths；B 刻意排除 `.github/` 改动、K 为隔离后同尺复跑 ⇒ 26→25 是范围不同、不是规模回退），RUN C/D/E/F/G/H/I/J/L/M 测**证据层面**（27→28→29→29→29→29→29→29→29→29，单调不减）。★ **本轮隔离效果（RUN K）**：隔离后代码候选面 25 paths 全 PASS、`protected_touches` = **[]**（同尺于 RUN A 的 26 paths ⇒ 受保护路径已不在本 PR 改动面内）。**★ 计数漂移根治**：本专项连续第 6/7/8 轮因「文件计数陈旧」判 FAIL，根因是计数靠**人工同步**；本轮新增**只读自检脚本** `evidence/CLEAR-03/tests/check_evidence_counts.py`，一条命令校验 ①证据集规模三方登记一致 ②PR 改动面计数与 `git diff` 一致 ③PR#2 四产物 blob 绑定 ④PR#2 演进链判定 ⑤**现在时陈旧计数拦截**（散文里带现在时标记的规模断言，其计数必须等于实测规模），退出码 1 即代表下轮复核必然再 FAIL；该脚本首次运行**如实报出 5 项 FAIL**（证明非空跑恒绿），同步后复跑 PASS。**★ 第十轮复核返修**（被复核候选 SHA `21c53394…`，verdict=FAIL）：旧判据只认哨兵与历史计数 ⇒ 拦不住「现在时 + 陈旧计数」的叙述漂移；本轮新增判据 ⑤ 后已做**反向测试**（故意注入一句带现在时标记的旧计数断言 → 脚本 exit=**1**；还原后 → exit=**0** PASS），完整 stdout 见司仓回执 `data/inbox/CLEAR-03/result.json` 的 evidence 条目。**★ 第十一轮复核返修**（事件 ID `bog5d/grill-to-spec#18:REVIEW-bog5d-grill-to-spec-pr18-independent.json@2026-12-24T01:15:20Z`，被复核候选 SHA `f5966de…`，verdict=FAIL）：坐实 4 条缺陷 —— ①PR 正文把 head 绑定为已作废 SHA；②`security_gate.log` 用现在时写「RUN E 仍是最新」；③NOTE G 宣称 `grep "当前 PR head"` 无命中但实测命中 2 处；④自检脚本不拦截「现在时 + 陈旧 head」。本轮消解：PR 正文所有「当前 head」引用改绑本轮复核候选（历史旧 head 改为历史语境）；`security_gate.log` 两处「RUN E 仍是最新」改为历史语境 + 现在时指向最新实跑（**第十一轮当时的指向为 RUN F，该轮门禁实跑续为 RUN G** —— 均为历史语境；当前最新实跑见本文件 `security_gate.log` 的 **RUN M** 段）；NOTE G 检索点改为与实测一致的字符类写法并写明命中位置解释；自检脚本新增判据 ⑥（现在时 + 陈旧 head ⇒ 退出码 1）与判据 ⑦（PR 正文 head 绑定实时核对，含 `--pr-body-file` 离线复核），并完成**反向测试**（注入旧 head ⇒ exit=**1**；还原 ⇒ exit=**0**），完整 stdout 见司仓回执 `data/inbox/CLEAR-03/result.json` 的 evidence 条目。★ **本轮证据集规模 = 29 个文件**（机器可读哨兵 + 自检脚本判据 1 每次机械复算；本仓不写 now-tense 的 head 绑定，见本文件抬头）。无凭据命中、无冲突、无越权。→ `tests/*.log`、`security_gate.log` |
| 4 | 独立验收与签署（15） | **BLOCKED / UNKNOWN** | 本席**未自签**。候选已由司仓运行时推送为 PR#18，可按 SHA 取证；本会话不产生 Dot 签署。已按 §4 向汇总载体 `bog5d/cangjie-gm#497` 提交候选与证据索引（提交记录见下），等待 Dot 按 PR#18 当前 head 出具签署（签署新鲜度以 `gh api repos/bog5d/grill-to-spec/pulls/18 -q .head.sha` 回读值为准）。**所需授权对象：Dot（独立验收）** |
| 5 | 正式合并（15） | **BLOCKED / UNKNOWN** | 本席无合并授权且 forbidden_scope 明令「禁止合并 PR」→ **未合并**。已按规则登记 UNKNOWN：目标分支 `main`（发行线）；所需授权：Owner/司仓授权席，在 Dot 独立签署后按「PR#16 → PR#17 改基 main → PR#15」顺序合规合并并回读（`ls-remote` + API 双回读 + 合后复测）。合并前 base SHA = `1e704153…`；合后回读与复测由授权席执行 |
| 6 | 部署或正式发布（10） | **部分满足（正式合入未完成）** | 规范类资产的「正式合入」= 合入 `main`（本仓 releases=0、tags=0，发行线即 main + `VERSION.md` 索引）→ 因第 5 项 BLOCKED，**尚未正式合入**；「被权威入口实际引用」已达成且给出引用点行号：仓内 `SCP-v3.8.md:67/71/76`、`HARNESS.md:42/45/49`、`GCCSEG.md:24/35`、`SPEC_LIFECYCLE.md:53/54/55/56/60`、`scripts/check_gccseg.py:6/7/136`、`README.md:3/65/71`、`START_HERE.md:3/59/63`、`VERSION.md:1/13`。→ `downstream_references.md` |
| 7 | 真实业务使用及复测（15） | **UNKNOWN** | 新条款尚未进入发行线，下游（司仓 `AGENTS.md` 第 7–8 行只引用 main 的 SCP/HARNESS/BLACKBOX_SEALING）零处引用新条款 → **无「正常入口真实使用」记录**，不以模拟页/本地截图/自评替代。真实使用须在合入 main 并由下游写者补引用后产生。人工干预计数：若不按本轮处置，重复建设 DMYZ 入口与目标不变量硬门的人工成本估 **6–10 人日**（1 份规范 + 1 套伴随检查 + 1 份契约模板 + 下游引用接线）；按本轮候选集成后，合入与下游接线仍需 **1.5–2.5 人日**（独立评审 + 合入回读 + 下游引用更新 + 真实负例取证） |

★ **最新门禁实跑 = RUN N**（= `security_gate.log` 里最后一个 `===== RUN <字母>` 段头；自检脚本判据 1k 实跑逐字校验一致）。

## 第 12 轮独立复核返修（R476）

★ **本段是历史记录**：第 12 轮被复核候选 SHA = `377ce2fa7ca4def17f04740150219c0486247022`（已被司仓代提交后的后续提交取代，不再是 PR head）；基线 SHA = `1e7041534d2d4d258ea859ba6bd8c5664e29137a`；verdict=FAIL（3 findings）；事件工件 sha256 = `534940fc68ecbac3deca745801b88cbb1a33c77736db30ca8a6f8330fc04f11a`。

**机制级根因**：司仓代提交后候选 head 必然前移 ⇒ 席写在**仓内**证据文件里的「now-tense head 绑定 = 被复核候选」立即变陈旧 ⇒ 自检判 FAIL、下一轮复核再判 FAIL；而仓内文件无法绑定「包含自身的那个 commit 的 SHA」（自指哈希不可计算）⇒ **仓内一律禁用 now-tense 的 SHA 绑定措辞**。

**本轮逐条消解（对应 R476 返修单）**：
1. `security_gate.log` / `report.md` / `change_surface_attribution.md`（另加 `inventory.md` / `downstream_references.md`）内的 now-tense head 绑定，全部改写为**历史语境**（轮次 + 被复核候选 SHA + 「已被后续提交取代」）；自检脚本判据 1i 实跑命中数 = 0。
2. now-tense 的 head 绑定**只保留在 PR#18 正文与需求 Issue#19**（GitHub 侧，司仓在代提交后即时改绑）；判据 1j 机械核对 PR 正文，判据 1l 软核对 Issue#19。
3. 自检脚本判据 1i **收口**为「仓内一律禁用 now-tense 的 SHA 绑定措辞（命中数必须 = 0，不设历史语境豁免）」，并保留**截断式 SHA 片段**的同义拦截。
4. 本文件「最新门禁实跑 = RUN N」与 `security_gate.log` 最后一个 RUN 段头逐字一致（判据 1k 实跑 PASS）。
5. 自检脚本实跑 exit=0，stdout 摘要见司仓回执 `data/inbox/CLEAR-03/result.json` 的 evidence 条目。
6. 未改 `.github/workflows/` 下任何文件（该文件由并发写入方改动，未纳入本席改动面）；未自行 commit / push（提交由司仓运行时 `artifacts.auto_commit` 执行）；本席**未自签独立 PASS**。


## 第 13 轮独立复核 FAIL 消解（2026-12-24，绑定被复核候选 `dcb6512c…`）

★ **本段是历史记录**：第 13 轮被复核候选 SHA = `dcb6512c5a4c19d020a14796791aa57ebf6756ef`（已被司仓代提交后的后续提交取代）；基线 SHA = `1e7041534d2d4d258ea859ba6bd8c5664e29137a`；verdict = FAIL（5 findings：3 high + 2 medium）；复核产物 = `REVIEW-bog5d-grill-to-spec-pr18-independent.json`（reviewed_at 2026-12-24T05:22:14Z，head_sha 与被复核候选逐字相等）。

| # | 级别 | finding（复核席原话摘要） | 本轮消解 | 改后位置 |
|---|---|---|---|---|
| 1 | high | PR 正文断言「PR head 与历史候选 `96af2f63e7af…` 之间只差 `evidence/CLEAR-03/**` 的追加」，与实测 diff 不符（实测含 `.github/workflows/scp-harness-gate.yml`，即隔离动作本身） | 改为历史语境 + 写出实测口径（30 个路径 / 54 个文件 / `.github/` 命中 0） | PR 正文「需求关联与候选绑定」段；本文件抬头；`inheritance.md` 抬头；`security_gate.log` SCOPE NOTE |
| 2 | medium | 正文计数口径「55 个文件 / 10 次（RUN A–J）」与实测不符（54 个文件；门禁日志 12 个段头且无 RUN J 段头） | 改写为同口径：改动面 54；段头字母唯一化（原误标为 `RUN L` 的第 12 轮返修实跑段按正文口径改标为 `RUN J`）+ 本轮内容变更后复跑续为 RUN M ⇒ 段头 13 个（RUN A–M）★ 该口径为**第 13 轮当时**的计数；其后第 15 轮返修复跑续为 **RUN N** ⇒ 当前段头 **14 个**（RUN A–N） | PR 正文「第 11 轮返修」段计数口径；`report.md` 第 3 项与证据索引；`security_gate.log` 全文计数与指向 |
| 3 | medium | `inventory.md` / `inheritance.md` / `report.md` / `security_gate.log` 的现在时核验句已陈旧 | 逐处改为历史语境（同源的「只追加 `evidence/CLEAR-03/**`」断言：`report.md` 抬头、`inheritance.md` 抬头、`security_gate.log` SCOPE NOTE、`change_surface_attribution.md` §4、`inventory.md` 抬头；SCOPE NOTE：`security_gate.log` 抬头段；改动面 55→54：`report.md` 抬头与 `change_surface_attribution.md` §4；RUN 指向：`security_gate.log` NOTE F/G/H/I 段与 `report.md` 的「最新门禁实跑」行） | ★ 第 15 轮复核实测：`inventory.md` 抬头第 7–15 行仍是现在时 ⇒ 第 13 轮那一行的「改写已完成」自述**与实测不符**；本轮按上列逐处清单补改 `inventory.md` 抬头，并把本行的自述改为**可核对的逐处清单**（不再使用无法逐条核对的整体性自述），复发由自检脚本判据 1n 机械拦截 |
| 4 | medium | `security_gate.log` 无 RUN J 段头却仍以现在时指向 RUN J；`report.md` 亦指向 RUN J | 段头标签按正文口径更正（误标 `RUN L` 的第 12 轮返修实跑段改标为 `RUN J`）⇒ 文件内段头字母唯一（A–M）；该轮现在时指向改指当时最新段头 **RUN M**（★ 历史语境；其后第 15 轮返修复跑续为 **RUN N** ⇒ 当前指向 = RUN N） | `security_gate.log` 段头与 NOTE 段；`report.md` 第 3 项、「最新门禁实跑」行与第 12 轮段第 4 条 |
| 5 | medium | G7「仅经单测间接覆盖」与隔离后 CI 不再触发 `tests/test_goal_lock.py` 矛盾；`inventory.md` 的 PR#18 阻塞点过时 | G7 改为「隔离后 CI 的发现模式为 `-p test_check_gccseg.py` ⇒ 连间接覆盖也一并失去」；`inventory.md` PR#18 阻塞点改为「本 PR 已不触碰受保护路径，剩 Dot 签署 + 合并授权」 | PR 正文「已知缺口」G7；`report.md` 缺口摘要 G7；`inheritance.md` G7 行；`inventory.md` PR#18 行 |

★ **本轮实测（可原样复跑）**：PR 改动面 = 54 个文件（`git diff --name-only 1e704153..HEAD`）；`.github/` 命中数 = 0（`git diff --name-only 1e704153..HEAD | grep -c '^\.github/'`）；门禁段头 = 13 个（★ 第 13 轮当时的计数；当前 = 14 个，RUN A–N）（`grep -c '^===== RUN ' evidence/CLEAR-03/security_gate.log`），字母唯一（A–M），该轮末次实跑 = RUN M（★ 历史语境；当前最新实跑 = RUN N，见 `security_gate.log` 的 RUN N 段；exit=0，`staged_files=29`／`index_files=71`）。
★ **未闭合**：独立 PASS 由独立监理（Dot）出具，本席**不自签**；七项固定一级分母的第 4/5/6/7 项仍为 UNKNOWN / BLOCKED。


## 第 15 轮独立复核 FAIL 消解（2026-12-24，绑定被复核候选 `302996e3c166b0c82d380f40861a48eeee8101b9`）

★ 本段是历史记录：第 15 轮被复核候选 SHA = `302996e3c166b0c82d380f40861a48eeee8101b9`（第 15 轮独立复核的对象；**已被司仓代提交后的后续提交取代**，不再是 PR head）；基线 SHA = `1e7041534d2d4d258ea859ba6bd8c5664e29137a`；复核产物 = `REVIEW-bog5d-grill-to-spec-pr18-independent.json`（reviewed_at 2026-12-24T06:37:38Z，verdict=FAIL，4 findings：2 high + 2 medium）。

| # | 级别 | finding（复核席原话摘要） | 本轮消解 | 改后位置 |
|---|---|---|---|---|
| 1 | high | `inventory.md` 第 7–15 行仍以现在时断言「只追加 `evidence/CLEAR-03/**`」「只差 `evidence/CLEAR-03/**`」「结果应全部落在 `evidence/CLEAR-03/` 之下」，与实测（30 个路径 = 29 + 1）矛盾 | 改为历史语境 + 写出实测口径（30 个路径 = 29 个 `evidence/CLEAR-03/` 文件 + 1 个 `.github/workflows/scp-harness-gate.yml`；相对基线 54 个文件、`.github/` 命中 0） | `inventory.md` 抬头第 7–12 行（逐行改写为「历史语境 · 已作废的旧断言」两条 + 「实测口径」两条 + head 回读口径一条） |
| 2 | high | PR 正文第 164 行与本文件第 65 行把第 13 轮的现在时核验句写成**整体性自述**（复核席原话：「…改写为历史语境」），而 `inventory.md` 抬头当轮并未改 ⇒ 自述与仓内事实矛盾 | 删掉该整体性自述，改为**逐处清单**（文件 + 行号）；并按 finding1 补改 `inventory.md` 抬头 | 本文件第 65 行（第 13 轮消解表第 3 行）、本节（本文件新增段）、PR#18 正文的第 13 轮段与新增第 15 轮段 |
| 3 | medium | `tests/ci_equivalent.log` 抬头仍称「CI-equivalent run」，而其命令是隔离前的 `-p 'test_*.py'`（Ran 37）；当前候选 workflow 的实际发现模式是 `-p test_check_gccseg.py`（复核席实跑 = Ran 14） | 该文件拆为两段：第 1 段 = 隔离前的全量单测（历史语境，Ran 37 属实）；第 2 段 = 本轮按当前 workflow 的实际命令实跑（`-p test_check_gccseg.py` ⇒ Ran 14 / OK / exit=0）+ workflow 的另两步 fixture 实跑 | `tests/ci_equivalent.log` 抬头与第 2 段 |
| 4 | medium | 本文件第 3 项仍写两个伴随检查器的结构门禁效果由 `tests/test_goal_lock.py` 单测覆盖，与同文件 G7（隔离后 CI 只触发 `-p test_check_gccseg.py`）矛盾 | 第 3 项改为当前 CI 真实覆盖口径：CI 只触发 `tests/test_check_gccseg.py`（Ran 14）；`tests/test_goal_lock.py` 不再被 CI 触发；两个 CLI 未被 CI 直接调用；本地全量 37 例只能表述为**本地全量自测** | 本文件第 3 项（表格第 34 行）与 G7 行 |

★ **机制级修复（第 15 轮返修单第 0 节的根因）**：本轮不再按「被点名的文件」改，而是按**断言类型**穷举 —— 自检脚本 `tests/check_evidence_counts.py` 新增三条机械判据（词表见脚本内 `COMPLETENESS_RE` / `SCOPE_ASSERTION_RE` / `workflow_discover_pattern()`）：
- **判据 1m（完备性断言守卫）**：全部登记文件 + PR#18 正文 + Issue#19 里，凡「…改写完毕 / …一致 / …消解 / …消除」这类**整体性自述**，所在行必须能机械列出它声称覆盖的**具体文件 + 位置**；无法机械核对者 ⇒ exit=1；且它引用的登记文件必须在判据 1i / 1n 下干净，否则 exit=1。
- **判据 1n（同源范围断言穷举）**：同源范围断言逐处输出**文件 + 行号**；出现在现在时语境 ⇒ exit=1（直接拦截 finding1 的复发）。
- **判据 1o（CI 覆盖口径一致性）**：以 `git show <候选>:.github/workflows/scp-harness-gate.yml` 的实际 `-p` 模式为准，校验本文件与 `inheritance.md` 的 CI 覆盖表述 ⇒ 不一致 exit=1（拦截 finding3 / finding4 的复发）。

★ 本轮改动范围：`evidence/CLEAR-03/` 下 7 个文件（`inventory.md` / `report.md` / `inheritance.md` / `security_gate.log` / `change_surface_attribution.md` / `tests/ci_equivalent.log` / `tests/check_evidence_counts.py`）+ PR#18 正文；**未改** `.github/workflows/**`、规范正文、生产代码、CI 规则；本席**未自签独立 PASS**（独立 PASS 由独立监理出具）。
★ **门禁**：本轮改写后的内容再实跑一次同款门禁 ⇒ **RUN N**（exit=0，`staged_files=29`／`index_files=71`，与 RUN M 逐字段一致；原始输出见 `security_gate.log` 的 RUN N 段）。
★ **计数口径**：证据集规模 = **29 个文件**（机器可读哨兵 + 判据 1 每次机械复算）｜PR 改动面 = **54 个文件**｜安全门禁实跑 = **14 次**（RUN A–N）。

## 第 17 轮（按独立监理 Dot R16 裁定收口）：实质变更、验证与遗留登记

★ 本轮**只做三件实质事**（G1 最小直接继承 / G4 最小语义继承 / G3 真实下游采用路径），并如实登记第 17 轮返修单第 4 节的 6 条 findings；**未**为文字计数增删任何判据条数或历史段落。

### 一、三件实质事

1. **G1 最小直接继承**：候选 `DMYZ.md` 新增「角色与最少加载的规则」小节 —— 标题第 13 行、表头第 15 行、表体第 17–22 行（Planner / 指令作者 / Executor / Dispatcher / Reviewer / 当前角色不变 六行）、逐字保留语义第 24 行。继承来源 = PR#12 `DMYZ.md` 第 7–16 行（未合并分支）。约束核验：`git diff --numstat DMYZ.md` = `13	0`（只新增、零删除）；候选既有段落未删改；表内规则文件名均为候选仓内真实存在的文件（`README.md`、`START_HERE.md`、`SCP-v3.8.md`、`HARNESS.md`、`docs/CONSTRUCTION_INSTRUCTION.md`、`docs/AI_CAPABILITY_ROUTING.md`）。登记见 `inheritance.md` §5.1。
2. **G4 最小语义继承**：候选 `docs/MODEL_CAPABILITY_PRESERVATION.md` 七项中央原则（第 7–13 行）原样保留、未改一字；仅在第 25 行补一条「原始输出 / 评价者（须非作者）/ 评价时间 / 反例（失败案例）」四要素证据语义保留句（`git diff --numstat` = `2	0`）；竞争分支 `docs/MODEL_CAPABILITY.md` 与 `templates/DMYZ_V4.1.md` 保持原样、不删除、不合并。登记见 `inheritance.md` §5.2。
3. **G3 真实下游采用路径**：引用点定位与下游实测读数见 `downstream_references.md` §4 —— 条款 A（`DMYZ.md` 第 13–24 行）与条款 B（`docs/MODEL_CAPABILITY_PRESERVATION.md` 第 25 行）所属文档的仓内引用点为 `SCP-v3.8.md:76`、`HARNESS.md:49`、`GCCSEG.md:35`、`SPEC_LIFECYCLE.md:55`、`SPEC_LIFECYCLE.md:56`、`README.md:3`、`START_HERE.md:3`、`VERSION.md:1`；下游 `AGENTS.md` 第 7–8 行与 `HARNESS.md` 第 13 行**只引用 main 的既有规范**，四个新条款关键词（`GOAL_LOCK_V1` / `GOAL_INVARIANT_INHERITANCE` / `MODEL_CAPABILITY_PRESERVATION` / `DMYZ`）在下游 `.md` 中**各 0 命中** ⇒ G3 **未闭合**，第 6/7 项**仍为 UNKNOWN**（「引用点存在」≠「真实业务使用已发生」）。

### 二、本轮实跑验证（命令 + 退出码）

| 验证项 | 命令 | 结果 |
|---|---|---|
| 仓库本地全量单测 | `python3.11 -m unittest discover -s tests -p 'test_*.py' -v` | `Ran 37 tests` / `OK` / exit=0 |
| 当前候选 workflow 实际发现模式的等价命令 | `python3.11 -m unittest discover -s tests -p test_check_gccseg.py` | `Ran 14 tests` / `OK` / exit=0 |
| 证据集自检脚本 | `python3.11 evidence/CLEAR-03/tests/check_evidence_counts.py --base 1e7041534d2d4d258ea859ba6bd8c5664e29137a` | 结论 PASS / exit=0 |
| 仓库自带安全门禁（代码候选面） | 克隆本席工作树 → 检出基线 → 应用候选 diff（排除 `evidence`）→ `git add -A` → `python3.11 <GM_REPO>/tools/repository_safety_gate.py --repo <scratch>/repo --allow docs/ --allow scripts/ --allow tests/ --allow templates/ --allow DMYZ.md --allow GCCSEG.md --allow HARNESS.md --allow README.md --allow SCP-v3.8.md --allow SPEC_LIFECYCLE.md --allow START_HERE.md --allow VERSION.md` | `status=PASS` / `reasons=[]` / `staged_files=25` / `out_of_scope=[]` / `protected_touches=[]` / `secret_hits=[]` / `conflicts=0` / exit=0 |
| 仓库自带安全门禁（证据层面） | 克隆本席工作树 → 检出基线 → `git read-tree HEAD` → 复制 `evidence/CLEAR-03` → `git add evidence` → `python3.11 <GM_REPO>/tools/repository_safety_gate.py --repo <scratch>/repo2 --allow evidence/` | `status=PASS` / `reasons=[]` / `staged_files=29` / `out_of_scope=[]` / `protected_touches=[]` / `secret_hits=[]` / `conflicts=0` / exit=0 |

★ 安全门禁本轮**未豁免**：受保护路径 `.github/` 的命中数仍为 0（本 PR 改动面不触碰该路径），凭据命中 0、越界路径 0、冲突 0。

### 三、已如实登记、按 Dot R16 裁定本轮**不返修**的 6 条 findings

第 17 轮返修单第 4 节所列 6 条均为**文字计数漂移**；按独立监理 Dot R16（2026-12-24T07:37:12Z）裁定「新 273 行证据自检不是任何原产品硬门，不继续为文字计数重派」，本轮**不返修**（未改 `security_gate.log` 的历史段落，未扩写 `evidence/CLEAR-03/tests/check_evidence_counts.py` 的判据条数）。**本段即为登记处**：

| # | finding | 实测位置（可复核） | 本轮处置 |
|---|---|---|---|
| 1 | 第 3 项表格行仍以现在时把「当前最新实跑」指向 RUN M 段（实测末段为 RUN N） | `evidence/CLEAR-03/report.md` 第 34 行 | 登记，不返修 |
| 2 | 第 3 项口径区分列表漏列 RUN N | `evidence/CLEAR-03/report.md` 第 34 行 | 登记，不返修 |
| 3 | 门禁日志维护纪律段仍写「当前 = 13：…L/M」 | `evidence/CLEAR-03/security_gate.log` 第 271 行 | 登记，不返修 |
| 4 | 门禁日志同段写「当前 = 13（RUN A–N）」自相矛盾（实测段头 14 个） | `evidence/CLEAR-03/security_gate.log` 第 341 行 | 登记，不返修 |
| 5 | 证据索引未登记自检判据 1m / 1n / 1o | `evidence/CLEAR-03/report.md` 第 97 行起的证据索引表 | 登记，不返修 |
| 6 | 自检脚本判据 1k 的匹配形态过窄 | `evidence/CLEAR-03/tests/check_evidence_counts.py` 第 235 行与第 671 行 | 登记，不返修 |

复核命令：`grep -c '^===== RUN ' evidence/CLEAR-03/security_gate.log` = **14**（实测）；`grep -n '当前 = 13' evidence/CLEAR-03/security_gate.log` = 第 271、341 行（实测）。

### 四、本轮**未做**与仍然 UNKNOWN / BLOCKED 的项

- **未做**：合并 PR（forbidden_scope 明令禁止）⇒ 第 5 项仍为 **BLOCKED / UNKNOWN**；未自签独立 PASS ⇒ 第 4 项仍为 **BLOCKED / UNKNOWN**（须独立监理 Dot 按候选 head 出具签署）；未改下游仓（下游只读）⇒ 第 6/7 项仍为 **UNKNOWN**；未改 `.github/workflows/**`、未改生产·名册·台账·CI；未自行 commit / push（提交由司仓运行时 `artifacts.auto_commit` 执行）。
- **最小下一步**：①独立监理对本候选出具绑定同一 head 的签署 → ②授权席按合规顺序把候选合入 main 并双回读（`ls-remote` + API）→ ③下游写者在 `AGENTS.md` / `HARNESS.md` 增加条款 A / 条款 B 的引用行并回读 ⇒ 才能产生第 6/7 项所需的「正式入口 + 真实引用 + 真实使用」证据。

## 真实交付缺口清单（摘要，详见 `inheritance.md` §3）

G1 DMYZ V4.0 角色—最少加载规则对照表未逐字保留 → **本轮已闭合**（最小直接继承补入候选 `DMYZ.md` 第 13–24 行，见 `inheritance.md` §5.1）｜G2 PR#17 的 CI 改动属受保护路径（**本 PR 已隔离、不再构成阻塞；该改动的授权仍留在 PR#17 的原授权门**）｜G3 下游司仓入口零引用新条款（**未闭合**：候选未入 main，引用点定位与下游实测读数见 `downstream_references.md` §4）｜G4 无 PR 分支 `policy/model-capability-no-degradation-20261201` 与 PR#15 竞争 → **本轮已闭合**（判 C，保守保留 + 最小语义继承，见 `inheritance.md` §5.2）｜G5 三条候选未获独立语义评审未入 main｜~~G6 候选分支未推送~~（已闭环：已推送为 PR#18）｜**G7（2026-12-24 独立复核席坐实）两个新随父 PR 集成的检查器 `scripts/check_goal_invariants.py` 与 `scripts/check_goal_lock.py` 被 `README.md:67/71`、`SPEC_LIFECYCLE.md:53/54/60`、`docs/GOAL_INVARIANT_INHERITANCE.md:16`、`docs/GOAL_LOCK_V1.md:23` 引用为规范检查器，但 CI workflow 只直接调用 `scripts/check_gccseg.py`，这两个 CLI **未被 CI 门禁直接调用**；**本轮隔离后**基线 CI 的发现模式为 `-p test_check_gccseg.py`，`tests/test_goal_lock.py` 不再被 CI 触发 ⇒ 连间接覆盖也一并失去（隔离前为 `-p 'test_*.py'` 间接覆盖）。阻塞点：规范正文声明的检查器不在 CI 门禁里。最小解法：把两个 CLI 加进 `.github/workflows/scp-harness-gate.yml` 的 step —— 但该文件属受保护路径（G2），**须 Owner 授权后由授权席执行**；本专项与司仓均未擅自改 CI。所需授权：Owner**。

## 证据索引

| 文件 | 内容 |
|---|---|
| `inventory.md` | 逐项裁定表（PR 17 / 分支 19 / issue 1） |
| `inheritance.md` | 继承矩阵 + 真实交付缺口清单 + 集成 diff 摘要 |
| `downstream_references.md` | 下游权威入口引用点行号 + 生效状态声明 |
| `security_gate.log` | 安全门禁 **14 次实跑**（RUN A–N）原始输出（exit 2 / 0 ×13；RUN A/B/K 测代码候选面，RUN C/D/E/F/G/H/I/J/L/M/N 测证据层面）+ 逐轮返修逐条消解说明（NOTE F / NOTE G / NOTE H / NOTE I） |
| `tests/unittest_candidate_branch.log` | 候选分支测试原始输出（37 tests, exit=0） |
| `tests/unittest_baseline_main_1e704153.log` | 基线 main 测试原始输出（7 tests, exit=0） |
| `tests/checkers_candidate_branch.log` | 三个结构检查器实跑输出（含反例 fixture 期望 FAIL） |
| `raw/*.json`, `raw/*.txt` | GitHub API 原始返回与祖先/内容比对原始输出 |
| `tests/check_evidence_counts.py` | 证据集计数自检脚本（判据 ①–⑧ + 1l：规模三方登记 / PR 改动面计数 / PR#2 blob 绑定 / PR#2 演进链 / **现在时陈旧计数拦截** / **仓内 now-tense SHA 绑定拦截（命中数 = 0，第 12 轮收口）** / **PR 正文 head 绑定实时核对** / **Issue#19 head 绑定（软校验）**）；只读脚本，exit=1 即代表下一轮独立复核必然再判 FAIL |
