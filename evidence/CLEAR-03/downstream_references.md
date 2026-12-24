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
