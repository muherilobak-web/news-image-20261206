#!/usr/bin/env python3
"""Draw the front page of THE WORLD for Sunday 6 December 2026.

Everything here (layout, text, illustrations) is written from the brief.
Illustrations are simple geometric shapes drawn with Pillow primitives.
Output: entry.png, 1024x1024, in the same directory as this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 227)   # pale cream paper
INK = (20, 20, 20)       # near-black ink
RED = (162, 59, 42)      # brick red accent
NAVY = (31, 58, 95)      # dark blue accent
GOLD = (201, 162, 39)
GREY = (120, 118, 110)
LIGHT = (232, 226, 210)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(size))


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines, min_size, path):
    """Wrap text, shrinking the font until it fits max_lines."""
    size = fnt.size
    while size >= min_size:
        f = font(path, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 0.5
    f = font(path, min_size)
    return f, wrap(draw, text, f, max_w)


def tracked(draw, xy, text, fnt, fill, tracking=0):
    """Draw text with extra letter spacing; returns total width."""
    x, y = xy
    total = 0
    for ch in text:
        draw.text((x + total, y), ch, font=fnt, fill=fill)
        total += draw.textlength(ch, font=fnt) + tracking
    return total - tracking


def center_tracked(draw, cx, y, text, fnt, fill, tracking=0):
    w = sum(draw.textlength(c, font=fnt) + tracking for c in text) - tracking
    tracked(draw, (cx - w / 2, y), text, fnt, fill, tracking)


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# double page border
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
d.rectangle([17, 17, W - 18, H - 18], outline=INK, width=1)

# ---------------------------------------------------------------- masthead
size = 118
while size > 60:
    f_mast = font(SERIF_B, size)
    if d.textlength("THE WORLD", font=f_mast) <= 940:
        break
    size -= 2
tw = d.textlength("THE WORLD", font=f_mast)
d.text(((W - tw) / 2, 26), "THE WORLD", font=f_mast, fill=INK)

# date line (the only date on the page)
f_date = font(SANS_B, 30)
center_tracked(d, W / 2, 148, "SUNDAY 6 DECEMBER 2026", f_date, INK, tracking=5)

# double rule under the date
d.line([(28, 188), (W - 28, 188)], fill=INK, width=3)
d.line([(28, 194), (W - 28, 194)], fill=INK, width=1)

# ---------------------------------------------------------------- hero
HY = 202
f_label = font(SANS_B, 15)
d.text((28, HY), "MIDDLE EAST", font=f_label, fill=RED)

f_hero_head = font(SERIF_B, 42)
d.text((28, HY + 24), "F-16 DOWN IN THE GULF", font=f_hero_head, fill=INK)

hero_body = (
    "A U.S. F-16 fighter jet went down near the Strait of Hormuz late last week; "
    "the pilot survived, first rescued by an uncrewed vessel, then by a U.S. Air "
    "Force team. The U.S. military is investigating whether the jet was hit by fire "
    "from a U.S. aircraft, Air and Space Forces Magazine reports. "
    "Iran claims the same; no official cause is confirmed. President Trump "
    "said the pilot is doing well."
)
f_hero_body = font(SANS, 15)
lines = wrap(d, hero_body, f_hero_body, 612)
y = HY + 76
for ln in lines:
    d.text((28, y), ln, font=f_hero_body, fill=INK)
    y += 19

# hero illustration: jet over the sea at dusk (geometric shapes only)
ix0, iy0, ix1, iy1 = 656, HY + 6, 996, HY + 190
d.rectangle([ix0, iy0, ix1, iy1], fill=(214, 222, 228))
d.ellipse([ix1 - 78, iy0 + 14, ix1 - 28, iy0 + 64], fill=(233, 196, 120))  # low sun
d.rectangle([ix0, iy0 + 118, ix1, iy1], fill=(38, 68, 102))              # sea
for wx in range(ix0 - 20, ix1, 46):                                       # wave crests
    d.arc([wx, iy0 + 128, wx + 44, iy0 + 150], 180, 360, fill=(214, 222, 228), width=3)
    d.arc([wx + 10, iy0 + 158, wx + 54, iy0 + 180], 180, 360, fill=(214, 222, 228), width=3)
# uncrewed rescue vessel
d.polygon([(ix0 + 30, iy1 - 34), (ix0 + 118, iy1 - 34), (ix0 + 104, iy1 - 16),
           (ix0 + 44, iy1 - 16)], fill=(90, 90, 88))
d.rectangle([ix0 + 66, iy1 - 52, ix0 + 82, iy1 - 34], fill=(90, 90, 88))
# smoke trail
for i, r in enumerate([7, 10, 13, 16]):
    d.ellipse([ix0 + 150 + i * 26, iy0 + 66 - i * 8 - r, ix0 + 150 + i * 26 + 2 * r,
               iy0 + 66 - i * 8 + r], fill=(150, 148, 142))
# jet silhouette, nose down toward the sea
d.polygon([(ix0 + 250, iy0 + 96), (ix0 + 196, iy0 + 76), (ix0 + 212, iy0 + 96),
           (ix0 + 196, iy0 + 116), (ix0 + 250, iy0 + 96)], fill=INK)      # wings
d.polygon([(ix0 + 252, iy0 + 88), (ix0 + 318, iy0 + 108), (ix0 + 318, iy0 + 116),
           (ix0 + 252, iy0 + 104)], fill=INK)                              # fuselage
d.polygon([(ix0 + 258, iy0 + 86), (ix0 + 272, iy0 + 66), (ix0 + 280, iy0 + 88)],
          fill=INK)                                                        # tail fin
d.polygon([(ix0 + 318, iy0 + 108), (ix0 + 332, iy0 + 112), (ix0 + 318, iy0 + 116)],
          fill=RED)                                                        # nose tip

d.line([(28, 404), (W - 28, 404)], fill=INK, width=2)

# ---------------------------------------------------------------- panels
def panel(x, y, w, h, label, headline, body, draw_art):
    f_lab = font(SANS_B, 11)
    tracked(d, (x, y), label, f_lab, RED, tracking=1)
    draw_art(x, y + 16, w, 38)
    f_head, hlines = fit_lines(d, headline, font(SERIF_B, 16), w, 2, 13, SERIF_B)
    if len(hlines) > 2:
        raise SystemExit("PANEL HEADLINE TRUNCATED: " + headline)
    yy = y + 60
    for ln in hlines:
        d.text((x, yy), ln, font=f_head, fill=INK)
        yy += 19
    max_body = 5 if len(hlines) == 1 else 4
    f_body, blines = fit_lines(d, body, font(SANS, 11), w, max_body, 10, SANS)
    if len(blines) > max_body:
        raise SystemExit("PANEL BODY TRUNCATED: " + headline)
    yy += 2
    for ln in blines:
        d.text((x, yy), ln, font=f_body, fill=INK)
        yy += 12.5


def art_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(42, 38, 36))
    d.pieslice([x + w * 0.28, y + 4, x + w * 0.72, y + h], 180, 360, fill=(24, 22, 20))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.50, y + 6), (x + w * 0.58, y + h)],
              fill=(226, 110, 30))
    d.polygon([(x + w * 0.52, y + h), (x + w * 0.62, y + 12), (x + w * 0.70, y + h)],
              fill=(226, 110, 30))
    d.rectangle([x + 8, y + h - 12, x + 52, y + h - 2], fill=(120, 120, 116))
    d.rectangle([x + 8, y + h - 12, x + 52, y + h - 8], fill=(70, 90, 120))


def art_star(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy, r = x + w / 2, y + h / 2, 13
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(246, 241, 227))
    d.rectangle([x, y + h - 5, x + w, y + h], fill=RED)


def art_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 210, 188))
    d.polygon([(x, y + h), (x + w * 0.42, y + 2), (x + w * 0.80, y + h)], fill=(146, 110, 74))
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.85, y + 10), (x + w, y + h)], fill=(120, 92, 62))
    d.pieslice([x + w * 0.34, y + h - 22, x + w * 0.52, y + h + 4], 180, 360, fill=(30, 28, 26))
    d.rectangle([x + w - 46, y + h - 14, x + w - 8, y + h - 4], fill=(201, 162, 39))


def art_bars(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT)
    d.rectangle([x + 18, y + h - 26, x + 58, y + h - 6], fill=NAVY)
    d.rectangle([x + 68, y + h - 18, x + 108, y + h - 6], fill=RED)
    d.rectangle([x + 118, y + h - 12, x + 158, y + h - 6], fill=NAVY)
    d.line([(x + 8, y + h - 6), (x + w - 8, y + h - 6)], fill=INK, width=1)


def art_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 32, 34))
    d.rectangle([x + w / 2 - 26, y + 6, x + w / 2 + 26, y + h - 6], fill=(60, 64, 68),
                outline=GOLD, width=2)
    for px in range(6):
        px0 = x + w / 2 - 22 + px * 9
        d.line([(px0, y + 2), (px0, y + 6)], fill=GOLD, width=2)
        d.line([(px0, y + h - 6), (px0, y + h - 2)], fill=GOLD, width=2)
    d.polygon([(x + w - 34, y + 8), (x + w - 22, y + 8), (x + w - 28, y + 30)],
              fill=RED)
    d.rectangle([x + w - 32, y + 8, x + w - 24, y + 12], fill=RED)


def art_coin(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT)
    d.ellipse([x + w / 2 - 16, y + 2, x + w / 2 + 16, y + 34], fill=GOLD,
              outline=(146, 110, 20), width=2)
    f_b = font(SANS_B, 20)
    d.text((x + w / 2 - 7, y + 6), "B", font=f_b, fill=(90, 64, 10))
    d.polygon([(x + w - 26, y + 6), (x + w - 16, y + 6), (x + w - 21, y + 18)],
              fill=RED)
    d.rectangle([x + w - 24, y + 6, x + w - 18, y + 30], fill=RED)


def art_knesset(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 204))
    d.polygon([(x + 20, y + 12), (x + w / 2, y + 2), (x + w - 20, y + 12)],
              fill=(120, 118, 110))
    for i in range(5):
        cx = x + 34 + i * (w - 68) / 4
        d.rectangle([cx - 4, y + 13, cx + 4, y + h - 4], fill=(246, 241, 227),
                    outline=GREY, width=1)
    d.rectangle([x + 14, y + h - 5, x + w - 14, y + h - 2], fill=(120, 118, 110))
    d.rectangle([x + w - 40, y + h - 16, x + w - 12, y + h - 5], fill=RED)


panels_row1 = [
    ("CHINA",
     "TUNNEL FIRE KILLS 26",
     "A truck fire in the Jikeng Tunnel trapped a bus in smoke. All 26 dead were bus "
     "passengers; 10 were taken to hospital; 58 vehicles were trapped.",
     art_fire),
    ("USA",
     "FIRING SQUAD EXECUTES FORT HOOD GUNMAN",
     "Nidal Malik Hasan was executed by firing squad at Fort Hood, the first U.S. "
     "military execution in 65 years. He killed 13 and wounded more than 30 at the "
     "same base.",
     art_star),
    ("PAKISTAN",
     "MINE SIEGE KILLS 8 HOSTAGES",
     "Fighters stormed the Reko Diq mine camp and seized about 30 workers. Eight "
     "hostages were killed and all seven attackers died; more than 1,000 evacuated.",
     art_mine),
    ("UKRAINE",
     "600,000 RUSSIAN TROOPS DEAD, MI6 CHIEF SAYS",
     "MI6 chief Blaise Metreweli told the Doha Forum that over 600,000 Russian soldiers "
     "have been killed in Ukraine, with total Russian casualties above 1.6 million.",
     art_bars),
]
panels_row2 = [
    ("TECH",
     "NVIDIA DELAYS 10-Q FILING",
     "Nvidia missed its 10-Q filing deadline; its board is investigating CEO Jensen Huang "
     "and former sales chief Ajay Puri. It admitted a material weakness in financial "
     "controls and plans to file next week. Shares fell about 8 percent.",
     art_chip),
    ("MARKETS",
     "BITCOIN SLIDES BELOW $42,000",
     "Bitcoin fell below $42,000, its lowest since January 2024, with "
     "market value under $1 trillion. A U.S. post-quantum warning, ETF outflows and "
     "$3.8 billion in liquidations in a day drove the slide. It is down about 65 percent "
     "from a peak near $126,000.",
     art_coin),
    ("ISRAEL",
     "EISENKOT FACES MIDNIGHT DEADLINE",
     "Gadi Eisenkot faces a midnight deadline to form a government to unseat Netanyahu. "
     "His bloc holds 48 of 120 seats, 13 short of a 61-seat majority, and he has "
     "pledged a minority emergency government if a broad coalition fails.",
     art_knesset),
]

PX, PY, PH, GAP = 28, 412, 148, 12
w1 = (968 - 3 * GAP) // 4
for i, (lab, head, body, art) in enumerate(panels_row1):
    panel(PX + i * (w1 + GAP), PY, w1, PH, lab, head, body, art)

w2 = (968 - 2 * GAP) // 3
for i, (lab, head, body, art) in enumerate(panels_row2):
    panel(PX + i * (w2 + GAP), PY + PH + 10, w2, PH, lab, head, body, art)

d.line([(28, 726), (W - 28, 726)], fill=INK, width=2)

# ---------------------------------------------------------------- in brief
BY = 734
f_ib_head = font(SANS_B, 15)
d.text((28, BY), "IN BRIEF", font=f_ib_head, fill=RED)
d.line([(28, BY + 22), (W - 28, BY + 22)], fill=RED, width=1)

brief_items = [
    ("SOUTH CHINA SEA", "China's coast guard fired water cannon at a Philippine coast guard ship near the Tan Suo Er Hao; Manila says it spent nine days in its zone without permission."),
    ("SPACE", "China is reported to have tested a space weapon: satellite Shiyan-33 fired a projectile at a missile launched from Earth; a U.S. admiral called the test audacious."),
    ("CHIPS", "TSMC broke ground on its fifth Arizona plant with Trump; total Arizona commitment $265 billion; Tim Cook and Lisa Su attended."),
    ("WHITE HOUSE", "Trump named U.N. Ambassador Mike Waltz as White House press secretary."),
    ("MARKETS", "U.S. stock exchanges begin trading 23 hours a day, five days a week, starting Sunday evening New York time."),
    ("JOBS", "U.S. employers cut about 6,000 jobs last month; unemployment fell to 4 percent."),
    ("LEBANON", "Hezbollah launched a political campaign against the government as supporters protested a fifth day in Beirut; the prime minister said more than 80 security personnel have been hurt."),
    ("YEMEN", "A Saudi-led coalition responded as the Houthis threatened Riyadh."),
    ("SPAIN", "The People's Party won the election and took a majority with Vox; Sanchez resigned as Socialist leader."),
]

y = BY + 28
for label, text in brief_items:
    size = 11.5
    while size >= 9.5:
        f_lb = font(SANS_B, size)
        f_tx = font(SANS, size)
        full = label + " — " + text
        if d.textlength(label + " — ", font=f_lb) + d.textlength(text, font=f_tx) <= 968:
            break
        size -= 0.5
    f_lb = font(SANS_B, size)
    f_tx = font(SANS, size)
    lx = d.textlength(label + " — ", font=f_lb)
    d.text((28, y), label + " — ", font=f_lb, fill=RED)
    d.text((28 + lx, y), text, font=f_tx, fill=INK)
    y += 13.8

d.line([(28, 890), (W - 28, 890)], fill=INK, width=2)

# ---------------------------------------------------------------- the day in numbers
NY = 896
d.text((28, NY), "THE DAY IN NUMBERS", font=f_ib_head, fill=RED)
d.line([(28, NY + 22), (W - 28, NY + 22)], fill=RED, width=1)

numbers = [
    ("26", "killed in the Fujian tunnel fire"),
    ("600,000+", "Russian soldiers killed in Ukraine"),
    ("1.6M", "total Russian casualties"),
    ("65%", "Bitcoin below its October peak"),
    ("8", "hostages killed at Reko Diq mine"),
    ("65", "years since last U.S. execution"),
    ("23", "hours a day of U.S. stock trading"),
    ("48 of 120", "seats held by Eisenkot's bloc"),
    ("14", "volunteers in Hasan's firing squad"),
    ("10", "injured in the Fujian tunnel fire"),
]
cell_w = 968 / 5
f_num = font(SANS_B, 19)
f_nlab = font(SANS, 10)
for row in range(2):
    ry = NY + 26 + row * 40
    for col in range(5):
        num, lab = numbers[row * 5 + col]
        cx = 28 + cell_w * col + cell_w / 2
        nw = d.textlength(num, font=f_num)
        d.text((cx - nw / 2, ry), num, font=f_num, fill=RED)
        lab_lines = wrap(d, lab, f_nlab, cell_w - 8)
        ly = ry + 22
        for ln in lab_lines[:1]:
            lw = d.textlength(ln, font=f_nlab)
            d.text((cx - lw / 2, ly), ln, font=f_nlab, fill=INK)
        if len(lab_lines) > 1:
            lw = d.textlength(lab_lines[1], font=f_nlab)
            d.text((cx - lw / 2, ly + 11), lab_lines[1], font=f_nlab, fill=INK)

img.save(OUT, format="PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
