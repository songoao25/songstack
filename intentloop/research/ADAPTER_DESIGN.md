# Platform Adapter Design

原则：adapter 只做能力映射与降级说明，不得改 Intent 语义、Audit 标准、停止条件。核心 skill 放 `.agents/skills/intentloop/SKILL.md`，Claude 镜像 `.claude/skills/`。未知字段静默忽略是常态，核心语义不写扩展字段。

## 通用 adapter 结构

每份 adapter 含：1) capability declaration（JSON，见 schemas/capability-declaration）；2) 抽象能力→平台原语映射表；3) 降级规则；4) 版本探测方法；5) 已知坑。运行开始 Declare→Probe→Plan-fit，冲突以实测下调。

抽象能力：ReadContext / AskUser / RequestApproval / ExecuteTool / DelegateTask / SpawnParallel / IsolateContext / ShareState / PersistState / StructuredOutput / VerifyResult / EmitProgress / Hook / Cancel-Resume / Write-ReadArtifact / SearchExternal。

## 逐平台映射

### Antigravity
AskUser=question card；Plan=artifact+Proceed（`/plan /grill-me` 必等批准）；Delegate=invoke_subagent（clean context，branch 隔离）；Parallel=swarm board 或 run-workflow agent()（App/CLI）；Audit=verifier worker；Hooks fail-open 只作增强；注意 customization budget 截断，skill body 保持短、细节进 references。降级：IDE surface 无 swarm/workflow 时串行+文件 board 披露。

### Claude Code
AskUser=A 对话/question 工具（规格查不到，探测）；Plan=plan mode；Delegate=subagents `.claude/agents/*.md`，skill `context:fork`；Parallel=dynamic workflows，teams 实验未启用降级 subagents；Audit=tools 白名单只读子代理；Hooks exit2 可作硬门增强，deny 规则全模式生效。allowed-tools 只预批准不限制。

### Gemini CLI
AskUser=ask_user；Plan=policy 强制只读+plan 文件批准；Delegate=`.gemini/agents/*.md` @name；无 board，parallel 靠多 invoke；Audit=custom tools 受限子代理；skill 激活 consent 预告；手动切 plan 不触发 hooks，硬门靠 policy。

### Codex
AskUser=S/A；Plan=plan mode/PLANS.md；Delegate=subagents，角色定义生成 TOML `.codex/agents/*.toml`（与 md 平台不兼容，adapter 负责生成）；sandbox+approval 作 approval 门；hooks 一手查不到，不假设。max_depth 默认 1，蜂群深度受限披露。

### GitHub Copilot
先探测 surface（CLI/VS Code/cloud/GitHub.com）：subagents/hooks/skills 有无逐 surface 不同。CLI plan/autopilot 映射 Plan/Execute；cloud agent PR 映射 Deliver，Grill 在异步形态无等价则先在本地交互完成 Restate/Grill 再委派。不可用能力降级单 agent 并明示。

### Cursor / Grok Build
先确认版本与 surface（更名、Agents Window vs Terminal 目录不同）。readonly 子代理作 Audit；plan mode+Q&A 映射 Grill/Plan；skill 兼容读 .claude/.codex 目录；cloud subagent 须 commit 角色定义进 repo。

### OpenCode
Plan agent+question tool 映射 Grill/Plan；permission 规则映射 approval；Explore 只读作 Audit；V1/V2 配置断代双写或声明单版；General 不能嵌套 spawn，深度受限披露；hooks 规格查不到不假设。

### Generic / 纯聊天
A 最低兼容：对话轮次提问、Markdown+JSON 代码块+validator、文件或状态摘要持久化、同 agent L1 审计轮次、串行角色。actual_execution_mode=sequential，审计上限 CONDITIONAL（高风险），不得称 swarm。

### Framework adapters（可选）
LangGraph：StateGraph 承载阶段机、interrupt 承载 Grill/approval、checkpointer 持久化，节点副作用幂等。CrewAI：Flow 包裹、Crew 执行、expected_output/guardrail 映射验收。OpenAI Agents SDK：agents-as-tools 主控汇总、guardrails 校验点、tracing 导出。MCP：工具/资源/elicitation，钉 revision。A2A：远程 Task/Artifact 委派，Audit 仍本地做。Microsoft 生态评估 Agent Framework，不押注已归档 AutoGen。

## 降级表（摘要）

无并行→拓扑串行披露 sequential；无子代理→分角色串行 L1；子代理不能问用户→question_envelope；无结构化输出→JSON fence+validator 重试≤2；无持久化→canonical 文件/状态摘要；无共享状态→artifact passing；无 hooks→阶段 checkpoint；无 approval UI→文本确认无回复不执行；无独立审计→确定性脚本+L1，高风险上限 CONDITIONAL；无文件系统→上下文状态、任务切小。
