# Issue #14｜冲突审计与整改台账

基线：`bog5d/grill-to-spec@28b2db7bdf3d81922c841ce81ccf4d39ec9044af`（2026-11-29 main）。Issue #14 于 2026-12-01 开放。此候选分支基于该 main。

| 位置/主题 | 现状 | 候选修正 | 机器可查 | 语义/运行状态 |
|---|---|---|---|---|
| SCP §8 规则高于模型判断 | 泛化表述可能压制商业判断与创作 | 限定为确定性事务；认知任务由合格模型判断；保留事实、安全、权限、隐私底线 | 文档链接/旧语句扫描 | 独立语义复核待做 |
| HARNESS / GCCSEG | 有目标对齐及证据契约，缺能力反降级对照 | 对认知类任务按风险设置裸模型基线和独立业务评价 | 结构与链接 | 真实业务验证待做 |
| 模块化/黑盒 | 强调接口与封存，可能被误读成必须走模块 | 契约受保护；可选模块可替换或绕过 | 文档反例 | 运行行为待做 |
| Schema/检查器 | 当前合同为 GCCSEG 3.8；结构检查不判语义正确 | 保持向后兼容；语义不强行 Schema 化 | 原有 fixtures/CI | 当前候选不改结构契约 |
| 入口与版本 | DMYZ V4.0 候选 PR #12 未审、未并 | V4.1 单一入口引用补充原则；历史内容保留 | 字符数/引用检查 | 跨端加载待做 |
| 司仓、Skills、业务仓 | 已有唯一调度、技能和 BP 项目规则 | 引用中央版本，按门槛适配；不复制中央全文 | 远端引用检查 | 独立配套PR和真实运行待做 |

## 反例回归矩阵

A 可绕过普通模板完成更优方案；B 权限/隐私/金额/外发仍阻断；C 工程测试绿但业务质量降不得通过业务 Gate；D 系统增强弱于裸基线触发整改/停止；E 无可验证收益不扩建；F 合法历史任务和确定性工具不回归；G 不同执行端能区分硬约束/可选能力；H 规范更新后司仓、Skills、入口确实读取并执行。

## 状态边界

此分支当前是文档候选。文档更新、CI、独立语义验收、真实业务验证、下游接线、合并和跨端生效分别报告。Issue #14 在所有适用层验收及配套引用回读前保持开放。

## 2026-12-01 配套候选与验证状态

| 仓库 | 候选/待办 | 验证状态 |
|---|---|---|
| 中央规范 | [PR #15](https://github.com/bog5d/grill-to-spec/pull/15) | SCP Harness Gate CI PASS；独立语义审查、合并及回读 UNKNOWN |
| 司仓 | [PR #438](https://github.com/bog5d/cangjie-gm/pull/438)，[运行时派发Issue #437](https://github.com/bog5d/cangjie-gm/issues/437) | 安全检查 PASS；全仓pr-check FAIL，日志显示基准夹具压缩率、仓库样本数及文档引用断言失败；改动仅触及入口/说明文档，未触及报错生产模块，但未做main同SHA基线差分；认知能力路由运行时仍未实现 |
| 全局Skills | [PR #33](https://github.com/bog5d/bog-global-skills/pull/33) | 无CI运行；独立审查、发布、隐私复核及跨端加载 UNKNOWN |
| BP Factory | [PR #37](https://github.com/bog5d/bp-factory/pull/37)，[运行时路由Issue #36](https://github.com/bog5d/bp-factory/issues/36) | 测试失败：test_legacy_provenance.test_imported_copies 中锁定的源blob SHA与当前对象不符；该测试在文档PR全仓CI触发，未做main同SHA基线差分。真实商业案例基线和自适应路由仍 UNKNOWN/未实现 |
| 史官入口 | [PR #176](https://github.com/bog5d/Cangjie_OBS_Notes/pull/176) | 首轮链接校验发现空格编码和版本天花板误报，已在候选分支改用中性文件名与中性入口文字；修复后 GitHub Actions Validate personal system 全部步骤 PASS。跨端加载与独立审查 UNKNOWN |

以上均为未合入草稿。机器检查结果仅覆盖对应工具实际执行的检查；没有真实业务裸模型对照，不能宣称业务增益或制度跨端生效。Issue #14继续开放。
