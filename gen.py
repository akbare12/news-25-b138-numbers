# gen.py -- renders entry.png (1024x1024) for news-image-20261125, b138 NUMBERS variant.
# Build-time renderer only: PIL is fine here. The grader runs main.py, which is
# stdlib-only and just copies the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR.
# All 50 stories happened on Wednesday 25 November 2026. Every card and every
# ALSO item carries a certainty letter: C = confirmed, R = reported, CL = claim.
# Layout: masthead + DATE CHECK (2 lines) + 3 heroes + 12 cards + 35 ALSO + footer.
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (16, 42, 90)
GOLD = (184, 134, 11)
GREY = (90, 90, 90)
RULE = (120, 110, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


f_title = F(SERIF_B, 46)
f_date = F(SANS_B, 17)
f_dc1 = F(SANS_B, 15)
f_dc2 = F(SANS_B, 12)
f_hero_head = F(SANS_B, 19)
f_hero_body = F(SANS, 13)
f_hero_why = F(SANS_B, 11)
f_bignum = F(SANS_B, 44)
f_card_head = F(SANS_B, 13)
f_card_body = F(SANS, 11)
f_card_num = F(SANS_B, 15)
f_also = F(SANS, 10)
f_also_b = F(SANS_B, 11)
f_sect = F(SANS_B, 15)
f_foot = F(SANS, 10)
f_cert = F(SANS_B, 12)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def scene(draw, box, kind, bg, num, big=True):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=bg)
    bw, bh = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    import math
    def X(f):
        return x0 + int(bw * f)
    def Y(f):
        return y0 + int(bh * f)
    if kind == "containers":
        for i, c in enumerate([(200, 60, 40), (30, 90, 140), (220, 160, 30)]):
            draw.rectangle([X(0.05 + i * 0.31), Y(0.55), X(0.30 + i * 0.31), Y(0.88)], fill=c, outline=(255, 255, 255))
        draw.rectangle([X(0.05), Y(0.88), X(0.95), Y(0.94)], fill=(60, 60, 60))
    elif kind == "chartdown":
        pts = [(X(0.07), Y(0.20)), (X(0.25), Y(0.37)), (X(0.43), Y(0.32)), (X(0.61), Y(0.63)), (X(0.79), Y(0.70)), (X(0.93), Y(0.87))]
        draw.line(pts, fill=(255, 255, 255), width=max(2, bh // 30))
        for px, py in pts:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 0))
    elif kind == "rocket":
        draw.polygon([(cx, Y(0.08)), (cx + int(bw * 0.06), Y(0.34)), (cx - int(bw * 0.06), Y(0.34))], fill=(255, 255, 255))
        draw.rectangle([cx - int(bw * 0.06), Y(0.34), cx + int(bw * 0.06), Y(0.64)], fill=(220, 220, 220))
        draw.polygon([(cx - int(bw * 0.06), Y(0.64)), (cx - int(bw * 0.10), Y(0.78)), (cx - int(bw * 0.06), Y(0.72))], fill=(255, 120, 40))
        draw.polygon([(cx + int(bw * 0.06), Y(0.64)), (cx + int(bw * 0.10), Y(0.78)), (cx + int(bw * 0.06), Y(0.72))], fill=(255, 120, 40))
        draw.ellipse([cx - int(bw * 0.03), Y(0.76), cx + int(bw * 0.03), Y(0.96)], fill=(255, 180, 40))
        draw.ellipse([cx - int(bw * 0.14), Y(0.10), cx - int(bw * 0.06), Y(0.24)], fill=(255, 255, 200))
    elif kind == "city":
        for i, h in enumerate([0.45, 0.72, 0.55, 0.78, 0.42]):
            draw.rectangle([X(0.04 + i * 0.19), Y(1 - h), X(0.20 + i * 0.19), Y(0.95)], fill=(40, 40, 60), outline=(255, 255, 255))
    elif kind == "flame":
        draw.polygon([(cx, Y(0.08)), (cx + int(bw * 0.09), Y(0.40)), (cx + int(bw * 0.04), Y(0.40)), (cx + int(bw * 0.10), Y(0.66)), (cx - int(bw * 0.10), Y(0.66)), (cx - int(bw * 0.04), Y(0.40)), (cx - int(bw * 0.09), Y(0.40))], fill=(255, 140, 0))
        draw.ellipse([cx - int(bw * 0.05), Y(0.42), cx + int(bw * 0.05), Y(0.92)], fill=(255, 220, 0))
    elif kind == "store":
        draw.rectangle([X(0.07), Y(0.26), X(0.93), Y(0.92)], fill=(30, 90, 140), outline=(255, 255, 255), width=2)
        draw.rectangle([X(0.07), Y(0.26), X(0.93), Y(0.42)], fill=(255, 220, 0))
    elif kind == "mine":
        draw.rectangle([cx - int(bw * 0.11), Y(0.06), cx + int(bw * 0.11), Y(0.94)], fill=(30, 30, 30))
        for k in range(4):
            draw.line([cx - int(bw * 0.11), Y(0.18 + k * 0.20), cx + int(bw * 0.11), Y(0.18 + k * 0.20)], fill=(150, 120, 60), width=3)
        draw.ellipse([cx - int(bw * 0.03), Y(0.80), cx + int(bw * 0.03), Y(0.92)], fill=(255, 220, 0))
    elif kind == "islands":
        for ix, iy, r in [(0.23, 0.52, 0.09), (0.50, 0.62, 0.11), (0.76, 0.46, 0.07)]:
            draw.ellipse([X(ix - r), Y(iy - r * bh / bw), X(ix + r), Y(iy + r * bh / bw)], fill=(30, 140, 70))
        draw.line([X(0.05), Y(0.85), X(0.95), Y(0.85)], fill=(255, 255, 255), width=2)
    elif kind == "blast":
        for i in range(8):
            ang = i * math.pi / 4
            ex = cx + int(bw * 0.16 * math.cos(ang))
            ey = cy + int(bh * 0.32 * math.sin(ang))
            draw.line([cx, cy, ex, ey], fill=(255, 220, 0), width=4)
        draw.ellipse([cx - int(bw * 0.07), cy - int(bh * 0.15), cx + int(bw * 0.07), cy + int(bh * 0.15)], fill=(255, 120, 0))
    elif kind == "plane":
        draw.polygon([(X(0.10), cy), (X(0.87), cy - int(bh * 0.12)), (X(0.93), cy), (X(0.87), cy + int(bh * 0.12))], fill=(255, 255, 255))
        draw.polygon([(cx - int(bw * 0.03), cy - int(bh * 0.06)), (cx + int(bw * 0.10), cy - int(bh * 0.30)), (cx + int(bw * 0.14), cy - int(bh * 0.06))], fill=(220, 220, 220))
    elif kind == "balloon":
        draw.ellipse([cx - int(bw * 0.11), Y(0.06), cx + int(bw * 0.11), Y(0.55)], fill=(255, 120, 160), outline=(255, 255, 255), width=2)
        draw.line([cx, Y(0.55), cx, Y(0.92)], fill=(255, 255, 255), width=2)
    elif kind == "chartup":
        pts = [(X(0.07), Y(0.74)), (X(0.25), Y(0.60)), (X(0.43), Y(0.64)), (X(0.61), Y(0.37)), (X(0.79), Y(0.32)), (X(0.93), Y(0.15))]
        draw.line(pts, fill=(255, 255, 255), width=max(2, bh // 30))
        for px, py in pts:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 0))
    elif kind == "jet":
        draw.polygon([(X(0.08), cy + int(bh * 0.04)), (X(0.90), cy - int(bh * 0.10)), (X(0.96), cy + int(bh * 0.04)), (X(0.90), cy + int(bh * 0.18))], fill=(255, 255, 255))
    elif kind == "ticker":
        for i, h in enumerate([0.27, 0.47, 0.35, 0.59, 0.40, 0.64]):
            draw.rectangle([X(0.05 + i * 0.16), Y(0.95 - h), X(0.18 + i * 0.16), Y(0.95)], fill=(255, 220, 0))
    if big:
        tw = draw.textlength(num, font=f_bignum)
        draw.rectangle([x1 - tw - 18, y0 + 8, x1 - 8, y0 + 60], fill=(0, 0, 0))
        draw.text((x1 - tw - 13, y0 + 14), num, font=f_bignum, fill=(255, 255, 255))
    else:
        tw = draw.textlength(num, font=f_card_num)
        draw.rectangle([x1 - tw - 10, y0 + 4, x1 - 4, y0 + 24], fill=(0, 0, 0))
        draw.text((x1 - tw - 7, y0 + 6), num, font=f_card_num, fill=(255, 220, 0))


