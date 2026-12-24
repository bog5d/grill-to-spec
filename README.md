# Grill to Spec · SCP v3.8 / Harness

> 模型能力保护与反降级：[`docs/MODEL_CAPABILITY_PRESERVATION.md`](docs/MODEL_CAPABILITY_PRESERVATION.md)。统一入口：[`DMYZ.md`](DMYZ.md)（V4.2 候选）。认知判断可绕过可选模块；确定性、安全和授权底线不变。

**Grill → Converge → Spec → Architecture → Project Roadmap → Phase → Plan → Tasks → SCP Gate**

一个面向 AI 开发的需求澄清与持续交付方法：先把需求问清楚，再形成可开发、可验收、可交接、可持续推进的施工体系。

## 解决什么问题

AI 开发常见两类失败：
1. 需求没说清楚就开始写代码；
2. 某个 Phase 做完后，AI误以为整个项目结束。

本仓同时解决这两类问题。

## 核心原则

1. 不直接开发，先 Grill。
2. 每轮只问 1–3 个真正改变架构/交付的问题。
3. P0 必须解决；P1 可显式假设；P2 进 backlog。
4. 持续检查 GCCSEG。
5. 足够施工时主动 Converge。
6. 形成 Spec + Architecture + **Project Roadmap** + Plan + Tasks。
7. **Phase completion ≠ Project completion。**
8. 只有重大技术未知才做 Spike。
9. 工程阶段遵守 SCP v3.8，先锁定用户可见终局目标、明确基线和硬门槛，再开发。
10. 非终态自动推进，不因阶段汇报停。
11. 工程进度与终局效果达成率分开，验收对象必须与用户目标同构；见 [GM 目标漂移反面案例](docs/INCIDENT-20261014-GM-GOAL-DRIFT.md)。

## 工程规范入口（SCP v3.8）

- **[SCP-v3.8.md](SCP-v3.8.md)**：现行工程原则，替代旧版 v3.4。
- **[HARNESS.md](HARNESS.md)**：GCCSEG / Harness 分级、目标对齐与反误判强制契约。
- **[黑盒封存执行规则](docs/BLACKBOX_SEALING.md)**：新 L1/L2 可复用模块的积木化/模块卡/独立验收/解封要求；不追溯旧项目。
- **[contracts/gccseg.schema.json](contracts/gccseg.schema.json)**：机器可读任务契约。
- **[scripts/check_gccseg.py](scripts/check_gccseg.py)**：无外部依赖的结构检查；仅做结构校验，不能代替独立语义验收。
- 小任务 L0 只遵守安全和回归；中大型 L1/L2 必须读取规范、按级复用 Harness。

## 最短用法

> 请读取本仓库 `START_HERE.md`，进入 Grill to Spec 模式。先不要开发；逐轮澄清需求。收敛后生成 Spec、Architecture、PROJECT_ROADMAP、Plan、Tasks。开发阶段必须按 Roadmap 自动推进；只有 PROJECT_COMPLETE=true 才能整体封箱。

## 目录

- `START_HERE.md`：AI 入口
- `GRILL.md`：追问协议
- `CONVERGE.md`：停止追问规则
- `GCCSEG.md`：需求完整性
- `SPEC_LIFECYCLE.md`：完整生命周期
- `PROJECT_ROADMAP.md`：项目阶段导航协议
- `SCP-v3.8.md`：当前工程原则；`SCP-v3.7.md` 与 `SCP-v3.4.md` 留存历史
- `docs/ESCALATION.md`：少问 / 升级纪律
- `templates/PROJECT_ROADMAP.md`：项目 Roadmap 模板
- `templates/`：其他标准产出
- `examples/`：真实案例
- `HANDOFF.md`：方法论仓交接

## 当前版本

V0.2-dogfood — 第一真实案例：`仓颉 Teams Channel`。

## P0 目标漂移治理（2026-12-07补充）

- [目标不变量与能力继承 V1.0](docs/GOAL_INVARIANT_INHERITANCE.md)：原意、必继承资产和能力基线不可被施工方静默替换；实际执行路径和反向测试为硬门。
- [反面案例：增加工作台却重建对话运行层](docs/INCIDENT-20261207-ARCHITECTURE-GOAL-DRIFT.md)。与[首次指标替代事故](docs/INCIDENT-20261014-GM-GOAL-DRIFT.md)共同作为回归样本。
- 适用项目将伴随检查 `scripts/check_goal_invariants.py` 接入原有 CI/独立Gate；中心结构测试不等于项目真实运行验收。


## 六层目标锁定 V1.0
- [中央规范](docs/GOAL_LOCK_V1.md) · [十二项开发契约](templates/GOAL_LOCK_CONTRACT.md) · `scripts/check_goal_lock.py` · `tests/test_goal_lock.py`。
- 复用 GCCSEG / Harness / 目标不变量；先独立审查和合并，再由下游原 Gate 采用；禁止另建调度控制面。
