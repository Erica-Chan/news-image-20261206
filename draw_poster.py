#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 world-news front page to entry.png.

Reads stories.json beside this file. Deterministic: fixed fonts, fixed
layout, no timestamps, no randomness. Output 1024x1024 PNG.
"""
import json
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (158, 24, 24)
DARKRED = (120, 16, 16)
GREY = (96, 92, 84)
LIGHT = (238, 233, 220)
RULE = (180, 172, 156)
BLUE = (28, 64, 110)
TEAL = (18, 96, 88)
ORANGE = (214, 96, 20)
GOLD = (176, 132, 24)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = fnt.size + 2
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rrect(draw, box, fill=None, outline=None, width=1, radius=6):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- scenes
def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 44, 34))
    # A-frame headframe tower
    d.line([(x + w * 0.66, y + h * 0.10), (x + w * 0.58, y + h * 0.78)],
           fill=(20, 16, 12), width=4)
    d.line([(x + w * 0.80, y + h * 0.10), (x + w * 0.88, y + h * 0.78)],
           fill=(20, 16, 12), width=4)
    d.line([(x + w * 0.66, y + h * 0.10), (x + w * 0.80, y + h * 0.10)],
           fill=(20, 16, 12), width=4)
    d.line([(x + w * 0.63, y + h * 0.44), (x + w * 0.83, y + h * 0.44)],
           fill=(20, 16, 12), width=3)
    d.rectangle([x + w * 0.60, y + h * 0.55, x + w * 0.84, y + h * 0.62],
                fill=(200, 170, 90))
    d.ellipse([x + w * 0.08, y + h * 0.12, x + w * 0.24, y + h * 0.28],
              fill=(240, 210, 130))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(38, 32, 24))
    for fx in (0.15, 0.35, 0.52):
        d.rectangle([x + w * fx, y + h * 0.68, x + w * fx + 5, y + h * 0.78],
                    fill=(240, 200, 120))
    d.rectangle([x + w * 0.86, y + h * 0.66, x + w, y + h * 0.78],
                fill=(200, 60, 40))


def scene_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 40, 46))
    d.pieslice([x + w * 0.14, y + h * 0.06, x + w * 0.86, y + h * 1.5],
               180, 360, fill=(12, 10, 12))
    for fx, fy, r in ((0.42, 0.62, 16), (0.52, 0.55, 22), (0.60, 0.66, 13)):
        d.ellipse([x + w * fx - r, y + h * fy - r, x + w * fx + r, y + h * fy + r],
                  fill=(235, 120, 30))
    for fx, fy, r in ((0.48, 0.62, 9), (0.55, 0.58, 11)):
        d.ellipse([x + w * fx - r, y + h * fy - r, x + w * fx + r, y + h * fy + r],
                  fill=(250, 200, 60))
    d.rectangle([x + w * 0.22, y + h * 0.72, x + w * 0.78, y + h * 0.82],
                fill=(210, 180, 90))
    d.rectangle([x + w * 0.26, y + h * 0.60, x + w * 0.50, y + h * 0.72],
                fill=(230, 220, 200))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(70, 66, 70))


def scene_port(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.62], fill=(176, 206, 224))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(38, 84, 120))
    d.rectangle([x + w * 0.06, y + h * 0.70, x + w * 0.94, y + h * 0.78],
                fill=(120, 100, 80))
    d.rectangle([x + w * 0.12, y + h * 0.52, x + w * 0.62, y + h * 0.70],
                fill=(60, 60, 70))
    d.rectangle([x + w * 0.30, y + h * 0.38, x + w * 0.38, y + h * 0.52],
                fill=(90, 90, 100))
    for fx in (0.16, 0.30, 0.44, 0.56):
        d.ellipse([x + w * fx, y + h * 0.58, x + w * fx + 7, y + h * 0.65],
                  fill=(240, 240, 240))
    d.line([(x + w * 0.80, y + h * 0.10), (x + w * 0.72, y + h * 0.42)],
           fill=(200, 60, 30), width=3)
    for fx, fy, r in ((0.72, 0.42, 12), (0.76, 0.36, 8)):
        d.ellipse([x + w * fx - r, y + h * fy - r, x + w * fx + r, y + h * fy + r],
                  fill=(250, 170, 40))


def scene_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.66], fill=(150, 190, 220))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(40, 90, 130))
    d.polygon([(x + w * 0.18, y + h * 0.30), (x + w * 0.55, y + h * 0.22),
               (x + w * 0.82, y + h * 0.30), (x + w * 0.55, y + h * 0.38)],
              fill=(70, 70, 80))
    d.polygon([(x + w * 0.52, y + h * 0.22), (x + w * 0.60, y + h * 0.10),
               (x + w * 0.64, y + h * 0.24)], fill=(70, 70, 80))
    d.ellipse([x + w * 0.60, y + h * 0.60, x + w * 0.66, y + h * 0.66],
              fill=(250, 200, 60))
    d.rectangle([x + w * 0.70, y + h * 0.74, x + w * 0.90, y + h * 0.82],
                fill=(230, 230, 230))
    d.line([(x + w * 0.70, y + h * 0.78), (x + w * 0.90, y + h * 0.78)],
           fill=(200, 60, 40), width=2)


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.60], fill=(168, 200, 220))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(36, 82, 118))
    d.rectangle([x + w * 0.10, y + h * 0.50, x + w * 0.80, y + h * 0.68],
                fill=(120, 40, 36))
    d.rectangle([x + w * 0.68, y + h * 0.34, x + w * 0.78, y + h * 0.50],
                fill=(220, 220, 210))
    for fx, fy, r in ((0.28, 0.38, 14), (0.36, 0.30, 18), (0.44, 0.40, 10)):
        d.ellipse([x + w * fx - r, y + h * fy - r, x + w * fx + r, y + h * fy + r],
                  fill=(240, 130, 40))
    for i in range(5):
        d.ellipse([x + w * (0.30 + i * 0.06), y + h * 0.20,
                   x + w * (0.36 + i * 0.06), y + h * 0.26], fill=(120, 120, 120))


def scene_podium(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 110, 140))
    d.rectangle([x + w * 0.08, y + h * 0.10, x + w * 0.20, y + h * 0.55],
                fill=(158, 24, 24))
    d.rectangle([x + w * 0.80, y + h * 0.10, x + w * 0.92, y + h * 0.55],
                fill=(28, 64, 110))
    d.polygon([(x + w * 0.34, y + h * 0.55), (x + w * 0.66, y + h * 0.55),
               (x + w * 0.60, y + h), (x + w * 0.40, y + h)], fill=(60, 48, 40))
    d.ellipse([x + w * 0.44, y + h * 0.22, x + w * 0.56, y + h * 0.34],
              fill=(230, 200, 170))
    d.rectangle([x + w * 0.42, y + h * 0.34, x + w * 0.58, y + h * 0.56],
                fill=(40, 40, 48))
    d.line([(x + w * 0.46, y + h * 0.40), (x + w * 0.40, y + h * 0.30)],
           fill=(20, 20, 20), width=2)


def scene_talks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 210, 188))
    d.rectangle([x + w * 0.14, y + h * 0.62, x + w * 0.86, y + h * 0.72],
                fill=(96, 70, 44))
    d.rectangle([x + w * 0.16, y + h * 0.72, x + w * 0.22, y + h * 0.92],
                fill=(96, 70, 44))
    d.rectangle([x + w * 0.78, y + h * 0.72, x + w * 0.84, y + h * 0.92],
                fill=(96, 70, 44))
    for fx, col in ((0.28, (200, 60, 50)), (0.62, (40, 90, 60))):
        d.ellipse([x + w * fx, y + h * 0.18, x + w * (fx + 0.10), y + h * 0.28],
                  fill=(230, 200, 170))
        d.polygon([(x + w * (fx - 0.02), y + h * 0.62),
                   (x + w * (fx + 0.12), y + h * 0.62),
                   (x + w * (fx + 0.08), y + h * 0.30),
                   (x + w * (fx + 0.02), y + h * 0.30)], fill=col)


def scene_flag(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 205, 190))
    for i in range(7):
        d.rectangle([x + w * 0.12, y + h * (0.12 + i * 0.10),
                     x + w * 0.88, y + h * (0.17 + i * 0.10)],
                    fill=(178, 34, 52) if i % 2 == 0 else (240, 240, 240))
    d.rectangle([x + w * 0.12, y + h * 0.12, x + w * 0.44, y + h * 0.42],
                fill=(28, 48, 96))
    for i in range(3):
        for j in range(4):
            d.ellipse([x + w * (0.16 + j * 0.07), y + h * (0.16 + i * 0.08),
                       x + w * (0.19 + j * 0.07), y + h * (0.19 + i * 0.08)],
                      fill=(255, 255, 255))
    d.rectangle([x + w * 0.10, y + h * 0.86, x + w * 0.90, y + h * 0.92],
                fill=(60, 55, 48))


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 222, 205))
    d.rectangle([x + w * 0.24, y + h * 0.52, x + w * 0.76, y + h * 0.92],
                fill=(28, 64, 110))
    d.rectangle([x + w * 0.20, y + h * 0.44, x + w * 0.80, y + h * 0.54],
                fill=(20, 50, 88))
    d.rectangle([x + w * 0.44, y + h * 0.46, x + w * 0.56, y + h * 0.52],
                fill=(228, 222, 205))
    d.polygon([(x + w * 0.40, y + h * 0.12), (x + w * 0.60, y + h * 0.10),
               (x + w * 0.58, y + h * 0.40), (x + w * 0.42, y + h * 0.42)],
              fill=(255, 255, 255), outline=(120, 120, 120))
    d.line([(x + w * 0.46, y + h * 0.34), (x + w * 0.50, y + h * 0.38),
            (x + w * 0.56, y + h * 0.26)], fill=(158, 24, 24), width=3)
    d.ellipse([x + w * 0.82, y + h * 0.16, x + w * 0.94, y + h * 0.28],
              fill=(240, 210, 130))


def scene_satellite(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    for i, (sx, sy) in enumerate(((0.15, 0.2), (0.8, 0.15), (0.3, 0.75), (0.9, 0.7))):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3],
                  fill=(255, 255, 255))
    d.ellipse([x + w * 0.05, y + h * 0.72, x + w * 0.55, y + h * 1.25],
              fill=(52, 110, 170))
    d.rectangle([x + w * 0.30, y + h * 0.30, x + w * 0.55, y + h * 0.48],
                fill=(200, 200, 210), outline=(120, 120, 130))
    d.rectangle([x + w * 0.12, y + h * 0.34, x + w * 0.30, y + h * 0.44],
                fill=(40, 80, 160))
    d.rectangle([x + w * 0.55, y + h * 0.34, x + w * 0.73, y + h * 0.44],
                fill=(40, 80, 160))
    d.line([(x + w * 0.70, y + h * 0.55), (x + w * 0.85, y + h * 0.85)],
           fill=(250, 180, 60), width=3)
    d.ellipse([x + w * 0.82, y + h * 0.82, x + w * 0.88, y + h * 0.88],
              fill=(250, 180, 60))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 40))
    d.rectangle([x + w * 0.28, y + h * 0.28, x + w * 0.72, y + h * 0.72],
                fill=(60, 70, 84), outline=(200, 200, 210), width=2)
    d.rectangle([x + w * 0.42, y + h * 0.42, x + w * 0.58, y + h * 0.58],
                fill=(200, 200, 210))
    for i in range(4):
        d.line([(x + w * (0.32 + i * 0.12), y + h * 0.28),
                (x + w * (0.32 + i * 0.12), y + h * 0.16)], fill=(180, 180, 190), width=3)
        d.line([(x + w * (0.32 + i * 0.12), y + h * 0.72),
                (x + w * (0.32 + i * 0.12), y + h * 0.84)], fill=(180, 180, 190), width=3)
    d.line([(x + w * 0.78, y + h * 0.62), (x + w * 0.90, y + h * 0.34)],
           fill=(220, 60, 50), width=3)
    d.polygon([(x + w * 0.90, y + h * 0.34), (x + w * 0.84, y + h * 0.34),
               (x + w * 0.90, y + h * 0.42)], fill=(220, 60, 50))


def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(236, 232, 220))
    d.line([(x + w * 0.12, y + h * 0.85), (x + w * 0.88, y + h * 0.85)],
           fill=(60, 60, 60), width=2)
    d.line([(x + w * 0.12, y + h * 0.15), (x + w * 0.12, y + h * 0.85)],
           fill=(60, 60, 60), width=2)
    bars = [0.42, 0.55, 0.48, 0.62, 0.34, 0.26]
    for i, b in enumerate(bars):
        bx = x + w * (0.18 + i * 0.12)
        d.rectangle([bx, y + h * (0.85 - b), bx + w * 0.08, y + h * 0.85],
                    fill=(158, 24, 24) if i >= 4 else (52, 90, 140))
    d.line([(x + w * 0.14, y + h * 0.30), (x + w * 0.86, y + h * 0.62)],
           fill=(220, 60, 50), width=3)


SCENES = {
    "mine": scene_mine, "tunnel": scene_tunnel, "port": scene_port,
    "jet": scene_jet, "tanker": scene_tanker, "podium": scene_podium,
    "talks": scene_talks, "flag": scene_flag, "ballot": scene_ballot,
    "satellite": scene_satellite, "chip": scene_chip, "chart": scene_chart,
}


# ---------------------------------------------------------------- layout
def render(data, out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    CW = W - 2 * M

    # ---- masthead
    d.line([(M, 16), (M + CW, 16)], fill=INK, width=3)
    f_title = font(SERIF_B, 40)
    f_date = font(SERIF_B, 33)
    d.text((M, 24), "THE WORLD IN ONE DAY", font=f_title, fill=INK)
    tw = d.textlength("THE WORLD IN ONE DAY", font=f_title)
    f_chip = font(SANS_B, 15)
    chip = "29 STORIES · 7 REGIONS"
    cw = d.textlength(chip, font=f_chip) + 18
    rrect(d, [M + CW - cw, 34, M + CW, 62], fill=INK, radius=4)
    d.text((M + CW - cw + 9, 38), chip, font=f_chip, fill=PAPER)
    d.text((M, 68), "SUNDAY 6 DECEMBER 2026", font=f_date, fill=RED)
    d.line([(M, 108), (M + CW, 108)], fill=RED, width=2)
    f_stand = font(SERIF_I, 17)
    for i, ln in enumerate(wrap(d, data["standfirst"], f_stand, CW)):
        d.text((M, 114 + i * 21), ln, font=f_stand, fill=DARKRED)

    # ---- numbers strip
    y0 = 158
    nums = data["numbers_strip"]
    cellw = CW / len(nums)
    d.rectangle([M, y0, M + CW, y0 + 46], fill=LIGHT, outline=RULE)
    f_num = font(SANS_B, 19)
    f_nlab = font(SANS, 9)
    for i, it in enumerate(nums):
        cx = M + i * cellw
        if i:
            d.line([(cx, y0 + 6), (cx, y0 + 40)], fill=RULE, width=1)
        n = it["n"]
        nw = d.textlength(n, font=f_num)
        d.text((cx + (cellw - nw) / 2, y0 + 4), n, font=f_num, fill=INK)
        lab_lines = wrap(d, it["label"], f_nlab, cellw - 8)
        ly = y0 + 26
        for ln in lab_lines[:2]:
            lw = d.textlength(ln, font=f_nlab)
            d.text((cx + (cellw - lw) / 2, ly), ln, font=f_nlab, fill=GREY)
            ly += 10

    # ---- three leads
    y0 = 214
    lead_h = 202
    lead_w = (CW - 20) / 3
    f_lead_h = font(SERIF_B, 16)
    f_lead_b = font(SANS, 11)
    f_lead_r = font(SANS_B, 10)
    f_tag = font(SANS_B, 9)
    for i, st in enumerate(data["leads"]):
        x = M + i * (lead_w + 10)
        d.rectangle([x, y0, x + lead_w, y0 + lead_h], outline=RULE, width=1)
        d.rectangle([x, y0, x + lead_w, y0 + 3], fill=RED)
        SCENES[st["scene"]](d, x + 1, y0 + 4, lead_w - 2, 88)
        d.rectangle([x, y0 + 92, x + lead_w, y0 + 92 + 18], fill=INK)
        d.text((x + 8, y0 + 95), "%d · %s · %s" % (st["id"], st["date"], st["place"].upper()),
               font=f_tag, fill=PAPER)
        yy = y0 + 114
        for ln in wrap(d, st["headline"], f_lead_h, lead_w - 16)[:2]:
            d.text((x + 8, yy), ln, font=f_lead_h, fill=INK)
            yy += 19
        for ln in wrap(d, st["body"], f_lead_b, lead_w - 16)[:3]:
            d.text((x + 8, yy), ln, font=f_lead_b, fill=(52, 50, 46))
            yy += 13
        for ln in wrap(d, st["result"], f_lead_r, lead_w - 16)[:1]:
            d.text((x + 8, y0 + lead_h - 16), ln, font=f_lead_r, fill=RED)

    # ---- mid grid: 2 columns x 5 rows
    y0 = 424
    row_h = 55
    col_w = (CW - 10) / 2
    f_mid_h = font(SERIF_B, 13)
    f_mid_b = font(SANS, 10)
    f_mid_r = font(SANS_B, 10)
    for i, st in enumerate(data["mid"]):
        col, row = i % 2, i // 2
        x = M + col * (col_w + 10)
        y = y0 + row * row_h
        if row:
            d.line([(M, y - 1), (M + CW, y - 1)], fill=RULE, width=1)
        ix, iy, iw, ih = x, y + 4, 46, 46
        d.rectangle([ix, iy, ix + iw, iy + ih], outline=RULE, width=1)
        SCENES[st["scene"]](d, ix + 1, iy + 1, iw - 2, ih - 2)
        tx = x + 54
        twd = col_w - 54
        tag = "%d · %s · %s" % (st["id"], st["date"], st["place"].upper())
        twd_tag = d.textlength(tag, font=f_tag)
        d.text((x + col_w - twd_tag, y + 4), tag, font=f_tag, fill=RED)
        hl = st["headline"]
        while d.textlength(hl, font=f_mid_h) > twd - twd_tag - 8 and len(hl) > 10:
            hl = hl[:-1]
        d.text((tx, y + 3), hl, font=f_mid_h, fill=INK)
        yy = y + 20
        for ln in wrap(d, st["body"], f_mid_b, twd)[:2]:
            d.text((tx, yy), ln, font=f_mid_b, fill=(52, 50, 46))
            yy += 12
        d.text((tx, y + 43), st["result"], font=f_mid_r, fill=RED)

    # ---- also on
    y0 = 706
    f_sec = font(SANS_B, 12)
    d.text((M, y0), "ALSO ON — THE REST OF THE DAY", font=f_sec, fill=INK)
    d.line([(M, y0 + 16), (M + CW, y0 + 16)], fill=INK, width=1)
    f_also = font(SANS, 10)
    items = data["also_on"]
    half = (len(items) + 1) // 2
    for col in range(2):
        for j, st in enumerate(items[col * half:(col + 1) * half]):
            yy = y0 + 22 + j * 13
            txt = "%d · %s — %s (%s)" % (st["id"], st["place"], st["headline"], st["date"])
            while d.textlength(txt, font=f_also) > col_w - 4 and len(txt) > 20:
                txt = txt[:-1]
            d.text((M + col * (col_w + 10), yy), txt, font=f_also, fill=(40, 38, 34))

    # ---- map + timeline
    y0 = 836
    map_w, map_h = 560, 112
    d.rectangle([M, y0, M + map_w, y0 + map_h], outline=RULE, width=1)
    d.text((M + 8, y0 + 5), "WHERE IT HAPPENED", font=f_sec, fill=INK)
    # rough world map: landmass blobs
    d.rectangle([M, y0, M + map_w, y0 + map_h], outline=None)
    land = (206, 198, 176)
    # North America
    d.ellipse([M + 28, y0 + 34, M + 150, y0 + 78], fill=land)
    # South America
    d.ellipse([M + 118, y0 + 82, M + 168, y0 + 118], fill=land)
    # Africa
    d.ellipse([M + 252, y0 + 62, M + 316, y0 + 108], fill=land)
    # Europe
    d.ellipse([M + 296, y0 + 32, M + 348, y0 + 56], fill=land)
    # Asia
    d.ellipse([M + 350, y0 + 30, M + 500, y0 + 76], fill=land)
    # Oceania
    d.ellipse([M + 490, y0 + 92, M + 536, y0 + 112], fill=land)
    f_pin = font(SANS_B, 9)
    for p in data["map_pins"]:
        px = M + p["x"] * map_w
        py = y0 + p["y"] * map_h
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=PAPER, width=1)
        label = str(p["n"])
        lw = d.textlength(label, font=f_pin)
        d.text((px - lw / 2, py - 5), label, font=f_pin, fill=PAPER)

    tx = M + map_w + 12
    twd = W - M - tx
    d.text((tx, y0 + 5), "THE DAY IN UTC", font=f_sec, fill=INK)
    f_tl = font(SANS, 10)
    f_tlb = font(SANS_B, 10)
    yy = y0 + 24
    for ev in data["timeline"]:
        d.text((tx, yy), ev["t"], font=f_tlb, fill=RED)
        tw_t = d.textlength(ev["t"], font=f_tlb)
        for ln in wrap(d, ev["e"], f_tl, twd - tw_t - 6)[:1]:
            d.text((tx + tw_t + 6, yy), ln, font=f_tl, fill=(40, 38, 34))
        yy += 12

    # ---- footer: date check, legend, sources
    y0 = 954
    d.line([(M, y0), (M + CW, y0)], fill=INK, width=2)
    f_dc = font(SANS_B, 10)
    f_leg = font(SANS, 9)
    f_src = font(SANS, 9)
    d.text((M, y0 + 6), data["date_check"], font=f_dc, fill=INK)
    d.text((M, y0 + 22), data["legend"], font=f_leg, fill=GREY)
    src_lines = wrap(d, data["sources"], f_src, CW)
    yy = y0 + 36
    for ln in src_lines[:2]:
        d.text((M, yy), ln, font=f_src, fill=GREY)
        yy += 11
    d.text((M, y0 + 58), data["note"], font=f_src, fill=GREY)

    img.save(out_path, "PNG", optimize=True)
    print("wrote", out_path, img.size)


def main():
    with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as f:
        data = json.load(f)
    render(data, os.path.join(HERE, "entry.png"))


if __name__ == "__main__":
    main()
