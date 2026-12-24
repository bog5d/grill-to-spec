# CLEAR-03 · 下游权威入口对新合入条款的实际引用（引用点行号）

- 被验对象：候选 `96af2f63e7af7dae24be257585dfbcf4023714a1`（本地 `feat/CLEAR-03`，未合入 main）
- 生效状态：**新条款处于候选状态**（本轮基线 main = `1e704153…`，不含这些文件）。下表区分「仓内权威入口对候选条款的引用」与「下游仓（只读）对已生效 main 的引用」。
- 取证命令（可原样复跑）：
  ```bash
  cd <grill-to-spec worktree>   # 本席独占写工作树
  git rev-parse HEAD
  grep -n "GOAL_INVARIANT_INHERITANCE\|GOAL_LOCK_V1\|MODEL_CAPABILITY_PRESERVATION\|DMYZ" SCP-v3.8.md HARNESS.md GCCSEG.md SPEC_LIFECYCLE.md README.md START_HERE.md VERSION.md
  grep -n "check_goal_invariants\|check_goal_lock\|companion" scripts/check_gccseg.py
  ```

## 1. grill-to-spec 仓内权威入口（候选态，行号对应 `96af2f6`）

| 入口 | 引用点行号 | 引用内容 | 引用形式 |
|---|---|---|---|
| `SCP-v3.8.md` | 67 | `docs/GOAL_INVARIANT_INHERITANCE.md`（目标不变量与能力继承 V1.0，§1/§3A 强制补充） | 条款正文 |
| `SCP-v3.8.md` | 71 | `docs/GOAL_LOCK_V1.md` + `templates/GOAL_LOCK_CONTRACT.md`（六层目标锁定 + 十二项契约） | 条款正文 |
| `SCP-v3.8.md` | 76 | `docs/MODEL_CAPABILITY_PRESERVATION.md`（模型能力保护补充，限定 §8 确定性规则适用范围） | 条款正文 |
| `HARNESS.md` | 42 | `docs/GOAL_INVARIANT_INHERITANCE.md`（P0 目标不变量与能力继承 Gate） | 条款正文 |
| `HARNESS.md` | 45 | `docs/GOAL_LOCK_V1.md` + `templates/GOAL_LOCK_CONTRACT.md` | 条款正文 |
| `HARNESS.md` | 49 | `docs/MODEL_CAPABILITY_PRESERVATION.md`（能力反降级与业务效果 Gate） | 条款正文 |
| `GCCSEG.md` | 24 | `docs/GOAL_INVARIANT_INHERITANCE.md`（伴随结构检查） | 条款正文 |
| `GCCSEG.md` | 35 | `docs/MODEL_CAPABILITY_PRESERVATION.md` | 条款正文 |
| `SPEC_LIFECYCLE.md` | 53 | `docs/GOAL_INVARIANT_INHERITANCE.md` + `scripts/check_goal_invariants.py` | **本席补齐**（原文件零引用） |
| `SPEC_LIFECYCLE.md` | 54 | `docs/GOAL_LOCK_V1.md` + `templates/GOAL_LOCK_CONTRACT.md` + `scripts/check_goal_lock.py` | **本席补齐** |
| `SPEC_LIFECYCLE.md` | 55 | `docs/MODEL_CAPABILITY_PRESERVATION.md` | **本席补齐** |
| `SPEC_LIFECYCLE.md` | 56 | `DMYZ.md`（V4.2 候选，未合并前不宣称生效） | **本席补齐** |
| `SPEC_LIFECYCLE.md` | 60 | 三个结构检查器入口（`check_gccseg.py` / `check_goal_invariants.py` / `check_goal_lock.py`） | **本席补齐** |
| `scripts/check_gccseg.py` | 6 | `scripts/check_goal_invariants.py`（伴随检查器指针） | **本席补齐** |
| `scripts/check_gccseg.py` | 7 | `scripts/check_goal_lock.py` | **本席补齐** |
| `scripts/check_gccseg.py` | 136 | usage 提示追加伴随检查器路径（仅 stderr 文案，不改校验逻辑） | **本席补齐** |
| `README.md` | 3 | `docs/MODEL_CAPABILITY_PRESERVATION.md` + `DMYZ.md`（V4.2 候选标注） | 候选自带 |
| `README.md` | 65 | `docs/GOAL_INVARIANT_INHERITANCE.md` | 候选自带 |
| `README.md` | 71 | `docs/GOAL_LOCK_V1.md` + `templates/GOAL_LOCK_CONTRACT.md` + `scripts/check_goal_lock.py` + `tests/test_goal_lock.py` | 候选自带 |
| `START_HERE.md` | 3 | `DMYZ.md` + `docs/MODEL_CAPABILITY_PRESERVATION.md` | 候选自带 |
| `START_HERE.md` | 59 | `docs/GOAL_INVARIANT_INHERITANCE.md` + 反面案例 | 候选自带 |
| `START_HERE.md` | 63 | `docs/GOAL_LOCK_V1.md` + `templates/GOAL_LOCK_CONTRACT.md` | 候选自带 |
| `VERSION.md` | 1 | DMYZ V4.2 / 模型能力保护（明示 **candidate，not effective on main**） | 候选自带 |
| `VERSION.md` | 13 | 目标不变量与能力继承 V1.0（明示 candidate，independent review and merge required） | 候选自带 |

