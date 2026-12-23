# Install / 安装

**Zero-adaptation standard / 零适配标准**: every songstack skill ships ready for
every major agent. Users never adapt formats themselves. Paths below were verified
against each vendor's official documentation (2026-12-21). Run `./install.sh` to
install all skills into all agents at once, or copy manually per the table.

每个 songstack skill 出厂即适配所有主流 Agent，用户不需要自行适配。以下路径均按
各厂商官方文档核实（2026-12-21）。运行 `./install.sh` 一次装入全部 Agent，
或按表手动复制。复制前先 `mkdir -p` 目标目录，避免层级错位。

## One command / 一键安装

```sh
git clone https://github.com/songoao25/songstack.git && cd songstack && ./install.sh
```

## Per-agent verified paths / 各 Agent 核实路径

| Agent | Skill install (native SKILL.md) |
|---|---|
| DSH | `~/.dsh/skills/` (personal) or `.dsh/skills/` / `.agents/skills/` (project) |
| GitHub Copilot | `.github/skills/` (project) or `~/.copilot/skills/` (personal); also reads `.agents/skills/` |
| Claude Code | `mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/` or project `.claude/skills/` |
| Codex | `~/.agents/skills/` or repo `.agents/skills/` (not `~/.codex/skills`, retired) |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/`; workspace `.gemini/skills/` |
| Antigravity | workspace `.agents/skills/`; global `~/.gemini/config/skills/` or `~/.agents/skills/` |
| Cursor | `.cursor/skills/` or `~/.cursor/skills/` (rules are `.cursor/rules/*.mdc`, not skill install) |
| Windsurf / Devin | `.devin/skills/`; global `~/.config/devin/skills/` (legacy `.windsurf/skills/` still read) |
| Cline | `.cline/skills/` or `~/.cline/skills/` |
| OpenCode | `.opencode/skills/` or `~/.config/opencode/skills/` |
| Trae (incl. former MarsCode) | `.trae/skills/`; global CN `~/.trae-cn/skills/`, intl `~/.trae/skills/` |
| CodeBuddy | `.codebuddy/skills/` or `~/.codebuddy/skills/` |
| Aider (no native skills) | `aider --read skills/intent-loop/SKILL.md`, or use `adapters/aider/.aider.conf.yml` |
| Continue (no native skills) | copy `adapters/continue/intent-loop.md` to `.continue/rules/` |
| Any other agent | Point it at `skills/<name>/SKILL.md`; Markdown is the interface |

## Format contract / 格式约定（仓库规范）

Every skill in songstack MUST, before merging:

1. Be a folder with `SKILL.md`: YAML frontmatter `name` (kebab-case, equals folder
   name, ≤64 chars) + `description` (≤1024 chars, bilingual trigger words).
2. Use plain Markdown, no vendor-specific tool names; host capabilities referenced
   generically with fallbacks.
3. Ship adapters for agents without native skills (Aider, Continue) under
   `adapters/`, and be covered by `install.sh`.
4. Have its install paths re-verified against official docs when vendors change them.

每个 skill 合并前必须满足以上四条；不满足不进仓。
