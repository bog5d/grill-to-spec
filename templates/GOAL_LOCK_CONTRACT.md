# 十二项开发契约｜Goal Lock V1.0

复用原 INTENT / REQUIREMENTS / SPEC / ACCEPTANCE / PLAN / TASKS / GCCSEG，不复制权威信息：引用稳定路径、ID、版本；确需冻结的数据由批准快照承载。以下十二项均必填，未知 P0 不开工，非 P0 显式记录假设。

1. **NORTH_STAR**：Owner 原话出处、最终可观察能力（不是技术路径）。
2. **USER_SCENARIO**：谁、何环境、何操作、预期真实结果；正例和反例。
3. **BASELINE**：现状、证据、版本；无证据 UNKNOWN。
4. **REQUIREMENTS**：稳定 ID、优先级、用户行为、原指标/硬门对应 ID。
5. **NON_GOALS**：不做事项、禁止替代、不得重复建设。
6. **ACCEPTANCE**：逐项冻结正反例、环境、证据类型、权重及不可抵消硬门；不擅改旧分母。
7. **TRACEABILITY**：需求↔WP↔PR/SHA↔测试↔证据；必需项全覆盖、无孤儿项；既有成果也需证据。
8. **AUTONOMY**：允许的低风险自主动作、禁止事项、需 Owner 授权的变更，保留现有租约与安全边界。
9. **DEPENDENCIES**：唯一责任方、恢复条件、可并行范围、跨任务依赖 DAG。
10. **PROGRESS**：工程进度与效果双账、最大缺口、有效轮定义、2/3/5 轮有界处置、等待触发。
11. **EVIDENCE_GATE**：原始证据、独立审查身份、SHA/环境、真实结果、负例；默认不通过。
12. **COMPLETION**：必需项及硬门通过，原流程合法合并、main 复测、实际交付与封存；非终态自动继续或合法阻塞。

## 结构化接口示例（虚构，不是生产证据）
批准基线（approved.json，摘要由外部可信 Gate 固定）：
```json
{"version":1,"task_id":"EXAMPLE","source_ref":"owner-approved-source","north_star":"Employee can use an authorized view","user_scenario":"Employee opens view and reads own data only","baseline_ref":"baseline-evidence","non_goals":["new scheduler"],"authorization_ref":"approved-scope","completion_ref":"original delivery gate","requirements":[{"id":"R1","acceptance":"real authorized view","negative_case":"other tenant denied","environment":"REAL","weight":100,"hard":true}],"prior_coverage":[]}
```
requirements 每项均必须验收；权重是原冻结分母的映射（原契约无评分时可统一为 0，不生成新分数）。prior_coverage 为已验收既有能力的需求 ID，必须有独立当前适用证据；不是绕过验证。候选（plan.json）：
```json
{"version":1,"task_id":"EXAMPLE","baseline_sha256":"<trusted digest>","work":[{"id":"WP1","requirements":["R1"],"action":"repair access","reuse_ref":"existing interface comparison","stop_condition":"R1 real test passes","forbidden":"change tenant boundaries"}],"next_work_id":"WP1","disposition":"CONTINUE"}
```
独立观察（reviewed.json，由既有独立 Gate 生成并在候选外固定摘要）：
```json
{"version":1,"task_id":"EXAMPLE","baseline_sha256":"<trusted digest>","sha":"<observed current 40 hex SHA>","author":"builder","reviewer":"independent-reviewer","dependencies":[{"id":"EXAMPLE","owner":"existing dispatcher","waits_for":[]}],"rounds":[],"evidence":[],"delivery_status":"UNKNOWN","dispatchable_work_ids":["WP1"]}
```
每条 evidence: requirement_id、subject_id（同任务）、sha（当前）、environment（冻结值）、result（PASS/FAIL/UNKNOWN）、positive_ref、negative_ref、negative_result=REJECTED、observed_at（带时区）、reviewer（同独立观察者）。引用必须由独立方实际读取，真实数据及运行凭证留授权仓。历史 rounds 按真实顺序独立记录，每项 id、kind=EFFECTIVE/WAIT/POLL、new_evidence_refs（经核实且不可重复）。依赖图使用司仓完整相关视图，引用节点须存在；不完整先 UNKNOWN。处置 disposition=CONTINUE/CORRECT/REVIEW/STOP_REPLAN/BLOCKED/COMPLETE；等待需 wait_ref 与独立观察 verified_wait_ref 一致。派工时独立观察必须列出 dispatchable_work_ids（受现有租约、依赖和范围约束的可派 WP），纠偏派工还需 approved_correction_ref 与候选 correction_ref 相等。禁止无证据等待或阻断合法纠偏。独立方在真实交付后才将 delivery_status 写 PASS。complete 阶段所有需求证据 PASS，不能由结构通过直接写项目完成。

变更申请复用现有 Issue/PR：原目标、变更原因、受影响ID、代价、替代方案、风险、回滚、Owner批准和独立复核。审批前保留旧摘要，审批后版本化新基线。任何既有资产继承要求继续执行专门硬门。