判定：**仓内 5 个点名入口中 4 个（HARNESS / GCCSEG / SPEC_LIFECYCLE / check_gccseg.py）已实际引用新条款**；其中 `SPEC_LIFECYCLE.md` 与 `scripts/check_gccseg.py` 的引用点由本席补齐（原候选未引用，属真实缺口，已在 `inheritance.md` §3 说明）。`SCP-v3.8.md` 作为规范正文本身承载新条款。

## 2. 下游仓（只读，未改）引用现状

| 下游仓/入口 | 现状引用行号 | 对新条款的引用 | 判定 |
|---|---|---|---|
| `bog5d/cangjie-gm` `AGENTS.md` | 第 7 行：`grill-to-spec/SCP-v3.8.md` 与 `HARNESS.md`（main 链接）；第 8 行：`docs/BLACKBOX_SEALING.md` | **零处**引用 `GOAL_LOCK_V1` / `GOAL_INVARIANT_INHERITANCE` / `MODEL_CAPABILITY_PRESERVATION` / `DMYZ` | **未满足（缺口 G3）**：候选未入 main，下游写者本席无权修改；需先合入 main，再由 cangjie-gm 写者补引用行并回读 |
| `bog5d/cangjie-gm` `HARNESS.md` / `GCCSEG` / `SPEC_LIFECYCLE` | 引用 main 的 v3.8 入口 | 同样零处引用新条款 | 同上（缺口 G3） |

取证命令（只读）：
```bash
cd <cangjie-gm worktree>        # 下游仓，只读
grep -n "grill-to-spec\|SCP-v3.8\|HARNESS.md\|GCCSEG" AGENTS.md
grep -rn "GOAL_LOCK_V1\|GOAL_INVARIANT_INHERITANCE\|MODEL_CAPABILITY_PRESERVATION\|DMYZ" --include=*.md . | grep -v "^./data/"
```

## 3. 生效状态声明（防止候选冒充现行规范）

- `origin/main` HEAD = `1e7041534d2d4d258ea859ba6bd8c5664e29137a`，**不含** `DMYZ.md`、`docs/MODEL_CAPABILITY_PRESERVATION.md`、`docs/GOAL_INVARIANT_INHERITANCE.md`、`docs/GOAL_LOCK_V1.md`、`scripts/check_goal_lock.py`、`scripts/check_goal_invariants.py`（`git rev-parse origin/main:<path>` → MISSING，证据 `raw/blob_compare_pr12_pr15.txt` 同批命令）。
- 现行（已生效）规范仍是：SCP v3.8 + `docs/DELIVERY_CLOSURE.md`（v3.8 交付补充）+ `docs/BLACKBOX_SEALING.md` + `docs/INCIDENT-20261014-GM-GOAL-DRIFT.md`，见 `VERSION.md` 与 `README.md`（main 版本）。
- 本轮所有新条款一律标注为「候选 / 随独立评审与合入后生效」，未在任何入口宣称现行。

## 4. 第 17 轮补登 · G3 真实下游采用路径（引用点定位 + 可核对路径）

### 4.1 本轮新增/继承条款的仓内引用点（本轮只补入两条条款）

- **条款 A** = 候选 `DMYZ.md` 第 13–24 行「角色与最少加载的规则」（表头第 15 行、表体第 17–22 行；第 24 行逐字保留「不可访问不得假装已读 / 不可编造未读规则」语义）。
- **条款 B** = 候选 `docs/MODEL_CAPABILITY_PRESERVATION.md` 第 25 行「证据语义保留：原始输出 / 评价者（须非作者）/ 评价时间 / 反例（失败案例）」。

仓内权威入口对这两条所属**文档**的引用点（实测行号）：

