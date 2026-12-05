#!/usr/bin/env python3
"""Code-drawn newspaper front page for Saturday 5 December 2026.

Every mark on the page is drawn with PIL primitives: the world map,
the numbered pins and the twelve scene illustrations. No photographs,
no generated imagery, no randomness -- two runs are byte-identical.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (26, 24, 22)
FAINT = (105, 100, 92)
RULE = (60, 56, 50)
RED = (168, 32, 26)

REGION_COLORS = {
    "ASIA": (196, 84, 24),
    "EUROPE": (38, 92, 158),
    "MIDEAST": (150, 44, 92),
    "AFRICA": (34, 128, 74),
    "AMERICAS": (120, 70, 160),
    "OCEANIA": (0, 128, 140),
    "GLOBAL": (90, 90, 90),
}
CRED_COLORS = {
    "OFFICIAL": (24, 110, 60),
    "CONFIRMED": (30, 90, 160),
    "REPORTED": (176, 110, 10),
    "CLAIM": (168, 32, 26),
}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# n, region, credibility, source, headline, dek, lon, lat, scene
BIG = [
    (1, "ASIA", "CONFIRMED", "Xinhua / Reuters",
     "Tunnel fire kills 26 in Fujian",
     "Toll confirmed Saturday after truck blaze; driver detained.",
     118.0, 26.0, "tunnel"),
    (2, "ASIA", "REPORTED", "Reuters / AFP",
     "Mine attack: five dead, hostages held",
     "Separatists seized about two dozen; some 950 others secured.",
     62.0, 29.0, "mine"),
    (3, "EUROPE", "REPORTED", "Reuters",
     "Strikes hit Kyiv and Kaniv; four killed",
     "Zelenskyy said 25 missiles downed, most of 123 drones stopped.",
     30.5, 50.4, "missile"),
    (4, "MIDEAST", "OFFICIAL", "UKMTO",
     "Tanker struck off Fujairah; crew safe",
     "Unknown projectile hit Indian-flagged ship; 33 crew unhurt.",
     56.6, 25.1, "tanker"),
    (5, "MIDEAST", "REPORTED", "Al Jazeera",
     "Floodwater swamps 12 Gaza camps",
     "Overnight flooding affected 4,000+ displaced people.",
     34.3, 31.4, "flood"),
    (6, "AFRICA", "CONFIRMED", "Reuters / AP",
     "Gambia votes with marbles",
     "Barrow seeks third term; results expected Sunday night.",
     -15.5, 13.4, "ballot"),
    (7, "AMERICAS", "OFFICIAL", "AP / Reuters",
     "Firing squad set at Fort Hood",
     "Scheduled 1pm CT Saturday, first since 1961 if carried out.",
     -97.7, 31.1, "fort"),
    (8, "MIDEAST", "OFFICIAL", "Reuters",
     "MI6 chief warns on AI and Russia",
     "Metreweli cited sabotage, spying and cyber operations.",
     51.5, 25.3, "podium"),
    (9, "EUROPE", "OFFICIAL", "Ukrenergo",
     "Ukraine rotates power cuts",
     "Saturday cuts run two to twelve hours by group.",
     36.2, 50.0, "power"),
    (10, "ASIA", "CONFIRMED", "Xinhua",
     "SpiceJet pauses scheduled flights",
     "Suspended Dec 5-10; charters continue, restart Dec 11.",
     77.2, 28.6, "plane"),
    (11, "OCEANIA", "OFFICIAL", "Bureau of Meteorology",
     "Severe heatwave warning for NSW",
     "Alert: mid-30s to low-40s C into Monday.",
     151.2, -33.9, "heat"),
    (12, "GLOBAL", "OFFICIAL", "Reuters",
     "Binance funds post-quantum push",
     "At least $10m to prepare crypto for quantum threats.",
     -25.0, -15.0, "quantum"),
]

# n, region, credibility, source, headline, lon, lat
BRIEFS = [
    (13, "MIDEAST", "OFFICIAL", "QNA",
     "Doha Forum opens for 126 countries", 52.2, 24.4),
    (14, "MIDEAST", "REPORTED", "The National / NNA",
     "Hezbollah roadblocks spread to Bekaa", 36.0, 33.8),
    (15, "MIDEAST", "CLAIM", "Mehr",
     "Iran claims friendly fire downed US F-16", 55.0, 27.2),
    (16, "MIDEAST", "REPORTED", "Reuters",
     "Coalition says Riyadh-bound missile destroyed", 46.7, 24.6),
    (17, "EUROPE", "CLAIM", "Rosatom / IAEA",
     "Zaporizhzhia repair truce proposed, unconfirmed", 34.6, 47.5),
    (18, "EUROPE", "OFFICIAL", "Nobel Prize Museum",
     "Nobel Week Lights opens with 19 artworks", 18.1, 59.3),
    (19, "EUROPE", "REPORTED", "ANSA",
     "Meloni to open Atreju festival in Rome", 12.5, 41.9),
    (20, "EUROPE", "REPORTED", "BBC",
     "UK services back online after cyberattack", -0.1, 51.5),
    (21, "EUROPE", "OFFICIAL", "UEFA",
     "Women's play-offs decide World Cup places", 4.35, 50.85),
    (22, "ASIA", "REPORTED", "Hindu BusinessLine",
     "Modi joins police chiefs in Tirupati", 79.4, 13.6),
    (23, "ASIA", "CONFIRMED", "K League / Sportradar",
     "Daegu FC win 2-0 to secure promotion", 127.0, 37.5),
    (24, "ASIA", "REPORTED", "Yonhap",
     "Seoul: Mercosur trade talks to resume", 128.6, 35.8),
    (25, "ASIA", "OFFICIAL", "APP",
     "Tajik media delegation arrives in Pakistan", 73.1, 33.7),
    (26, "ASIA", "REPORTED", "Nation Press",
     "Mumbai suspends star-linked restaurant licenses", 72.9, 19.1),
    (27, "AFRICA", "REPORTED", "Cape Times",
     "Winds topple KwaZulu-Natal lighthouse", 31.0, -29.9),
    (28, "AFRICA", "REPORTED", "Rio Times",
     "EFF quits Pretoria coalition", 28.2, -25.7),
    (29, "AMERICAS", "CONFIRMED", "AP",
     "Waltz named White House press secretary", -77.0, 38.9),
    (30, "AMERICAS", "REPORTED", "AP",
     "Huang: don't know/recall 200+ times", -75.4, 37.4),
    (31, "AMERICAS", "REPORTED", "AP / NASA",
     "Astronaut to run Memphis marathon in orbit", -90.0, 35.1),
    (32, "AMERICAS", "REPORTED", "AP",
     "Drone-bombing video shows Mexico cartel war", -99.1, 19.4),
    (33, "AMERICAS", "REPORTED", "NOAA SPC",
     "Severe-storm risk: Oklahoma, Texas, Arkansas", -97.5, 35.5),
    (34, "AMERICAS", "REPORTED", "Communications Biology",
     "Blue suckers can live past 130 years", -110.0, 47.5),
    (35, "OCEANIA", "REPORTED", "Univ. of Queensland",
     "Cyborg insects face rescue trials in Brisbane", 153.0, -27.5),
    (36, "OCEANIA", "REPORTED", "ABC Australia",
     "Smylie equals Australian Open course record", 145.1, -37.9),
    (37, "GLOBAL", "OFFICIAL", "Epic Games",
     "Fortnite Chapter 7 finale set for Saturday", -160.0, -10.0),
]

NUMBERS = [
    ("26", "tunnel-fire deaths, Fujian"),
    ("~24", "hostages at Reko Diq"),
    ("4", "killed in Kyiv / Kaniv"),
    ("1.1m", "Gambian voters"),
    ("33", "tanker crew safe"),
    ("$10m", "post-quantum fund"),
]

TIMELINE = [
    ("04:56", "UKMTO tanker warning"),
    ("07:30", "Daegu promotion match"),
    ("08:00", "Gambia polls open"),
    ("08:51", "MI6 chief in Doha"),
    ("14:45", "Nobel lights open*"),
    ("19:00", "Fort Hood execution*"),
]

DATE_CHECK = (
    "Excluded as not 5 Dec: Tunisia migrant boat, 23 dead (4 Dec) - Sarov blast (3 Dec) - "
    "record El Nino declared (3 Dec) - US jobs and stock slide (4 Dec) - "
    "Bolton six-month sentence (4 Dec) - Ronaldo's 988th goal (4 Dec)."
)


# ---------------------------------------------------------------- helpers
def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill, leading, max_lines=99):
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label, color):
    fnt = font(SANS_B, 8)
    w = draw.textlength(label, font=fnt) + 8
    draw.rounded_rectangle([x, y, x + w, y + 12], 3, fill=color)
    draw.text((x + 4, y + 1.5), label, font=fnt, fill=(255, 255, 255))
    return x + w


def person(draw, x, y, s, color):
    draw.ellipse([x - 3 * s, y - 14 * s, x + 3 * s, y - 8 * s], fill=color)
    draw.line([x, y - 8 * s, x, y], fill=color, width=max(2, int(3 * s)))
    draw.line([x, y, x - 4 * s, y + 8 * s], fill=color, width=max(2, int(2.5 * s)))
    draw.line([x, y, x + 4 * s, y + 8 * s], fill=color, width=max(2, int(2.5 * s)))


def flame(draw, x, y, s):
    draw.polygon([(x - 6 * s, y), (x, y - 20 * s), (x + 6 * s, y)], fill=(232, 116, 20))
    draw.polygon([(x - 3 * s, y), (x, y - 12 * s), (x + 3 * s, y)], fill=(250, 196, 60))


def building(draw, x, y, w, h, color, lit=(250, 220, 130)):
    draw.rectangle([x, y - h, x + w, y], fill=color)
    for r in range(int(h // 11)):
        for c in range(int(w // 10)):
            if (r * 3 + c * 7) % 4:
                draw.rectangle([x + 3 + c * 10, y - h + 4 + r * 11,
                                x + 7 + c * 10, y - h + 9 + r * 11], fill=lit)


# ---------------------------------------------------------------- scenes
def scene(draw, kind, x, y, w, h):
    """Draw one small scene inside the box (x, y, w, h)."""
    sky = {"tunnel": (40, 38, 44), "missile": (52, 58, 86), "power": (34, 40, 66),
           "heat": (250, 214, 150), "flood": (150, 168, 180)}.get(kind, (176, 205, 226))
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    gy = y + h - 12
    ground = {"flood": (86, 122, 148), "tanker": (52, 110, 150),
              "heat": (222, 178, 110), "mine": (196, 160, 110)}.get(kind, (110, 150, 96))
    draw.rectangle([x, gy, x + w, y + h], fill=ground)

    if kind == "tunnel":
        draw.rectangle([x + 18, y + 8, x + w - 18, gy], fill=(70, 66, 72))
        draw.pieslice([x + 34, y + 6, x + w - 34, gy + 26], 180, 360, fill=(18, 16, 18))
        draw.rectangle([x + 34, y + 22, x + w - 34, gy], fill=(18, 16, 18))
        draw.rectangle([x + 52, gy - 16, x + 92, gy - 4], fill=(200, 60, 40))
        draw.ellipse([x + 56, gy - 7, x + 64, gy + 1], fill=(20, 20, 20))
        draw.ellipse([x + 80, gy - 7, x + 88, gy + 1], fill=(20, 20, 20))
        for fx in (58, 72, 86):
            flame(draw, x + fx, gy - 14, 0.9)
        for i in range(5):
            draw.ellipse([x + 60 + i * 9, y + 8 + (i % 2) * 4,
                          x + 76 + i * 9, y + 20 + (i % 2) * 4], fill=(120, 116, 120))
    elif kind == "mine":
        draw.polygon([(x + 6, gy), (x + 52, y + 14), (x + 96, gy)], fill=(160, 118, 76))
        draw.polygon([(x + 66, gy), (x + 108, y + 22), (x + w - 4, gy)], fill=(140, 102, 66))
        draw.rectangle([x + 96, gy - 26, x + 132, gy], fill=(96, 96, 104))
        draw.line([x + 114, gy - 26, x + 114, y + 8], fill=(60, 60, 66), width=3)
        draw.line([x + 114, y + 8, x + 140, y + 8], fill=(60, 60, 66), width=3)
        draw.line([x + 140, y + 8, x + 140, gy - 18], fill=(60, 60, 66), width=2)
        for px in (30, 44, 58):
            person(draw, x + px, gy - 8, 0.8, (40, 36, 34))
        draw.ellipse([x + w - 26, y + 6, x + w - 12, y + 20], fill=(250, 214, 90))
    elif kind == "missile":
        building(draw, x + 10, gy, 26, 40, (66, 70, 92))
        building(draw, x + 44, gy, 30, 52, (54, 58, 80))
        building(draw, x + 104, gy, 28, 36, (66, 70, 92))
        draw.line([x + w - 8, y + 4, x + 66, gy - 34], fill=(240, 200, 120), width=3)
        draw.polygon([(x + 60, gy - 40), (x + 74, gy - 36), (x + 66, gy - 26)], fill=(220, 80, 40))
        flame(draw, x + 66, gy - 24, 1.1)
        draw.line([x + 20, gy - 6, x + 34, y + 16], fill=(170, 210, 240), width=2)
        draw.ellipse([x + 30, y + 10, x + 40, y + 20], fill=(250, 220, 130))
    elif kind == "tanker":
        for i in range(6):
            draw.arc([x + 4 + i * 24, gy + 1, x + 26 + i * 24, gy + 11], 180, 360,
                     fill=(220, 240, 250), width=2)
        draw.polygon([(x + 16, gy - 14), (x + w - 14, gy - 14),
                      (x + w - 26, gy - 2), (x + 28, gy - 2)], fill=(44, 52, 66))
        draw.rectangle([x + 24, gy - 22, x + w - 40, gy - 14], fill=(150, 60, 44))
        draw.rectangle([x + w - 38, gy - 34, x + w - 22, gy - 14], fill=(236, 236, 230))
        flame(draw, x + 62, gy - 20, 1.0)
        draw.ellipse([x + 54, y + 6, x + 74, y + 18], fill=(110, 110, 114))
    elif kind == "flood":
        for tx in (14, 58, 102):
            draw.polygon([(x + tx, gy - 2), (x + tx + 18, gy - 26), (x + tx + 36, gy - 2)],
                         fill=(226, 220, 204))
            draw.polygon([(x + tx + 13, gy - 2), (x + tx + 18, gy - 14), (x + tx + 23, gy - 2)],
                         fill=(90, 84, 76))
        for i in range(7):
            draw.arc([x + 2 + i * 21, gy - 4, x + 24 + i * 21, gy + 7], 180, 360,
                     fill=(226, 242, 250), width=2)
        for i in range(9):
            draw.line([x + 10 + i * 16, y + 4, x + 6 + i * 16, y + 16],
                      fill=(90, 120, 150), width=2)
    elif kind == "ballot":
        draw.ellipse([x + w - 34, y + 5, x + w - 16, y + 23], fill=(250, 214, 90))
        for i, c in enumerate([(196, 60, 48), (240, 240, 236), (48, 96, 168)]):
            bx = x + 18 + i * 40
            draw.polygon([(bx, gy - 26), (bx + 30, gy - 26), (bx + 26, gy), (bx + 4, gy)],
                         fill=c, outline=(60, 56, 50))
            draw.ellipse([bx + 11, gy - 30, bx + 19, gy - 22], fill=(30, 30, 30))
        person(draw, x + 30, gy - 26, 0.9, (44, 40, 38))
        person(draw, x + 112, gy - 26, 0.9, (44, 40, 38))
    elif kind == "fort":
        draw.rectangle([x + 34, gy - 34, x + w - 34, gy], fill=(214, 204, 184))
        draw.polygon([(x + 28, gy - 34), (x + w // 2, y + 8), (x + w - 28, gy - 34)],
                     fill=(120, 70, 54))
        for cx in (44, 66, 88, 110):
            draw.rectangle([x + cx, gy - 30, x + cx + 6, gy - 4], fill=(240, 234, 220))
        draw.line([x + w // 2, y + 8, x + w // 2, y + 2], fill=(60, 56, 50), width=2)
        draw.rectangle([x + w // 2, y + 2, x + w // 2 + 16, y + 9], fill=(48, 70, 140))
        draw.rectangle([x + w // 2, y + 2, x + w // 2 + 16, y + 5], fill=(196, 60, 48))
    elif kind == "podium":
        draw.rectangle([x, y, x + w, gy], fill=(52, 64, 92))
        for i in range(4):
            draw.line([x + 12 + i * 34, y + 10, x + 30 + i * 34, y + 30],
                      fill=(120, 180, 230), width=1)
            draw.ellipse([x + 9 + i * 34, y + 7, x + 15 + i * 34, y + 13], fill=(170, 220, 250))
        person(draw, x + w // 2, gy - 18, 1.3, (236, 226, 210))
        draw.polygon([(x + w // 2 - 20, gy), (x + w // 2 + 20, gy),
                      (x + w // 2 + 14, gy - 22), (x + w // 2 - 14, gy - 22)],
                     fill=(96, 66, 44))
        draw.line([x + w // 2 + 16, gy - 22, x + w // 2 + 8, gy - 34],
                  fill=(30, 30, 30), width=2)
    elif kind == "power":
        building(draw, x + 8, gy, 28, 44, (30, 34, 54), lit=(70, 76, 96))
        building(draw, x + 108, gy, 28, 38, (30, 34, 54), lit=(70, 76, 96))
        for px in (56, 92):
            draw.line([x + px, gy, x + px, y + 12], fill=(20, 22, 30), width=3)
            draw.line([x + px - 12, y + 16, x + px + 12, y + 16], fill=(20, 22, 30), width=3)
        draw.line([x + 44, y + 16, x + 104, y + 16], fill=(20, 22, 30), width=2)
        draw.polygon([(x + 76, y + 20), (x + 68, y + 38), (x + 75, y + 38),
                      (x + 66, y + 54), (x + 84, y + 34), (x + 77, y + 34)],
                     fill=(250, 214, 80))
        draw.ellipse([x + w - 30, y + 6, x + w - 16, y + 20], fill=(236, 236, 220))
    elif kind == "plane":
        draw.rectangle([x, gy, x + w, y + h], fill=(120, 122, 128))
        for i in range(5):
            draw.rectangle([x + 8 + i * 30, gy + 5, x + 24 + i * 30, gy + 7],
                           fill=(240, 240, 236))
        draw.ellipse([x + 22, gy - 30, x + w - 18, gy - 14], fill=(240, 242, 246))
        draw.polygon([(x + w - 34, gy - 28), (x + w - 16, gy - 46), (x + w - 10, gy - 28)],
                     fill=(196, 60, 48))
        draw.polygon([(x + 66, gy - 16), (x + 92, gy - 2), (x + 104, gy - 2),
                      (x + 84, gy - 16)], fill=(170, 178, 190))
        for i in range(6):
            draw.ellipse([x + 34 + i * 13, gy - 26, x + 40 + i * 13, gy - 20],
                         fill=(70, 100, 140))
        draw.line([x + 40, gy - 14, x + 40, gy - 2], fill=(60, 60, 66), width=3)
        draw.line([x + 96, gy - 14, x + 96, gy - 2], fill=(60, 60, 66), width=3)
    elif kind == "heat":
        draw.ellipse([x + w - 52, y + 4, x + w - 14, y + 42], fill=(246, 160, 40))
        for ang in range(8):
            import math
            cx, cy = x + w - 33, y + 23
            dx, dy = math.cos(ang * math.pi / 4), math.sin(ang * math.pi / 4)
            draw.line([cx + dx * 22, cy + dy * 22, cx + dx * 30, cy + dy * 30],
                      fill=(246, 140, 30), width=3)
        for tx in (16, 44, 72):
            draw.line([x + tx, gy, x + tx, gy - 22], fill=(96, 70, 44), width=3)
            draw.ellipse([x + tx - 13, gy - 40, x + tx + 13, gy - 18], fill=(120, 140, 70))
        draw.rectangle([x + 96, gy - 18, x + 124, gy], fill=(236, 226, 208))
        draw.polygon([(x + 92, gy - 18), (x + 110, gy - 30), (x + 128, gy - 18)],
                     fill=(170, 84, 54))
    elif kind == "quantum":
        draw.rectangle([x, y, x + w, gy], fill=(30, 36, 58))
        cx, cy = x + w // 2, y + h // 2 - 4
        for r, c in ((26, (90, 180, 240)), (18, (240, 190, 80))):
            draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], outline=c, width=2)
            draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=c, width=2)
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(250, 214, 90))
        draw.polygon([(cx + 34, cy - 22), (cx + 52, cy - 16), (cx + 52, cy + 6),
                      (cx + 34, cy + 20), (cx + 16, cy + 6), (cx + 16, cy - 16)],
                     outline=(120, 230, 170), width=3)
        draw.line([cx + 26, cy - 2, cx + 32, cy + 6], fill=(120, 230, 170), width=3)
        draw.line([cx + 32, cy + 6, cx + 44, cy - 8], fill=(120, 230, 170), width=3)
    draw.rectangle([x, y, x + w, y + h], outline=(90, 84, 76), width=1)


# ---------------------------------------------------------------- map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-78, 58), (-65, 50), (-60, 46), (-70, 42), (-74, 39), (-76, 35), (-80, 32),
     (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18),
     (-90, 21), (-87, 21), (-88, 16), (-83, 9), (-79, 9), (-83, 15), (-92, 15),
     (-97, 16), (-102, 18), (-105, 20), (-110, 24), (-114, 29), (-117, 33),
     (-122, 37), (-124, 46), (-130, 54), (-145, 60), (-158, 58), (-165, 60)],
    # South America
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13),
     (-40, -21), (-48, -26), (-52, -33), (-58, -39), (-62, -41), (-65, -45),
     (-67, -50), (-68, -55), (-71, -54), (-74, -50), (-73, -44), (-72, -37),
     (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-80, -4), (-77, 4)],
    # Africa
    [(-17, 15), (-16, 21), (-13, 28), (-6, 35), (3, 37), (10, 37), (11, 34),
     (20, 32), (30, 31), (32, 31), (34, 28), (36, 22), (39, 20), (43, 12),
     (48, 11), (51, 12), (48, 5), (42, -2), (40, -10), (39, -18), (36, -22),
     (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10),
     (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    # Eurasia
    [(-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (8, 57), (12, 56), (18, 56),
     (21, 60), (25, 60), (28, 66), (32, 70), (45, 68), (60, 69), (75, 72),
     (95, 76), (110, 74), (130, 72), (150, 70), (170, 67), (178, 65), (162, 60),
     (156, 51), (142, 50), (140, 40), (129, 38), (122, 38), (120, 32), (122, 28),
     (114, 22), (108, 16), (106, 9), (103, 2), (100, 7), (98, 13), (94, 17),
     (91, 22), (88, 22), (84, 19), (80, 13), (77, 8), (73, 18), (68, 23),
     (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (43, 12),
     (40, 15), (38, 21), (35, 29), (36, 36), (30, 36), (27, 37), (23, 36),
     (22, 38), (19, 40), (15, 38), (16, 40), (12, 44), (7, 44), (3, 43),
     (0, 39), (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    # Australia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25),
     (151, -20), (149, -20), (146, -19), (143, -15), (142, -11), (141, -13),
     (140, -18), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
     (122, -17), (118, -20), (114, -22)],
    # Britain, Japan, Indonesia, New Zealand (small marks)
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 55), (1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 44),
     (139, 38), (135, 34), (131, 32)],
    [(95, 5), (102, -2), (108, -6), (114, -7), (120, -9), (128, -8), (136, -4),
     (142, -4), (146, -7), (141, -8), (133, -3), (124, 0), (116, 2), (108, 2), (99, 3)],
    [(167, -46), (170, -44), (173, -41), (176, -38), (178, -37), (175, -36),
     (173, -39), (170, -42), (167, -45)],
]



PIN_OFFSET = {
    1: (8, -4), 2: (0, -9), 3: (-7, -7), 4: (11, 5), 5: (-13, 3), 7: (0, 9),
    8: (-9, -7), 9: (9, 1), 10: (0, 9), 11: (7, 7), 13: (-3, 11), 14: (-7, -11),
    15: (13, -9), 16: (-13, 7), 17: (3, 11), 18: (0, -5), 19: (1, 7), 20: (-11, -1),
    21: (7, 9), 22: (7, 7), 23: (7, -7), 24: (11, 7), 25: (9, -7), 26: (-7, 5),
    27: (9, 5), 28: (-9, -5), 29: (7, -7), 30: (-3, 11), 31: (9, 1), 32: (0, 7),
    33: (-9, 5), 34: (0, -7), 35: (9, -7), 36: (-7, 9),
}

def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(196, 220, 232), outline=RULE, width=1)

    def proj(lon, lat):
        return (x + (lon + 180) / 360 * w, y + (84 - lat) / 142 * h)

    for poly in CONTINENTS:
        draw.polygon([proj(lon, lat) for lon, lat in poly],
                     fill=(222, 214, 188), outline=(150, 140, 116))
    pins = [(s[0], s[1], s[6], s[7]) for s in BIG]
    pins += [(b[0], b[1], b[5], b[6]) for b in BRIEFS]
    fnt = font(SANS_B, 8)
    for n, region, lon, lat in pins:
        px, py = proj(lon, lat)
        dx, dy = PIN_OFFSET.get(n, (0, 0))
        px, py = px + dx, py + dy
        px = min(max(px, x + 8), x + w - 8)
        py = min(max(py, y + 8), y + h - 8)
        r = 7.5
        draw.ellipse([px - r, py - r, px + r, py + r],
                     fill=REGION_COLORS[region], outline=(255, 255, 255), width=2)
        label = str(n)
        tw = draw.textlength(label, font=fnt)
        draw.text((px - tw / 2, py - 5), label, font=fnt, fill=(255, 255, 255))
    draw.text((x + 8, y + 6), "WHERE IT HAPPENED - pin = story number, colour = region",
              font=font(SANS_B, 10), fill=(40, 60, 80))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.text((18, 8), "THE WORLD IN ONE DAY", font=font(SERIF_B, 40), fill=INK)
    d.text((652, 14), "Saturday", font=font(SERIF_B, 24), fill=RED)
    d.text((652, 42), "5 December 2026", font=font(SERIF_B, 19), fill=INK)
    d.text((18, 54), "37 stories from one day - 12 illustrated, 25 in brief - "
                     "every story sourced and graded",
           font=font(SERIF, 13.5), fill=FAINT)
    d.line([18, 76, 1006, 76], fill=INK, width=3)
    d.line([18, 80, 1006, 80], fill=INK, width=1)

    # number strip
    bw = (1006 - 18) / 6
    for i, (num, label) in enumerate(NUMBERS):
        bx = 18 + i * bw
        if i:
            d.line([bx, 86, bx, 118], fill=(190, 182, 168), width=1)
        d.text((bx + 10, 84), num, font=font(SERIF_B, 21), fill=RED)
        text_block(d, bx + 10, 108, label, font(SANS, 9), bw - 16, FAINT, 10, 1)
    d.line([18, 122, 1006, 122], fill=RULE, width=1)

    # map (left) and briefs (right)
    draw_map(d, 18, 128, 628, 212)

    rx, rw = 656, 350
    d.rectangle([rx, 128, rx + rw, 150], fill=INK)
    d.text((rx + 8, 132), "THE DAY IN BRIEF - 13 to 37",
           font=font(SANS_B, 12), fill=(255, 255, 255))
    by = 154
    row_h = (966 - by) / len(BRIEFS)
    for n, region, cred, source, headline, lon, lat in BRIEFS:
        color = REGION_COLORS[region]
        d.ellipse([rx + 2, by + 3, rx + 19, by + 20], fill=color)
        label = str(n)
        tw = d.textlength(label, font=font(SANS_B, 9))
        d.text((rx + 10.5 - tw / 2, by + 5.5), label,
               font=font(SANS_B, 9), fill=(255, 255, 255))
        text_block(d, rx + 24, by + 1, headline, font(SANS_B, 11),
                   rw - 28, INK, 13, 1)
        sx = chip(d, rx + 24, by + row_h - 14, cred, CRED_COLORS[cred])
        d.text((sx + 5, by + row_h - 12.5), f"{region} - {source}",
               font=font(SANS, 8.5), fill=FAINT)
        by += row_h
        d.line([rx, by - 2, rx + rw, by - 2], fill=(214, 206, 190), width=1)

    # twelve illustrated stories, 4 x 3
    gx, gy = 18, 346
    cw, chh, gap = 154, 146, 4.7
    for i, (n, region, cred, source, headline, dek, lon, lat, kind) in enumerate(BIG):
        cx = gx + (i % 4) * (cw + gap)
        cy = gy + (i // 4) * (chh + gap)
        scene(d, kind, cx, cy, cw, 56)
        color = REGION_COLORS[region]
        d.ellipse([cx + 3, cy + 3, cx + 21, cy + 21], fill=color,
                  outline=(255, 255, 255), width=2)
        label = str(n)
        tw = d.textlength(label, font=font(SANS_B, 10))
        d.text((cx + 12 - tw / 2, cy + 5.5), label,
               font=font(SANS_B, 10), fill=(255, 255, 255))
        ty = text_block(d, cx + 2, cy + 59, headline, font(SERIF_B, 12.5),
                        cw - 4, INK, 14, 2)
        ty = text_block(d, cx + 2, ty + 1, dek, font(SANS, 9.5),
                        cw - 4, (58, 54, 50), 11.5, 3)
        sx = chip(d, cx + 2, cy + chh - 13, cred, CRED_COLORS[cred])
        d.text((sx + 4, cy + chh - 11.5), source, font=font(SANS, 8), fill=FAINT)

    # timeline
    ty = 800
    d.text((18, ty), "SATURDAY IN UTC  (* scheduled)", font=font(SANS_B, 11), fill=INK)
    d.line([18, ty + 26, 646, ty + 26], fill=RULE, width=2)
    tw_ = 628 / len(TIMELINE)
    for i, (time, label) in enumerate(TIMELINE):
        tx = 18 + i * tw_ + tw_ / 2
        d.ellipse([tx - 4, ty + 22, tx + 4, ty + 30], fill=RED)
        t = time
        d.text((tx - d.textlength(t, font=font(SANS_B, 11)) / 2, ty + 33), t,
               font=font(SANS_B, 11), fill=INK)
        lines = wrap(d, label, font(SANS, 8.5), tw_ - 6)
        for j, line in enumerate(lines[:2]):
            d.text((tx - d.textlength(line, font=font(SANS, 8.5)) / 2,
                    ty + 47 + j * 10), line, font=font(SANS, 8.5), fill=FAINT)

    # region counts + how-sure legend
    ly = 880
    counts = {}
    for s in BIG:
        counts[s[1]] = counts.get(s[1], 0) + 1
    for b in BRIEFS:
        counts[b[1]] = counts.get(b[1], 0) + 1
    d.text((18, ly), "STORIES BY REGION", font=font(SANS_B, 10.5), fill=INK)
    cx = 18
    for region in ["ASIA", "EUROPE", "MIDEAST", "AFRICA", "AMERICAS", "OCEANIA", "GLOBAL"]:
        label = f"{region} {counts[region]}"
        wlab = d.textlength(label, font=font(SANS_B, 9)) + 12
        d.rounded_rectangle([cx, ly + 16, cx + wlab, ly + 32], 4,
                            fill=REGION_COLORS[region])
        d.text((cx + 6, ly + 19), label, font=font(SANS_B, 9), fill=(255, 255, 255))
        cx += wlab + 5
    d.text((18, ly + 40), "HOW SURE", font=font(SANS_B, 10.5), fill=INK)
    legend = [
        ("OFFICIAL", "authority-stated"),
        ("CONFIRMED", "wire-verified"),
        ("REPORTED", "still developing"),
        ("CLAIM", "one side only"),
    ]
    lx = 18
    for label, meaning in legend:
        sx = chip(d, lx, ly + 56, label, CRED_COLORS[label])
        d.text((sx + 4, ly + 57.5), meaning, font=font(SANS, 8.5), fill=FAINT)
        lx = sx + 4 + d.textlength(meaning, font=font(SANS, 8.5)) + 12

    # date-check footer
    d.line([18, 972, 1006, 972], fill=INK, width=2)
    d.text((18, 978), "DATE CHECK", font=font(SANS_B, 11), fill=RED)
    text_block(d, 104, 978, DATE_CHECK, font(SANS, 10), 902, (58, 54, 50), 12, 2)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