# --- DATA: 50 stories, all 25 November 2026. cert: C confirmed / R reported / CL claim ---
HEROES = [
    dict(num="20%", kind="containers", bg=(16, 42, 90), cert="C",
         head="TRUMP SLAPS NEW TARIFFS ON 14 PARTNERS",
         body="China 20%, up to 40% if the truce lapses. EU 15%; Vietnam 20%, India 17%, SE Asia 18%.",
         why="WHY IT MATTERS: Biggest US trade shock since the court ruling - prices move next."),
    dict(num="-6.16%", kind="chartdown", bg=(178, 34, 34), cert="C",
         head="KOSPI CRASHES 6.16% IN AI-CHIP SELLOFF",
         body="Ends 4,697.51, down 308.52. Samsung -9.9%, SK Hynix -11.1%. Sidecar halt at 09:08.",
         why="WHY IT MATTERS: One day erased the 24 Nov rebound - the AI rally is on trial."),
    dict(num="1ST", kind="rocket", bg=(20, 60, 90), cert="C",
         head="FIRST FOREIGN ASTRONAUT ON TIANGONG",
         body="Liftoff 08:18 Beijing. Pakistani pilot Muhammad Zeeshan Ali, 40, docks 3.5 hrs later.",
         why="WHY IT MATTERS: China's station goes international - Pakistan in orbit."),
]

