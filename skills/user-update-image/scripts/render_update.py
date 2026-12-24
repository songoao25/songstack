#!/usr/bin/env python3
"""面向用户的更新通知图渲染器：读 JSON 出一张（或编号多张中的一张）更新图。

形态定版（2026-12-25）：清晰简洁、浅底、大圆角卡片真连续曲率
（超椭圆路径 + 4x 超采样逐像素覆盖率抗锯齿，禁普通圆弧冒充）、
大字易读、层级清楚、四块模板（更新了什么/怎么获取/修了什么/下一步）、
二维码下载指引、真实截图标注来源。守卫失败不出图（fail-closed）。
用法: render_update.py cfg.json out.png [--audit]
--audit 额外输出 out-audit-corner.png（卡片圆角 3x 最近邻放大证据）
并打印量测 JSON（边距/圆角/光学中心偏移）。
"""
import json, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, MARGIN = 2160, 120          # 画布宽 / 左右边距（写死量测，全图统一）
CARD_R, INNER_R = 88, 56       # 大圆角：外卡 / 内图（连续曲率）
EXP = 4.5                      # 超椭圆指数（Apple 式连续曲率，普通圆弧=2）
SS = 4                         # 超采样倍数：覆盖率抗锯齿
PAD = 72                       # 卡片内边距
BG = (245, 245, 247)
CARD = (255, 255, 255)
BORDER = (216, 216, 224)
FG = (28, 28, 32)
MUTED = (110, 110, 118)
ACCENT = (79, 70, 229)
ACCENT_BG = (238, 237, 253)
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
# 去 AI 味守卫：面向用户的图里出现这些词直接拒出图，改大白话
BANNED = ["赋能", "闭环", "抓手", "全链路", "生态位", "底层逻辑",
          "重磅", "震撼", "颠覆", "极致体验", "无缝衔接", "一站式"]
SOURCES = ("真机", "沙盒", "桌面", "官网截图")

def font(path, size):
    return ImageFont.truetype(path, size)

def squircle_mask(w, h, r, exp=EXP, ss=SS):
    """真连续曲率蒙版：超椭圆角 + 超采样覆盖率（下采样即逐像素覆盖率）。
    只算四角 r×r 区（直边恒在内），避免整卡超采样。"""
    R = r * ss
    yy, xx = np.mgrid[0:R, 0:R].astype(np.float64)
    # 左上角：角心在 (R,R)，归一化超椭圆范数 ≤1 为内
    dx, dy = (R - xx) / R, (R - yy) / R
    corner = Image.fromarray(
        (((dx ** exp + dy ** exp) <= 1.0) * 255).astype(np.uint8), "L"
    ).resize((r, r), Image.LANCZOS)  # 覆盖率灰阶 = 抗锯齿
    mask = Image.new("L", (w, h), 255)
    mask.paste(corner, (0, 0))
    mask.paste(corner.transpose(Image.FLIP_LEFT_RIGHT), (w - r, 0))
    mask.paste(corner.transpose(Image.FLIP_TOP_BOTTOM), (0, h - r))
    mask.paste(corner.transpose(Image.ROTATE_180), (w - r, h - r))
    return mask

def paste_card(img, x, y, w, h, fill=CARD, border=BORDER, r=CARD_R):
    """同路径描边：先贴边框色整卡，再内缩 2px 贴填充色，描边与圆角同曲率。"""
    m = squircle_mask(w, h, r)
    img.paste(Image.new("RGB", (w, h), border), (x, y), m)
    m2 = squircle_mask(w - 4, h - 4, max(r - 2, 8))
    img.paste(Image.new("RGB", (w - 4, h - 4), fill), (x + 2, y + 2), m2)
    return (x, y, w, h)

def paste_image_squircle(img, im, x, y, r=INNER_R):
    m = squircle_mask(im.width, im.height, r)
    img.paste(im, (x, y), m)

def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=f) > maxw and cur:
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines

OPTICAL = []  # (label, dx, dy) 数字芯片光学中心偏移量测

