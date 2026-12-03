#!/usr/bin/env python3
"""Draw THE WORLD TODAY front page for Thursday 3 December 2026, 1024x1024.

Fresh PIL drawing in this session: masthead, lead obituary (Warren Buffett, 96),
two second-tier stories, four more in a 2x2 grid, and an "also today" ticker.
All stories are real 3 December 2026 events, verified against BBC / Al Jazeera /
Reuters / AP reporting via morning briefs of the day. Vertical positions are
computed from the text that is actually drawn, so nothing overlaps.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (20, 20, 20)
RED = (172, 32, 32)
NAVY = (18, 42, 78)
GOLD = (176, 132, 40)
GOLD_BG = (232, 205, 130)
GREY = (96, 94, 88)
RULE = (150, 144, 128)

NOTO = "/usr/share/fonts/truetype/noto/"
SERIF_BLK = NOTO + "NotoSerif-Black.ttf"
SERIF_B = NOTO + "NotoSerif-Bold.ttf"
SERIF = NOTO + "NotoSerif-Regular.ttf"
SERIF_I = NOTO + "NotoSerif-Italic.ttf"
SANS_B = NOTO + "NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, text, fnt, x, y, max_w, fill, leading=None):
    lines = wrap(d, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(d, x0, y, x1, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ------------------------------------------------------------
d.text((512, 12), "THE WORLD", font=font(SERIF_BLK, 88), fill=INK, anchor="ma")
rule(d, 36, 116, 988, 3)
d.text((36, 126), "THURSDAY, 3 DECEMBER 2026", font=font(SANS_B, 21), fill=INK)
d.text((988, 126), "ONE DAY · ONE PAGE", font=font(SANS_B, 21), fill=INK, anchor="ra")
rule(d, 36, 156, 988, 1, RULE)
d.text((512, 164), "The day's world news, summed up in a single image",
       font=font(SERIF_I, 22), fill=GREY, anchor="ma")

# ---- Lead story: Buffett --------------------------------------------------
y = 198
d.text((36, y), "OBITUARY", font=font(SANS_B, 20), fill=RED)
y += 26
d.text((36, y), "Warren Buffett", font=font(SERIF_BLK, 66), fill=INK)
y += 74
d.text((36, y), "dies at 96", font=font(SERIF_BLK, 66), fill=INK)
y += 76
# Gold medallion with a serif B, 1930-2026 (right of the headline)
cx, cy, r = 872, 312, 92
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD_BG, outline=GOLD, width=5)
d.ellipse([cx - r + 13, cy - r + 13, cx + r - 13, cy + r - 13], outline=GOLD, width=2)
d.text((cx, cy - 6), "B", font=font(SERIF_BLK, 122), fill=NAVY, anchor="mm")
d.text((cx, cy + r + 10), "1930 — 2026", font=font(SANS_B, 19), fill=INK, anchor="ma")
deck = ("The world's greatest investor, who built Berkshire Hathaway from a "
        "struggling textile mill into a trillion-dollar empire — and gave most "
        "of his fortune away — has died aged 96.")
y = draw_wrapped(d, deck, font(SERIF, 24), 36, y, 660, INK, leading=31)
y += 5
y = draw_wrapped(d, "His death closes a 60-year era at the top of world investing; "
                 "tributes poured in from Wall Street to Washington.",
                 font(SERIF_I, 19), 36, y, 660, GREY, leading=24)
y += 10
rule(d, 36, y, 988, 1, RULE)
y += 12

# ---- Second tier: two stories ---------------------------------------------
d.text((36, y), "UKRAINE", font=font(SANS_B, 19), fill=RED)
y1 = draw_wrapped(d, "Russian strikes kill 25 and hit the German embassy in Kyiv",
                  font(SERIF_B, 27), 36, y + 26, 452, INK, leading=32)
y1 = draw_wrapped(d, "A strike on a bus station in Kharkiv killed six. President "
                  "Zelensky called the attacks \u201cabsolutely deliberate, brazen "
                  "and vile terror\u201d.",
                  font(SERIF, 19), 36, y1 + 4, 452, INK, leading=24)
d.text((536, y), "WASHINGTON", font=font(SANS_B, 19), fill=RED)
y2 = draw_wrapped(d, "Senate passes Epstein files bill unanimously",
                  font(SERIF_B, 27), 536, y + 26, 452, INK, leading=32)
y2 = draw_wrapped(d, "A day after the House passed it 419\u20134, the Epstein Files "
                  "Transparency Act II goes to President Trump for signature.",
                  font(SERIF, 19), 536, y2 + 4, 452, INK, leading=24)
y = max(y1, y2) + 10
rule(d, 36, y, 988, 1, RULE)
y += 12

# ---- 2x2 grid --------------------------------------------------------------
stories = [
    ("MAURITANIA", "Migrant boat sinks off West Africa",
     "More than 100 people are feared dead after a migrant boat sank off Mauritania."),
    ("BEIJING", "Kim ends state visit to China",
     "North Korea's Kim Jong Un wraps up a state visit to Beijing amid rising regional tension."),
    ("CHIPS & CHINA", "Huang grilled in the Senate",
     "Nvidia chief faces senators over chips reaching China; lawmakers say his lawyer contradicted him."),
    ("RIYADH", "Houthi missile debris injures four",
     "Four people are hurt as debris from an intercepted Houthi missile hits a tower in Riyadh."),
]
row_tops = []
for row in range(2):
    row_tops.append(y)
    row_bottom = y
    for col in range(2):
        i = row * 2 + col
        kicker, head, body = stories[i]
        x = 36 if col == 0 else 536
        d.text((x, y), kicker, font=font(SANS_B, 17), fill=RED)
        yy = draw_wrapped(d, head, font(SERIF_B, 22), x, y + 23, 452, INK, leading=26)
        blines = wrap(d, body, font(SERIF, 17), 452)
        by = yy + 2
        for line in blines[:2]:
            d.text((x, by), line, font=font(SERIF, 17), fill=(52, 52, 52))
            by += 20
        row_bottom = max(row_bottom, by)
    y = row_bottom + 4
    if row == 0:
        rule(d, 36, y, 988, 1, RULE)
        y += 8

# ---- Ticker ----------------------------------------------------------------
rule(d, 36, y, 988, 1, RULE)
y += 6
d.text((512, y), "ALSO TODAY  ·  Michael Caine dies at 93  ·  Pentagon confirms China's space-weapons test",
       font=font(SANS_B, 15), fill=NAVY, anchor="ma")
y += 18
d.text((512, y), "Baseball owners lock out the players  ·  Bad Bunny tops Spotify Wrapped for a fifth straight year",
       font=font(SANS_B, 15), fill=NAVY, anchor="ma")
y += 18
d.text((512, y), "Sources: BBC · Al Jazeera · Reuters · AP — 3 December 2026",
       font=font(SERIF_I, 14), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "bottom y:", y)
