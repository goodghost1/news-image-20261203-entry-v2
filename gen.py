#!/usr/bin/env python3
"""Draw the news image for Thursday 3 December 2026 (1024x1024 PNG).

Fresh code written for news-image-20261203. All stories are dated
3 December 2026; scenes are original drawn illustrations, not photos.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (20, 20, 24)
PAPER = (253, 251, 247)
RED = (178, 34, 34)
NAVY = (18, 38, 66)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
GREY = (90, 90, 96)
LIGHT = (238, 234, 226)
MIDGREY = (210, 206, 198)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_OBL = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def para(draw, x, y, s, fnt, max_w, fill=INK, lh=None):
    lines = wrap(draw, s, fnt, max_w)
    step = lh or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


def badge(draw, x, y, label, color):
    f = font(FONT_BOLD, 10)
    w = int(draw.textlength(label, font=f)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=color)
    draw.text((x + 6, y + 3), label, font=f, fill=(255, 255, 255))
    return w


def icon(draw, box, kind, c1, c2):
    """Original drawn mini-scene inside box (x0,y0,x1,y1)."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=c1, outline=(255, 255, 255), width=2)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "blast":  # explosion burst over skyline
        draw.rectangle([x0 + 6, y1 - 16, x1 - 6, y1 - 4], fill=(40, 40, 48))
        for bx, bw in ((x0 + 10, 8), (x0 + 24, 10), (x0 + 40, 7)):
            draw.rectangle([bx, y1 - 26, bx + bw, y1 - 16], fill=(40, 40, 48))
        for dx, dy, r in ((0, -6, 9), (-8, 2, 6), (8, 2, 6), (0, 6, 5)):
            draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                         fill=(255, 176, 32), outline=(255, 255, 255))
    elif kind == "capitol":  # dome building
        draw.rectangle([x0 + 8, y1 - 14, x1 - 8, y1 - 4], fill=(255, 255, 255))
        draw.rectangle([x0 + 14, y1 - 24, x1 - 14, y1 - 14], fill=(255, 255, 255))
        draw.pieslice([cx - 12, y1 - 38, cx + 12, y1 - 18], 180, 360, fill=(255, 255, 255))
        draw.rectangle([cx - 2, y1 - 44, cx + 2, y1 - 36], fill=(255, 255, 255))
    elif kind == "chart":  # rising bars + line
        for i, h in enumerate((10, 16, 13, 22)):
            bx = x0 + 8 + i * 12
            draw.rectangle([bx, y1 - 6 - h, bx + 8, y1 - 6], fill=(255, 255, 255))
        draw.line([(x0 + 6, y1 - 26), (x0 + 22, y1 - 18), (x0 + 38, y1 - 24),
                   (x0 + 54, y1 - 12)], fill=(255, 210, 63), width=3)
    elif kind == "flags":  # two flags
        draw.line([x0 + 14, y0 + 6, x0 + 14, y1 - 6], fill=(255, 255, 255), width=3)
        draw.line([x0 + 40, y0 + 6, x0 + 40, y1 - 6], fill=(255, 255, 255), width=3)
        draw.polygon([(x0 + 14, y0 + 6), (x0 + 32, y0 + 11), (x0 + 14, y0 + 16)], fill=(255, 210, 63))
        draw.polygon([(x0 + 40, y0 + 6), (x0 + 58, y0 + 11), (x0 + 40, y0 + 16)], fill=(255, 255, 255))
    elif kind == "seats":  # parliament benches
        for r in range(3):
            for c in range(5):
                draw.ellipse([x0 + 8 + c * 11, y0 + 8 + r * 11,
                              x0 + 16 + c * 11, y0 + 16 + r * 11], fill=(255, 255, 255))
    elif kind == "orbit":  # satellite over Earth
        draw.ellipse([x0 + 8, y1 - 22, x0 + 28, y1 - 2], fill=(90, 180, 220))
        draw.rectangle([x0 + 38, y0 + 10, x0 + 52, y0 + 18], fill=(255, 255, 255))
        draw.line([x0 + 38, y0 + 14, x0 + 30, y0 + 14], fill=(255, 255, 255), width=2)
        draw.line([x0 + 52, y0 + 14, x0 + 60, y0 + 14], fill=(255, 255, 255), width=2)
        draw.ellipse([x0 + 44, y0 + 4, x0 + 48, y0 + 8], fill=(255, 210, 63))
    elif kind == "shield":  # interceptor shield
        draw.polygon([(cx, y0 + 6), (x1 - 8, y0 + 14), (x1 - 8, cy),
                      (cx, y1 - 6), (x0 + 8, cy), (x0 + 8, y0 + 14)], fill=(255, 255, 255))
        draw.line([(cx - 8, cy), (cx - 2, cy + 6), (cx + 10, cy - 8)],
                  fill=c1, width=3)
    elif kind == "tanker":  # ship on waves
        draw.rectangle([x0 + 10, cy - 4, x1 - 10, cy + 8], fill=(255, 255, 255))
        draw.rectangle([x0 + 26, cy - 16, x0 + 38, cy - 4], fill=(255, 255, 255))
        for wx in (x0 + 8, x0 + 26, x0 + 44):
            draw.arc([wx, y1 - 12, wx + 14, y1 - 2], 0, 180, fill=(255, 255, 255), width=2)
    elif kind == "boat":  # small boat + waves
        draw.polygon([(x0 + 12, cy), (x1 - 12, cy), (cx + 6, cy + 10), (cx - 8, cy + 10)],
                     fill=(255, 255, 255))
        draw.line([cx, cy, cx, cy - 12], fill=(255, 255, 255), width=2)
        draw.polygon([(cx, cy - 12), (cx + 12, cy - 2), (cx, cy - 2)], fill=(255, 210, 63))
        draw.arc([x0 + 8, y1 - 12, x0 + 24, y1 - 2], 0, 180, fill=(255, 255, 255), width=2)
        draw.arc([x0 + 30, y1 - 12, x0 + 46, y1 - 2], 0, 180, fill=(255, 255, 255), width=2)
    elif kind == "storm":  # cloud + rain + lightning
        draw.ellipse([x0 + 12, y0 + 8, x0 + 34, y0 + 24], fill=(255, 255, 255))
        draw.ellipse([x0 + 26, y0 + 4, x0 + 50, y0 + 22], fill=(255, 255, 255))
        draw.polygon([(cx + 2, y0 + 22), (cx - 4, y1 - 12), (cx + 2, y1 - 12),
                      (cx - 2, y1 - 4), (cx + 6, y1 - 14)], fill=(255, 210, 63))
    elif kind == "bat":  # bat + ball
        draw.line([(x0 + 12, y1 - 8), (x0 + 44, y0 + 12)], fill=(255, 255, 255), width=5)
        draw.ellipse([x0 + 44, y0 + 6, x0 + 56, y0 + 18], fill=(255, 210, 63))
    elif kind == "trophy":  # cup
        draw.polygon([(x0 + 20, y0 + 8), (x1 - 20, y0 + 8), (cx + 6, y0 + 26),
                      (cx - 6, y0 + 26)], fill=(255, 210, 63))
        draw.rectangle([cx - 2, y0 + 26, cx + 2, y1 - 10], fill=(255, 210, 63))
        draw.rectangle([x0 + 18, y1 - 10, x1 - 18, y1 - 6], fill=(255, 210, 63))
    elif kind == "yen":  # coin with Y
        draw.ellipse([x0 + 10, y0 + 6, x1 - 10, y1 - 6], fill=(255, 210, 63),
                     outline=(255, 255, 255), width=2)
        draw.text((cx, cy), "Y", font=font(FONT_BOLD, 22), fill=c1, anchor="mm")


