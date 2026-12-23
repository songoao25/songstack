# Platform Capability Matrix

访问日期 2026-12-21。图例：**N** Native 原生 / **S** Skill-implementable 指令可实现（advisory）/ **A** Adapter-dependent 需适配层 / **R** Runtime-dependent 需宿主运行时 / **U** Unsupported 或查不到。同一格多字母表示分层（如 N/S）。

| 能力 | Antigravity | Claude Code | Gemini CLI | Codex | Copilot | Cursor/Grok | OpenCode | 纯聊天 |
|---|---|---|---|---|---|---|---|---|
| Skill 发现/激活 | N | N | N（consent） | N | N（surface 异） | N | N | S（粘贴） |
| Progressive disclosure | N（budget 截断） | N | N | N | N | N | N | U |
| AskUser 结构化提问 | N question card | A（规格查不到） | N ask_user | S/A | A（cloud U） | N Q&A tool | N question | S 对话轮次 |
| Plan 只读门 | N artifact+policy | N plan mode | N policy 强制 | N plan mode | N CLI plan | N plan mode | N plan agent | S |
| Plan artifact 审批 | N inline comments | S | N plan 文件 | S PLANS.md | S | N 可编辑 plan | S | S |
| Subagent 委派 | N | N | N | N | N（surface 异） | N | N | U |
| 真并行 | N swarm/workflow | N workflows；teams 实验 | A 多 invoke | N 并发上限 | N CLI/cloud | N background | N background | U |
| Shared board/唤醒 | N | A teams 实验 | U | U | U | U | U | U |
| 脚本编排 agent() | N run-workflow | N dynamic workflows | U | U | U | U | U | U |
| 长时自治 teamwork | N paid | A projects | U | A scheduled | A cloud | A goal | U | U |
| Hooks 强制 | A fail-open | N exit2 阻断 | A 手动切换不触发 | A 一手查不到 | A surface 异 | N | A 规格查不到 | U |
| Permissions/approval | N Deny/Ask/Allow | N modes+deny | N approval modes | N sandbox+approval | N permission levels | A | N 规则 last-match | S 文本确认 |
| 隔离 workspace | N branch worktree | N worktrees | A sandbox | A sandbox | N cloud/worktree | N isolation | A | U |
| 只读审计子代理 | N verifier | N tools 白名单 | N custom tools | A explorer TOML | N read-only agent | N readonly | N Explore | S L1 轮次 |
| Structured output 强制 | N workflow schema | A | A | A | A | A | A | S JSON+校验 |
| Persistent state/resume | A artifacts 交接 | N resume/compact | N checkpoint/restore | N resume/fork | N cloud resume | N checkpoints | N session | S 状态摘要 |
| MCP | N | N | N | N | N | N | N | U/A |
| 角色定义文件 | .agents/agents/*.md | .claude/agents/*.md | .gemini/agents/*.md | .codex/agents/*.toml | .github/agents/*.md | .cursor/agents/ | .opencode/agents/*.md | S |
| Skill 路径 | .agents/skills | .claude/skills | .gemini/.agents/skills | .agents/skills | .github/.agents/skills | .agents/.cursor/skills | .opencode/.agents/skills | — |

## 判读规则

1. IntentLoop 核心只依赖 S 层可达语义；N 层能力经 capability declaration 探测后增强，探测不到按降级表走（见 ADAPTER_DESIGN）。
2. Hooks 永不作唯一硬门：Antigravity fail-open、Gemini 手动切换不触发、Copilot surface 差异。硬门优先 permission/plan mode。
3. Board 唤醒、脚本 agent()、多日自治是 R 层：无则串行/文件 board/分段续跑并披露，不得称 swarm/teamwork 等价。
4. 版本漂移普遍（OpenCode V1/V2、Cursor 更名、Codex 字段改名、Gemini 定位变化）：adapter 必须带版本探测，矩阵每季度或大版本时复核。
5. U 含“查不到”：Codex hooks 一手、Copilot cloud Grill、OpenCode hooks 规格、Claude AskUserQuestion 完整规格。U 不等于不存在，等于 IntentLoop 不得假设存在。