CARDS = [
    dict(num="4 DEAD", kind="city", bg=(70, 30, 30), cert="C",
         head="ISRAEL KILLS HAMAS SECURITY CHIEF + FAMILY",
         body="Col. Abuelouf, 47, wife + 2 daughters die in a Shati strike. IDF confirms."),
    dict(num="31 DEAD", kind="flame", bg=(120, 40, 10), cert="C",
         head="FUEL TANKER BLAST TORCHES CAIRO RING ROAD",
         body="Tanker overturns in Warraq; fire hits 27 vehicles. 21 hurt, 39 ambulances."),
    dict(num="76 FREED", kind="store", bg=(16, 70, 110), cert="C",
         head="ALL 76 HOSTAGES FREED IN SUPERMARKET SIEGE",
         body="Troops storm the Exito store; 1 captor killed, 4 arrested. All 76 unharmed."),
    dict(num="9 DEAD", kind="mine", bg=(60, 45, 20), cert="C",
         head="9 DEAD, 17 TRAPPED IN FLOODED GOLD MINE",
         body="Illegal 100-m shaft floods near Pongkor, Bogor. 11 escape; search goes on."),
    dict(num="$740M", kind="islands", bg=(10, 90, 90), cert="C",
         head="AUSTRALIA SIGNS SECURITY TREATY WITH SOLOMONS",
         body="Canberra is 'defence partner of choice'; no foreign base. $740m over 10 years."),
    dict(num="9,500 LBS", kind="blast", bg=(90, 60, 10), cert="C",
         head="ARMY BLOWS UP 5 TONS OF TOXIC EXPLOSIVE",
         body="Entire US lead azide stockpile blown up in Iowa. EPA finds 0.0 lead in the air."),
    dict(num="90 DAYS", kind="plane", bg=(30, 60, 120), cert="C",
         head="ABREGO GARCIA LANDS IN SPAIN A FREE MAN",
         body="'I am leaving with my freedom,' he says in Madrid on a 90-day tourist visa."),
    dict(num="100TH", kind="balloon", bg=(140, 30, 70), cert="C",
         head="MACY'S PARADE POSTPONED - FIRST TIME IN 100 YEARS",
         body="Nor'easter gusts to 65 mph ground balloons. Parade moves to Saturday 28 Nov."),
    dict(num="+4.3%", kind="chartup", bg=(20, 100, 50), cert="C",
         head="US GDP REVISED UP TO 4.3% IN Q3",
         body="Growth beats forecasts; confidence at a near-2-year high. Core inflation 3.3%."),
    dict(num="-4.8%", kind="chartdown", bg=(140, 30, 30), cert="C",
         head="SELL-OFF SPREADS: TAIEX -4.8%, NIKKEI -2.8%",
         body="Chip fear sweeps Asia on Wall Street AI doubts. Foreigners sell Korean shares."),
    dict(num="10%", kind="jet", bg=(50, 50, 110), cert="C",
         head="US SLAPS 10% TARIFF ON BRAZILIAN JETS",
         body="Finished Embraer jets hit; higher duties on out-of-quota Brazilian sugar too."),
    dict(num="-0.25%", kind="ticker", bg=(40, 40, 40), cert="C",
         head="S&P 500 SLIPS 0.25% AS TARIFFS LAND",
         body="Stocks end lower on tariff news; traders brace for the public-comment window."),
]