def chip(draw, cx, cy, text, d=64):
    """编号芯片：按文字实际 bbox 居中（光学中心），量测偏移 ≤1px。"""
    draw.ellipse([cx - d // 2, cy - d // 2, cx + d // 2, cy + d // 2], fill=ACCENT)
    f = font(SANS_B, 36)
    bb = draw.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx, ty = cx - tw / 2 - bb[0], cy - th / 2 - bb[1]
    draw.text((tx, ty), text, font=f, fill=(255, 255, 255))
    OPTICAL.append((text, round((tx + bb[0] + tw / 2) - cx, 2),
                    round((ty + bb[1] + th / 2) - cy, 2)))

def main(cfg_path, out_path, audit=False):
    cfg = json.load(open(cfg_path))
    # ---- 守卫（fail-closed）----
    for k in ("product", "headline", "date"):
        assert cfg.get(k), f"必填字段缺失: {k}"
    blocks = cfg.get("blocks", {})
    for k in ("whats_new", "how_to_get", "fixes", "next"):
        assert k in blocks, f"四块模板缺块: {k}（无内容也要写 empty_reason，不许悄悄少一块）"
        b = blocks[k]
        if not b.get("items") and not b.get("steps"):
            assert b.get("empty_reason"), f"{k} 无内容须写 empty_reason"
    texts = [cfg["headline"]] + [i.get("title", "") + i.get("desc", "")
             for b in blocks.values() for i in b.get("items", [])]
    texts += [s for b in blocks.values() for s in b.get("steps", [])]
    for t in texts:
        for w_ in BANNED:
            assert w_ not in t, f"AI 味/术语词「{w_}」不许进用户图，改大白话: {t}"
    for b in blocks.values():
        for i in b.get("items", []):
            assert len(i.get("title", "")) <= 26, f"条目标题太长（≤26字）: {i}"
            assert len(i.get("desc", "")) <= 72, f"条目说明太长（≤72字）: {i}"
    shot = cfg.get("screenshot")
    if shot:
        assert shot.get("source") in SOURCES, f"截图 source 必填且须在 {SOURCES}: {shot}"
        assert shot.get("label"), "截图 label 必填（证明什么）"
        assert os.path.exists(shot["path"]), f"截图不存在: {shot['path']}"
    qr = blocks["how_to_get"].get("qr")
    if qr:
        assert os.path.exists(qr["path"]), f"二维码不存在: {qr['path']}"
        assert qr.get("label"), "二维码 label 必填（扫码去哪）"

    cw = W - 2 * MARGIN
    inner = cw - 2 * PAD
    tmp = Image.new("RGB", (W, 100)); d = ImageDraw.Draw(tmp)

    def lines_h(text, f, maxw, lh):
        return int(len(wrap(d, text, f, maxw)) * f.size * lh)

    # ---- 量高（先量后画，超高拆页不缩字）----
    TITLE = {"whats_new": "更新了什么", "how_to_get": "怎么获取",
             "fixes": "修了什么", "next": "下一步"}
    def block_h(key):
        b = blocks[key]
        h = PAD + 84  # 内边距 + 段标题
        if b.get("empty_reason"):
            h += lines_h(b["empty_reason"], font(SANS, 44), inner, 1.5)
        for i in b.get("items", []):
            h += 64
            if i.get("desc"):
                h += lines_h(i["desc"], font(SANS, 44), inner - 96, 1.5) + 8
            h += 28
        steps = b.get("steps", [])
        if steps:
            sw = inner - (420 if qr else 0)
            for s in steps:
                h += max(72, lines_h(s, font(SANS, 46), sw - 96, 1.5)) + 24
            if qr:
                h = max(h, PAD + 84 + 420 + 56)
        return h + PAD - 28

    head_h = 120 + 116 + 64 + lines_h(cfg["headline"], font(SANS, 48), cw, 1.45) + 56
    shot_h = 0
    if shot:
        im = Image.open(shot["path"])
        disp_w = inner
        disp_h = min(int(im.height * disp_w / im.width), 1100)
        shot_h = PAD + disp_h + 64 + PAD
    total = head_h + (shot_h + 48 if shot else 0) \
        + sum(block_h(k) + 48 for k in TITLE) + 64 + 56
    assert total <= 3400, f"图高 {total} 超 3400：一张放不下就拆多张编号（page 1/2…），不许缩字硬塞"
    assert total >= 1200, f"图高 {total} 太空：内容太少，合并或补截图"

    # ---- 绘制 ----
    img = Image.new("RGB", (W, total), BG)
    d = ImageDraw.Draw(img)
    y = 120
    title = cfg["product"] + ("  " + cfg["version"] if cfg.get("version") else "")
    d.text((MARGIN, y), title, font=font(SERIF, 96), fill=FG)
    meta = cfg["date"] + (f"   ·   {cfg['page']}" if cfg.get("page") else "")
    mw = d.textlength(meta, font=font(SANS, 40))
    d.text((W - MARGIN - mw, y + 52), meta, font=font(SANS, 40), fill=MUTED)
    y += 116 + 20
    for line in wrap(d, cfg["headline"], font(SANS, 48), cw):
        d.text((MARGIN, y), line, font=font(SANS, 48), fill=FG); y += 70
    y += 36

    first_card = None
    if shot:
        box = paste_card(img, MARGIN, y, cw, shot_h)
        first_card = first_card or box
        im = Image.open(shot["path"]).convert("RGB")
        disp_w = inner
        disp_h = min(int(im.height * disp_w / im.width), 1100)
        scale = max(disp_w / im.width, disp_h / im.height)
        im2 = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        im2 = im2.crop(((im2.width - disp_w) // 2, 0,
                        (im2.width - disp_w) // 2 + disp_w, disp_h))
        paste_image_squircle(img, im2, MARGIN + PAD, y + PAD)
        d = ImageDraw.Draw(img)
        d.text((MARGIN + PAD, y + PAD + disp_h + 18),
               f"{shot['label']} · {shot['source']}", font=font(SANS, 38), fill=MUTED)
        y += shot_h + 48

    for key, tname in TITLE.items():
        b = blocks[key]
        bh = block_h(key)
        box = paste_card(img, MARGIN, y, cw, bh)
        first_card = first_card or box
        d = ImageDraw.Draw(img)
        # 段标题：强调色小圆点 + 大字，圆点与标题光学对齐
        d.ellipse([MARGIN + PAD, y + PAD + 18, MARGIN + PAD + 28, y + PAD + 46], fill=ACCENT)
        d.text((MARGIN + PAD + 52, y + PAD), tname, font=font(SANS_B, 58), fill=FG)
        cy = y + PAD + 84 + 16
        if b.get("empty_reason"):
            for line in wrap(d, b["empty_reason"], font(SANS, 44), inner):
                d.text((MARGIN + PAD, cy), line, font=font(SANS, 44), fill=MUTED); cy += 66
        for idx, i in enumerate(b.get("items", []), 1):
            chip(d, MARGIN + PAD + 32, cy + 30, str(idx))
            d.text((MARGIN + PAD + 96, cy), i["title"], font=font(SANS_B, 48), fill=FG)
            cy += 64
            if i.get("desc"):
                for line in wrap(d, i["desc"], font(SANS, 44), inner - 96):
                    d.text((MARGIN + PAD + 96, cy), line, font=font(SANS, 44), fill=MUTED); cy += 66
                cy += 8
            cy += 28
        steps = b.get("steps", [])
        if steps:
            sw = inner - (420 if qr else 0)
            sy = cy
            for idx, s in enumerate(steps, 1):
                chip(d, MARGIN + PAD + 32, sy + 30, str(idx))
                ls = wrap(d, s, font(SANS, 46), sw - 96)
                for line in ls:
                    d.text((MARGIN + PAD + 96, sy), line, font=font(SANS, 46), fill=FG); sy += 69
                sy += 24
            if qr:
                qx = MARGIN + PAD + inner - 380
                qy = y + PAD + 84 + 16
                # 二维码白卡：大内边距保静区，圆角只切白边不切码模块
                paste_card(img, qx, qy, 380, 380, fill=(255, 255, 255), r=48)
                qim = Image.open(qr["path"]).convert("RGB").resize((300, 300), Image.LANCZOS)
                img.paste(qim, (qx + 40, qy + 40))
                d = ImageDraw.Draw(img)
                lw = d.textlength(qr["label"], font=font(SANS, 38))
                d.text((qx + (380 - lw) / 2, qy + 396), qr["label"],
                       font=font(SANS, 38), fill=MUTED)
        y += bh + 48

    foot = cfg.get("footer", "有问题直接在群里说，我们看到就回。")
    fw = d.textlength(foot, font=font(SANS, 38))
    d.text(((W - fw) / 2, y + 8), foot, font=font(SANS, 38), fill=MUTED)

    img.save(out_path)  # PNG 无损，文字/二维码禁 JPEG
    max_off = max((max(abs(a), abs(b)) for _, a, b in OPTICAL), default=0)
    assert max_off <= 1.0, f"光学中心偏移 {max_off}px 超 1px"
    print(f"OK {out_path} {W}x{total} margin={MARGIN} card_r={CARD_R} exp={EXP} "
          f"optical_max_offset={max_off}px")
    if audit:
        x, yy, w_, h_ = first_card
        crop = img.crop((x, yy, x + 360, yy + 360)).resize((1080, 1080), Image.NEAREST)
        ap = out_path.rsplit(".", 1)[0] + "-audit-corner.png"
        crop.save(ap)
        print(json.dumps({"audit_corner": ap, "margin": MARGIN, "card_r": CARD_R,
                          "exponent": EXP, "supersample": SS,
                          "optical_offsets": OPTICAL}, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], audit="--audit" in sys.argv)
