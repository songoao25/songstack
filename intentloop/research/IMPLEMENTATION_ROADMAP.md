# Implementation Roadmap

研究期不实现；以下为批准后路线。每阶段验收门不过不进下一阶段。

## MVP（Phase 0–1）
- Protocol spec 定稿 + schemas 校验通过示例集。
- 纯 Skill（A）：SKILL.md<500 行，references 分阶段规程，templates 意图/计划/审计。
- 2–3 个 adapters（建议首发：Antigravity、Claude Code、Codex 或 OpenCode，待拍板）+ capability declaration 模板 + generic adapter。
- 验收：同一案例纯聊天与两平台产出等价 Validated Intent/Plan，降级如实披露；grill-plan-swarm 案例迁移不丢复述纪律。
风险：skill body 超 budget 截断；adapter 漂移。依赖：schema 冻结。

## Cross-platform compatibility（Phase 2）
- 轻量 validators：schema、DAG 无环、traceability、executor≠auditor、assumption origin 不升级、intent hash amendment 检查。Property tests：每修一 bug 加一条。
- 补齐主流 adapters（Gemini/Copilot/Cursor/OpenCode/Trae/CodeBuddy/DSH 等按使用量），install 覆盖，版本探测。
- 验收：故意构造自证/循环/缺字段校验失败；各平台 conformance Core 通过。
风险：平台更名断代。依赖：validators 语言拍板（Python/Node）。

## Multi-agent capabilities（Phase 3a）
- 自适应执行选择器、question_envelope、effect ledger、checkpoint 文件格式、adversarial challenge 模式。
- 可选 runtime：状态机、DAG 调度、并行、取消/恢复、事件日志；runtime 只做 orchestrator/validator/state store，不另造全能 agent。
- 验收：中断恢复无重复副作用；并行与串行结果等价；审计门不可绕过。
风险：与宿主权限上下文割裂。依赖：canonical 目录拍板。

## Independent audit（Phase 3b）
- 审计角色定义各平台生成（md/TOML）、L0–L3 判定、植入缺陷自测、证据复核工具。
- 验收：Critical Defect Recall 达评测门槛；L3 任务无 L2 审计不得 PASS。
风险：同模型自偏好。依赖：评测植入集。

## Benchmarking（Phase 4a）
- 开发集→PREREG→密封集三组对比，安全子集单报，成本四本账。
- 验收：见 EVALUATION_PLAN 成功标准；未达标如实报告，不改规则重跑冒充正式成绩。
风险：模拟器偏差、污染。依赖：题集独立制作。

## Community ecosystem（Phase 4b）
- MCP 暴露（Resources 意图/计划/审计、Tools 校验、Prompts 模板，钉 revision）；A2A 任务面（可选）；conformance test kit；adapter 贡献规范；MITNC-1.0、README 英文为主互链中文、Description 纯英文、全 Agent 零适配标准。
- 明确推迟：自研 workflow DSL、自研 tool RPC、子代理配置新标准、trace 后端、模型路由、付费 pipeline 复刻、多日自治 runtime。

## 待拍板（按优先级）
1. 首发 adapters 平台。2. canonical 目录项目内 vs 全局。3. validators 语言。4. L2 最低审计等级。5. IntentLoop 与 grill-plan-swarm 命名关系（新 skill vs 升格改名）。6. MCP 目标 revision。
