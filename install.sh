#!/bin/sh
# songstack installer: installs every skill into every detected agent. Zero manual adaptation.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)/skills"
install_to() { mkdir -p "$1"; for s in "$SRC"/*/; do cp -r "$s" "$1/"; done; echo "installed -> $1"; }
install_to "$HOME/.agents/skills"
install_to "$HOME/.claude/skills"
install_to "$HOME/.copilot/skills"
install_to "$HOME/.dsh/skills"
install_to "$HOME/.cursor/skills"
install_to "$HOME/.cline/skills"
install_to "$HOME/.config/opencode/skills"
install_to "$HOME/.config/devin/skills"
install_to "$HOME/.gemini/skills"
install_to "$HOME/.trae-cn/skills"
install_to "$HOME/.trae/skills"
install_to "$HOME/.codebuddy/skills"
echo "Aider: use adapters/aider/.aider.conf.yml or aider --read skills/intent-loop/SKILL.md"
echo "Continue: copy adapters/continue/intent-loop.md to .continue/rules/"