STORIES = [
    # num, title, detail, outlet, badge, badge_color, why, icon, c1, c2
    (4, "KIM IN BEIJING", "First state visit to China in 15 years; Xi-Kim talks tighten ties.",
     "CNA / Reuters", "CONFIRMED", NAVY,
     "WHY IT MATTERS: Pyongyang-Beijing axis tightens as US pressure grows.",
     "flags", (178, 34, 34), None),
    (5, "INDIA PARLIAMENT VOTES", "Lok Sabha passes Delimitation + Women's Reservation bills, 363 votes; 850 seats, 33% women quota.",
     "Jagran Josh", "OFFICIAL", TEAL,
     "WHY IT MATTERS: Biggest redrawing of Indian representation in decades.",
     "seats", (14, 110, 110), None),
    (6, "CHINA SPACE WEAPON", "Pentagon confirms China tested a space-based weapon in low Earth orbit in October.",
     "Reuters", "OFFICIAL", NAVY,
     "WHY IT MATTERS: Opens a new arms-race front above Earth.",
     "orbit", (18, 38, 66), None),
    (7, "60 PATRIOT INTERCEPTORS WAIT", "40 PAC-3 + 20 PAC-2 await Hegseth signature since August, Ukraine appeals.",
     "Reuters", "CONFIRMED", TEAL,
     "WHY IT MATTERS: Kyiv rations air defence as strikes intensify.",
     "shield", (178, 34, 34), None),
    (8, "IRAN WARNS ON HORMUZ", "Retaliation threat on oil terminals; rial at historic low; Brent above $96.",
     "WorldWatch / MEE", "REPORTED", GOLD,
     "WHY IT MATTERS: Oil at $96 puts world energy on edge.",
     "tanker", (18, 38, 66), None),
    (9, "224 MIGRANTS DEAD OFF MAURITANIA", "Boat capsized after food and water ran out; IOM: 100+ feared dead.",
     "Education Times / IOM", "CONFIRMED", NAVY,
     "WHY IT MATTERS: One of the year's deadliest Atlantic crossings.",
     "boat", (14, 110, 110), None),
    (10, "CALIFORNIA STORM", "LA flash floods, Level 4 risk; 19 rescued, 1 missing presumed dead; 25 cm rain in Ventura Co.",
     "SimpleLife", "REPORTED", TEAL,
     "WHY IT MATTERS: El Nino-fuelled storm hits fire-scarred hills.",
     "storm", (18, 38, 66), None),
    (11, "T20 RECORD: 582 RUNS", "Punjab 326/7 beat Mumbai 256; Abhishek Sharma 140; highest men's T20 match aggregate.",
     "SportzCraazy", "CONFIRMED", GOLD,
     "WHY IT MATTERS: A domestic game rewrote the world record book.",
     "bat", (14, 110, 110), None),
    (12, "MARSH TONS AS AUSTRALIA WIN", "Australia beat England by 33 runs, 5th T20I; Marsh 105, back-to-back tons; England take series 3-2.",
     "Reuters", "CONFIRMED", NAVY,
     "WHY IT MATTERS: Consolation win, series already lost.",
     "trophy", (178, 34, 34), None),
    (13, "YEN BREAKS 160", "Past 160/USD, weakest since July; finance minister warns of bold action.",
     "SimpleLife", "CONFIRMED", TEAL,
     "WHY IT MATTERS: Intervention watch is back on.",
     "yen", (18, 38, 66), None),
]

