# Spec Lifecycle

```text
Idea
→ Intake
→ Grill (P0/P1/P2)
→ GCCSEG Check
→ Converge
→ Spec
→ Architecture
→ Project Roadmap
→ Current Phase
→ Spike? (only if necessary)
→ Plan
→ Tasks / Work Packages
→ SCP Preflight
→ Implement
→ Evidence
→ Gate
→ Phase Advance?
   ├─ Yes → next Phase / Parent / Tasks
   └─ No  → only then evaluate PROJECT_COMPLETE
→ Handoff / Freeze
```

## Lifecycle invariant

**Phase completion ≠ Project completion。**

多阶段项目必须有 `PROJECT_ROADMAP.md`。只要其中
`PROJECT_COMPLETE = false`，当前 Phase PASS 后就必须继续读取下一 Phase，
不能因为阶段汇报、V1 可演示或某个 Parent 完成而整体封箱。

详见 `PROJECT_ROADMAP.md`。

## Spike 的定义

Spike 只用于验证一个会改变技术方案的未知，例如：
- 某同步工具是否支持既有大文件只传差异
- 某第三方 API 是否能返回必须的字段
- 某模型在固定样本上的质量是否达标

Spike 必须：
- 单问题
- 时间盒化
- 有明确结论格式
- 不演变成正式产品代码

## 采用的强制补充（与 SCP v3.8 兼容）

以下补充复用同一 Goal Contract / GCCSEG，不新增控制面；每条都须先独立评审并合入生效分支后才对新任务生效，存量与在建任务仍按冻结的验收尺：

- [目标不变量与能力继承 V1.0](docs/GOAL_INVARIANT_INHERITANCE.md)：集成、迁移、升级、替换既有资产前先冻结原意、必继承资产与能力基线；伴随检查 `scripts/check_goal_invariants.py`。
- [六层目标锁定 V1.0](docs/GOAL_LOCK_V1.md) + [十二项开发契约](templates/GOAL_LOCK_CONTRACT.md)：意图、规格、施工、证据、裁决、收敛六层；伴随检查 `scripts/check_goal_lock.py`。
- [模型能力保护补充](docs/MODEL_CAPABILITY_PRESERVATION.md)：区分硬约束与可选能力，认知类中大型工程按需裸模型业务对照。
- [统一工程入口](DMYZ.md)：角色识别、派工与接棒入口（V4.2 候选，未合并前不宣称生效）。

## Gate 与证据入口

- 结构检查：`scripts/check_gccseg.py`（3.8 机器契约）、`scripts/check_goal_invariants.py`、`scripts/check_goal_lock.py`。
- 结构 PASS 不等于语义或真实业务验收；语义由独立 Reviewer 与真实业务证据给出。
