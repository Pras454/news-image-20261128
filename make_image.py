#!/usr/bin/env python3
"""Draw the 28 November 2026 front page: one image summing up the day's world news."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 242, 231)
INK = (20, 33, 61)
RED = (176, 32, 40)
GOLD = (201, 138, 44)
GREY = (70, 74, 84)

F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 150], fill=INK)
d.text((48, 26), "THE WORLD IN ONE PAGE", font=font("DejaVuSans-Bold.ttf", 44), fill=(255, 255, 255))
d.text((48, 84), "SATURDAY 28 NOVEMBER 2026", font=font("DejaVuSans-Bold.ttf", 34), fill=(255, 205, 92))
d.ellipse([880, 30, 970, 120], outline=(255, 205, 92), width=5)
d.line([880, 75, 970, 75], fill=(255, 205, 92), width=3)
d.line([925, 30, 925, 120], fill=(255, 205, 92), width=3)

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, w, h, kicker, head, body, accent):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=3)
    d.rectangle([x, y, x + w, y + 34], fill=accent)
    d.text((x + 14, y + 6), kicker, font=font("DejaVuSans-Bold.ttf", 20), fill=(255, 255, 255))
    yy = y + 48
    for ln in wrap(head, font("DejaVuSans-Bold.ttf", 27), w - 28):
        d.text((x + 14, yy), ln, font=font("DejaVuSans-Bold.ttf", 27), fill=INK); yy += 33
    yy += 4
    for ln in wrap(body, font("DejaVuSans.ttf", 20), w - 28):
        d.text((x + 14, yy), ln, font=font("DejaVuSans.ttf", 20), fill=GREY); yy += 26

d.rectangle([40, 175, 984, 400], outline=INK, width=4)
d.rectangle([40, 175, 984, 215], fill=RED)
d.text((58, 184), "LEAD STORY  ·  ISRAEL POLITICS", font=font("DejaVuSans-Bold.ttf", 22), fill=(255, 255, 255))
yy = 232
for ln in wrap("NETANYAHU OFFERS UNITY DEAL AS POWER SLIPS", font("DejaVuSans-Bold.ttf", 40), 900):
    d.text((58, yy), ln, font=font("DejaVuSans-Bold.ttf", 40), fill=INK); yy += 48
yy += 6
for ln in wrap("At risk of losing power, Israel's prime minister says he would temporarily step aside in a unity government led first by rival Gadi Eisenkot.", font("DejaVuSans.ttf", 24), 900):
    d.text((58, yy), ln, font=font("DejaVuSans.ttf", 24), fill=GREY); yy += 32

block(40, 425, 462, 255, "ECONOMY  ·  RETAIL", "BLACK FRIDAY ONLINE SALES HIT $13.1B",
      "U.S. online spending rose 11% to a record as shoppers snapped up toys and AI gadgets.", GOLD)
block(522, 425, 462, 255, "CRYPTO  ·  MARKETS", "TRUMP-BACKED CRYPTO TOKEN FALLS 50%",
      "World Liberty Financial's token lost about half its value overnight.", RED)
block(40, 700, 462, 255, "AMERICAS  ·  UN", "UN RAPPORTEUR REACHES MEXICO",
      "Francesca Albanese arrives in Mexico City after Costa Rica barred her entry.", INK)
block(522, 700, 462, 255, "SPORT  ·  PREMIER LEAGUE", "BRENTFORD THRASH MAN UNITED 4-0",
      "Callum Wilson scored twice as Pochettino's home debut turned sour.", INK)

d.rectangle([40, 975, 984, 1010], fill=INK)
d.text((58, 982), "ALSO: CHINA'S BUDGET PUFFER JACKETS OUTSELL PREMIUM BRANDS", font=font("DejaVuSans-Bold.ttf", 19), fill=(255, 255, 255))

img.save("entry.png", optimize=True)
print("wrote entry.png")
