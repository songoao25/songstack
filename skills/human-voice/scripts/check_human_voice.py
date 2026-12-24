#!/usr/bin/env python3
"""人味初筛：报黑话/总结腔/超长句。只提醒，不判死。用法: check_human_voice.py 文件|-"""
import re, sys

JARGON = ["赋能","闭环","抓手","沉淀","颗粒度","打通","对齐一下","综上所述",
          "总的来说","值得注意的是","需要指出的是","希望对你有帮助","大幅提升",
          "显著优化","全面升级","深度赋能","生态化","体系化推进"]
PATTERNS = [(r"不仅.+更", "不仅…更…抬语气"), (r"不是[^，。]{2,20}，而是", "不是X而是Y")]

def check(text):
    hits = []
    for w in JARGON:
        if w in text: hits.append(f"黑话/套话: {w}")
    for p, name in PATTERNS:
        if re.search(p, text): hits.append(f"句式: {name}")
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if len(s) > 120 and not s.startswith(("http", "|", "```")):
            hits.append(f"第{i}行太长({len(s)}字)，拆短句")
        if s.count("；") >= 3:
            hits.append(f"第{i}行分号串句，拆开")
    return hits

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    hits = check(text)
    print("\n".join(hits) if hits else "OK 没抓到明显AI味")
    sys.exit(1 if hits else 0)
