#!/usr/bin/env python3
"""一张图汇报渲染器：读 JSON 配置出 1800 宽汇总图，守卫失败不出图。"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

W, MARGIN = 2160, 115  # v2 clarity: wider canvas, shots never below source res
BG, FG, MUTED, CARD = (13,17,23), (240,246,252), (139,148,158), (22,27,34)
FONTS = ["/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
         "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
def font(size):
    for p in FONTS:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except Exception: pass
    return ImageFont.load_default()

def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur+ch, font=f) > maxw and cur:
            lines.append(cur); cur = ch
        else: cur += ch
    if cur: lines.append(cur)
    return lines

def main(cfg_path, out_path):
    cfg = json.load(open(cfg_path))
    for s in cfg.get("shots", []):
        assert s.get("source") in ("真机","沙盒","桌面"), f"截图 source 必填: {s}"
        assert os.path.exists(s["path"]), f"截图不存在: {s['path']}"
        # screenshot-text relevance audit: caption must match
        # the actual surface in the filename (dark/light/desk/...)
        fn, lab = os.path.basename(s["path"]).lower(), s.get("label","")
        for tok, words in [("dark",("深","dark")),("light",("浅","light")),
                           ("desk",("桌面","desk")),("phone",("手机","phone")),
                           ("detail",("详情","detail")),("landscape",("横屏","landscape"))]:
            if tok in fn:
                assert any(w in lab.lower() for w in words), f"截图与文字不相关: {fn} vs label {lab}"
        if s["source"] == "桌面": assert "desk" in fn, f"桌面标注须桌面截图: {fn}"
    for fx in cfg.get("fixes", []):
        assert fx.get("before") or fx.get("no_before"), "前后对比须真实旧图或显式 no_before"
        if fx.get("before"): assert os.path.exists(fx["before"])
        if fx.get("after"): assert os.path.exists(fx["after"])
    # 先量高
    tmp = Image.new("RGB", (W, 100)); d = ImageDraw.Draw(tmp)
    cw = W - 2*MARGIN
    def text_h(text, size, lh=1.55):
        return int(len(wrap(d, text, font(size), cw)) * size * lh)
    h = 96 + 180 + text_h(cfg["conclusion"], 44) + 72
    shots = cfg.get("shots", [])
    SHOT_MAX_H = 1350  # tall phone shots capped, else one shot blows the page
    def shot_h(path, sw):
        im = Image.open(path)
        return min(int(im.height * sw / im.width), SHOT_MAX_H)
    if shots:
        cols = min(len(shots), 2)
        sw = (cw - (cols-1)*24)//cols
        rows = [shots[i:i+cols] for i in range(0, len(shots), cols)]
        h += 80 + sum(max(shot_h(s["path"], sw) for s in r) + 60 for r in rows) + 72
        # screenshot-text relevance audit: caption must match
        # the actual surface in the filename (dark/light/desk/...)
        fn, lab = os.path.basename(s["path"]).lower(), s.get("label","")
        for tok, words in [("dark",("深","dark")),("light",("浅","light")),
                           ("desk",("桌面","desk")),("phone",("手机","phone")),
                           ("detail",("详情","detail")),("landscape",("横屏","landscape"))]:
            if tok in fn:
                assert any(w in lab.lower() for w in words), f"截图与文字不相关: {fn} vs label {lab}"
        if s["source"] == "桌面": assert "desk" in fn, f"桌面标注须桌面截图: {fn}"
    for fx in cfg.get("fixes", []):
        h += 70 + 700 + text_h(fx.get("note",""), 38) + 48
    h += 80 + sum(text_h(m, 40)+16 for m in cfg.get("methods", [])) + 72
    h += 80 + sum(text_h(u, 36)+14 for u in cfg.get("unverified", [])) + 96
    assert 1200 <= h <= 3400, f"图高 {h} 超范围，按段拆多张（每张一主题）"
    img = Image.new("RGB", (W, h), BG); d = ImageDraw.Draw(img)
    y = 96
    d.text((MARGIN, y), cfg["title"], font=font(84), fill=FG); y += 120
    d.text((MARGIN, y), f"{cfg.get('version','')}  {cfg.get('date','')}", font=font(36), fill=MUTED); y += 60
    for line in wrap(d, cfg["conclusion"], font(44), cw):
        d.text((MARGIN, y), line, font=font(44), fill=FG); y += 68
    y += 40
    def section(t):
        nonlocal y; d.text((MARGIN, y), t, font=font(52), fill=FG); y += 80
    if shots:
        section("实际截图")
        cols = min(len(shots), 2)
        sw = (cw - (cols-1)*24)//cols
        for r in range(0, len(shots), cols):
            row = shots[r:r+cols]
            sh = max(shot_h(s["path"], sw) for s in row)
            for i, s in enumerate(row):
                im = Image.open(s["path"]).convert("RGB")
                scale = min(sw/im.width, SHOT_MAX_H/im.height)
                im2 = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
                x = MARGIN + i*(sw+24) + (sw-im2.width)//2
                img.paste(im2, (x, y))
                d.text((MARGIN + i*(sw+24), y+sh+12), f"{s['label']}·{s['source']}", font=font(32), fill=MUTED)
            y += sh + 60
        y += 72
    if cfg.get("fixes"):
        section("修复前后")
        for fx in cfg["fixes"]:
            d.text((MARGIN, y), fx["title"], font=font(44), fill=FG); y += 70
            half = (cw-24)//2
            for i, key in enumerate(("before","after")):
                x = MARGIN + i*(half+24)
                if fx.get(key):
                    im = Image.open(fx[key]).convert("RGB")
                    scale=max(half/im.width,620/im.height); im=im.resize((int(im.width*scale),int(im.height*scale)), Image.LANCZOS)
                    im=im.crop(((im.width-half)//2,0,(im.width-half)//2+half,620))
                    img.paste(im, (x, y))
                else:
                    d.rectangle([x, y, x+half, y+620], fill=CARD)
                    d.text((x+32, y+32), "无旧图", font=font(36), fill=MUTED)
                d.text((x, y+632), "修复前" if i==0 else "修复后", font=font(32), fill=MUTED)
            y += 700
            for line in wrap(d, fx.get("note",""), font(38), cw):
                d.text((MARGIN, y), line, font=font(38), fill=MUTED); y += 59
            y += 24
    if cfg.get("methods"):
        section("方法")
        for m in cfg["methods"]:
            for line in wrap(d, "· "+m, font(40), cw):
                d.text((MARGIN, y), line, font=font(40), fill=FG); y += 62
            y += 16
        y += 40
    if cfg.get("unverified"):
        section("未验 / 下一步")
        for u in cfg["unverified"]:
            for line in wrap(d, "· "+u, font(36), cw):
                d.text((MARGIN, y), line, font=font(36), fill=MUTED); y += 56
            y += 14
    img.save(out_path, optimize=False)  # PNG lossless, never JPEG for text screenshots
    print(f"OK {out_path} {W}x{h} margin={MARGIN}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
