# -*- coding: utf-8 -*-
"""从 1.0.7 游戏资产提取台历正面底图与日历图标。

输入（由 ueparse 导出到 .tmp/calendar107）：
  - .tmp/calendar107/calendar_base_color.png (dkg_Calendar_01a 1024×1024 漫反射贴图)
  - .tmp/calendar107/T_Icon_CalendarToday/T_Icon_CalendarToday.uasset (256×256 BGRA8)

输出：
  - public/icons/calendar.png (96×96 单色剪影源图，供 build-icon-sprite.py 并入 ui-sprite.webp)
  - public/books/desk-calendar.webp (首页书架台历立体底图，带三个镂空/纸面凹槽窗口)
"""
import pathlib
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = pathlib.Path(r'F:\wiki')
SRC_DIR = ROOT / '.tmp' / 'calendar107'
OUT_ICON = ROOT / 'public' / 'icons' / 'calendar.png'
OUT_CAL = ROOT / 'public' / 'books' / 'desk-calendar.webp'


def extract_icon():
    raw = (SRC_DIR / 'T_Icon_CalendarToday' / 'T_Icon_CalendarToday.uasset').read_bytes()
    # 验证过 footer=28 居中对称 (bbox 19,18,237,235)
    off = len(raw) - 262144 - 28
    im = Image.frombytes('RGBA', (256, 256), raw[off:off + 262144], 'raw', 'BGRA')
    # 转成纯白 + alpha（单色 mask 图标，兼容 ui-sprite.webp）
    r, g, b, a = im.split()
    # 检查是不是黑白灰在 RGB 而 alpha 全 255，或 alpha 本身就是遮罩
    a_ext = a.getextrema()
    r_ext = r.getextrema()
    print(f'T_Icon_CalendarToday alpha={a_ext}, red={r_ext}, bbox={im.getbbox()}')
    mask = a if a_ext[0] < 250 else r
    white = Image.new('RGBA', im.size, (255, 255, 255, 0))
    white.putalpha(mask)
    bb = mask.getbbox()
    if bb:
        # 裁成正方形留少许边距
        pad = 10
        x0, y0, x1, y1 = bb
        w, h = x1 - x0, y1 - y0
        s = max(w, h) + pad * 2
        sq = Image.new('RGBA', (s, s), (0, 0, 0, 0))
        sq.alpha_composite(white.crop(bb), ((s - w) // 2, (s - h) // 2))
        white = sq.resize((128, 128), Image.LANCZOS)
    OUT_ICON.parent.mkdir(parents=True, exist_ok=True)
    white.save(OUT_ICON, 'PNG')
    print(f'Saved {OUT_ICON} ({white.size})')


def build_desk_calendar():
    tex = Image.open(SRC_DIR / 'calendar_base_color.png').convert('RGBA')
    # 正面木板在左下角：经观察在 x=10..248, y=530..1006
    # 先精确探测一下木板边界（避免留黑边）
    front = tex.crop((14, 534, 246, 1002))  # 232 x 468
    # 纯木纹块用于修补和做底座/顶檐：底部中间 x=268..496, y=560..990
    wood_clean = tex.crop((268, 560, 496, 990))  # 228 x 430

    # 构建一台比例优雅的复古胡桃木万年历：宽 276，高 360（适合站在书架木板上，高度约 150-165px）
    W, H = 276, 360
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))

    # 1. 两侧旋钮（万年历特征：左右各两个小木旋钮 + 连接轴，紧贴主体两侧）
    knob_src = wood_clean.crop((40, 40, 100, 100)).resize((22, 26), Image.LANCZOS)
    knob_dark = ImageEnhance.Brightness(knob_src).enhance(0.76)
    body_w, body_h = 224, 294
    body_x, body_y = (W - body_w) // 2, 34
    stem_draw = ImageDraw.Draw(canvas)
    for yk in (106, 256):
        # 铜质连接轴（直接插进主体侧壁，绝不悬空）
        stem_draw.rectangle((body_x - 10, yk + 8, body_x + 2, yk + 16), fill=(116, 86, 50, 255))
        stem_draw.rectangle((body_x + body_w - 2, yk + 8, body_x + body_w + 10, yk + 16), fill=(116, 86, 50, 255))
        kmask = Image.new('L', (16, 24), 0)
        ImageDraw.Draw(kmask).rounded_rectangle((0, 0, 15, 23), radius=5, fill=255)
        k_img = knob_dark.resize((16, 24), Image.LANCZOS)
        # 旋钮高光与暗边
        ks = Image.new('RGBA', (16, 24), (0, 0, 0, 0))
        ksd = ImageDraw.Draw(ks)
        ksd.rounded_rectangle((0, 0, 15, 23), radius=5, outline=(24, 14, 8, 200), width=1)
        ksd.line([(3, 2), (12, 2)], fill=(255, 224, 180, 55), width=1)
        k_img = Image.alpha_composite(k_img, ks)
        canvas.paste(k_img, (body_x - 18, yk), kmask)
        canvas.paste(k_img, (body_x + body_w + 2, yk), kmask)

    # 2. 顶部雕花木檐（阶梯式复古眉檐，用原木纹裁切 + 明暗层次）
    def wood_bar(bw, bh, bright=1.0, radius=4):
        bar = wood_clean.resize((bw, bh), Image.LANCZOS)
        bar = ImageEnhance.Brightness(bar).enhance(bright)
        shade = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shade)
        sd.line([(2, 1), (bw - 3, 1)], fill=(255, 224, 180, 62), width=2)
        sd.line([(2, bh - 2), (bw - 3, bh - 2)], fill=(0, 0, 0, 135), width=2)
        bar = Image.alpha_composite(bar, shade)
        mask = Image.new('L', (bw, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=radius, fill=255)
        out = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
        out.paste(bar, (0, 0), mask)
        return out

    # 3. 主体面板（用干净胡桃木纹做底，保留立体的暗边和顶檐投影）
    body = wood_clean.resize((body_w, body_h), Image.LANCZOS)
    body = ImageEnhance.Contrast(body).enhance(1.08)
    body = ImageEnhance.Brightness(body).enhance(1.03)

    bshade = Image.new('RGBA', (body_w, body_h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bshade)
    bd.rectangle((0, 0, body_w - 1, body_h - 1), outline=(22, 12, 7, 190), width=2)
    bd.line([(2, 2), (2, body_h - 3)], fill=(255, 224, 184, 42), width=2)
    bd.line([(body_w - 3, 2), (body_w - 3, body_h - 3)], fill=(0, 0, 0, 105), width=2)
    # 顶檐投在木板上的柔和阴影
    for i in range(10):
        a = int(125 * (1 - i / 10))
        bd.line([(2, i), (body_w - 3, i)], fill=(12, 6, 3, a))
    # 底托上方的轻微收暗
    for i in range(6):
        a = int(75 * (1 - i / 6))
        bd.line([(2, body_h - 1 - i), (body_w - 3, body_h - 1 - i)], fill=(12, 6, 3, a))
    body = Image.alpha_composite(body, bshade)

    # 绘制三个复古雕木凹槽窗口
    ov = Image.new('RGBA', (body_w, body_h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    def draw_window(x0, y0, x1, y1, radius, fill_rgba, parchment=False):
        od.rounded_rectangle((x0 - 4, y0 - 4, x1 + 4, y1 + 4), radius=radius + 3, fill=(24, 13, 8, 185))
        od.rounded_rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), radius=radius + 1,
                             outline=(184, 142, 88, 145), width=1)
        od.rounded_rectangle((x0, y0, x1, y1), radius=radius, fill=fill_rgba)
        if parchment:
            # 羊皮纸四角轻压暖暗角 + 细内框线
            od.rounded_rectangle((x0 + 5, y0 + 5, x1 - 5, y1 - 5), radius=max(2, radius - 4),
                                 outline=(176, 150, 114, 120), width=1)
            for i in range(8):
                a = int(34 * (1 - i / 8))
                od.line([(x0 + radius // 2, y1 - i), (x1 - radius // 2, y1 - i)], fill=(96, 68, 42, a))
        for i in range(6):
            a = int(115 * (1 - i / 6))
            od.line([(x0 + radius // 2, y0 + i), (x1 - radius // 2, y0 + i)], fill=(14, 8, 5, a))
        for i in range(3):
            a = int(55 * (1 - i / 3))
            od.line([(x0 + i, y0 + radius // 2), (x0 + i, y1 - radius // 2)], fill=(14, 8, 5, a))
            od.line([(x1 - i, y0 + radius // 2), (x1 - i, y1 - radius // 2)], fill=(14, 8, 5, a))

    # 上窗（年份 1900）：深褐底凹窗
    draw_window(28, 22, body_w - 29, 62, 7, (30, 18, 12, 248))
    # 中窗（主日历纸窗）：复古暖羊皮纸卡片
    draw_window(34, 82, body_w - 35, 204, 10, (238, 223, 196, 252), parchment=True)
    # 下窗（深底铭牌：栏目名）
    draw_window(20, 224, body_w - 21, 272, 7, (28, 17, 12, 248))

    # 四个角落小铜钉装饰
    for cx, cy in ((14, 14), (body_w - 15, 14), (14, body_h - 15), (body_w - 15, body_h - 15)):
        od.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=(182, 138, 78, 205), outline=(36, 20, 11, 230))

    body = Image.alpha_composite(body, ov)
    canvas.alpha_composite(body, (body_x, body_y))

    # 顶饰小冠 + 眉檐（盖在主体最顶边，衔接紧密）
    canvas.alpha_composite(wood_bar(156, 16, 1.06, 5), ((W - 156) // 2, 6))
    canvas.alpha_composite(wood_bar(246, 18, 1.12, 4), ((W - 246) // 2, 18))

    # 4. 底部稳重的双层木底座（紧贴书架木板）
    canvas.alpha_composite(wood_bar(246, 16, 0.96, 3), ((W - 246) // 2, 324))
    canvas.alpha_composite(wood_bar(264, 16, 0.84, 3), ((W - 264) // 2, 338))

    OUT_CAL.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT_CAL, 'WEBP', quality=90, method=6)
    canvas.save(SRC_DIR / 'desk-calendar-preview.png', 'PNG')
    print(f'Saved {OUT_CAL} ({canvas.size}, {OUT_CAL.stat().st_size / 1024:.1f} KB)')


if __name__ == '__main__':
    extract_icon()
    build_desk_calendar()