| 入口文件 | 引用行号 | 引用的是哪一份文档 | 与本轮条款的关系 |
|---|---|---|---|
| `SCP-v3.8.md` | 76 | `docs/MODEL_CAPABILITY_PRESERVATION.md` | 条款 B 所在文档被规范正文引用 |
| `HARNESS.md` | 49 | `docs/MODEL_CAPABILITY_PRESERVATION.md` | 同上 |
| `GCCSEG.md` | 35 | `docs/MODEL_CAPABILITY_PRESERVATION.md` | 同上 |
| `SPEC_LIFECYCLE.md` | 55 | `docs/MODEL_CAPABILITY_PRESERVATION.md` | 同上（该引用点由本席补齐） |
| `SPEC_LIFECYCLE.md` | 56 | `DMYZ.md` | 条款 A 所在文档被入口引用（该引用点由本席补齐） |
| `README.md` | 3 | `docs/MODEL_CAPABILITY_PRESERVATION.md` + `DMYZ.md` | 两条条款所属文档同时被引用 |
| `START_HERE.md` | 3 | `DMYZ.md` + `docs/MODEL_CAPABILITY_PRESERVATION.md` | 同上 |
| `VERSION.md` | 1 | `docs/MODEL_CAPABILITY_PRESERVATION.md` + `DMYZ.md` | 同上（并明示 candidate，not effective on main） |

★ **诚实口径**：入口文件引用的是**文档**，不是本轮新增的具体行；条款 A / 条款 B 落在文档内的行号见本节开头。合并进 main 后，下游读者经由这些入口即可到达新增条款 —— 这属于「**引用点存在**」，**不等于**「真实业务使用已发生」。

取证命令（可原样复跑）：
```bash
grep -n "MODEL_CAPABILITY_PRESERVATION\|DMYZ" SCP-v3.8.md HARNESS.md GCCSEG.md SPEC_LIFECYCLE.md README.md START_HERE.md VERSION.md
sed -n '13,24p' DMYZ.md
sed -n '25p' docs/MODEL_CAPABILITY_PRESERVATION.md
```

### 4.2 下游权威入口实测读数（只读，本轮未改下游仓）

| 下游入口 | 实测读数 | 是否引用条款 A / 条款 B 所属文档 |
|---|---|---|
| 下游仓 `bog5d/cangjie-gm` 的 `AGENTS.md` 第 7 行 | 引用 main 的 `SCP-v3.8.md` 与 `HARNESS.md` | 否 |
| 下游仓 `bog5d/cangjie-gm` 的 `AGENTS.md` 第 8 行 | 引用 main 的 `docs/BLACKBOX_SEALING.md` | 否 |
| 下游仓 `bog5d/cangjie-gm` 的 `HARNESS.md` 第 13 行 | 引用 `bog5d/grill-to-spec/SCP-v3.8.md` + `HARNESS.md`（main） | 否 |
| 下游仓 `bog5d/cangjie-gm` 全仓 `.md`（排除 `data/`）检索 `GOAL_LOCK_V1` / `GOAL_INVARIANT_INHERITANCE` / `MODEL_CAPABILITY_PRESERVATION` / `DMYZ` | **四个关键词各 0 命中** | **零处引用** |

取证命令（只读，在下游仓根目录执行）：
```bash
grep -n "grill-to-spec\|SCP-v3.8\|HARNESS.md\|GCCSEG\|BLACKBOX" AGENTS.md
grep -rn "GOAL_LOCK_V1\|GOAL_INVARIANT_INHERITANCE\|MODEL_CAPABILITY_PRESERVATION\|DMYZ" --include=*.md . | grep -v "^./data/"
```

### 4.3 生效状态与真实使用（G3 诚实标注）

- 候选**未合入 main**（main 的 HEAD 以 `gh api repos/bog5d/grill-to-spec/commits/main -q .sha` 实时回读为准；实测口径见本文件 §3）⇒ 新增/继承条款**尚未生效**。
- 下游权威入口对条款 A / 条款 B 所属文档的引用数 = **0**（见 §4.2）⇒ G3「真实下游采用」**未闭合**。
- 第 6 项（正式合入 + 被权威入口实际引用）与第 7 项（正常入口真实使用）在本轮**仍为 UNKNOWN**：「引用点存在」不得写成「真实业务使用已发生」，不以模拟页、本地截图或施工自评替代真实使用记录。
- 闭合路径（不需要 Owner 再判文字取舍）：独立监理对本候选出具签署 → 授权席按合规顺序把候选合入 main 并双回读 → 下游写者（唯一写者 = `cangjie-gm`）在 `AGENTS.md` / `HARNESS.md` 增加条款 A / 条款 B 的引用行并回读 ⇒ 才能产生第 6/7 项所需的「正式入口 + 真实引用 + 真实使用」证据。
