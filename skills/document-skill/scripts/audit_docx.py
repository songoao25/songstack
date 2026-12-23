#!/usr/bin/env python3
"""Machine-check a .docx before delivery: word count, placeholders, strikethrough.

Usage: python3 audit_docx.py file.docx [file2.docx ...]
Stdlib only. Exit 1 if placeholders found.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
PLACEHOLDERS = [r"XXX+", r"待填", r"Lorem", r"\[姓名\]", r"\[学号\]", r"TBD", r"TODO"]


def audit(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    texts = [t.text or "" for t in root.iter(f"{{{NS['w']}}}t")]
    full = "".join(texts)
    def _on(el):
        return el.get(f"{{{NS['w']}}}val") not in ("0", "false", "off")
    strikes = sum(_on(e) for e in root.findall(".//w:strike", NS) + root.findall(".//w:dstrike", NS))
    hits = [p for p in PLACEHOLDERS if re.search(p, full)]
    cjk = len(re.findall(r"[一-鿿]", full))
    print(f"{path}: chars={len(full)} cjk={cjk} strikethrough={strikes} placeholders={hits or 'none'}")
    return not hits


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(0 if all(audit(p) for p in sys.argv[1:]) else 1)
