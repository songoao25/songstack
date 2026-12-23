# IntentLoop Ecosystem Research

访问日期：2026-12-21。事实与推断分开标注；查不到明写查不到。并行调研四路：生态、标准、架构、安全评测，本文为 Chief Architect 汇总。

## 0. 现有项目盘点（songstack）

- songstack 已有 `grill-plan-swarm` skill：复述（亲口说 vs 推测）→盘问→计划审批→蜂群分工简报→并行执行→Verifier 对照复述验收、不符回环。它是 IntentLoop 的前身，缺：结构化 Intent 契约、Intent Lock、自适应执行选择（现偏蜂群）、审计等级、capability negotiation、schema、评测。
- `document-skill` 与 IntentLoop 无关，保留。
- 结论：IntentLoop 不推倒 grill-plan-swarm，而是把它升格为协议：保留复述纪律与接缝（计划→分工简报），补契约、门禁、审计、降级、评测。grill-plan-swarm 可作为 IntentLoop 的一个 profile（heavy engineering）继续存在，或在实现期改名为 intentloop skill 的引用实现。研究期不改现有 skill。

## 1. 共同底座：Agent Skills

agentskills.io/specification（2026-08-04 更新）：Skill=目录+`SKILL.md`（YAML frontmatter+Markdown）；`name`≤64、`description`≤1024 必填；可选 license/compatibility/metadata/allowed-tools（experimental）。Progressive disclosure：metadata ~100 tokens → instructions <5000 tokens/<500 行 → scripts/references/assets 按需。

IntentLoop portable core 只依赖最小交集；平台扩展字段（Claude `context:fork`、Antigravity `disable-slash-command`、Cursor `paths`）只作可选增强。未知字段多被静默忽略，核心语义不能只写在扩展字段里。

## 2. Google Antigravity

形态：App/IDE/extensions/CLI(agy)/Python SDK/Web。Skills：workspace `.agents/skills/`、global `~/.gemini/config/skills/`、`~/.agents/skills/`。限制：单文件 800 行/45KiB、preloaded 24KB 截断、customization budget 20,000 tokens 超限 evict 至 name-only。Hooks fail-open。Permissions Deny/Ask/Allow+preset，子代理继承并 bubble up。Subagents clean context、workspace inherit/branch/share、idle 唤醒。

六命令结论：

| 命令 | 机制 | Portable 复刻 |
|---|---|---|
| `/grill-me` | 先查代码、一次一问、推荐首位、可 Skip/Other，答后直接执行 | 协议可，question card UI 不可 |
| `/plan` | 探索→澄清→Implementation Plan artifact→评论/Proceed 后执行；`/plan /grill-me` 必等批准 | 流程可，物理编辑门靠宿主 plan mode |
| `/swarm` | coordinator+命名 worker+shared board+verifier+monitor，@mention 唤醒，idle 零 token | 角色协议可，board/唤醒运行时不可；文件即 board 降级 |
| `/boost` | implement→challenge→fix→spot-check，审计者重读 verbatim 需求；paid | 大半可，付费门/调度不可 |
| `/teamwork` | scoping interview→prompt artifact 批准→milestones+四道 adversarial gates+文件交接；paid，小时到天 | 骨架可，长时自治不可 |
| `/run-workflow` | Python 脚本 `agent()/parallel()/pipeline()`+JSON Schema 结果，脚本须批准；仅 App/CLI | 思想可，`agent()` 原语是宿主运行时 API，不可 |

总评：grill/plan/boost 协议层可高保真复刻；swarm/teamwork/run-workflow 调度层须原生，Skill 只能显式降级近似，静默降级违反不变式。

## 3. Claude Code

Skills `.claude/skills/`，扩展 invocation control、allowed-tools（仅 invoking turn 预批准）、`context:fork`、dynamic context injection。Plan mode 只读、批准后编辑。Subagents `.claude/agents/*.md` 独立 context。Agent teams experimental 默认关；dynamic workflows JS 编排。Hooks 约三十事件、exit 2 阻断，官方区分 advisory 指令与 harness 强制。

对 IntentLoop 最友好，但 teams 未启用须降级 subagents 并声明；allowed-tools 只预批准不限制工具池。

## 4. Gemini CLI

Skills `.gemini/skills/` 或 `.agents/skills/`，activate 时弹用户 consent。Subagents `.gemini/agents/*.md`，无 peer board（查不到）。Plan Mode policy engine 强制只读、ask_user、plan 文件批准。Hooks 11 事件，手动切 plan 不触发 hooks。2026-06-18 起消费者迁 Antigravity CLI，Gemini CLI 面向企业/付费 API。

consent 摩擦须在流程预告；policy 强制只读是最硬的计划门之一。

## 5. OpenAI Codex

Plan mode、AGENTS.md 分层、config.toml、sandbox+approval 双旋钮。Skills `$HOME/.agents/skills` 与 repo `.agents/skills`。Subagents bounded offload；custom agents TOML（`.codex/agents/*.toml`，二次源，置信度中），max_depth 默认 1。Hooks 一手细节查不到。