ALSO = [
    ("C", "VIETNAM 20% TARIFF - 35% IF TALKS FAIL"),
    ("C", "INDIA 17% - RISES TO 25% IF TALKS FAIL"),
    ("C", "EU TARIFF CAPPED AT 15%"),
    ("C", "SINGAPORE LOWEST AT 10%"),
    ("C", "INDONESIA, MALAYSIA, THAILAND AT 18%"),
    ("C", "8-MONTH SECTION 301 PROBE COVERED 16 PARTNERS"),
    ("C", "USTR GREER: DUTIES FACE PUBLIC COMMENT FIRST"),
    ("R", "EXIT POLLS: 62% SAY TARIFFS HURT ECONOMY"),
    ("C", "MEXICO + NORWAY EXCLUDED - FOR NOW"),
    ("C", "SHENZHOU DOCKS 11:56 BEIJING, 3.5 HRS AFTER LIFTOFF"),
    ("C", "ALI STAYS 5-10 DAYS, RETURNS ON SHENZHOU-23"),
    ("C", "CHINA'S 18TH CREWED SPACEFLIGHT"),
    ("C", "CMDR TANG HONGBO MAKES 3RD TIANGONG VISIT"),
    ("C", "WU YI FLIES TO SPACE FOR FIRST TIME"),
    ("C", "GAZA: 2ND HAMAS SECURITY CHIEF KILLED IN 24 HRS"),
    ("C", "GAZA: KARAMA STRIKE KILLS 1 MORE"),
    ("C", "CAIRO: 39 AMBULANCES, 27 VEHICLES BURNED"),
    ("R", "CAIRO: CAUSE DISPUTED - CABLE FELL VS DRIVER ERROR"),
    ("C", "CARTAGENA FLIGHTS DIVERTED TO BARRANQUILLA"),
    ("C", "SIEGE LASTED 17-18 HOURS"),
    ("C", "SOLOMONS: $670M GRANTS + $70M LOANS"),
    ("C", "SOLOMONS: 2022 CHINA PACT SET TO LAPSE"),
    ("C", "IOWA: 68 BARRELS - ENTIRE NATIONAL STOCKPILE"),
    ("C", "IOWA: 20-MILE SHELTER ZONE LIFTED AFTER ALL-CLEAR"),
    ("C", "ABREGO GARCIA: WIFE JENNIFER AT HIS SIDE IN MADRID"),
    ("C", "ABREGO: LAWYER SAYS STAY IS TEMPORARY"),
    ("C", "MACY'S: GUSTS 50-65 MPH, BALLOONS GROUNDED OVER 34"),
    ("C", "MACY'S: MAYOR MAMDANI TO MISS PARADE AFTER FOOT SURGERY"),
    ("C", "MACY'S: PARADE ONLY EVER HALTED 1942-44, FOR WWII"),
    ("C", "US CONFIDENCE HIGHEST IN NEARLY 2 YEARS"),
    ("C", "KOSPI: SIDECAR HALTED TRADING AT 09:08"),
    ("C", "KOSPI: FOREIGNERS SOLD KRW 1.95TN NET"),
    ("C", "SAMSUNG -9.9% TO 170,700 WON"),
    ("C", "SK HYNIX -11.1% TO 1,030,000 WON"),
    ("C", "LIBYA: EASTERN FORCES VOW RESPONSE"),
]