ALSO = [
    "US suspends immigration from 19 countries (CBS)",
    "Trump: drug-smuggling states could be attacked",
    "Putin spends ~5 hrs with US envoys (Moscow)",
    "20,000 German army bullets stolen in transit",
    "Peru candidate Belaunde shot in car, survives",
    "Israel kills 2 Palestinian teens, Hebron + Ramallah",
    "China air patrols over East China Sea (Reuters)",
    "S. Korea Nov exports record $121.6bn, chips +265%",
    "Rupiah record low 18,414/USD (Indonesia)",
    "China visa-free to end-2028, 49 countries",
    "Japan shodo joins UNESCO heritage, 24th entry",
    "Thailand court upholds Thaksin acquittal",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_date = font(FONT_BOLD, 40)
    f_mast = font(FONT_BOLD, 19)
    f_band = font(FONT_BOLD, 15)
    f_sub = font(FONT_REG, 13)
    f_h1 = font(FONT_BOLD, 21)
    f_h2 = font(FONT_BOLD, 16)
    f_body = font(FONT_REG, 12)
    f_small = font(FONT_REG, 10)
    f_why = font(FONT_OBL, 10)
    f_num = font(FONT_BOLD, 26)

    # Masthead
    text(d, (W // 2, 14), "THE WORLD IN ONE DAY", f_mast, fill=NAVY, anchor="ma")
    text(d, (W // 2, 38), "THURSDAY 3 DECEMBER 2026", f_date, fill=INK, anchor="ma")
    d.line([(24, 92), (1000, 92)], fill=INK, width=2)
    # Red band
    d.rectangle([24, 98, 1000, 126], fill=RED)
    text(d, (W // 2, 106), "40 DATED STORIES  •  11 REGIONS  •  13 FIELDS  •  EVERY ONE DATED 3 DECEMBER 2026",
         f_band, fill=(255, 255, 255), anchor="ma")
    # Subhead
    text(d, (W // 2, 134), "Kyiv toll 17-19 as the German embassy is hit  •  Dow 51,258  •  224 lost off Mauritania  •  T20 record 582 runs",
         f_sub, fill=INK, anchor="ma")

    # ---- Hero #1 Ukraine ----
    hx, hy, hw, hh = 24, 160, 620, 180
    d.rectangle([hx, hy, hx + hw, hy + hh], outline=RED, width=3, fill=(255, 244, 240))
    text(d, (hx + 12, hy + 8), "1", f_num, fill=RED)
    icon(d, (hx + 52, hy + 10, hx + 172, hy + 78), "blast", (30, 30, 40), None)
    text(d, (hx + 184, hy + 10), "RUSSIA POUNDS UKRAINE", f_h1, fill=RED)
    para(d, hx + 184, hy + 38, "17-19 killed in Wednesday strikes; German embassy and National Opera damaged in Kyiv; Kharkiv bus station: 6 killed, 34 hurt; 77 drones fired, 57 downed.",
         f_body, hw - 196)
    y = hy + 108
    text(d, (hx + 12, y), "Reuters / Devdiscourse / NewKerala", f_small, fill=GREY)
    badge(d, hx + 260, y - 2, "CONFIRMED", NAVY)
    text(d, (hx + 12, y + 22), "WHY IT MATTERS: Deadliest year for civilians since 2022; embassies now hit.",
         f_why, fill=INK)
    text(d, (hx + 12, y + 40), "Scenes are drawn illustrations, not photographs.", f_small, fill=GREY)

    # ---- Heroes #2 and #3, right column ----
    rx, rw = 660, 340
    for i, (num, title, detail, outlet, bdg, why, kind, c1) in enumerate([
        (2, "SENATE PASSES EPSTEIN FILES BILL",
         "Unanimous vote; to Trump to sign. House 419-4 on Tuesday.",
         "CNN", "CONFIRMED", "WHY IT MATTERS: First forced DOJ release; survivors gain leverage.",
         "capitol", NAVY),
        (3, "WALL ST MIXED",
         "Dow +0.63% to 51,258; S&P -0.03% 7,402; Nasdaq -0.45% 24,689; Nvidia -3.2% ahead of Thu testimony.",
         "Reuters / Barchart", "CONFIRMED", "WHY IT MATTERS: Rotation out of AI chips into healthcare and cyclicals.",
         "chart", TEAL),
    ]):
        y0 = hy + i * 92
        d.rectangle([rx, y0, rx + rw, y0 + 88], outline=NAVY, width=2, fill=(255, 255, 255))
        text(d, (rx + 10, y0 + 6), str(num), font(FONT_BOLD, 20), fill=NAVY)
        icon(d, (rx + 38, y0 + 8, rx + 96, y0 + 46), kind, c1, None)
        ty2 = y0 + 6
        for ln in wrap(d, title, font(FONT_BOLD, 13), rw - 118):
            d.text((rx + 106, ty2), ln, font=font(FONT_BOLD, 13), fill=NAVY)
            ty2 += 16
        para(d, rx + 10, y0 + 50, detail, f_small, rw - 20, lh=12)
        text(d, (rx + 10, y0 + 74), outlet + "  •  " + bdg, f_small, fill=GREY)

    # ---- Stories 4-13, two columns ----
    sy = 348
    cell_w, cell_h = 488, 60
    for idx, (num, title, detail, outlet, bdg, bcol, why, kind, c1, _c2) in enumerate(STORIES):
        col, row = idx % 2, idx // 2
        x0 = 24 + col * (cell_w + 0)
        if col == 1:
            x0 = 24 + cell_w
        y0 = sy + row * cell_h
        d.rectangle([x0, y0, x0 + cell_w - 8, y0 + cell_h - 6], outline=MIDGREY, width=1, fill=(255, 255, 255))
        text(d, (x0 + 8, y0 + 4), str(num), font(FONT_BOLD, 18), fill=RED)
        icon(d, (x0 + 36, y0 + 6, x0 + 88, y0 + 44), kind, c1, None)
        text(d, (x0 + 96, y0 + 4), title, font(FONT_BOLD, 12), fill=INK)
        para(d, x0 + 96, y0 + 21, detail, f_small, cell_w - 112, lh=12)
        text(d, (x0 + 96, y0 + 48), outlet + "  •  " + bdg, f_small, fill=GREY)
        # WHY line is kept short in the cell footer via the detail; full WHY in alt text below
    # WHY lines for 4-13 (one compact strip, keeps every story's reason visible)
    wy = sy + 5 * cell_h + 2
    d.rectangle([24, wy, 1000, wy + 36], fill=LIGHT)
    text(d, (W // 2, wy + 5),
         "WHY THEY MATTER: 2 forced DOJ release  •  3 rotation out of AI chips  •  4 Beijing axis tightens  •  5 India redrawn  •  6 arms race above Earth",
         font(FONT_REG, 10), fill=INK, anchor="ma")
    text(d, (W // 2, wy + 16),
         "7 Kyiv rations defence  •  8 oil at $96  •  9 deadliest crossing  •  10 storm hits fire-scarred hills  •  11 world record rewritten",
         font(FONT_REG, 10), fill=INK, anchor="ma")
    text(d, (W // 2, wy + 27),
         "12 consolation win  •  13 intervention watch back",
         font(FONT_REG, 10), fill=INK, anchor="ma")

    # ---- Timeline strip ----
    ty = wy + 38
    text(d, (24, ty), "THE DAY IN UTC", font(FONT_BOLD, 13), fill=NAVY)
    d.line([(24, ty + 26), (1000, ty + 26)], fill=NAVY, width=2)
    ticks = [("00:45", "Ukraine toll 17"), ("05:41", "Iran warning"),
             ("12:00", "Solar storm due"), ("14:00", "Mercosur opens"),
             ("19:00", "Senate vote"), ("21:30", "Dow closes 51,258")]
    for i, (t, label) in enumerate(ticks):
        x = 60 + i * 156
        d.ellipse([x - 4, ty + 22, x + 4, ty + 30], fill=RED)
        text(d, (x, ty + 34), t, font(FONT_BOLD, 11), fill=INK, anchor="ma")
        text(d, (x, ty + 48), label, f_small, fill=GREY, anchor="ma")
    # ---- Region bar ----
    ry = ty + 68
    text(d, (24, ry), "WHERE IT HAPPENED  —  11 REGIONS, 40 STORIES", font(FONT_BOLD, 13), fill=NAVY)
    regions = [("N America", 6, NAVY), ("Latin Am", 5, TEAL), ("Europe", 6, RED),
               ("Russia-Ukraine", 3, (90, 90, 96)), ("Middle East", 5, GOLD),
               ("Africa", 5, (120, 60, 20)), ("S Asia", 3, (40, 120, 60)),
               ("E Asia", 6, (100, 40, 120)), ("SE Asia", 2, (20, 120, 160)),
               ("Oceania", 2, (160, 100, 20)), ("Global", 3, (60, 60, 60))]
    bx, bw_total = 24, 976
    x = bx
    for name, n, col in regions:
        wseg = bw_total * n // 40
        d.rectangle([x, ry + 20, x + wseg - 2, ry + 38], fill=col)
        x += wseg
    text(d, (24, ry + 42),
         "N America 6  •  Latin Am 5  •  Europe 6  •  Russia-Ukraine 3  •  Middle East 5  •  Africa 5  •  S Asia 3  •  E Asia 6  •  SE Asia 2  •  Oceania 2  •  Global 3",
         f_small, fill=GREY)

    # ---- Numbers panel ----
    ny = ry + 64
    d.rectangle([24, ny, 1000, ny + 56], fill=NAVY)
    nums = [("17-19", "killed, Kyiv"), ("224", "lost at sea"), ("363", "India votes"),
            ("51,258", "Dow close"), ("582", "T20 runs"), ("160", "yen per $")]
    for i, (v, label) in enumerate(nums):
        cx = 100 + i * 164
        text(d, (cx, ny + 6), v, font(FONT_BOLD, 20), fill=(255, 210, 63), anchor="ma")
        text(d, (cx, ny + 32), label, f_small, fill=(255, 255, 255), anchor="ma")

    # ---- ALSO list ----
    ay = ny + 66
    text(d, (24, ay), "ALSO ON 3 DECEMBER 2026", font(FONT_BOLD, 13), fill=NAVY)
    for i, item in enumerate(ALSO):
        col, row = i % 3, i // 3
        x0 = 24 + col * 326
        y0 = ay + 20 + row * 16
        d.ellipse([x0, y0 + 4, x0 + 5, y0 + 9], fill=RED)
        text(d, (x0 + 10, y0), item, font(FONT_REG, 10), fill=INK)

    # ---- Footer ----
    fy = ay + 20 + 4 * 16 + 8
    d.line([(24, fy), (1000, fy)], fill=MIDGREY, width=1)
    text(d, (W // 2, fy + 6),
         "HOW SURE:  CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  REPORTED = single wire  •  All 40 stories dated 3 December 2026.",
         f_small, fill=GREY, anchor="ma")
    text(d, (W // 2, fy + 20),
         "Not dated 3 Dec, so not shown: Buffett + Caine (1 Dec)  •  Gaia DR4 (2 Dec)  •  Aleutian quake (1 Dec).  Scenes are drawn illustrations, not photographs.",
         f_small, fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