角色定义须为 Codex 单独生成 TOML；skill 本体 `.agents/skills` 是最佳共同落点。

## 6. GitHub Copilot / Cursor / OpenCode

- Copilot：多 surface 功能矩阵差异最大（subagents/hooks/skills 逐 surface 有无不一）；Skills `.github/skills/`、`.agents/skills/` 等；CLI plan/autopilot；cloud agent PR 形态。须 surface 探测，cloud 异步下 Grill 等价机制查不到。
- Cursor：官方 docs 现更名 Grok Build/SpaceXSI（重大版本依赖）；skill 兼容面最宽，readonly 子代理是现成审计载体；surface 分裂须确认版本。
- OpenCode：开源 provider-agnostic；Plan agent+question tool；permission 规则 last-match；V1/V2 配置不兼容须双写或声明单版；General 不能嵌套 spawn。

横向：`.agents/skills/<name>/SKILL.md` 被 Antigravity/Gemini/Codex/Copilot/Cursor/OpenCode 共同读取，Claude 用 `.claude/skills/` 镜像。独立审计载体各平台都有只读子代理。Hooks 不可作唯一强制（fail-open/不触发/surface 差异）。失败恢复不能假设宿主自动续跑，须自带 checkpoint/状态文件。

## 7. 标准与框架

| 项目 | 层级 | 复用 | 不指望 |
|---|---|---|---|
| Agent Skills | Skill format | 阶段规程打包触发 | 状态机/权限/审计 |
| MCP | Protocol | 工具与上下文、capability negotiation、elicitation | 意图理解/计划质量；须钉 revision（2025-03-26 stateful vs draft stateless） |
| AGENTS.md | Convention | 项目级长期规则 | 机器校验/版本化状态 |
| 子代理配置 | Harness convention | 最小角色契约 adapter 目标 | 跨厂商统一标准查不到 |
| LangGraph | Framework/runtime | StateGraph/checkpoint/interrupt/subgraph | 跨厂商协议；恢复节点重跑须幂等 |
| AutoGen | Framework 已归档 | 分层思想 | 新项目地基；Microsoft 生态看 Agent Framework |
| CrewAI | Framework | Task 契约、Flow 包裹自治 Crew | 审计独立性证明 |
| OpenAI Agents SDK | SDK | agents-as-tools 主控、guardrails、tracing | 全程默认门禁；handoff 不自动回控制权 |
| A2A | Protocol | Agent Card/Task/Artifact 远程委派 | 远程内部审计（不透明是设计目标） |
| Open Workflow | Workflow DSL | 可移植任务图候选 | LLM 意图语义；最新 DSL 官方页查不到，不承诺兼容 |
| JSON Schema 2020-12 | Schema spec | 阶段记录契约 | 值真实性/意图一致性 |
| OTel GenAI | Observability | trace 命名映射 | Development 状态，不作稳定审计契约 |

核心判断：IntentLoop 是现有层之上的意图保真与阶段门禁约定，不是新 runtime/tool protocol/workflow engine。执行、工具、持久化、远程通信留给已有层。

## 8. 冲突与未决

Antigravity swarm 是否 preview 未决；Cursor 更名对应关系；Gemini/Antigravity CLI 目录互通查不到完整对照；Codex hooks 一手细节查不到；Copilot cloud Grill、OpenCode hooks 规格、Claude AskUserQuestion 完整规格查不到；MCP 目标 revision 未定；子代理跨厂商标准查不到；Open Workflow 1.1.0 说法未核实；Audit 独立性分级与意图保真指标无现成标准（IntentLoop 自建，见评测计划）。

## 9. 来源（2026-12-21 访问）

- https://agentskills.io/specification
- https://antigravity.google/docs/commands/grill-me/; /docs/plan/; /docs/swarm/; /docs/boost/; /docs/teamwork/; /docs/dynamic-workflows/; /docs/skills/; /docs/subagents/; /docs/hooks/; /docs/permissions/（antigravity.google 域）
- https://code.claude.com/docs/en/skills; https://code.claude.com/docs/en/agents
- https://geminicli.com/docs/cli/skills; https://geminicli.com/docs/core/subagents; https://github.com/google-gemini/gemini-cli/blob/HEAD/docs/cli/plan-mode.md
- https://learn.chatgpt.com/guides/best-practices; https://learn.chatgpt.com/docs/cli/slash-commands
- https://docs.github.com/en/copilot/reference/customization-cheat-sheet 等 Copilot 官方页
- https://cursor.com/docs/subagents
- https://opencode.ai/docs/agents; https://opencode.ai/v1/docs/skills/
- https://modelcontextprotocol.io/specification/2025-03-26; https://modelcontextprotocol.io/specification/draft/basic
- https://github.com/agentsmd/agents.md
- https://docs.langchain.com/oss/python/langgraph/checkpointers 等
- https://microsoft.github.io/autogen/dev/index.html
- https://docs.crewai.com/v1.15.24/en/concepts/crews
- https://openai.github.io/openai-agents-python/multi_agent/
- https://a2a-protocol.org/dev/specification/
- https://json-schema.org/draft/2020-12