def cert_chip(draw, x, y, cert):
    col = {"C": (20, 100, 50), "R": (184, 134, 11), "CL": (178, 34, 34)}[cert]
    draw.rectangle([x, y, x + 22, y + 16], fill=col)
    draw.text((x + 6, y + 2), cert, font=f_cert, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 14
    # --- masthead ---
    d.text((mx, 8), "THE WORLD IN ONE PAGE", font=f_title, fill=INK)
    d.text((mx, 60), "WEDNESDAY, NOVEMBER 25, 2026  |  50 STORIES  |  ALL EVENTS VERIFIED FOR THIS DAY", font=f_date, fill=RED)
    d.line([mx, 82, W - mx, 82], fill=RULE, width=2)
    # --- DATE CHECK, 2 lines ---
    d.rectangle([mx, 88, W - mx, 128], fill=(255, 250, 205), outline=RED, width=2)
    d.text((mx + 8, 91), "DATE CHECK - WEDNESDAY, 25 NOVEMBER 2026: EVERY STORY BELOW HAPPENED ON THIS DAY", font=f_dc1, fill=INK)
    d.text((mx + 8, 110), "LEFT OUT (NOT 25 NOV): Huawei verdict 24 Nov  -  PIF Tower strike 24 Nov  -  Sudan strikes 24 Nov  -  Nvidia CEO reinstated 23 Nov", font=f_dc2, fill=(120, 20, 20))
    # --- heroes ---
    hy, hh, hw, gap = 136, 288, 326, 8
    for i, h in enumerate(HEROES):
        x0 = mx + i * (hw + gap)
        x1 = x0 + hw
        d.rectangle([x0, hy, x1, hy + hh], outline=INK, width=2)
        scene(d, (x0 + 2, hy + 2, x1 - 2, hy + 152), h["kind"], h["bg"], h["num"])
        cert_chip(d, x0 + 8, hy + 156, h["cert"])
        for j, ln in enumerate(wrap(d, h["head"], f_hero_head, hw - 16)[:2]):
            d.text((x0 + 8, hy + 176 + j * 21), ln, font=f_hero_head, fill=INK)
        for j, ln in enumerate(wrap(d, h["body"], f_hero_body, hw - 16)[:2]):
            d.text((x0 + 8, hy + 222 + j * 15), ln, font=f_hero_body, fill=(40, 40, 40))
        wy = hy + hh - 34
        d.line([x0 + 8, wy - 4, x1 - 8, wy - 4], fill=RULE, width=1)
        for j, ln in enumerate(wrap(d, h["why"], f_hero_why, hw - 16)[:2]):
            d.text((x0 + 8, wy + j * 14), ln, font=f_hero_why, fill=RED)
    # --- cards ---
    d.text((mx, 432), "TOP STORIES", font=f_sect, fill=INK)
    d.line([mx, 452, W - mx, 452], fill=RULE, width=2)
    cy, ch, cw, cg = 458, 100, 244, 8
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        x0 = mx + col * (cw + cg)
        y0 = cy + r * (ch + cg)
        x1 = x0 + cw
        d.rectangle([x0, y0, x1, y0 + ch], outline=INK, width=1, fill=(255, 255, 255))
        scene(d, (x0 + 1, y0 + 1, x1 - 1, y0 + 46), c["kind"], c["bg"], c["num"], big=False)
        cert_chip(d, x0 + 5, y0 + 50, c["cert"])
        lines = wrap(d, c["head"], f_card_head, cw - 34)
        for j, ln in enumerate(lines[:2]):
            d.text((x0 + 30, y0 + 49 + j * 14), ln, font=f_card_head, fill=INK)
        bl = wrap(d, c["body"], f_card_body, cw - 12)
        for j, ln in enumerate(bl[:2]):
            d.text((x0 + 6, y0 + 77 + j * 11), ln, font=f_card_body, fill=(50, 50, 50))
    # --- ALSO ---
    ay = 780
    d.text((mx, ay), "ALSO ON 25 NOVEMBER - 35 MORE", font=f_sect, fill=INK)
    d.line([mx, ay + 20, W - mx, ay + 20], fill=RULE, width=2)
    colw = 198
    for i, (cert, txt) in enumerate(ALSO):
        r, col = divmod(i, 5)
        x0 = mx + col * colw
        y0 = ay + 26 + r * 24
        cert_chip(d, x0, y0, cert)
        for j, ln in enumerate(wrap(d, txt, f_also, colw - 28)[:2]):
            d.text((x0 + 26, y0 + 2 + j * 11), ln, font=f_also, fill=INK)
    # --- footer ---
    fy = 980
    d.line([mx, fy, W - mx, fy], fill=RULE, width=2)
    d.text((mx, fy + 6), "Sources: Reuters - AP - BBC - CNN - Xinhua - Korea Exchange - pm.gov.au - DFAT - WSJ - Le Monde - Al Jazeera.", font=f_foot, fill=GREY)
    d.text((mx, fy + 20), "C = confirmed by officials or primary sources  |  R = reported, not yet confirmed  |  CL = claim by one side only.  50 stories, all 25 November 2026.", font=f_foot, fill=GREY)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
