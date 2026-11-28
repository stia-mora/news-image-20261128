#!/usr/bin/env python3
"""Draw 'The World Today' -- a newspaper front page summing up the world
news of Saturday 28 November 2026. Vector shapes + Liberation fonts only.

Output: entry.png, 1024x1024, well under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (18, 18, 18)           # near-black text
NAVY = (20, 33, 61)          # masthead band
GOLD = (201, 162, 39)        # masthead accent
RED = (178, 34, 34)          # lead-story accent
GREY = (90, 86, 78)          # secondary text
RULE = (160, 152, 138)       # hairline rules

FDIR = "/usr/share/fonts/truetype/liberation/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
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


def para(draw, x, y, text, fnt, fill, max_w, spacing=4):
    """Draw a wrapped paragraph; returns the y just below it."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 48  # side margin

    # ---- Masthead band -------------------------------------------------
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.rectangle([0, 128, W, 132], fill=GOLD)
    centred(d, W // 2, 10, "THE WORLD TODAY", SERIF_B(60),
            (247, 243, 234))
    centred(d, W // 2, 78, "SATURDAY  28  NOVEMBER  2026",
            SANS_B(28), GOLD)
    centred(d, W // 2, 110, "THE DAY'S WORLD NEWS, IN ONE PAGE",
            SANS(13), (200, 205, 220))

    # ---- Lead story -----------------------------------------------------
    y = 146
    d.rectangle([M, y, M + 150, y + 26], fill=RED)
    d.text((M + 12, y + 4), "LEAD STORY", font=SANS_B(16), fill=(255, 255, 255))
    d.text((M + 166, y + 3), "AFGHANISTAN", font=SANS_B(17), fill=RED)
    y += 34
    y = para(d, M, y, "Seven pupils killed in blast at Afghan school",
             SERIF_B(50), INK, W - 2 * M, spacing=4)
    y += 2
    y = para(d, M, y,
             "An explosion at an explosives depot beside a middle school in "
             "Asadabad, Kunar province, killed seven students and injured "
             "nearly 100 people. Officials blame negligence at the depot.",
             SERIF(23), INK, W - 2 * M, spacing=5)
    y += 8
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 14

    # ---- Secondary stories: two columns, two rows ----------------------
    col_w = (W - 2 * M - 28) // 2
    row_h = 192
    stories = [
        ("UKRAINE WAR", "Record drone night over Ukraine",
         "Russia says it shot down 1,246 Ukrainian drones overnight, a "
         "record claim that could not be independently verified. Ukraine "
         "says Russia launched 162 drones. Kyiv proposes a Black Sea "
         "ceasefire for food exports; Moscow has not yet replied."),
        ("TAIWAN", "Taiwan votes as China sends warplanes",
         "Local elections across 22 cities and counties, plus a referendum "
         "on reversing the nuclear-free energy policy. The opposition "
         "Kuomintang held Taipei and New Taipei; China sent 33 warplanes "
         "and eight warships around the island."),
        ("AUSTRALIA", "Conservatives sweep Victoria",
         "A landslide win in the state election ends 12 years of Labor "
         "government in Victoria. Liberal leader Jess Wilson is set to "
         "become the state's first popularly elected female premier."),
        ("KENYA", "Cult leader guilty over 123 deaths",
         "A court in Mombasa found doomsday cult leader Paul Mackenzie "
         "guilty of the manslaughter of 123 of his followers, who he told "
         "to fast to death in Shakahola forest."),
    ]
    top = y
    for i, (kicker, head, deck) in enumerate(stories):
        cx = M + (i % 2) * (col_w + 28)
        cy = top + (i // 2) * row_h
        d.text((cx, cy), kicker, font=SANS_B(16), fill=RED)
        cy += 22
        cy = para(d, cx, cy, head, SERIF_B(27), INK, col_w, spacing=2)
        cy += 2
        para(d, cx, cy, deck, SERIF(18), (40, 38, 34), col_w, spacing=4)
    # one continuous divider between the columns
    d.line([M + col_w + 14, top, M + col_w + 14, top + 2 * row_h - 8],
           fill=RULE, width=1)
    y = top + 2 * row_h
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 12

    # ---- In brief --------------------------------------------------------
    d.text((M, y), "IN BRIEF", font=SANS_B(18), fill=NAVY)
    src = "Sources: Reuters and AP"
    d.text((W - M - d.textlength(src, font=SERIF_I(16)), y + 1), src,
           font=SERIF_I(16), fill=GREY)
    y += 28
    briefs = [
        ("GULF", "US forces disabled the Palau-flagged ship Pacific Archer "
         "in the Gulf of Oman, saying it tried to breach the Iran blockade. "
         "Iran vows to defy the Hormuz blockade."),
        ("GAZA", "An Israeli strike killed two M\u00e9decins Sans Fronti\u00e8res "
         "staff outside a clinic in Gaza City. The Israeli military "
         "acknowledged the strike; MSF staff killed in Gaza now number 17."),
        ("SPAIN", "Voters go to the polls on Sunday in a snap general "
         "election, with final polls putting the conservative People's "
         "Party ahead of Prime Minister Pedro S\u00e1nchez."),
        ("MYANMAR", "An airstrike on a wedding venue killed about "
         "20 people."),
    ]
    for kicker, text in briefs:
        # small red square bullet, then bold kicker, then wrapped body;
        # every body line is wrapped to the same (narrower) width so no
        # line can ever run past the right margin.
        d.rectangle([M, y + 7, M + 8, y + 15], fill=RED)
        kx = M + 16
        d.text((kx, y), kicker, font=SANS_B(18), fill=INK)
        lead_w = 16 + d.textlength(kicker + " \u2014  ", font=SANS_B(18))
        body_w = W - 2 * M - lead_w
        d.text((kx + d.textlength(kicker, font=SANS_B(18)), y), " \u2014  ",
               font=SANS_B(18), fill=INK)
        lines = wrap(d, text, SERIF(19), body_w)
        for j, line in enumerate(lines):
            lx = M + lead_w if j == 0 else M
            d.text((lx, y), line, font=SERIF(19), fill=INK)
            y += 24
        y += 5

    # ---- Markets bar -----------------------------------------------------
    my = 986
    d.rectangle([0, my, W, H], fill=NAVY)
    markets = ("MARKETS    S&P 500  +1.6%      Shanghai  +3.73%      "
               "Brent crude near $91 a barrel")
    centred(d, W // 2, my + 9, markets, SANS_B(20), (247, 243, 234))

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
