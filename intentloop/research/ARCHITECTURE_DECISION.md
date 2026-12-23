# Architecture Decision Record

日期 2026-12-21。状态：Proposed，待批准后实现。

## 决策问题

IntentLoop 应为 A 纯 Skill / B Skill+adapters / C Skill+独立 runtime / D Hybrid？

## 三个选项（Minimal / Recommended / Advanced）

### Minimal（A 纯 Skill）
一个 SKILL.md+references/templates，靠宿主自觉。
优点：零安装、随处可贴、验证话术快、上下文成本低。
缺点：无强制力，长任务丢状态，无法证明真并行/真独立审计，schema 靠自律。
适用：L0/L1 小任务、纯聊天、教学版。

### Recommended（D Hybrid，分阶段）
Protocol（语义+schemas）唯一真相；Skill 为入口；Adapters 平台映射；轻量 validators；可选 runtime 强制与持久化。默认分发 B（Skill+adapters），最低兼容 A，增强 C。
优点：同一协议三档落地，数据可迁移，降级显式，审计等级可声明。
缺点：分层纪律要求高，边界不清会变三套实现；adapter 需维护版本探测。
复杂度中，可移植最高，维护成本中。

### Advanced（C 独立 runtime 先行）
Skill 只触发，编排/状态机/DAG/审计门由独立程序执行。
优点：一致性、恢复、并行、审计强制最强。
缺点：安装/权限/密钥/上下文同步重，与宿主订阅工具重复，纯聊天不可用；与 LangGraph/CrewAI/OpenAI Agents SDK 重复造轮子。
适用：企业合规、长程多 agent。首版不做。

## 决策

选 **D Hybrid**，分阶段：Phase 0 protocol+schemas+纯 Skill → Phase 1 adapters+capability declaration → Phase 2 validators → Phase 3 可选 runtime → Phase 4 MCP/A2A 互操作。

理由：生态调研显示协议层（提问纪律、计划模板、审计重读 verbatim、交付清单）全平台可复刻，调度层（board 唤醒、agent()、多日自治）必须原生。纯 Skill 守不住不变式，独立 runtime 首版过重且重复。Hybrid 让不变式写在 protocol、强制力按平台能力分级、降级不撒谎。

## 四层分离

| 层 | 职责 | 禁止 |
|---|---|---|
| Protocol | 阶段、语义、schema、invariants、停止、审计标准 | 平台工具名、假设并行/文件系统 |
| Capability | 抽象能力、协商、降级规则 | 绑定具体 API、把宣称当已验证 |
| Adapter | 平台映射+能力声明 | 改 Intent 语义、放宽 Audit、隐藏降级 |
| Runtime（可选） | 状态机、DAG、checkpoint、预算、事件日志 | 改写 Validated Intent、executor 兼 auditor |

依赖向下：Runtime→Adapter→Capability→Protocol。

## 迁移路径

数据先行（版本化 JSON，Markdown 渲染）；adapter 可丢弃退 generic；runtime 可旁路退 Skill+文件；同一 run 一个 canonical store。grill-plan-swarm 保留为 heavy profile，其复述/接缝/Verifier 纪律并入 protocol，不推倒。

## 未决风险

首发 adapters 平台选择；canonical 文件目录（项目内 .intentloop/ vs 全局）与隐私/git 污染；validators 语言（Python/Node）；L2 任务最低审计等级（L1 还是 L2）；MCP 目标 revision；平台更名/断代（Cursor、OpenCode）导致 adapter 漂移；审计独立性与意图保真无现成标准，靠自建评测证明。

## Conformance 分级

Core：explicit/inferred 分离、假设登记、审计与执行分离≥L1、降级披露、traceability。
Standard：Core+文件持久化+schema 校验+DAG+capability declaration+软锁。
Full：Standard+runtime 状态机/checkpoint+真并行+L2/L3 审计+事件日志。
