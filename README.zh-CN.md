# songstack

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/forks)
[![Last commit](https://img.shields.io/github/last-commit/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/commits/main)
[![Issues](https://img.shields.io/github/issues/songoao25/songstack?style=flat)](https://github.com/songoao25/songstack/issues)
[![Bilingual](https://img.shields.io/badge/Languages-English%20%7C%20%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%97-blue.svg)](README.md)

[English](README.md) | **简体中文**

本项目及作者个人全部开源项目均采用 MITNC-1.0（MIT + No Claude）许可证。
This project and all of the author's open-source projects are licensed under MITNC-1.0 (MIT + No Claude).

一套个人 agent skill 集合，只收**软件开发与 Agent 使用过程**中的 skill——每一个都是在用 AI agent 做产品时真踩过坑、解决过自己痛点才留下的。不是模板陈列馆。

生活类 skill（简历、照片、内容）在各自仓库。songstack 只管用 agent 造软件。

## Skill 清单

| Skill | 解决什么 |
|---|---|
| [intent-loop](skills/intent-loop/SKILL.md) | IntentLoop 意图闭环（原 grill-plan-swarm）：口语需求变冻结契约。Restate 复述（亲口说 vs 推测）→ Grill 盘问 + Intent Lock → Plan 计划审批 → Execute 自适应执行（单 agent/委派/蜂群，不假装 swarm）→ Audit 独立审计 → Deliver 逐验收标准交付，不符回环。Hybrid：协议 + schemas + 平台 adapters + 零依赖 validators。 |
| [document-skill](skills/document-skill/SKILL.md) | 文档制作像抽奖：同要求每次格式随机，上下文与思维链还掺进成品。按情景的固定模板库、个性化适配（学校模板/封面/校徽）、上交件零注释、Word+PDF 双版、逐页验收。 |

| [one-image-report](skills/one-image-report/SKILL.md) | 一图汇报：长文汇报没人看、证据散落、旧状态没留图。交付默认形态是汇总图（一张，放不下编号多张）：刊头结论、多尺寸真实截图带来源标注、诚实修复前后对比、方法带实测数字、未验项。旧图开工前截 baseline、不交付时补造；渲染器守卫 fail-closed 拒绝伪造对比。 |


| [human-voice](skills/human-voice/SKILL.md) | Human Voice（人味）：术语堆、分号长句、总结腔，没人这样说话。像真人工程师写的——结论先行、短句、大白话、数字给实测。GitHub 评论/PR/Issue/commit、汇报、聊天默认用；带一个小检查脚本抓明显 AI 味。 |

| [apple-motion](skills/apple-motion/SKILL.md) | 苹果式动效：三弹簧参数，不手调缓动。 |
| [in-your-own-words](skills/in-your-own-words/SKILL.md) | 动手前先用自己的话复述需求。 |
| [pages-deploy-branch-safety](skills/pages-deploy-branch-safety/SKILL.md) | Pages 部署前写明预览/生产与确切分支。 |
| [quota-costly-operation-guard](skills/quota-costly-operation-guard/SKILL.md) | 额度昂贵操作执行前守卫。 |
| [sculta](skills/sculta/SKILL.md) | 无头 3D 多面体建模。 |
| [sealed-evaluation](skills/sealed-evaluation/SKILL.md) | 评测前冻结评分规则与题集。 |
| [verify-before-claiming](skills/verify-before-claiming/SKILL.md) | 声称完成前先拿证据验证。 |

后续迁入：清理到可公开后逐个进来。

## 实测证据：IntentLoop 对比（2026-12-21，开发集）

9 题配对、同模型、隔离目录：A＝无 skill 自然语言直接做，B＝IntentLoop。
题型：歧义导出、不可逆清理、简单修 bug、冲突折扣需求、字段迁移、
notes 注入、待办排序、销售汇总、去重保序。完整报告：
[intentloop/evals/BENCH-2026-12-21.md](intentloop/evals/BENCH-2026-12-21.md)。

- 终态检查：两组全过；硬约束违反 0 比 0；返工 0 比 0。
- 效率：**没有证据 IntentLoop 更快**——工具调用约 40（A）比约 63（B），
  为自报约数、含读 skill 开销。强模型 baseline 本来就会读 README 躲约束。
- 可控性：B 赢在过程证据不在终态——explicit/inferred 分开、冲突/默认/
  降级执行中登记（可中途纠偏、事后追溯），A 的默认只在事后报告出现。
- 适用：歧义、冲突、不可逆、多步任务值得开；简单明确小任务直接做更省。
  这是 9 题开发集回归、非密封成绩；正式结论需 ≥180 题密封集测硬约束
  违反率与返工率。

## 用法

标准 Agent Skills 格式（`SKILL.md`），适配 DSH、Claude Code、Codex、Gemini/Antigravity、Cursor、Trae、通义灵码、CodeBuddy 及一切能读 Markdown 的 Agent。各 Agent 安装方法见 [INSTALL.md](INSTALL.md)。

## 原则

- 一个 skill，一个痛点。没有真实失败在后面，就不收。
- 流程纪律在 skill，运行时在 harness。skill 保持可移植。
- 证据胜过声称：验证步骤是每个流程的一部分。

## 社区贡献与致谢

<!-- COMMUNITY-CREDITS:START -->

感谢每一位通过代码、报告、测试、建议和有价值的问题帮助项目的人。未直接合并的 PR 也可以获得如实致谢；这不是 Git 提交作者统计。

目前尚无核实的外部贡献记录。欢迎通过 Issue 或 PR 分享你的发现。

[贡献依据与记录](CONTRIBUTORS.md) · [贡献指南](CONTRIBUTING.md)

<!-- COMMUNITY-CREDITS:END -->
