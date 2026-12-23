# IntentLoop adapters（Hybrid 适配层）

Adapter 只做三件事：能力映射、九项能力声明、降级披露。
不得改协议语义、放宽审计、隐藏降级。未声明/未探测 = 不存在。
流程：Declare → Probe（能实测的实测）→ Plan-fit → Re-negotiate。

九项能力：user_interaction / parallel_execution / subagent_delegation /
shared_state / persistent_state / hooks / structured_output /
independent_audit / human_approval。取值 native|emulated|sequential|manual|absent。
声明文件按 `../schemas/capability-declaration.schema.json`，用
`../scripts/validate.py capability-declaration <file>` 校验（九项缺一不可）。

| 平台 | 文件 | 要点 |
|---|---|---|
| 通用/未知 | generic.md | 全 sequential/manual，协议完整可跑 |
| Antigravity | antigravity.md | /grill-me /plan /swarm 原生映射 |
| Claude Code | claude-code.md | .claude/skills 镜像，subagent 委派 |
| Codex / OpenCode | codex-opencode.md | .agents/skills，角色 TOML |
| DSH | dsh.md | ~/.dsh/skills，插件蜂群可选 |
| Copilot/Cursor/Windsurf/Cline/Trae/CodeBuddy/Gemini CLI | mainstream.md | 原生 skills 目录，surface 探测 |
| Aider / Continue | 仓库根 adapters/ | 无原生 skill，规则文件适配 |
