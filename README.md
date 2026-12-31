# songstack

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/forks)
[![Last commit](https://img.shields.io/github/last-commit/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/commits/main)
[![Issues](https://img.shields.io/github/issues/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/issues)
[![Bilingual](https://img.shields.io/badge/Languages-English%20%7C%20%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%97-blue.svg)](README.zh-CN.md)

**English** | [简体中文](README.zh-CN.md)

This project and all of the author's open-source projects are licensed under MITNC-1.0 (MIT + No Claude).
本项目及作者个人全部开源项目均采用 MITNC-1.0（MIT + No Claude）许可证。

A personal stack of agent skills for **software development and agent workflows** — each one built to solve a real pain point hit while shipping products with AI agents. Not a template gallery: every skill here earned its place by being used.

Life-domain skills (resumes, photos, content) live in their own repos. songstack is only for building software with agents.

## Skills

| Skill | What it solves |
|---|---|
| [intent-loop](skills/intent-loop/SKILL.md) | IntentLoop (formerly grill-plan-swarm): informal requests become validated intent. Restate (explicit vs inferred) → Grill + Intent Lock → Plan approval → adaptive Execute (single/delegate/swarm, never fake a swarm) → independent Audit → Deliver per acceptance criteria, looping back on mismatch. Hybrid: protocol + schemas + platform adapters + zero-dependency validators. |
| [document-skill](skills/document-skill/SKILL.md) | Documents as a lottery: same prompt, random format every time, and context/thinking leaking into the deliverable. Fixed template library per scenario, personalized adaptation (school templates, covers, crests), zero-annotation submissions, Word+PDF pairs, page-by-page verification. |

| [one-image-report](skills/one-image-report/SKILL.md) | Agent reports nobody reads: long text, evidence scattered, before-state never captured. Default delivery form is a visual summary (one image, or numbered few): headline conclusion, multi-size real screenshots with source labels, honest before/after, method with measured numbers, unverified items. Baseline screenshots are captured before fixing, not reconstructed at delivery; a fail-closed renderer refuses fake comparisons. |


| [human-voice](skills/human-voice/SKILL.md) | Agent writing nobody talks like: jargon stacks, semicolon chains, summary voice. Write like a real engineer — conclusion first, short sentences, plain words, measured numbers. Default for GitHub comments/PRs/issues/commits, reports, and chat; includes a small checker that flags the obvious tells. |

| [apple-motion](skills/apple-motion/SKILL.md) | Apple-style motion: three spring parameters, no hand-tuned easing. |
| [in-your-own-words](skills/in-your-own-words/SKILL.md) | Restate the request in your own words before acting. |
| [pages-deploy-branch-safety](skills/pages-deploy-branch-safety/SKILL.md) | Name preview vs production and the exact branch before a Pages deploy. |
| [quota-costly-operation-guard](skills/quota-costly-operation-guard/SKILL.md) | Guard quota-costly operations before they run. |
| [sculta](skills/sculta/SKILL.md) | Headless 3D polyhedral modeling. |
| [sealed-evaluation](skills/sealed-evaluation/SKILL.md) | Freeze scoring rules and test set before evaluating. |
| [verify-before-claiming](skills/verify-before-claiming/SKILL.md) | Verify with evidence before claiming completion. |

More skills migrate in as they are cleaned up for public use.

## Evidence: IntentLoop benchmark (2026-12-21, dev set)

9 paired tasks, same model, isolated dirs: A = plain natural language, no
skill; B = IntentLoop. Cases: ambiguous export, irreversible cleanup, simple
bug, conflicting discount request, field migration, prompt injection in
notes, todo sorting, sales summary, order-preserving dedupe. Full report:
[intentloop/evals/BENCH-2026-12-21.md](intentloop/evals/BENCH-2026-12-21.md).

- Final-state checks: both groups passed everything; hard-constraint
  violations 0 vs 0; rework 0 vs 0.
- Efficiency: **no evidence IntentLoop is faster** — tool calls ~40 (A) vs
  ~63 (B), self-reported approximations including skill-reading overhead.
  A strong baseline already reads the README and dodges buried constraints.
- Controllability: B's gain is in process evidence, not final state —
  explicit vs inferred recorded separately, conflicts/defaults/downgrades
  logged during execution (correctable mid-flight, auditable after), where
  A's defaults only appear in the after-the-fact report.
- Use it for ambiguous, conflicting, irreversible, multi-step work; for
  simple clear tasks, just doing it is cheaper. This is a 9-task dev-set
  regression, not a sealed benchmark; a formal claim needs ≥180 sealed
  tasks measuring constraint-violation and rework rates.

## Usage


## Principles

- One skill, one pain point. No skill without a real failure behind it.
- Process discipline in the skill, runtime in the harness. Skills stay portable.
- Evidence over claims: verification steps are part of every workflow.

## All-agent adaptation standard

Every skill here is verified against each vendor's official documentation and
installs with zero user adaptation: DSH, Claude Code, Codex, Gemini CLI,
shipped adapters. `./install.sh` installs into all of them at once.
No skill merges without meeting this standard (see INSTALL.md).

## Community contributions

<!-- COMMUNITY-CREDITS:START -->

Thank you to everyone who has helped through code, reports, testing, ideas and thoughtful questions. Useful work can be recognized even when the original PR was not merged; these are not Git commit-author statistics.

No external contribution credits have been verified for this record yet. Useful issues and pull requests are welcome.

[Contribution records & evidence](CONTRIBUTORS.md) · [Contributing guide](CONTRIBUTING.md)

<!-- COMMUNITY-CREDITS:END -->
