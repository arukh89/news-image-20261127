#!/usr/bin/env python3
"""Render THE WORLD TODAY - Friday 27 November 2026 (1024x1024).

Original layout and code. Story facts are the day's reported news of
27 November 2026; claims stay labelled as claims and every lead/card
names its source. Output is deterministic: same code, same bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (179, 35, 27)
NAVY = (23, 58, 94)
TEAL = (14, 107, 107)
GOLD = (176, 124, 18)
GREY = (92, 88, 80)
LAND = (203, 188, 152)
SEA = (233, 238, 240)
RULE = (190, 182, 166)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

# n, tier, place, lat, lon, headline, summary, source, label
STORIES = [
    (1, "lead", "GULF OF OMAN", 24.5, 58.5,
     "US says it disabled a blockade runner",
     "A strike hit the stern of the Pacific Archer, out of Bandar Abbas; "
     "its crew is unharmed.",
     "US Central Command · AP", "US SAYS", "6th ship disabled since July"),
    (2, "lead", "SHANGHAI", 31.23, 121.47,
     "Beijing's pledge sends Chinese shares soaring",
     "A State Council pledge lifts the CSI 300 4.2%, its best day since "
     "October 2024.",
     "State Council via Xinhua · CNBC", "REPORTED", "Beijing backs its market"),
    (3, "lead", "WELLINGTON", -41.29, 174.78,
     "Final count leaves Luxon one seat short",
     "National, ACT and NZ First hold 65 of 130 seats; the Opportunity "
     "Party's 7 MPs decide.",
     "Electoral Commission · RNZ", "REPORTED", "Another vote is possible"),
    (4, "card", "UKRAINE", 49.0, 31.0,
     "Russian drones hit rail and power",
     "110 of 155 downed; 9 regions hit; 4 killed, 3 in Nizhyn.",
     "Ukrainian Air Force", "KYIV REPORTS", ""),
    (5, "card", "SEVERODVINSK", 64.56, 39.83,
     "Putin commissions a Zircon-armed sub",
     "Nuclear boat Perm is the first with Zircons fitted as standard.",
     "Kremlin · Reuters", "REPORTED", ""),
    (6, "card", "BERLIN", 52.52, 13.41,
     "Germany's parliament backs a €556bn budget",
     "Passed 317-260; new borrowing of €210.4bn is second only to 2021's.",
     "Bundestag · DW", "REPORTED", ""),
    (7, "card", "MOMBASA", -4.04, 39.67,
     "Starvation-cult pastor convicted in Kenya",
     "Paul Mackenzie is guilty of manslaughter in 123 deaths.",
     "Mombasa court · BBC", "COURT", ""),
    (8, "card", "OTTAWA", 45.42, -75.70,
     "Canada's top court upholds most of Bill 21",
     "Quebec's religious-symbol ban for some public staff stands.",
     "Supreme Court · CBC", "COURT", ""),
    (9, "card", "ROME", 41.90, 12.50,
     "Hunger set to deepen in 16 hotspots, UN says",
     "Gravest in Sudan, South Sudan, Somalia, N. Nigeria, Yemen.",
     "FAO · WFP", "UN FORECAST", ""),
    (10, "card", "GAZA CITY", 31.50, 34.47,
     "Strike on Gaza MSF clinic kills 2 staff",
     "MSF calls it a direct hit; Israel says the two were Hamas fighters.",
     "MSF · Israeli military", "DISPUTED", ""),
    (11, "card", "NEW DELHI", 28.61, 77.21,
     "India's cabinet backs a 50% bigger parliament",
     "Lok Sabha seats would rise by half, with a 33% quota for women.",
     "The Hindu · Reuters", "REPORTED", ""),
    (12, "card", "TOKYO", 35.68, 139.65,
     "Malinin skates to a world-record 114.81",
     "His short programme beats Nathan Chen's 113.97 from 2022.",
     "ISU · Japan Times", "RECORD", ""),
    (13, "card", "MEXICO CITY", 19.43, -99.13,
     "Mexico protests a US tip line on cartels",
     "Sheinbaum: ties mean coordination, not subordination.",
     "Mexican presidency · AP", "REPORTED", ""),
    (14, "brief", "London", 51.51, -0.13, "Cyber incident shuts benefit sites", "", "", "REPORTED", ""),
    (15, "brief", "Paris", 48.86, 2.35, "Q3 output revised down to -0.2%", "", "", "REPORTED", ""),
    (16, "brief", "Madrid", 40.42, -3.70, "Last rallies before Sunday's vote", "", "", "REPORTED", ""),
    (17, "brief", "El Hierro", 27.74, -18.0, "At least 8 dead on a migrant boat", "", "", "REPORTED", ""),
    (18, "brief", "Norway", 60.47, 8.47, "Norse Atlantic files for bankruptcy", "", "", "REPORTED", ""),
    (19, "brief", "St Petersburg", 59.93, 30.34, "45 Ukrainian drones downed", "", "", "RUSSIA SAYS", ""),
    (20, "brief", "Beirut", 33.89, 35.50, "PM: plan to keep UNIFIL at work", "", "", "REPORTED", ""),
    (21, "brief", "Taiz", 13.58, 44.02, "Saudi strike kills 11, Houthis say", "", "", "HOUTHIS SAY", ""),
    (22, "brief", "Jerusalem", 31.77, 35.21, "Eisenkot says Likud talks stall", "", "", "REPORTED", ""),
    (23, "brief", "Baghdad", 33.32, 44.37, "Trump backs oil-smuggling curbs", "", "", "REPORTED", ""),
    (24, "brief", "Lubero", -0.16, 29.24, "Uganda to pull its troops out", "", "", "REPORTED", ""),
    (25, "brief", "Nairobi", -1.29, 36.82, "Obaid gets 25 years for murder", "", "", "COURT", ""),
    (26, "brief", "Islamabad", 33.68, 73.05, "Meccah pact rebuts the Houthis", "", "", "REPORTED", ""),
    (27, "brief", "Beijing", 39.90, 116.41, "Industrial profits up 20.1%", "", "", "REPORTED", ""),
    (28, "brief", "Hanoi", 21.03, 105.83, "Indonesia gets a CPTTP entry path", "", "", "REPORTED", ""),
    (29, "brief", "Canberra", -35.28, 149.13, "Sanctions over Iran-backed arson", "", "", "REPORTED", ""),
    (30, "brief", "Brisbane", -27.47, 153.03, "Overton's 5-17 routs Australia", "", "", "REPORTED", ""),
    (31, "brief", "New York", 40.71, -74.01, "Dow's best week since 2022", "", "", "REPORTED", ""),
    (32, "brief", "Washington", 38.91, -77.04, "Air Force cloud breach reported", "", "", "REPORTED", ""),
    (33, "brief", "San Juan", 18.47, -66.11, "Thousands protest power bills", "", "", "REPORTED", ""),
    (34, "brief", "Costa Rica", 9.75, -83.75, "UN urges it to admit Albanese", "", "", "REPORTED", ""),
]

REGION_COLOR = {
    "lead": RED, "card": NAVY, "brief": TEAL,
}

LANDMASSES = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-60, 46), (-70, 42), (-74, 39),
     (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29),
     (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21), (-88, 16),
     (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-95, 16), (-97, 16),
     (-102, 18), (-105, 20), (-110, 23), (-114, 29), (-117, 33),
     (-122, 37), (-124, 46), (-130, 54), (-145, 60), (-158, 58), (-165, 60)],
    [(-45, 60), (-30, 68), (-22, 70), (-25, 76), (-35, 80), (-55, 76),
     (-58, 68), (-52, 61)],
    [(-79, 9), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33), (-58, -39),
     (-65, -41), (-67, -46), (-69, -52), (-71, -54), (-74, -50), (-73, -44),
     (-72, -37), (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4),
     (-80, 1), (-77, 4)],
    [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28), (36, 22),
     (39, 20), (43, 12), (48, 11), (51, 12), (48, 5), (41, -2), (40, -10),
     (37, -18), (35, -24), (31, -29), (26, -34), (19, -35), (17, -32),
     (15, -27), (12, -18), (13, -12), (9, -1), (9, 4), (4, 6), (-3, 5),
     (-8, 5), (-13, 8), (-17, 15), (-16, 21), (-15, 27), (-10, 31)],
    [(-9, 37), (-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (8, 57),
     (12, 56), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (28, 66),
     (25, 71), (18, 69), (12, 65), (5, 60), (5, 58), (-3, 53), (-5, 50),
     (-2, 49), (-2, 44), (0, 40), (-2, 37)],
    [(3, 42), (7, 44), (10, 44), (12, 46), (14, 45), (16, 40), (18, 40),
     (16, 38), (15, 40), (12, 44), (8, 44), (3, 43)],
    [(19, 42), (23, 40), (23, 36), (26, 38), (27, 37), (24, 40), (20, 42)],
    [(30, 41), (36, 36), (44, 38), (48, 30), (50, 29), (57, 27), (61, 25),
     (66, 25), (72, 20), (76, 10), (80, 13), (85, 19), (89, 22), (92, 21),
     (95, 16), (98, 10), (100, 6), (103, 1), (104, 8), (107, 12),
     (109, 15), (106, 20), (110, 20), (114, 22), (118, 25), (121, 28),
     (122, 31), (120, 34), (122, 37), (126, 38), (126, 41), (130, 42),
     (132, 43), (135, 45), (138, 46), (140, 48), (142, 50), (140, 53),
     (142, 56), (150, 60), (156, 52), (160, 55), (162, 60), (170, 66),
     (178, 66), (178, 70), (160, 70), (140, 72), (120, 73), (100, 77),
     (85, 73), (70, 72), (60, 69), (50, 68), (40, 66), (35, 60), (30, 55),
     (28, 48)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (140, 45), (139, 38), (136, 34), (132, 33)],
    [(-5, 50), (-3, 53), (-2, 55), (-4, 58), (-7, 58), (-8, 55), (-6, 52)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -36), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (151, -24), (149, -20), (146, -19), (143, -15), (142, -11),
     (142, -14), (141, -17), (140, -18), (136, -15), (135, -12), (132, -11),
     (129, -14), (126, -14), (122, -17), (118, -20)],
    [(167, -45), (169, -43), (172, -41), (174, -39), (176, -38), (178, -37),
     (175, -37), (173, -39), (171, -42), (168, -46)],
]
ISLANDS = [(102, 0, 9, 4), (110, -2, 8, 4), (118, -2, 7, 4), (125, -1, 6, 3),
           (107, -7, 8, 3), (115, -8, 6, 3), (122, 13, 4, 6), (121, 24, 3, 4)]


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


def draw_wrap(draw, x, y, text, fnt, width, fill, leading, max_lines=99):
    lines = wrap(draw, text, fnt, width)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def pin(draw, cx, cy, n, color, r=9):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color,
                 outline=(255, 255, 255), width=2)
    fnt = font(SANS_B, 10 if n < 10 else 8)
    tw = draw.textlength(str(n), font=fnt)
    draw.text((cx - tw / 2, cy - 6), str(n), font=fnt, fill=(255, 255, 255))


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    # Masthead
    d.text((M, 14), "THE WORLD TODAY", font=font(SERIF_B, 42), fill=INK)
    d.text((M, 62), "The day's world news on one page",
           font=font(SERIF, 15), fill=GREY)
    right = "FRIDAY 27 NOVEMBER 2026"
    f = font(SANS_B, 21)
    d.text((W - M - d.textlength(right, font=f), 16), right, font=f, fill=RED)
    sub = "34 stories · 7 regions · one day"
    f2 = font(SANS_B, 14)
    d.text((W - M - d.textlength(sub, font=f2), 44), sub, font=f2, fill=NAVY)
    d.rectangle([M, 84, W - M, 88], fill=RED)
    # Time-zone strip
    d.rectangle([M, 92, W - M, 116], fill=NAVY)
    strip = ("ONE DAY, EVERY TIME ZONE    Pacific  >  Asia  >  Middle East  >  "
             "Europe & Africa  >  Americas")
    fs = font(SANS_B, 12)
    d.text(((W - d.textlength(strip, font=fs)) / 2, 98), strip,
           font=fs, fill=(255, 255, 255))
    # Leads
    leads = [s for s in STORIES if s[1] == "lead"]
    lx, ly, lw, lh = M, 124, 318, 172
    for i, s in enumerate(leads):
        x = lx + i * (lw + 11)
        d.rectangle([x, ly, x + lw, ly + lh], outline=RULE, width=2,
                    fill=(255, 255, 255))
        d.rectangle([x, ly, x + lw, ly + 22], fill=RED)
        d.text((x + 8, ly + 4), f"{s[0]}  {s[2]}", font=font(SANS_B, 11),
               fill=(255, 255, 255))
        lab = s[8]
        fl = font(SANS_B, 10)
        d.text((x + lw - 8 - d.textlength(lab, font=fl), ly + 5), lab,
               font=fl, fill=(255, 255, 255))
        y = draw_wrap(d, x + 8, ly + 28, s[5], font(SERIF_B, 19), lw - 16,
                      INK, 22, 3)
        y = draw_wrap(d, x + 8, y + 2, s[6], font(SANS, 12), lw - 16,
                      (45, 45, 45), 15, 4)
        d.text((x + 8, ly + lh - 42), "WHY IT MATTERS",
               font=font(SANS_B, 9), fill=RED)
        draw_wrap(d, x + 8, ly + lh - 30, s[9], font(SANS_B, 11), lw - 16,
                  NAVY, 13, 1)
        d.text((x + 8, ly + lh - 14), s[7], font=font(SANS, 8), fill=GREY)
    # Map + date check
    my, mh = 304, 252
    mapw = 648
    d.rectangle([M, my, M + mapw, my + mh], fill=SEA, outline=RULE, width=2)
    d.text((M + 8, my + 6), "WHERE IT HAPPENED — pins match story numbers",
           font=font(SANS_B, 12), fill=NAVY)

    def proj(lat, lon):
        px = M + 6 + (lon + 180) / 360 * (mapw - 12)
        py = my + 28 + (78 - lat) / 140 * (mh - 36)
        return px, py

    for poly in LANDMASSES:
        pts = [proj(lat, lon) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(170, 158, 128))
    for lon, lat, rx, ry in ISLANDS:
        cx, cy = proj(lat, lon)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LAND,
                  outline=(170, 158, 128))
    for s in sorted(STORIES, key=lambda s: (s[1] == "lead", s[0])):
        cx, cy = proj(s[3], s[4])
        pin(d, cx, cy, s[0], REGION_COLOR[s[1]], 11 if s[1] == "lead" else 9)
    # Date check box
    bx = M + mapw + 11
    bw = W - M - bx
    d.rectangle([bx, my, bx + bw, my + mh], outline=RED, width=3,
                fill=(255, 252, 244))
    d.text((bx + 10, my + 8), "DATE CHECK", font=font(SANS_B, 16), fill=RED)
    y = draw_wrap(d, bx + 10, my + 34,
                  "Every story on this page was first reported on Friday "
                  "27 November 2026, in some time zone. Nothing from "
                  "26 November is shown as 27 November news.",
                  font(SANS, 12), bw - 20, INK, 16)
    y += 6
    d.text((bx + 10, y), "HOW TO READ", font=font(SANS_B, 12), fill=NAVY)
    y += 18
    y = draw_wrap(d, bx + 10, y,
                  "Red pins: the day's three leads. Blue: ten main stories. "
                  "Teal: briefs. Numbers match the map.",
                  font(SANS, 11), bw - 20, (45, 45, 45), 14)
    y += 4
    y = draw_wrap(d, bx + 10, y,
                  "Claims stay labelled as claims (US SAYS, DISPUTED, "
                  "HOUTHIS SAY). Numbers are as reported by the named "
                  "source on each story.",
                  font(SANS, 11), bw - 20, (45, 45, 45), 14)
    # Cards
    cards = [s for s in STORIES if s[1] == "card"]
    cy0 = my + mh + 10
    cw, ch = 192, 98
    for i, s in enumerate(cards):
        x = M + (i % 5) * (cw + 5)
        y = cy0 + (i // 5) * (ch + 6)
        d.rectangle([x, y, x + cw, y + ch], outline=RULE, width=1,
                    fill=(255, 255, 255))
        d.text((x + 6, y + 4), f"{s[0]} {s[2]}", font=font(SANS_B, 8),
               fill=NAVY)
        fl = font(SANS_B, 7)
        d.text((x + cw - 6 - d.textlength(s[8], font=fl), y + 4), s[8],
               font=fl, fill=RED)
        yy = draw_wrap(d, x + 6, y + 16, s[5], font(SANS_B, 11), cw - 12,
                       INK, 13, 2)
        yy = draw_wrap(d, x + 6, yy + 1, s[6], font(SANS, 9), cw - 12,
                       (55, 55, 55), 11, 3)
        d.text((x + 6, y + ch - 12), s[7], font=font(SANS, 7), fill=GREY)
    # Briefs
    briefs = [s for s in STORIES if s[1] == "brief"]
    by = cy0 + 2 * (ch + 6) + 8
    d.rectangle([M, by, W - M, by + 20], fill=TEAL)
    d.text((M + 8, by + 4), "THE REST OF THE DAY — 21 BRIEFS",
           font=font(SANS_B, 11), fill=(255, 255, 255))
    by += 26
    colw = 320
    for i, s in enumerate(briefs):
        x = M + (i % 3) * (colw + 8)
        y = by + (i // 3) * 26
        d.text((x, y), f"{s[0]}", font=font(SANS_B, 11), fill=TEAL)
        txt = f"{s[2]} — {s[5]}"
        draw_wrap(d, x + 22, y, txt, font(SANS, 10), colw - 24, INK, 12, 2)
    # Footer
    fy = by + 7 * 26 + 2
    d.rectangle([M, fy, W - M, fy + 3], fill=RED)
    foot = ("Every story first reported 27 Nov 2026 · Sources named on each "
            "story · Claims labelled, not stated as fact")
    ff = font(SANS_B, 11)
    d.text(((W - d.textlength(foot, font=ff)) / 2, fy + 8), foot,
           font=ff, fill=NAVY)
    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    render()
