"""Original article graphics, drawn as inline SVG in the site's dusk palette.
Every function returns a <figure>. Text sizes stay at 24+ in an 800-wide box so they read on phones."""
import math

INK, SUN, PINK, BG, MUTED, GOOD = "#f7effd", "#ffc35a", "#ff4fa3", "#120824", "#d9c8ea", "#5fe6a8"
D = "Anton,'Arial Narrow',Impact,sans-serif"
L = "'Barlow Condensed','Arial Narrow',Arial,sans-serif"


def t(x, y, s, size=30, fill=INK, anchor="middle", font=D, extra=""):
    w = ' font-weight="700" letter-spacing="1.5"' if font == L else ' letter-spacing="1"'
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{s}</text>'


def panel(x, y, w, h, dashed=False):
    d = ' stroke-dasharray="10 8"' if dashed else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{BG}" fill-opacity=".6" stroke="#ffffff" stroke-opacity=".28" stroke-width="2"{d}/>'


def star(cx, cy, r, solid=True):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    fill = SUN if solid else "none"
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{SUN}" stroke-width="4" stroke-linejoin="round"/>'


def fig(body, label, caption=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (
        f'<figure class="art"><svg viewBox="0 0 800 400" role="img" aria-label="{label}"><defs>'
        '<linearGradient id="aSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#160a33"/><stop offset=".55" stop-color="#3a1268"/><stop offset="1" stop-color="#8f2283"/></linearGradient>'
        '<linearGradient id="aBar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff4fa3"/><stop offset="1" stop-color="#ff8f3f"/></linearGradient>'
        '<linearGradient id="aNum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/><stop offset=".55" stop-color="#ffb14a"/><stop offset="1" stop-color="#ff5fa2"/></linearGradient>'
        f'</defs><rect width="800" height="400" rx="18" fill="url(#aSky)"/>{body}</svg>{cap}</figure>'
    )


def bars(title, rows, unit_px, label, caption):
    """rows: (name, value or None, value_text)"""
    out = t(400, 62, title, 34)
    for i, (name, val, txt) in enumerate(rows):
        y = 110 + i * 88
        out += t(40, y + 40, name, 32, anchor="start")
        if val is None:
            out += f'<rect x="200" y="{y}" width="480" height="56" rx="10" fill="none" stroke="{SUN}" stroke-width="3" stroke-dasharray="12 8"/>'
            out += t(440, y + 39, txt, 28, SUN, font=L)
        else:
            w = val * unit_px
            out += f'<rect x="200" y="{y}" width="{w:.0f}" height="56" rx="10" fill="url(#aBar)"/>'
            out += t(200 + w + 14, y + 40, txt, 32, SUN, anchor="start")
    return fig(out, label, caption)


def pc_gap():
    return bars("MONTHS FROM CONSOLE LAUNCH TO PC", [("GTA V", 19, "19"), ("RDR 2", 12, "12"), ("GTA VI", None, "NOT ANNOUNCED")], 480 / 19,
                "Bar chart: GTA V took 19 months to reach PC, Red Dead Redemption 2 took 12, GTA VI is not announced",
                "GTA V: September 2013 on console, April 2015 on PC. Red Dead Redemption 2: October 2018 on console, November 2019 on PC.")


def length_chart():
    return bars("MAIN STORY LENGTH IN HOURS", [("GTA V", 32, "ABOUT 32"), ("RDR 2", 50, "ABOUT 50"), ("GTA VI", 80, "ABOUT 80")], 4.6,
                "Bar chart: GTA V about 32 hours, Red Dead Redemption 2 about 50 hours, GTA VI about 80 hours",
                "GTA VI figure: one Rockstar developer's playthrough. GTA V and Red Dead Redemption 2: typical player-reported main-story times.")


def online_status():
    b = t(400, 62, "WHAT YOU GET AT LAUNCH", 34)
    b += panel(40, 100, 340, 250) + t(210, 150, "NOVEMBER 19", 28, SUN, font=L) + t(210, 222, "STORY MODE", 42)
    b += f'<circle cx="118" cy="290" r="18" fill="{GOOD}"/><path d="M109 290l7 7 12-14" fill="none" stroke="{BG}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' + t(146, 300, "CONFIRMED", 28, GOOD, anchor="start", font=L)
    b += panel(420, 100, 340, 250, dashed=True) + t(590, 150, "ONLINE MODE", 28, SUN, font=L) + t(590, 222, "NO DATE YET", 42) + t(590, 300, "NOT ANNOUNCED", 28, MUTED, font=L)
    return fig(b, "At launch on November 19: story mode confirmed, online mode has no date yet")


def fps():
    b = t(400, 62, "GTA VI PERFORMANCE AT LAUNCH", 34)
    b += f'<text x="215" y="235" font-family="{D}" font-size="170" fill="url(#aNum)" text-anchor="middle">30</text>' + t(215, 280, "FPS, ALL CONSOLES", 26, font=L)
    b += f'<text x="570" y="220" font-family="{D}" font-size="110" fill="url(#aNum)" text-anchor="middle">1440p</text>' + t(570, 280, "PS5 + PRO RENDER", 26, font=L)
    b += panel(140, 312, 520, 62, dashed=True) + t(400, 353, "NO 60 FPS MODE, EVEN ON PS5 PRO", 28, SUN, font=L)
    return fig(b, "GTA VI runs at 30 frames per second on every console, renders internally at 1440p on PS5 and PS5 Pro, and has no 60 fps mode")


def reviews_cal():
    b = t(400, 62, "REVIEW TIMING", 34)
    b += f'<rect x="110" y="100" width="260" height="270" rx="14" fill="{BG}" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>' + t(240, 146, "NOVEMBER", 28, SUN, font=L)
    b += f'<text x="240" y="268" font-family="{D}" font-size="120" fill="url(#aNum)" text-anchor="middle">18</text>' + t(240, 322, "REVIEWS LIVE", 25, font=L) + t(240, 354, "HAPPENED", 26, GOOD, font=L)
    b += f'<rect x="430" y="100" width="260" height="270" rx="14" fill="{BG}" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>' + t(560, 146, "NOVEMBER", 28, SUN, font=L)
    b += f'<text x="560" y="268" font-family="{D}" font-size="120" fill="url(#aNum)" text-anchor="middle">19</text>' + t(560, 322, "GAME UNLOCKS", 25, font=L) + t(560, 354, "CONFIRMED", 26, GOOD, font=L)
    return fig(b, "Calendar: reviews went live on November 18; the game unlocks at local midnight on November 19")


def radio():
    st = [("FLASH FM", "POP"), ("COCOTEO FM", "MODERN LATIN"), ("BACK COUNTRY RADIO", "COUNTRY"),
          ("AFROBANK FM", "AFRICAN MUSIC"), ("THE CHAMBER 106.6", "METAL"), ("DIRTY SOUTH CLASSICS", "SOUTHERN RAP")]
    b = t(400, 62, "SIX STATIONS REVEALED SO FAR", 34)
    for i, (n, g) in enumerate(st):
        x, y = 40 + (i % 2) * 370, 96 + (i // 2) * 98
        b += panel(x, y, 350, 86) + t(x + 20, y + 38, n, 24, anchor="start") + t(x + 20, y + 70, g, 24, SUN, anchor="start", font=L)
    return fig(b, "The six GTA VI radio stations revealed so far and their genres")


def map_size():
    b = t(400, 62, "HOW BIG IS LEONIDA?", 34)
    base = 330
    def sq(x, side, grad):
        f = "url(#aBar)" if grad else "none"
        s = "" if grad else f' stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"'
        return f'<rect x="{x}" y="{base - side}" width="{side}" height="{side}" rx="8" fill="{f}"{s}/>'
    b += sq(40, 100, False) + t(90, 370, "RDR 2", 24, font=L) + sq(170, 173, True) + t(256, 370, "GTA VI · 3×", 24, SUN, font=L)
    b += f'<line x1="372" y1="100" x2="372" y2="375" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>'
    b += sq(430, 80, False) + t(470, 370, "LOS SANTOS", 24, font=L) + sq(620, 113, True) + t(676, 370, "VICE CITY · 2×", 24, SUN, font=L)
    b += t(190, 112, "WHOLE MAP", 24, MUTED, font=L) + t(580, 112, "MAIN CITY", 24, MUTED, font=L)
    return fig(b, "Size comparison: the GTA VI map is about three times Red Dead Redemption 2's; Vice City is about twice Los Santos",
               "Squares are drawn to scale by area, using the sizes reported from preview events.")


def cast():
    groups = [("THE LEADS", ["JASON DUVAL", "LUCIA CAMINOS"]), ("LEONIDA KEYS", ["CAL HAMPTON", "BRIAN HEDER"]),
              ("VICE CITY MUSIC", ["BOOBIE IKE", "DRE'QUAN PRIEST", "REAL DIMEZ"]), ("THE HEIST PLANNER", ["RAUL BAUTISTA"])]
    b = t(400, 58, "WHO'S WHO IN GTA VI", 34)
    for i, (h, names) in enumerate(groups):
        x, y = 40 + (i % 2) * 370, 84 + (i // 2) * 152
        b += panel(x, y, 350, 140) + t(x + 20, y + 34, h, 24, SUN, anchor="start", font=L)
        for j, n in enumerate(names):
            b += t(x + 20, y + 68 + j * 31, n, 27, anchor="start")
    return fig(b, "The main GTA VI characters grouped by where they fit in the story")


def platforms():
    cols = [("PLAYS GTA VI", GOOD, ["PS5 / PS5 PRO", "SERIES X", "SERIES S", "XBOX ONE*"]),
            ("NOT AT LAUNCH", PINK, ["PS4", "PC", "SWITCH 2"])]
    b = t(400, 62, "WHERE YOU CAN PLAY", 34)
    for i, (h, c, names) in enumerate(cols):
        x = 40 + i * 370
        b += panel(x, 96, 350, 268, dashed=(i == 1)) + t(x + 24, 140, h, 28, c, anchor="start", font=L)
        for j, n in enumerate(names):
            y = 190 + j * 52
            mark = (f'<path d="M{x + 26} {y - 10}l8 8 14-17" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' if i == 0
                    else f'<path d="M{x + 28} {y - 20}l18 18m0-18l-18 18" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')
            b += mark + t(x + 66, y, n, 32, anchor="start")
    b += t(400, 392, "* STREAMING THROUGH XBOX CLOUD GAMING", 20, MUTED, font=L)
    return fig(b, "GTA VI plays on PS5, PS5 Pro, Xbox Series X and Series S, and streams to Xbox One through the cloud. It is not on PS4, PC or Switch 2 at launch")


def wanted():
    b = t(400, 62, "THE WANTED LEVEL", 34)
    for i in range(6):
        b += star(215 + i * 74, 138, 30, True)
    b += t(400, 208, "SOLID: POLICE KNOW WHO YOU ARE", 28, font=L)
    for i in range(6):
        b += star(215 + i * 74, 282, 30, False)
    b += t(400, 352, "HOLLOW: THEY KNOW THE CRIME, NOT WHO", 28, font=L)
    return fig(b, "Six solid stars mean police have identified you; hollow stars mean they know a crime happened but not who did it")


def cloud():
    b = t(400, 62, "GTA VI ON XBOX ONE", 34)
    b += panel(40, 110, 230, 240) + t(155, 165, "YOUR XBOX ONE", 24, SUN, font=L)
    b += f'<rect x="85" y="200" width="140" height="60" rx="10" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="200" cy="230" r="7" fill="{INK}"/>' + t(155, 310, "STREAMS IT", 28, font=L)
    b += f'<path d="M290 230 H500" stroke="#ff6fa0" stroke-width="6" stroke-dasharray="14 10" stroke-linecap="round"/><path d="M495 215 L515 230 L495 245" fill="none" stroke="#ff8f3f" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    b += t(395, 205, "INTERNET", 24, MUTED, font=L)
    b += f'<path d="M560 255 a40 40 0 0 1 10 -78 a55 55 0 0 1 104 -12 a42 42 0 0 1 56 40 a36 36 0 0 1 -6 50 Z" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b += t(640, 310, "MICROSOFT SERVERS", 22, font=L) + t(640, 345, "RUN THE GAME", 22, SUN, font=L)
    return fig(b, "Diagram: an Xbox One streams GTA VI over the internet from Microsoft's servers, which run the game")


def preload_bar():
    b = t(400, 62, "PRELOAD IS OPEN", 34)
    b += f'<rect x="80" y="120" width="640" height="56" rx="28" fill="#120824" stroke="#ffffff" stroke-opacity=".3" stroke-width="2"/><rect x="86" y="126" width="420" height="44" rx="22" fill="url(#aBar)"/>'
    b += f'<text x="400" y="290" font-family="{D}" font-size="110" fill="url(#aNum)" text-anchor="middle">212 GB</text>'
    b += t(400, 345, "THE MOST THE GAME NEEDS, BEFORE THE DAY-ONE PATCH", 22, MUTED, font=L)
    return fig(b, "Progress bar for the GTA VI preload, with the 212 GB maximum download size")


def cheats_check():
    b = t(400, 62, "LEAKED GTA 6 CHEATS?", 34)
    b += panel(40, 100, 340, 250) + t(210, 150, "VIRAL LISTS", 28, SUN, font=L)
    b += f'<text x="210" y="262" font-family="{D}" font-size="100" fill="{INK}" text-anchor="middle">GTA V</text>' + t(210, 318, "CODES FROM 2013", 26, MUTED, font=L)
    b += f'<rect x="420" y="100" width="340" height="250" rx="14" fill="#120824" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>' + t(590, 150, "CONFIRMED IN GTA VI", 22, SUN, font=L)
    b += f'<text x="590" y="275" font-family="{D}" font-size="130" fill="url(#aNum)" text-anchor="middle">0</text>' + t(590, 318, "SO FAR", 26, MUTED, font=L)
    return fig(b, "Comparison: viral leaked cheat lists are GTA V codes; zero cheats are confirmed for GTA VI")


def nz_first():
    b = t(400, 62, "WHO PLAYS GTA VI FIRST", 34)
    rows = [("NEW ZEALAND", "NOV 18, 11:00 UTC", 600), ("SYDNEY", "2 HOURS LATER", 520), ("LONDON", "13 HOURS LATER", 300), ("NEW YORK", "18 HOURS LATER", 170), ("LOS ANGELES", "21 HOURS LATER", 110)]
    for i, (n, w, px) in enumerate(rows):
        y = 100 + i * 56
        fill = "url(#aBar)" if i == 0 else "#ffffff"
        op = "1" if i == 0 else ".25"
        b += t(40, y + 32, n, 24, INK if i == 0 else MUTED, anchor="start", font=L)
        b += f'<rect x="330" y="{y + 8}" width="{px * 0.3:.0f}" height="34" rx="17" fill="{fill}" fill-opacity="{op}"/>'
        b += t(770, y + 32, w, 22, SUN if i == 0 else MUTED, anchor="end", font=L)
    return fig(b, "Chart: GTA VI unlocked first in New Zealand at 11:00 UTC on November 18, hours ahead of Australia, the UK and the US")


def metascore():
    b = t(400, 62, "WHAT CRITICS SAY", 34)
    b += f'<rect x="60" y="100" width="300" height="270" rx="14" fill="{BG}" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>'
    b += f'<text x="210" y="265" font-family="{D}" font-size="170" fill="url(#aNum)" text-anchor="middle">99</text>' + t(210, 310, "METASCORE, PS5", 26, font=L) + t(210, 345, "98 REVIEWS, EARLY", 24, MUTED, font=L)
    b += panel(400, 100, 340, 125) + t(570, 148, "PRAISED", 26, GOOD, font=L) + t(570, 196, "WORLD · DRIVING · STORY", 22, font=L)
    b += panel(400, 245, 340, 125) + t(570, 293, "CRITICISED", 26, SUN, font=L) + t(570, 341, "CONTROLS · 30 FPS · GUNS", 22, font=L)
    return fig(b, "GTA VI has a 99 Metascore on PS5 from an early sample of 98 reviews; critics praise the world, driving and story and criticise controls, the 30 fps cap and gunplay")


def xbox_fps():
    b = t(400, 62, "GTA VI ON XBOX, TESTED", 34)
    b += panel(40, 96, 345, 278) + t(212, 140, "SERIES X", 30, SUN, font=L)
    b += f'<text x="212" y="238" font-family="{D}" font-size="96" fill="url(#aNum)" text-anchor="middle">1440p</text>'
    b += t(212, 290, "MOSTLY HOLDS 30 FPS", 25, font=L) + t(212, 332, "CLOSE TO BASE PS5", 24, GOOD, font=L)
    b += f'<rect x="415" y="96" width="345" height="278" rx="14" fill="{BG}" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>' + t(587, 140, "SERIES S", 30, SUN, font=L)
    b += f'<text x="587" y="238" font-family="{D}" font-size="96" fill="url(#aNum)" text-anchor="middle">720p</text>'
    b += t(587, 290, "OFTEN 25 TO 30 FPS", 25, font=L) + t(587, 332, "AROUND 20 AT WORST", 24, PINK, font=L)
    return fig(b, "Digital Foundry's Xbox results: Series X renders at about 1440p and mostly holds 30 fps; Series S renders at 720p, often runs at 25 to 30 fps and drops to about 20 at worst")


def cheats_real():
    b = t(400, 62, "GTA VI CHEATS ARE REAL", 34)
    b += f'<rect x="40" y="96" width="300" height="278" rx="14" fill="{BG}" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>'
    b += f'<text x="190" y="252" font-family="{D}" font-size="150" fill="url(#aNum)" text-anchor="middle">61</text>' + t(190, 300, "CHEATS IN TOTAL", 25, font=L) + t(190, 336, "PER GUIDES", 22, MUTED, font=L)
    steps = [("1", "PRESS UP: PHONE OUT"), ("2", "HOLD L1 + R1 (LB + RB)"), ("3", "ENTER THE D-PAD CODE")]
    for i, (n, s) in enumerate(steps):
        y = 96 + i * 72
        b += panel(370, y, 390, 60) + t(400, y + 41, n, 30, SUN) + t(425, y + 40, s, 23, anchor="start", font=L)
    b += panel(370, 312, 390, 62, dashed=True) + t(565, 352, "UNLOCK: BEAT THE STORY", 23, SUN, font=L)
    return fig(b, "GTA VI has 61 cheats. Press Up to take out the phone, hold L1 and R1 (LB and RB on Xbox), then enter a D-pad code. Cheats unlock after the main story")


def trophies():
    b = t(400, 62, "THE GTA VI TROPHY LIST", 34)
    b += f'<rect x="40" y="96" width="300" height="278" rx="14" fill="{BG}" fill-opacity=".6" stroke="url(#aBar)" stroke-width="4"/>'
    b += f'<text x="190" y="252" font-family="{D}" font-size="150" fill="url(#aNum)" text-anchor="middle">55</text>' + t(190, 300, "TROPHIES IN TOTAL", 25, font=L) + t(190, 336, "1,000G ON XBOX", 22, MUTED, font=L)
    tiers = [("PLATINUM", "1", INK), ("GOLD", "2", SUN), ("SILVER", "6", MUTED), ("BRONZE", "46", "#ff8f3f")]
    for i, (name, n, col) in enumerate(tiers):
        y = 96 + i * 52
        b += panel(370, y, 390, 44) + t(395, y + 31, name, 23, col, anchor="start", font=L) + t(735, y + 32, n, 28, col, anchor="end")
    b += panel(370, 312, 390, 62, dashed=True) + t(565, 352, "PLATINUM NEEDS 100%", 23, SUN, font=L)
    return fig(b, "GTA VI has 55 trophies: 1 platinum, 2 gold, 6 silver and 46 bronze, worth 1,000 Gamerscore on Xbox. The platinum needs 100% completion")


def sales_estimate():
    b = t(400, 62, "COPIES SOLD BY LAUNCH, ESTIMATED", 34)
    rows = [("GTA V", 11.2, "11.2M", "FIRST 24 HOURS, 2013"), ("GTA VI", 19.1, "19.1M", "SENSOR TOWER ESTIMATE")]
    for i, (name, val, txt, note) in enumerate(rows):
        y = 112 + i * 120
        w = val * 22
        b += t(40, y + 40, name, 32, anchor="start")
        b += f'<rect x="200" y="{y}" width="{w:.0f}" height="56" rx="10" fill="url(#aBar)"/>'
        b += t(200 + w + 14, y + 41, txt, 32, SUN, anchor="start")
        b += t(200, y + 88, note, 22, MUTED, anchor="start", font=L)
    b += t(400, 376, "NO OFFICIAL GTA VI NUMBER YET", 24, PINK, font=L)
    return fig(b, "GTA V sold 11.2 million copies in its first 24 hours. Sensor Tower estimates GTA VI sold about 19.1 million by the morning of launch day. There is no official GTA VI figure yet")

def launch_bugs():
    b = t(400, 62, "GTA VI LAUNCH WEEK: BUG CHECK", 34)
    cols = [("PLAYER CLIPS", "LOTS", ["CLIPPING AND", "MAP FALLS"]),
            ("PSN OUTAGES", "2", ["NOV 18 AND", "NOV 19"]),
            ("PATCH NOTES", "NONE", ["NO FIX", "ANNOUNCED YET"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 270) + t(cx, 148, h, 26, SUN, font=L)
        b += f'<text x="{cx}" y="262" font-family="{D}" font-size="{96 if len(big) < 3 else 80}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 314 + j * 30, line, 22, MUTED, font=L)
    return fig(b, "Launch-week status: many player clips of bugs, two PlayStation Network outages on November 18 and 19, and no Rockstar patch notes or fix announcement yet")


def sales_official():
    b = t(400, 62, "DAY-ONE SALES, TAKE-TWO FIGURES", 34)
    rows = [("GTA V", 0.8, "$0.8B", "FIRST DAY, SEPTEMBER 2013"), ("GTA VI", 3.79, "$3.79B", "TO END OF NOVEMBER 19, 2026")]
    for i, (name, val, txt, note) in enumerate(rows):
        y = 112 + i * 120
        w = val * 105
        b += t(40, y + 40, name, 32, anchor="start")
        b += f'<rect x="200" y="{y}" width="{w:.0f}" height="56" rx="10" fill="url(#aBar)"/>'
        b += t(200 + w + 14, y + 41, txt, 32, SUN, anchor="start")
        b += t(200, y + 88, note, 22, MUTED, anchor="start", font=L)
    b += t(400, 376, "PLUS 32.5 MILLION COPIES SOLD BEFORE RELEASE", 24, PINK, font=L)
    return fig(b, "Take-Two says GTA VI made $3.79 billion in retail sales on day one, about five times GTA V's roughly $800 million first day in 2013, and sold 32.5 million copies before release")


def easter_eggs():
    b = t(400, 62, "LAUNCH-WEEK EASTER EGGS", 34)
    cols = [("FAST & FURIOUS", "CAR", ["'95 ECLIPSE,", "VESPUCCI ISLE"], "2 OUTLETS"),
            ("DEXTER", "FLAT", ["APARTMENT ON", "WASHINGTON IS."], "REPORTED"),
            ("TOWER NEST", "EGG", ["THROW ONE FOR", "A CUTSCENE"], "PLAYER CLIP")]
    for i, (h, big, sub, tag) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 96, 224, 284) + t(cx, 140, h, 22 if len(h) > 12 else 24, SUN, font=L)
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="84" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 290 + j * 28, line, 20, MUTED, font=L)
        b += t(cx, 360, tag, 20, GOOD if tag == "2 OUTLETS" else PINK, font=L)
    return fig(b, "Three launch-week GTA VI easter eggs: a Fast and Furious 1995 Eclipse on Vespucci Island, reported by two outlets; a Dexter-style apartment on Washington Island, reported; and a nest of eggs on a tower that triggers a cutscene, from a player clip")


def dev_notes():
    b = t(400, 62, "FROM ROCKSTAR'S DEVELOPER NOTES", 34)
    cols = [("NPC ROUTINES", "1,000", ["ACTIVITY", "ANIMATION SETS"]),
            ("ONE DOOR", "MONTHS", ["ON LUCIA'S", "HIP DOOR PUSH"]),
            ("THE ASK", "NO", ["GUIDES OR", "CHECKLISTS"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 270) + t(cx, 146, h, 24, SUN, font=L)
        size = 84 if len(big) <= 3 else 62
        b += f'<text x="{cx}" y="250" font-family="{D}" font-size="{size}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 306 + j * 30, line, 22, MUTED, font=L)
    return fig(b, "From Rockstar's GTA VI developer notes: about 1,000 activity animation sets for background characters, months of work on Lucia pushing a door open with her hip, and a hope that players set aside guides and checklists")


def first_patch():
    b = t(400, 62, "FIRST POST-LAUNCH PATCH: 01.002.002", 34)
    cols = [("PS5 SIZE", "604", ["MB, IN THREE", "ROLLOUT WAVES"]),
            ("XBOX SIZE", "1.6", ["GB, SERIES X|S", "VERSION 1.0.2.2"]),
            ("PATCH NOTES", "7", ["FIXES, NOTES", "POSTED NOV 23"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 270) + t(cx, 148, h, 23, SUN, font=L)
        b += f'<text x="{cx}" y="262" font-family="{D}" font-size="{96 if len(big) < 4 else 80}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 314 + j * 30, line, 22, MUTED, font=L)
    return fig(b, "GTA VI's first post-launch patch, 01.002.002, released November 23: about 604 MB on PS5 in three rollout waves, about 1.6 GB on Xbox Series X|S as version 1.0.2.2, with Rockstar's notes listing seven fixes")


def patch_notes():
    b = t(400, 58, "PATCH 01.002.002: ROCKSTAR'S NOTES", 32)
    b += panel(40, 86, 250, 290)
    b += f'<text x="165" y="250" font-family="{D}" font-size="150" fill="url(#aNum)" text-anchor="middle">7</text>'
    b += t(165, 300, "FIXES LISTED", 26, SUN, font=L)
    b += t(165, 340, "NO FPS CHANGES", 22, PINK, font=L)
    b += panel(310, 86, 450, 290)
    fixes = ["CRASHES", "WEATHER STUCK", "AUTOSAVE", "STORY PHONE CALLS", "WANTED LEVEL", "GYM DEADLIFT BAR", "PARTNER BAG HANDOVER"]
    for i, f in enumerate(fixes):
        y = 128 + i * 36
        b += f'<circle cx="344" cy="{y - 8}" r="7" fill="{GOOD}"/>' + t(364, y, f, 24, INK, anchor="start", font=L)
    return fig(b, "Rockstar's notes for GTA VI update 01.002.002 list seven fixes: crashes, weather that stopped changing, autosave, story phone calls, wanted levels that could not be lost, the gym deadlift bar and partners not handing over bags. No frame rate or performance changes are listed")


def side_secrets():
    b = t(400, 62, "THREE SIDE SECRETS TO FIND", 34)
    cols = [("OUT AT SEA", "DOG", ["COOL DOG'S", "JET SKI RESCUE"], "OUTLET TESTED"),
            ("PORT GELLHORN", "3", ["MISSING PERSONS", "TO TRACK DOWN"], "OUTLET TESTED"),
            ("BELVILLE", "SIM?", ["A GARAGE FULL", "OF RED STRING"], "PLAYER POST")]
    for i, (h, big, sub, tag) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 96, 224, 284) + t(cx, 140, h, 24 if len(h) < 12 else 20, SUN, font=L)
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="{96 if len(big) < 4 else 80}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 290 + j * 28, line, 20, MUTED, font=L)
        b += t(cx, 360, tag, 18, GOOD if "TESTED" in tag else PINK, font=L)
    return fig(b, "Three GTA VI side secrets: Cool Dog, who rescues you on a jet ski if you drift far out to sea, tested by GamesRadar; three missing persons to find around Port Gellhorn, tested by GamesRadar; and a Belville garage covered in simulation-theory notes, from a player post")


def playstation_record():
    b = t(400, 62, "PLAYSTATION'S BIGGEST LAUNCH", 34)
    cols = [("UNIQUE PLAYERS", "39M+", ["ON PS5 IN", "FOUR DAYS"]),
            ("HOURS PLAYED", "683M", ["ACROSS ALL", "PS5 PLAYERS"]),
            ("PER PLAYER", "17.4", ["HOURS ON", "AVERAGE"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 96, 224, 250) + t(cx, 140, h, 20, SUN, font=L)
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="80" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 290 + j * 28, line, 20, MUTED, font=L)
    b += t(400, 378, "SONY FIGURES, NOVEMBER 19 TO 22, PS5 ONLY", 22, PINK, font=L)
    return fig(b, "Sony says more than 39 million unique players played GTA VI on PS5 from November 19 to 22, for a total of 683 million hours, or 17.4 hours each on average. The figures cover PS5 only")


def vice_portal():
    b = t(400, 62, "THE SECRET VICE CITY PORTAL", 34)
    cols = [("THE PUZZLE", "12", ["LPL POWER", "SUBSTATIONS"], "NO FAST TRAVEL"),
            ("THE CLUE", "1986", ["SPELLS AN OLD", "VICE CITY CHEAT"], "FOUND NOV 23"),
            ("THE TRIP", "2002", ["A PS2-STYLE", "VICE CITY SCENE"], "PLAYER VIDEO")]
    for i, (h, big, sub, tag) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 96, 224, 284) + t(cx, 140, h, 22, SUN, font=L)
        b += f'<ellipse cx="{cx}" cy="216" rx="92" ry="54" fill="none" stroke="{PINK}" stroke-opacity=".35" stroke-width="6"/>'
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="{84 if len(big) < 3 else 64}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 290 + j * 28, line, 20, MUTED, font=L)
        b += t(cx, 360, tag, 18, PINK, font=L)
    return fig(b, "GTA VI's secret Vice City portal: a puzzle across 12 LPL power substations with no fast travel, a clue that spells a cheat from the 1986-set Vice City, and a trip to a PS2-style 2002 Vice City scene, shown so far in one player's video from November 23")


def trading_cards():
    b = t(400, 62, "GTA VI TRADING CARDS, FOR REAL", 34)
    cols = [("EACH BOX", "16", ["FOUR PACKS OF", "FOUR CARDS"]),
            ("RAREST", "1/1", ["GOLD LEGEND", "PARALLEL"]),
            ("OUT", "DEC 18", ["EXPECTED · BOXES", "$250 TO $300"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 96, 224, 270)
        b += f'<rect x="{cx - 46}" y="162" width="92" height="122" rx="8" fill="none" stroke="{SUN}" stroke-opacity=".35" stroke-width="3" transform="rotate(-8 {cx} 223)"/>'
        b += t(cx, 140, h, 22, SUN, font=L)
        size = 84 if len(big) <= 3 else 60
        b += f'<text x="{cx}" y="250" font-family="{D}" font-size="{size}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 306 + j * 28, line, 20, MUTED, font=L)
    b += t(400, 390, "PANINI AMERICA WITH ROCKSTAR GAMES · PRE-ORDERS OPEN", 18, PINK, font=L)
    return fig(b, "Panini's GTA VI Sports Trading Card Collection: four packs of four cards per box, numbered parallels down to a one-of-one Gold Legend, pre-orders open since December 4 at about $250 to $300 a box, with boxes expected on December 18, 2026")


def hidden_hats():
    b = t(400, 62, "TWO HATS WORTH HUNTING", 34)
    cols = [("LUMMOX COUNTY", "J+L", ["A HIDDEN BLOCK,", "TWO PLUMBER CAPS"], "KOTAKU CONFIRMED", PINK),
            ("PORT GELLHORN", "$35", ["A COWBOY HAT", "AT A YARD SALE"], "CHAPTER 2", SUN)]
    for i, (h, big, sub, tag, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 284) + t(cx, 140, h, 24, SUN, font=L)
        if i == 0:
            b += f'<rect x="{cx - 52}" y="160" width="104" height="104" rx="10" fill="none" stroke="{SUN}" stroke-opacity=".35" stroke-width="4"/>'
        else:
            b += f'<path d="M{cx - 110} 236 Q{cx} 270 {cx + 110} 236 M{cx - 50} 236 Q{cx - 46} 168 {cx} 176 Q{cx + 46} 168 {cx + 50} 236" fill="none" stroke="{SUN}" stroke-opacity=".35" stroke-width="4"/>'
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="80" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 296 + j * 28, line, 21, MUTED, font=L)
        b += t(cx, 362, tag, 19, GOOD if "CONFIRMED" in tag else col, font=L)
    return fig(b, "Two wearable GTA VI easter eggs: a hidden block in Lummox County that drops J and L caps in the style of Mario and Luigi, confirmed by Kotaku, and a $35 cowboy hat like Arthur Morgan's at a Port Gellhorn yard sale in Chapter 2")


def xbox_glitch():
    b = t(400, 62, "THE XBOX 60 FPS GLITCH, TESTED", 34)
    cols = [("BEST CASE", "60", ["FLYING HIGH,", "LOOKING AT SKY"], GOOD),
            ("FIRST HOUR", "36", ["AVERAGE FPS,", "SERIES X"], SUN),
            ("BUSY STREETS", "30s", ["BARELY ABOVE", "THE NORMAL CAP"], PINK)]
    for i, (h, big, sub, col) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 96, 224, 260) + t(cx, 140, h, 22, col, font=L)
        b += f'<text x="{cx}" y="250" font-family="{D}" font-size="88" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 296 + j * 28, line, 20, MUTED, font=L)
    b += t(400, 386, "AND THE WHOLE GAME RUNS FASTER", 20, PINK, font=L)
    return fig(b, "Digital Foundry's test of the Xbox Quick Resume glitch: about 60 fps only when flying high and looking at the sky, about 36 fps on average over the first hour on Series X, and barely above 30 in busy streets, while the whole game runs faster than normal")


def console_ranking():
    b = t(400, 62, "DIGITAL FOUNDRY'S CONSOLE RANKING", 34)
    rows = [("1", "PS5 PRO", "ROCK-SOLID 30", GOOD, 450),
            ("2", "SERIES X", "FEWER DROPS + VRR", GOOD, 400),
            ("3", "PS5", "MORE FREQUENT DROPS", SUN, 350),
            ("4", "SERIES S", "720P, OFTEN BELOW 30", PINK, 280)]
    for i, (n, name, note, col, w) in enumerate(rows):
        y = 92 + i * 64
        b += panel(60, y, 680, 52)
        b += t(96, y + 38, n, 32, col)
        b += f'<rect x="130" y="{y + 12}" width="{w - 130}" height="28" rx="6" fill="{col}" fill-opacity=".22"/>'
        b += t(146, y + 34, name, 23, INK, anchor="start", font=L)
        b += t(716, y + 33, note, 18, MUTED, anchor="end", font=L)
    b += t(400, 370, "ALL FOUR ARE CAPPED AT 30 FPS", 20, SUN, font=L)
    return fig(b, "Digital Foundry's GTA VI console ranking: PS5 Pro first with a rock-solid 30 fps, Xbox Series X second with fewer drops and VRR support, the standard PS5 third with more frequent drops, and Series S last at 720p and often below 30 fps. All four are capped at 30 fps")


def design_choices():
    b = t(400, 62, "WHY ROCKSTAR BUILT IT THIS WAY", 34)
    cols = [("MISSION REPLAY", "NO", ["DROPPED: IT FELT AT", "ODDS WITH THE STORY"], "SCOTT BUTCHARD", PINK),
            ("CRIMINAL PROFILE", "NPCs", ["NOTICE HOW YOU", "PLAY, NOT JUST GUNS"], "ROB NELSON", SUN)]
    for i, (h, big, sub, tag, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 284) + t(cx, 140, h, 24, SUN, font=L)
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="80" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 296 + j * 28, line, 20, MUTED, font=L)
        b += t(cx, 362, tag, 19, col, font=L)
    return fig(b, "Two GTA VI design choices Rockstar has explained: no mission replay, which senior design director Scott Butchard says was dropped because it felt at odds with the story, and the Criminal Profile, which Rob Nelson says makes NPCs react to how you play rather than only to a drawn gun")


def uk_retail():
    b = t(400, 62, "UK GAMES RETAIL, LAUNCH WEEK", 34)
    cols = [("GAMES RETAIL", "£142M", ["UP 99% ON THE", "WEEK BEFORE"]),
            ("GTA VI BOXED", "£32M", ["ABOUT 74% OF", "BOXED GAMES"]),
            ("ACCESSORIES", "£21M", ["UP 123%", "PADS UP 194%"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 145 + i * 255
        b += panel(cx - 120, 96, 240, 220) + t(cx, 138, h, 21, SUN, font=L)
        b += f'<text x="{cx}" y="232" font-family="{D}" font-size="64" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 274 + j * 24, line, 17, MUTED, font=L)
    b += t(400, 362, "NIELSENIQ, PHYSICAL RETAIL ONLY, NOVEMBER 19-21", 20, SUN, font=L)
    return fig(b, "UK games retail in GTA VI's launch week, according to NielsenIQ: 142 million pounds across all games retail, up 99 percent on the week before; 32 million pounds of boxed GTA VI copies, about 74 percent of boxed game sales; and 21 million pounds of accessories, up 123 percent, with controllers up 194 percent. Physical retail only, November 19 to 21")


def japan_version():
    b = t(400, 62, "THE JAPANESE VERSION (CERO Z)", 34)
    cols = [("WHAT CHANGES", ["NO NUDITY", "LESS BLOOD", "FEWER LANGUAGES"], PINK),
            ("WHAT DOESN'T", ["SAME MISSIONS", "SAME MAP", "SAME GAMEPLAY"], GOOD)]
    for i, (h, rows, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 230) + t(cx, 140, h, 26, SUN, font=L)
        for j, line in enumerate(rows):
            b += t(cx, 200 + j * 46, line, 30, col)
    b += t(400, 368, "1.2 GB SMALLER DOWNLOAD. NO WORD FROM ROCKSTAR", 19, MUTED, font=L)
    return fig(b, "The Japanese CERO Z version of GTA VI: no nudity, less blood and fewer language options, but the same missions, map and gameplay. The download is about 1.2 GB smaller and Rockstar hasn't commented")


def music_releases():
    b = t(400, 62, "TWO GTA VI ALBUMS", 34)
    cols = [("THE ALBUM", "34", ["LICENSED SONGS", "OUT NOW (NOV 20)"], GOOD),
            ("ORIGINAL SCORE", "30", ["COMPOSED BY JUSTICE", "OUT DECEMBER 11"], PINK)]
    for i, (h, big, sub, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 230) + t(cx, 140, h, 26, SUN, font=L)
        b += f'<text x="{cx}" y="228" font-family="{D}" font-size="72" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        b += t(cx, 256, "TRACKS", 18, MUTED, font=L)
        for j, line in enumerate(sub):
            b += t(cx, 284 + j * 26, line, 19, col, font=L)
    b += t(400, 366, "SCORE: VINYL, CD AND DIGITAL, PLUS BONUS TRACKS", 19, MUTED, font=L)
    return fig(b, "GTA VI's two music releases: The Album, 34 licensed songs released November 20 with Atlantic Records, and the Original Score by Justice, 30 tracks plus bonus digital tracks, out December 11 on vinyl, CD and digital")


def union_vote():
    b = t(400, 62, "ROCKSTAR UK UNION BALLOT", 34)
    cols = [("AGAINST", "1,163", ["75.3% OF VOTES"], PINK),
            ("FOR", "381", ["24.7% OF VOTES"], GOOD)]
    for i, (h, big, sub, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 220) + t(cx, 140, h, 26, SUN, font=L)
        b += f'<text x="{cx}" y="232" font-family="{D}" font-size="72" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 276 + j * 26, line, 20, col, font=L)
    b += t(400, 362, "93.2% TURNOUT, FIVE UK STUDIOS, RESULT NOV 26", 19, MUTED, font=L)
    return fig(b, "Result of the Rockstar UK union recognition ballot announced November 26, 2026: 1,163 votes against recognition (75.3 percent) and 381 for (24.7 percent), on a 93.2 percent turnout across five UK studios")


def hidden_playlists():
    b = t(400, 62, "TWO HIDDEN PLAYLISTS", 34)
    cols = [("SNIPER OF LA PERLE", "4", ["POSTERS TO SCAN", "LA PERLE + CROSSTOWN"], PINK),
            ("THE VAULT", "1", ["POSTER TO SCAN", "DOWNTOWN CLUB"], GOOD)]
    for i, (h, big, sub, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 230) + t(cx, 140, h, 22, SUN, font=L)
        b += f'<text x="{cx}" y="228" font-family="{D}" font-size="72" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 264 + j * 26, line, 18, col, font=L)
    b += t(400, 366, "BOTH COUNT TOWARD 100% COMPLETION", 20, MUTED, font=L)
    return fig(b, "GTA VI's two hidden playlists: The Sniper of La Perle, unlocked by scanning four posters in La Perle and Crosstown, and The Vault, unlocked by scanning one poster inside a Downtown nightclub. Both count toward 100 percent completion")


def stat_missions():
    b = t(400, 62, "HIDDEN STAT BOOST MISSIONS", 34)
    cols = [("HEALTH", "2", ["ABDUCTION", "CIRCLES OF HELL"], PINK),
            ("STAMINA", "4", ["ABDUCTION, FLUSH", "CROPS, MUSHROOMS"], GOOD),
            ("FOCUS", "2", ["ABDUCTION", "IGUANA SHOOT"], SUN)]
    for i, (h, big, sub, col) in enumerate(cols):
        cx = 145 + i * 255
        b += panel(cx - 115, 96, 230, 230) + t(cx, 140, h, 24, SUN, font=L)
        b += f'<text x="{cx}" y="228" font-family="{D}" font-size="72" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 266 + j * 26, line, 16, col, font=L)
    b += t(400, 366, "SIX MISSIONS, PERMANENT BOOSTS, NO MAP MARKERS", 19, MUTED, font=L)
    return fig(b, "GTA VI's six hidden stat boost missions by stat: two raise max health (the alien abduction and Circles of Hell), four raise stamina (the abduction, The Final Flush, crop dusting and the mushroom obstacle course) and two raise Focus (the abduction and the iguana shooting bet)")


def deep_roots():
    b = t(400, 62, "DEEP ROOTS MEMORIAL SANCTUARY", 34)
    b += panel(60, 92, 440, 250)
    # a wall of small plaques; a few are lit to show the names developers have shared
    lit = {(0, 1), (1, 3), (2, 0), (3, 2)}
    for r in range(4):
        for c in range(5):
            x, y = 88 + c * 82, 112 + r * 56
            on = (r, c) in lit
            fill = SUN if on else "#ffffff"
            op = ".85" if on else ".14"
            b += f'<rect x="{x}" y="{y}" width="66" height="40" rx="6" fill="{fill}" fill-opacity="{op}"/>'
    b += panel(530, 92, 210, 250)
    b += f'<text x="635" y="190" font-family="{D}" font-size="72" fill="url(#aNum)" text-anchor="middle">4</text>'
    for j, line in enumerate(["NAMES SHARED", "BY DEVELOPERS", "SO FAR"]):
        b += t(635, 232 + j * 26, line, 18, PINK if j < 2 else MUTED, font=L)
    b += t(400, 372, "FREE ROAM, NORTH OF HAMLET, MANY MORE NAMES ON THE WALL", 18, MUTED, font=L)
    return fig(b, "Illustration of the memorial wall at GTA VI's Deep Roots Memorial Sanctuary north of Hamlet: a wall of many plaques, four of which have been identified publicly by Rockstar developers as honouring their own family members")


def skunk_ape():
    b = t(400, 62, "THE SKUNK APE QUESTLINE", 34)
    parts = [("PART 1", "CHAPTER 1", ["SKUNK APEOLOGY", "101"], PINK),
             ("PART 2", "EFFIGIES", ["SEARCH FOR TREE", "EFFIGIES"], GOOD),
             ("PART 3", "CHAPTER 2", ["ADVANCED SKUNK", "APEONOMICS"], SUN)]
    for i, (h, big, sub, col) in enumerate(parts):
        cx = 145 + i * 255
        b += panel(cx - 115, 96, 230, 230) + t(cx, 140, h, 24, SUN, font=L)
        b += t(cx, 200, big, 34, INK)
        for j, line in enumerate(sub):
            b += t(cx, 252 + j * 26, line, 17, col, font=L)
        if i < 2:
            b += f'<path d="M{cx + 120} 211 l14 0 m-7 -7 l7 7 l-7 7" stroke="{SUN}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += t(400, 366, "GIVEN BY KIRK, NIGHT ONLY, ENDS WITH A CHOICE", 19, MUTED, font=L)
    return fig(b, "GTA VI's Skunk Ape side questline for the cryptid hunter Kirk, in three parts: Skunk Apeology 101 in Chapter 1 in the Mariana County swamps at night, Search for Tree Effigies, and Advanced Skunk Apeonomics in Chapter 2, which ends with a choice")


def stash_glitch():
    b = t(400, 62, "THE STASH BAG DUPLICATION GLITCH", 34)
    steps = [("1", ["CROUCH,", "DON'T MOVE"], PINK),
             ("2", ["DROP THE BAG", "FROM ITEMS"], GOOD),
             ("3", ["TURN THE", "CAMERA ONLY"], SUN),
             ("4", ["PICK IT UP,", "REPEAT"], PINK)]
    for i, (n, sub, col) in enumerate(steps):
        cx = 115 + i * 190
        b += panel(cx - 82, 96, 164, 230) + t(cx, 138, "STEP", 22, SUN, font=L)
        b += f'<text x="{cx}" y="222" font-family="{D}" font-size="72" fill="url(#aNum)" text-anchor="middle">{n}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 266 + j * 26, line, 17, col, font=L)
        if i < 3:
            b += f'<path d="M{cx + 86} 211 l12 0 m-6 -6 l6 6 l-6 6" stroke="{SUN}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += t(400, 366, "THE BAG'S VALUE GOES UP EACH TIME, UNTIL IT CAPS", 19, MUTED, font=L)
    return fig(b, "The four steps of GTA VI's stash bag duplication glitch as reported by VICE, Insider Gaming and ComicBook: crouch and stay still, drop a stash bag from the Items tab of the weapon wheel, turn only the camera, then pick the bag up again and repeat; the bag's value rises each time until it hits a cap")


def patch_three():
    b = t(400, 62, "SECOND PATCH: 01.003.000", 34)
    cols = [("PS5 SIZE", "1.18", ["GB, IN THREE", "ROLLOUT WAVES"]),
            ("XBOX SIZE", "2.34", ["GB, SERIES X|S", "VERSION 1.0.3.0"]),
            ("PATCH NOTES", "117", ["ITEMS IN THE", "FULL NOTES"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 270) + t(cx, 148, h, 23, SUN, font=L)
        b += f'<text x="{cx}" y="262" font-family="{D}" font-size="{96 if len(big) < 4 else 80}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 314 + j * 30, line, 22, MUTED, font=L)
    return fig(b, "GTA VI's second post-launch update, 01.003.000, released November 30: about 1.18 GB on PS5 in three rollout waves, about 2.34 GB on Xbox Series X|S as version 1.0.3.0, with 117 items in the full notes as copied by GameRant")


def patch_aftermath():
    b = t(400, 62, "AFTER 01.003.000: WHAT STILL WORKS", 34)
    cols = [("FIRST-PERSON", "PHONE GLITCH", "GONE", PINK),
            ("XBOX FPS", "UNLOCK TRICK", "GONE", PINK),
            ("STASH BAG", "DUPLICATION", "WORKS", GOOD)]
    for i, (h1, h2, verdict, col) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 250) + t(cx, 146, h1, 23, SUN, font=L) + t(cx, 176, h2, 23, SUN, font=L)
        b += f'<text x="{cx}" y="276" font-family="{D}" font-size="64" fill="{col}" text-anchor="middle" letter-spacing="1">{verdict}</text>'
    b += t(400, 384, "STATUS AS REPORTED ON NOVEMBER 30", 19, MUTED, font=L)
    return fig(b, "After GTA VI update 01.003.000: the phone first-person camera glitch is gone, the Xbox uncapped frame rate trick is reported gone, and the stash bag duplication glitch still works in GamesRadar's test")


def turtle_drain():
    b = t(400, 62, "THE STORM DRAIN SECRET", 34)
    b += panel(60, 96, 680, 250)
    # drain mouth
    b += '<path d="M270 300 L270 200 A130 90 0 0 1 530 200 L530 300 Z" fill="#0a0418" stroke="#ffffff" stroke-opacity=".35" stroke-width="4"/>'
    b += f'<path d="M290 300 Q400 270 510 300 L510 310 L290 310 Z" fill="{GOOD}" fill-opacity=".75"/>'
    # four shells
    for i, c in enumerate(["#3b82f6", "#ef4444", "#a855f7", "#f97316"]):
        x = 330 + i * 46
        b += f'<ellipse cx="{x}" cy="262" rx="18" ry="13" fill="#2f7d4a" stroke="{c}" stroke-width="4"/>'
    # pizza boxes
    b += f'<rect x="120" y="268" width="80" height="16" rx="3" fill="#c8a46a"/><rect x="128" y="250" width="80" height="16" rx="3" fill="#d9b77a"/>'
    b += t(170, 230, "PIZZA", 20, SUN, font=L)
    b += t(630, 230, "AFTER 10PM", 20, SUN, font=L) + t(630, 262, "SCAN THE", 20, MUTED, font=L) + t(630, 288, "GREEN OOZE", 20, MUTED, font=L)
    b += t(400, 384, "EAST LUMMOX COUNTY, SOUTH OF LAKE TALLALOKO", 19, MUTED, font=L)
    return fig(b, "Original illustration of GTA VI's storm drain easter egg: four turtles and pizza boxes by a sewer opening with green water, best seen after 10pm, in East Lummox County south of Lake Tallaloko")


def playtime_share():
    b = t(400, 62, "SHARE OF ALL CONSOLE PLAY TIME", 34)
    rows = [("GTA VI", 40, "40%+", "url(#aBar)"), ("NBA 2K27*", 20, "~20%", "#6b4fa0"), ("ANY OTHER", 7, "UNDER 7%", "#6b4fa0")]
    for i, (name, val, txt, fill) in enumerate(rows):
        y = 104 + i * 80
        b += t(40, y + 38, name, 28, anchor="start")
        w = val * 11
        b += f'<rect x="230" y="{y}" width="{w}" height="52" rx="10" fill="{fill}"/>'
        b += t(230 + w + 14, y + 37, txt, 28, SUN, anchor="start")
    b += t(400, 352, "CIRCANA, WEEK TO NOV 21: PS5 US, XBOX SERIES WORLDWIDE", 19, MUTED, font=L)
    b += t(400, 380, "* NBA 2K27 IN ITS OWN LAUNCH WEEK", 19, MUTED, font=L)
    return fig(b, "Bar chart from Circana data: GTA VI took over 40% of all play time on PS5 in the US and Xbox Series worldwide in the week ending November 21, 2026; NBA 2K27 reached about 20% in its launch week; no other title passed 7% that week")


def sideways():
    b = t(400, 62, "UP OR SIDEWAYS?", 34)
    b += panel(60, 96, 300, 250) + panel(440, 96, 300, 250, dashed=True)
    b += t(210, 140, "GTA V → GTA VI", 24, SUN, font=L)
    b += f'<text x="210" y="250" font-family="{D}" font-size="88" fill="url(#aNum)" text-anchor="middle">~8</text>'
    b += t(210, 300, "YEARS TO MAKE", 22, MUTED, font=L)
    b += t(590, 140, "WHAT'S NEXT", 24, SUN, font=L)
    b += f'<path d="M500 210 L660 210 m-18 -16 l18 16 l-18 16" stroke="{PINK}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += t(590, 280, "“MORE STUFF,", 24, INK, font=L) + t(590, 308, "FASTER”", 24, INK, font=L)
    b += t(590, 334, "NOTHING ANNOUNCED", 18, MUTED, font=L)
    b += t(400, 384, "AS REPORTED BY BLOOMBERG'S JASON SCHREIER", 19, MUTED, font=L)
    return fig(b, "GTA VI took about eight years to make; Bloomberg's Jason Schreier says Rockstar told him its plan now is sideways expansion, more stuff faster, though nothing has been announced")


def album_no1():
    b = t(400, 62, "BILLBOARD 200: FIRST WEEK", 34)
    b += panel(40, 92, 230, 260)
    b += f'<text x="155" y="230" font-family="{D}" font-size="120" fill="url(#aNum)" text-anchor="middle">#1</text>'
    b += t(155, 280, "CHART DATED", 20, MUTED, font=L) + t(155, 306, "DEC 5", 26, SUN)
    rows = [("SALES", 85, "85K", "url(#aBar)"), ("STREAMS", 78, "78K", "#6b4fa0"), ("TRACKS", 2, "2K", "#6b4fa0")]
    for i, (name, val, txt, fill) in enumerate(rows):
        y = 104 + i * 66
        b += t(300, y + 32, name, 22, anchor="start", font=L)
        w = max(int(val * 2.7), 6)
        b += f'<rect x="445" y="{y}" width="{w}" height="44" rx="8" fill="{fill}"/>'
        b += t(445 + w + 12, y + 32, txt, 24, SUN, anchor="start")
    b += t(560, 336, "165,000 UNITS IN ALL", 24, INK, font=L)
    b += t(400, 384, "PREVIOUS BEST FOR A GAME SOUNDTRACK: NO. 26", 19, MUTED, font=L)
    return fig(b, "Grand Theft Auto VI: The Album debuted at number 1 on the Billboard 200 chart dated December 5, 2026, with 165,000 US units: 85,000 in album sales, 78,000 from streams and 2,000 from track sales. The best a game soundtrack had managed before was number 26")


def horse_mystery():
    b = t(400, 62, "THE FOUR HORSES MYSTERY", 34)
    steps = [("1", "MONUMENT", ("MANIFEST", "CANYON")), ("2", "3 SYMBOLS", ("ACROSS", "LEONIDA")), ("3", "2 EMAILS", ("PHOTO", "BOTH")), ("4", "THE CABIN", ("LAKE", "TALLALOKO"))]
    for i, (n, head, sub) in enumerate(steps):
        x = 40 + i * 185
        b += panel(x, 96, 165, 220)
        b += f'<text x="{x + 82}" y="186" font-family="{D}" font-size="80" fill="url(#aNum)" text-anchor="middle">{n}</text>'
        b += t(x + 82, 234, head, 24, INK, font=L) + t(x + 82, 266, sub[0], 21, MUTED, font=L) + t(x + 82, 292, sub[1], 21, MUTED, font=L)
        if i < 3:
            b += f'<path d="M{x + 168} 206 l12 0 m-6 -7 l7 7 l-7 7" stroke="{PINK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += t(400, 352, "REWARD: TALLALOKO KNIFE + ABOUT $60,000 IN JEWELLERY", 22, SUN, font=L)
    b += t(400, 384, "UNLOCKS AFTER CHAPTER 2", 19, MUTED, font=L)
    return fig(b, "The four steps of GTA VI's four horses mystery: the Monument of Leonidan Supremacy in Manifest Canyon, three matching symbols across Leonida, two emails to photograph, and a locked room at Evergreen Cabin by Lake Tallaloko. The reward is the Tallaloko Knife and about $60,000 in jewellery, after Chapter 2")


def holiday_ad():
    b = t(400, 62, "NEW ON THE RADIO", 34)
    b += panel(60, 96, 400, 250)
    # radio body
    b += f'<rect x="100" y="140" width="320" height="170" rx="22" fill="#2a1250" stroke="{SUN}" stroke-width="4"/>'
    b += f'<circle cx="185" cy="225" r="52" fill="none" stroke="{PINK}" stroke-width="6"/><circle cx="185" cy="225" r="16" fill="{PINK}"/>'
    b += f'<rect x="262" y="172" width="130" height="44" rx="8" fill="{BG}"/>' + t(327, 204, "WKTT", 26, GOOD)
    for k in range(4):
        b += f'<rect x="262" y="{236 + k * 14}" width="130" height="6" rx="3" fill="#ffffff" fill-opacity=".25"/>'
    b += f'<path d="M150 140 L230 104" stroke="{MUTED}" stroke-width="4" stroke-linecap="round"/>'
    b += panel(490, 96, 250, 250, dashed=True)
    b += t(615, 140, "UNCLE JACK'S", 26, SUN, font=L) + t(615, 170, "LIQUOR", 26, SUN, font=L)
    b += t(615, 214, "THANKSGIVING AD", 22, INK, font=L)
    b += t(615, 262, "NOT AT LAUNCH", 20, MUTED, font=L) + t(615, 292, "NOT IN PATCH NOTES", 20, MUTED, font=L)
    b += t(400, 384, "CHRISTMAS CONTENT: UNCONFIRMED", 19, MUTED, font=L)
    return fig(b, "Original illustration of a radio tuned to WKTT next to a card reading Uncle Jack's Liquor Thanksgiving ad: not heard at launch and not in any patch notes. Christmas content is unconfirmed")


def downgrade_test():
    b = t(400, 62, "DID THE PATCH DOWNGRADE IT?", 34)
    b += panel(40, 92, 470, 262)
    b += t(185, 128, "LAUNCH VS PATCHED", 22, MUTED, font=L) + t(430, 128, "RESULT", 22, MUTED, font=L)
    rows = ["SHADOWS", "RAY-TRACED LIGHTING", "TEXTURES", "CROWDS + TRAFFIC", "FRAME RATE"]
    for i, name in enumerate(rows):
        y = 168 + i * 38
        b += t(70, y, name, 22, INK, anchor="start", font=L)
        b += t(430, y, "SAME", 22, GOOD, font=L)
    b += panel(530, 92, 230, 262, dashed=True)
    b += t(645, 140, "WHAT DID", 24, MUTED, font=L) + t(645, 168, "CHANGE", 24, MUTED, font=L)
    b += f'<circle cx="618" cy="222" r="22" fill="{SUN}"/>'
    b += f'<path d="M600 262 h76 a20 20 0 0 0 0 -40 a28 28 0 0 0 -52 -6 a18 18 0 0 0 -24 46 z" fill="{MUTED}" fill-opacity=".85"/>'
    b += t(645, 318, "THE WEATHER", 30, SUN)
    b += t(400, 386, "DIGITAL FOUNDRY TESTS, DECEMBER 1, 2026", 19, MUTED, font=L)
    return fig(b, "Digital Foundry compared GTA VI at launch with the patched game: shadows, ray-traced lighting, textures, crowds and traffic, and frame rate were all the same. The difference people noticed was the weather, which the first patch unstuck")


def pc_takedown():
    b = t(400, 62, "TAKE-TWO VS UNOFFICIAL PC PORTS", 32)
    stats = [("11", "DMCA NOTICES", "DECEMBER 1"), ("7,855+", "GITHUB REPOS", "INCLUDING FORKS")]
    for i, (num, head, sub) in enumerate(stats):
        x = 40 + i * 250
        b += panel(x, 96, 230, 220)
        b += f'<text x="{x + 115}" y="196" font-family="{D}" font-size="{72 if len(num) < 4 else 58}" fill="url(#aNum)" text-anchor="middle">{num}</text>'
        b += t(x + 115, 244, head, 24, INK, font=L) + t(x + 115, 278, sub, 20, MUTED, font=L)
    b += panel(540, 96, 220, 220, dashed=True)
    b += t(650, 150, "OFFICIAL PC", 24, INK, font=L) + t(650, 180, "VERSION", 24, INK, font=L)
    b += t(650, 236, "NO DATE", 34, SUN)
    b += t(650, 278, "NOT ANNOUNCED", 20, MUTED, font=L)
    b += t(400, 360, "NOTICES MENTION A “COMMERCIAL RELEASE”", 24, SUN, font=L)
    b += t(400, 390, "STILL PS5 AND XBOX SERIES X|S ONLY", 19, MUTED, font=L)
    return fig(b, "Take-Two filed 11 DMCA notices on GitHub on December 1, 2026, covering more than 7,855 repositories including forks, aimed at unofficial GTA VI PC ports. The notices mention a commercial release, but no official PC version or date has been announced")


def rivals_drop():
    b = t(400, 58, "DAILY PLAYERS, 11 DAYS AFTER LAUNCH", 32)
    rows = [("CYBERPUNK 2077", 63), ("BATTLEFIELD 6", 57), ("GHOST OF YŌTEI", 57), ("CALL OF DUTY", 56), ("ROBLOX", 26)]
    for i, (name, val) in enumerate(rows):
        y = 92 + i * 50
        b += t(40, y + 30, name, 24, anchor="start", font=L)
        w = val * 6
        fill = "url(#aBar)" if val > 50 else "#6b4fa0"
        b += f'<rect x="290" y="{y}" width="{w}" height="38" rx="8" fill="{fill}"/>'
        b += t(290 + w + 12, y + 30, f"−{val}%", 26, SUN, anchor="start")
    b += t(400, 358, "SENSOR TOWER, PLAYSTATION, NOV 19–29 VS 11 DAYS BEFORE", 19, MUTED, font=L)
    b += t(400, 386, "GTA VI: ~55M COPIES, ~$4.81B BY NOV 30 (ESTIMATE)", 20, INK, font=L)
    return fig(b, "Bar chart of Sensor Tower estimates: in the 11 days after GTA VI launched, daily players on PlayStation fell 63% for Cyberpunk 2077, 57% for Battlefield 6 and Ghost of Yotei, 56% for Call of Duty and 26% for Roblox. Sensor Tower estimates GTA VI at about 55 million copies and $4.81 billion by November 30")


def three_eggs():
    b = t(400, 62, "THREE NEW FINDS", 34)
    cards = [("NOON–2PM", ("OCEAN BEACH", "APARTMENT"), "LITTLE FRIEND"), ("RANDOM", ("ON THE", "ROAD"), "2022 MODELS"), ("LUMMOX", ("COUNTY", "TOWN"), "GRAYSON")]
    for i, (top, sub, foot) in enumerate(cards):
        x = 40 + i * 245
        b += panel(x, 92, 225, 250)
        b += t(x + 112, 150, top, 30, SUN)
        b += t(x + 112, 200, sub[0], 24, INK, font=L) + t(x + 112, 230, sub[1], 24, INK, font=L)
        b += f'<line x1="{x + 40}" y1="262" x2="{x + 185}" y2="262" stroke="{PINK}" stroke-width="3"/>'
        b += t(x + 112, 306, foot, 24, MUTED, font=L)
    b += t(400, 384, "A SCARFACE NOD · THE 2022 LEAK MODELS · A REAL TOWN", 19, MUTED, font=L)
    return fig(b, "Three GTA VI finds: a Scarface-style apartment in Ocean Beach between noon and 2pm with the Little Friend SMG, the 2022 leak versions of Jason and Lucia as a random roadside encounter, and the Lummox County town of Grayson, modelled on Bat Cave, North Carolina")


def two_not_three():
    b = t(400, 62, "HOW GTA VI GOT TWO LEADS", 34)
    steps = [("3", "SEPARATE", "LIVES"), ("1", "BACK TO", "ONE LEAD"), ("2", "A COUPLE", "THE A-HA")]
    for i, (num, a, c) in enumerate(steps):
        x = 40 + i * 250
        dashed = i < 2
        b += panel(x, 92, 220, 230, dashed=dashed)
        b += f'<text x="{x + 110}" y="200" font-family="{D}" font-size="88" fill="{"url(#aNum)" if not dashed else MUTED}" text-anchor="middle">{num}</text>'
        b += t(x + 110, 252, a, 24, INK, font=L) + t(x + 110, 284, c, 22, SUN if not dashed else MUTED, font=L)
        if i < 2:
            b += f'<path d="M{x + 226} 207 l18 0 m-8 -9 l9 9 l-9 9" stroke="{PINK}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += t(400, 362, "ROCKSTAR NORTH'S ROB NELSON", 24, SUN, font=L)
    b += t(400, 390, "INTERVIEW WITH SLANT MAGAZINE, DEC 2026", 19, MUTED, font=L)
    return fig(b, "Rockstar North's Rob Nelson says GTA VI was first planned with three protagonists living separate lives, then the team thought about going back to one lead, and the breakthrough was making the leads a couple, Jason and Lucia")


def tga_noms():
    b = t(400, 62, "THE GAME AWARDS 2026", 34)
    b += panel(40, 92, 190, 250)
    b += f'<text x="135" y="232" font-family="{D}" font-size="128" fill="url(#aNum)" text-anchor="middle">8</text>'
    b += t(135, 290, "NOMINATIONS", 21, INK, font=L) + t(135, 322, "FOR GTA VI", 22, MUTED, font=L)
    cats = ["GAME OF THE YEAR", "ACTION/ADVENTURE", "ART DIRECTION", "SCORE &amp; MUSIC", "GAME DIRECTION", "NARRATIVE", "AUDIO DESIGN", "PERFORMANCE"]
    b += panel(250, 92, 510, 250, dashed=True)
    for i, c in enumerate(cats):
        col, row = i // 4, i % 4
        x = 262 + col * 252
        y = 140 + row * 54
        b += star(x + 8, y - 8, 9) + t(x + 24, y, c, 19, INK, anchor="start", font=L)
    b += t(400, 376, "WINNERS DECEMBER 10 · FAN VOTE CLOSES DECEMBER 9", 21, SUN, font=L)
    return fig(b, "GTA VI has eight nominations at The Game Awards 2026: Game of the Year, Best Game Direction, Best Narrative, Best Art Direction, Best Score and Music, Best Audio Design, Best Performance for Manni L. Perez as Lucia, and Best Action/Adventure. Winners are announced on December 10, and fan voting closes on December 9")


def tga_wins():
    b = t(400, 62, "THE GAME AWARDS 2026 RESULTS", 34)
    b += panel(40, 92, 190, 250)
    b += f'<text x="135" y="232" font-family="{D}" font-size="128" fill="url(#aNum)" text-anchor="middle">8</text>'
    b += t(135, 290, "AWARDS WON", 21, INK, font=L) + t(135, 322, "BY GTA VI", 22, MUTED, font=L)
    cats = [("GAME OF THE YEAR", True), ("ACTION/ADVENTURE", True), ("GAME DIRECTION", True), ("NARRATIVE", True),
            ("SCORE &amp; MUSIC", True), ("AUDIO DESIGN", True), ("PERFORMANCE", True), ("PLAYERS' VOICE", True)]
    b += panel(250, 92, 510, 250, dashed=True)
    for i, (c, won) in enumerate(cats):
        col, row = i // 4, i % 4
        x = 262 + col * 266
        y = 140 + row * 54
        b += star(x + 8, y - 8, 9, solid=won) + t(x + 24, y, c, 19, INK, anchor="start", font=L)
    b += t(400, 376, "LOST ONLY ART DIRECTION · ONE SHORT OF THE RECORD", 21, SUN, font=L)
    return fig(b, "GTA VI won eight awards at The Game Awards 2026 on December 10: Game of the Year, Best Action/Adventure, Best Game Direction, Best Narrative, Best Score and Music, Best Audio Design, Best Performance for Manni L. Perez as Lucia, and the fan-voted Players' Voice. It lost only Best Art Direction, and its eight wins are one short of the record for a single night")


def music_fees():
    b = t(400, 62, "WHAT GTA VI'S RADIO MUSIC REPORTEDLY COST", 30)
    b += panel(40, 92, 330, 250)
    b += t(205, 136, "ESTIMATED TOTAL", 22, SUN, font=L)
    b += f'<text x="205" y="232" font-family="{D}" font-size="76" fill="url(#aNum)" text-anchor="middle">$11-16M+</text>'
    b += t(205, 276, "LICENSED SONGS ONLY", 20, INK, font=L) + t(205, 306, "NO SCORE, NO NEW SONGS", 18, MUTED, font=L)
    b += panel(390, 92, 370, 250, dashed=True)
    b += t(575, 136, "FLAT FEE PER ARTIST", 22, SUN, font=L)
    rows = [("LOWEST TIER", "BELOW GOLD", "$6,875"), ("TOP TIER", "10X PLATINUM", "$20,000")]
    for i, (a, a2, v) in enumerate(rows):
        y = 190 + i * 74
        b += t(410, y, a, 20, INK, anchor="start", font=L) + t(410, y + 26, a2, 17, MUTED, anchor="start", font=L)
        b += t(740, y + 22, v, 38, INK, anchor="end")
    b += t(575, 330, "PAID TO ARTIST AND LABEL EACH", 17, MUTED, font=L)
    b += t(400, 378, "THE ANKLER REPORT, DEC 3 · NOT CONFIRMED BY ROCKSTAR", 20, SUN, font=L)
    return fig(b, "A December 3 report by The Ankler estimates that licensing GTA VI's existing radio songs cost Rockstar between 11 million and more than 16 million dollars, using flat fees per artist based on their biggest record, from 6,875 dollars at the lowest tier to 20,000 dollars at the top tier, paid to both the artist and the label. It excludes the original score and new songs. Rockstar hasn't confirmed the figures")


def japan_charts():
    b = t(400, 62, "GTA VI ON JAPAN'S FAMITSU CHART", 32)
    cols = [("LAUNCH WEEK", "200,759", ["NOV 16-22", "NO. 1, PS5"], GOOD),
            ("SECOND WEEK", "48,124", ["NOV 23-29", "STILL NO. 1"], PINK)]
    for i, (h, big, sub, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 96, 340, 230) + t(cx, 140, h, 26, SUN, font=L)
        b += f'<text x="{cx}" y="226" font-family="{D}" font-size="64" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        b += t(cx, 254, "BOXED COPIES", 18, MUTED, font=L)
        for j, line in enumerate(sub):
            b += t(cx, 284 + j * 26, line, 19, col, font=L)
    b += t(400, 366, "PHYSICAL SALES ONLY · DIGITAL NOT COUNTED", 20, MUTED, font=L)
    return fig(b, "GTA VI on Famitsu's Japanese chart: 200,759 boxed PS5 copies at number one in its launch week, November 16 to 22, and 48,124 more at number one in its second week, November 23 to 29. Physical sales only; digital isn't counted")


def tenebrae_lux():
    b = t(400, 58, "TENEBRAE LUX: THE ROAD TO THE SECRET ENDING", 28)
    # small lighthouse, drawn in black and white like the minigame
    b += f'<rect x="64" y="96" width="150" height="250" rx="12" fill="#0b0b0b" stroke="{INK}" stroke-opacity=".5" stroke-width="2"/>'
    b += f'<polygon points="122,300 156,300 150,170 128,170" fill="{INK}"/>'
    b += f'<rect x="124" y="148" width="30" height="22" fill="#0b0b0b" stroke="{INK}" stroke-width="3"/>'
    b += f'<polygon points="120,148 158,148 139,128" fill="{INK}"/>'
    b += f'<polygon points="154,156 214,130 214,184" fill="{INK}" fill-opacity=".25"/>'
    b += f'<rect x="64" y="300" width="150" height="46" rx="0" fill="{MUTED}" fill-opacity=".25"/>'
    b += t(139, 334, "IN-GAME GAME", 16, INK, font=L)
    steps = [("1", "FIND 11 NOTES", "SOME SPAWN AT RANDOM"), ("2", "CRACK THE PHONE CODES", "MOON PHASES, PAGES, KABBALAH"),
             ("3", "OPEN THE PIER DOOR", "THEN BEAT IT IN ABOUT 20 MIN")]
    for i, (n, a, s) in enumerate(steps):
        y = 96 + i * 86
        b += panel(240, y, 520, 72)
        b += f'<circle cx="282" cy="{y + 36}" r="22" fill="url(#aBar)"/>' + t(282, y + 47, n, 28, BG)
        b += t(322, y + 34, a, 26, INK, anchor="start") + t(322, y + 60, s, 18, MUTED, anchor="start", font=L)
    b += t(400, 382, "OPTIONAL MINIGAME SECRET · AS REPORTED BY KOTAKU, DEC 3", 20, SUN, font=L)
    return fig(b, "How to reach the secret ending of Tenebrae Lux, the black-and-white puzzle game you can play on Jason's JoyStation in GTA VI: find 11 hidden notes, some of which appear at random; use them to crack phone codes based on moon phases, page numbers and Kabbalah terms; open the door at the end of the pier; then beat the game again in about 20 minutes")


def marbelle_hotel():
    b = t(400, 58, "THE MARBELLE HOTEL, CROSSTOWN", 32)
    # boarded-up three-storey hotel in the fog
    b += f'<rect x="64" y="96" width="170" height="250" rx="12" fill="{BG}" fill-opacity=".6" stroke="#ffffff" stroke-opacity=".28" stroke-width="2"/>'
    b += f'<rect x="92" y="150" width="114" height="170" fill="#2a1446" stroke="{MUTED}" stroke-width="3"/>'
    for r in range(3):
        for c in range(2):
            x, y = 104 + c * 52, 162 + r * 50
            b += f'<rect x="{x}" y="{y}" width="38" height="34" fill="#0b0618"/>'
            b += f'<line x1="{x - 2}" y1="{y + 8}" x2="{x + 40}" y2="{y + 26}" stroke="{SUN}" stroke-width="4" stroke-opacity=".7"/>'
    b += f'<rect x="92" y="132" width="114" height="20" fill="{PINK}" fill-opacity=".85"/>'
    b += t(149, 148, "MARBELLE", 16, BG, font=L)
    b += f'<circle cx="190" cy="120" r="9" fill="{PINK}"/><circle cx="114" cy="120" r="5" fill="{PINK}" fill-opacity=".7"/>'
    for i in range(3):
        y = 296 + i * 16
        b += f'<rect x="64" y="{y}" width="170" height="14" fill="{INK}" fill-opacity="{.12 + i * .08}"/>'
    steps = [("1", "GO IN THE SIDE DOOR", "THE FRONT IS BARRED"), ("2", "CLIMB TO THE TOP FLOOR", "LIGHTS OUT, FOG ROLLS IN"),
             ("3", "OPEN THE GROUND-FLOOR SAFE", "CODE 955214 · WATCH AND CASH")]
    for i, (n, a, s) in enumerate(steps):
        y = 96 + i * 86
        b += panel(258, y, 502, 72)
        b += f'<circle cx="298" cy="{y + 36}" r="22" fill="url(#aBar)"/>' + t(298, y + 47, n, 28, BG)
        b += t(336, y + 34, a, 24, INK, anchor="start") + t(336, y + 60, s, 18, MUTED, anchor="start", font=L)
    b += t(400, 382, "OPTIONAL SECRET · NO STORY SPOILERS", 20, SUN, font=L)
    return fig(b, "The Marbelle Hotel secret in GTA VI: an abandoned, boarded-up hotel in Crosstown, Vice City. Go in through the side door because the front is barred, climb to the top floor where the lights go out and fog covers the city, then open the ground-floor safe with the code 955214 for a Crowex watch and some cash")


def bnf_archive():
    b = t(400, 58, "GTA VI GOES INTO THE ARCHIVE", 34)
    # a hard drive on a library shelf
    b += panel(52, 92, 300, 280)
    for i in range(9):
        x, h = 84 + i * 26, 76 + (i * 37) % 24
        b += f'<rect x="{x}" y="{228 - h}" width="20" height="{h}" rx="3" fill="{PINK if i == 6 else MUTED}" fill-opacity="{.85 if i == 6 else .2 + (i % 3) * .06}"/>'
    b += f'<line x1="70" y1="230" x2="334" y2="230" stroke="{SUN}" stroke-width="4" stroke-opacity=".6"/>'
    b += f'<rect x="124" y="250" width="156" height="92" rx="12" fill="#2a1446" stroke="{SUN}" stroke-width="3"/>'
    b += f'<circle cx="202" cy="296" r="28" fill="none" stroke="{SUN}" stroke-width="3" stroke-opacity=".7"/><circle cx="202" cy="296" r="6" fill="{SUN}"/>'
    b += f'<circle cx="262" cy="330" r="4" fill="{GOOD}"/>'
    facts = [("WHAT", "SKETCHES, WORKING BUILDS", "AND JUSTICE'S MUSIC"), ("WHERE", "BnF, FRANÇOIS-MITTERRAND", "PARIS · DECEMBER 3"),
             ("WHO SEES IT", "ACCREDITED RESEARCHERS", "FROM EARLY 2027")]
    for i, (h, a, s) in enumerate(facts):
        y = 92 + i * 96
        b += panel(376, y, 384, 82)
        b += t(396, y + 26, h, 18, SUN, anchor="start", font=L)
        b += t(396, y + 52, a, 20, INK, anchor="start", font=L) + t(396, y + 74, s, 18, MUTED, anchor="start", font=L)
    return fig(b, "Rockstar has deposited GTA VI development material at the National Library of France: sketches, working builds and Justice's music, handed over at the François-Mitterrand site in Paris on December 3, 2026, and open to accredited researchers from early 2027")


def metacritic_99():
    b = t(400, 58, "TWO 99s, ONE TOP SPOT", 34)
    cols = [("GTA VI (2026)", "99", ["163 PS5 + 14 XBOX", "CRITIC REVIEWS"], "GUINNESS: MOST ACCLAIMED", PINK),
            ("OCARINA OF TIME (1998)", "99", ["22 CRITIC", "REVIEWS"], "METACRITIC LIST: NO. 1 AGAIN", SUN)]
    for i, (h, big, sub, tag, col) in enumerate(cols):
        cx = 210 + i * 380
        b += panel(cx - 170, 92, 340, 280) + t(cx, 132, h, 22, SUN, font=L)
        b += f'<rect x="{cx - 62}" y="150" width="124" height="112" rx="16" fill="none" stroke="{col}" stroke-width="4"/>'
        b += f'<text x="{cx}" y="244" font-family="{D}" font-size="88" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 292 + j * 26, line, 20, MUTED, font=L)
        b += t(cx, 356, tag, 18, col, font=L)
    b += t(400, 392, "SAME ROUNDED SCORE · ORDER SET BY UNROUNDED AVERAGE", 16, MUTED, font=L)
    return fig(b, "GTA VI and The Legend of Zelda: Ocarina of Time both have a 99 Metascore. Guinness World Records named GTA VI the most critically acclaimed game on December 1, but by December 5 Metacritic's all-time list had Ocarina back at No. 1, because the order is set by the unrounded average")


def special_cars():
    b = t(400, 58, "SPECIAL CARS BEHIND LOCKED DOORS", 34)
    # a garage door with a keypad
    b += panel(40, 92, 220, 280)
    b += f'<path d="M64 186 L150 128 L236 186" fill="none" stroke="{MUTED}" stroke-width="4" stroke-opacity=".6" stroke-linejoin="round"/>'
    b += f'<rect x="76" y="186" width="148" height="160" rx="6" fill="#2a1446" stroke="{SUN}" stroke-width="3"/>'
    for i in range(5):
        b += f'<line x1="80" y1="{214 + i * 28}" x2="220" y2="{214 + i * 28}" stroke="{MUTED}" stroke-width="2" stroke-opacity=".35"/>'
    b += f'<rect x="196" y="140" width="34" height="44" rx="6" fill="{BG}" stroke="{PINK}" stroke-width="3"/>'
    for r in range(3):
        for c in range(2):
            b += f'<circle cx="{206 + c * 14}" cy="{152 + r * 11}" r="3" fill="{SUN if (r + c) % 2 else PINK}"/>'
    cars = [("SPIDERWEB COQUETTE", "KEY LENTO · DATE ON A PICTURE"),
            ("VANESSA'S GROWLER", "LA PERLE · CHAPTER 3 LAPTOP"),
            ("TOROS, TEMPESTA, DUBSTA", "THREE GOLD CARS · KEY CLONER")]
    for i, (a, s) in enumerate(cars):
        y = 92 + i * 96
        b += panel(284, y, 476, 82)
        b += f'<circle cx="316" cy="{y + 41}" r="12" fill="{[PINK, PINK, SUN][i]}"/>'
        b += t(344, y + 36, a, 24, INK, anchor="start") + t(344, y + 64, s, 18, MUTED, anchor="start", font=L)
    b += t(400, 392, "FREE TO TAKE · NO STORY SPOILERS", 18, SUN, font=L)
    return fig(b, "Special cars hidden behind locked doors in GTA VI: the Spiderweb Coquette in a Key Lento garage opened with a date from a picture, Vanessa's Growler in a La Perle garage unlocked through a Chapter 3 laptop puzzle, and three gold cars, the Lustrous Toros, Gold Rush Tempesta and Gilded Dubsta, taken with the key cloner")


def horror_secrets():
    b = t(400, 58, "LEONIDA AFTER DARK", 36)
    # a moon over dark pines
    b += panel(40, 92, 220, 280)
    b += f'<circle cx="150" cy="170" r="46" fill="{INK}" fill-opacity=".9"/><circle cx="170" cy="158" r="40" fill="#2a1446"/>'
    for i in range(5):
        x = 62 + i * 40
        h = 90 + (i * 23) % 40
        b += f'<polygon points="{x},{352} {x + 18},{352 - h} {x + 36},{352}" fill="#0b0618" stroke="{PINK}" stroke-opacity=".5" stroke-width="2"/>'
    rows = [("THE CRYING WOMAN", "LUMMOX COUNTY ROAD · 1 TO 4 AM"),
            ("A RED CAR CALLED CHRISTINE", "FARM GARAGE · N. LEONARD COUNTY"),
            ("THE GLIDING MAN", "FOUR FIRE TOWERS · STILL UNSOLVED")]
    for i, (a, s) in enumerate(rows):
        y = 92 + i * 96
        b += panel(284, y, 476, 82)
        b += f'<circle cx="316" cy="{y + 41}" r="12" fill="{[PINK, SUN, MUTED][i]}"/>'
        b += t(344, y + 36, a, 24, INK, anchor="start") + t(344, y + 64, s, 18, MUTED, anchor="start", font=L)
    b += t(400, 392, "OPTIONAL SECRETS · NO STORY SPOILERS", 18, SUN, font=L)
    return fig(b, "Three horror secrets in GTA VI: a crying ghost woman on a Lummox County road between 1 and 4 in the morning, a red car styled on Stephen King's Christine in a North Leonard County farm garage, and the still-unsolved Gliding Man mystery across four fire lookout towers around Mount Kalaga")


def npc_numbers():
    b = t(400, 58, "LEONIDA BY THE NUMBERS", 36)
    cols = [("33,000+", "UNIQUE NPCs", "WHO CAN START SOMETHING"),
            ("1,000+", "BUILDINGS", "YOU CAN WALK INTO"),
            ("100+", "BARS", "BUILT FROM MIAMI RESEARCH")]
    for i, (big, a, s) in enumerate(cols):
        cx = 146 + i * 254
        b += panel(cx - 116, 96, 232, 262)
        b += f'<text x="{cx}" y="208" font-family="{D}" font-size="{60 if i == 0 else 68}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        b += t(cx, 262, a, 26, INK)
        b += t(cx, 300, s.split(" ", 2)[0] + " " + s.split(" ", 2)[1], 18, MUTED, font=L)
        b += t(cx, 324, s.split(" ", 2)[2], 18, MUTED, font=L)
    b += t(400, 392, "ROB NELSON, ROCKSTAR, TO THE WASHINGTON POST", 18, SUN, font=L)
    return fig(b, "Rockstar's Rob Nelson told The Washington Post that GTA VI has more than 33,000 unique NPCs who can engage the player on their own, more than 1,000 buildings you can enter and more than 100 bars")


def crab_clown_tunnel():
    b = t(400, 58, "THREE MORE SECRETS", 36)
    # a painted tunnel on a wall: brick panel, dark arch, road narrowing into it
    b += panel(40, 92, 220, 280)
    for r in range(7):
        y = 110 + r * 34
        off = 0 if r % 2 == 0 else 26
        for c in range(5):
            x = 52 + off + c * 52
            if x + 44 <= 252:
                b += f'<rect x="{x}" y="{y}" width="44" height="26" rx="3" fill="#2a1446" stroke="{PINK}" stroke-opacity=".25"/>'
    b += f'<path d="M86 352 L86 220 A64 64 0 0 1 214 220 L214 352 Z" fill="#0b0618" stroke="{SUN}" stroke-width="3"/>'
    b += f'<polygon points="104,352 196,352 160,236 140,236" fill="#3a3a4a"/>'
    b += f'<line x1="150" y1="352" x2="150" y2="240" stroke="{SUN}" stroke-width="4" stroke-dasharray="14 12"/>'
    rows = [("A GIANT CRAB", "PELICAN VALLEY · A UNIQUE SMG"),
            ("A CLOWN IN THE LIFT", "OCEAN BEACH HOTEL · AT NIGHT"),
            ("A TUNNEL THAT ISN'T", "VICE DECOR DISTRICT · SOLID WALL")]
    for i, (a, s) in enumerate(rows):
        y = 92 + i * 96
        b += panel(284, y, 476, 82)
        b += f'<circle cx="316" cy="{y + 41}" r="12" fill="{[PINK, SUN, MUTED][i]}"/>'
        b += t(344, y + 36, a, 24, INK, anchor="start") + t(344, y + 64, s, 18, MUTED, anchor="start", font=L)
    b += t(400, 392, "OPTIONAL SECRETS · NO STORY SPOILERS", 18, SUN, font=L)
    return fig(b, "Three GTA VI secrets: a giant crab at a swamp research outpost in Pelican Valley that guards the Crabshack VF5 SMG, a killer clown scare in an Ocean Beach hotel elevator at night, and a painted tunnel on a solid wall in Vice City's Vice Decor District")


def paper_map():
    b = t(400, 58, "A PAPER MAP AGAIN", 36)
    # a folded map: three panels with fold shading, a made-up coastline and a route
    b += panel(40, 90, 380, 270)
    xs = [64, 176, 288]
    for i, x in enumerate(xs):
        shade = "#2c1550" if i % 2 == 0 else "#241044"
        b += f'<rect x="{x}" y="112" width="112" height="226" fill="{shade}" stroke="#ffffff" stroke-opacity=".18"/>'
    b += f'<path d="M96 330 C110 280 90 240 130 210 C170 180 150 140 200 126 C250 116 270 150 300 140 C340 128 360 170 372 200 L380 338 Z" fill="#3c8f7a" fill-opacity=".55" stroke="{GOOD}" stroke-width="3"/>'
    b += f'<path d="M140 300 C180 270 220 250 250 210 C270 185 300 180 330 170" fill="none" stroke="{SUN}" stroke-width="4" stroke-dasharray="10 8"/>'
    b += f'<circle cx="330" cy="170" r="10" fill="{PINK}"/>'
    rows = [("$0.99", "ON ITS OWN + SHIPPING", SUN),
            ("FREE", "IN A PHYSICAL ORDER", GOOD),
            ("FREE", "PRINT-AT-HOME FILES", MUTED)]
    for i, (a, s, c) in enumerate(rows):
        y = 90 + i * 94
        b += panel(444, y, 316, 80)
        b += t(466, y + 38, a, 26, c, anchor="start") + t(466, y + 66, s, 18, INK, anchor="start", font=L)
    b += t(400, 390, "ROCKSTAR STORE · WHILE SUPPLIES LAST", 18, SUN, font=L)
    return fig(b, "Original illustration of a folded paper map of an invented coastline with a dotted route, next to three ways to get GTA VI's Leonida map: 99 cents on its own plus shipping, free with a physical Rockstar Store order, or free as print-at-home files")


def christmas_house():
    b = t(400, 58, "CHRISTMAS IN THE KEYS", 36)
    b += panel(40, 90, 400, 270)
    # stilt house with string lights, a palm and a boat
    b += f'<rect x="60" y="318" width="360" height="30" rx="6" fill="#1d4f7a" fill-opacity=".7"/>'
    for x in (130, 200, 270, 340):
        b += f'<rect x="{x}" y="270" width="8" height="58" fill="{MUTED}" fill-opacity=".6"/>'
    b += f'<rect x="118" y="196" width="236" height="78" fill="#2a1250" stroke="{SUN}" stroke-width="3"/>'
    for k in range(6):
        b += f'<rect x="{126 + k * 38}" y="204" width="18" height="66" fill="{PINK if k % 2 == 0 else INK}" fill-opacity=".35"/>'
    b += f'<polygon points="106,198 236,128 366,198" fill="#3a1a5c" stroke="{SUN}" stroke-width="3"/>'
    cols = [PINK, SUN, GOOD, INK]
    for k in range(11):
        x = 112 + k * 23
        y = 196 - (70 * (1 - abs(x - 236) / 130))
        b += f'<circle cx="{x:.0f}" cy="{y + 6:.0f}" r="6" fill="{cols[k % 4]}"/>'
    b += f'<path d="M84 318 L84 230" stroke="#7a5a3a" stroke-width="7"/>'
    b += f'<path d="M84 232 C64 214 54 218 46 226 M84 232 C100 210 114 214 122 222 M84 232 C76 206 82 196 92 190" fill="none" stroke="{GOOD}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<path d="M300 330 L396 330 L386 346 L308 346 Z" fill="{GOOD}" fill-opacity=".8"/>'
    rows = [("KEY LENTO", "SUNSET DRIVE", SUN),
            ("1 OF 35", "WAiNK CURIOSITIES", GOOD),
            ("SCAN 3 THINGS", "HOUSE · POODLE · BOAT", PINK)]
    for i, (a, s, c) in enumerate(rows):
        y = 90 + i * 94
        b += panel(464, y, 296, 80)
        b += t(484, y + 38, a, 26, c, anchor="start") + t(484, y + 66, s, 18, INK, anchor="start", font=L)
    b += t(400, 390, "GO AT NIGHT FOR THE LIGHTS · NO SNOW", 18, MUTED, font=L)
    return fig(b, "Original illustration of a stilt house in the Keys strung with Christmas lights, with a palm tree and a green boat, next to facts: Key Lento, Sunset Drive on the north coast; one of 35 WAiNK curiosities; scan the house, the poodle and the boat")


def patch_four():
    b = t(400, 62, "THIRD PATCH: 01.003.001", 34)
    cols = [("PS5 SIZE", "612", ["MB, ROLLING", "OUT IN WAVES"]),
            ("XBOX SIZE", "1.77", ["GB, SERIES X|S", "VERSION 1.0.3.1"]),
            ("MISSIONS", "3", ["STORY MISSIONS", "UNBLOCKED"])]
    for i, (h, big, sub) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 270) + t(cx, 148, h, 23, SUN, font=L)
        b += f'<text x="{cx}" y="262" font-family="{D}" font-size="{96 if len(big) < 4 else 80}" fill="url(#aNum)" text-anchor="middle">{big}</text>'
        for j, line in enumerate(sub):
            b += t(cx, 314 + j * 30, line, 22, MUTED, font=L)
    return fig(b, "GTA VI's third post-launch update, 01.003.001, released December 8: about 612 MB on PS5 in staged waves, about 1.77 GB on Xbox Series X|S as version 1.0.3.1, with fixes for three story missions that could not be completed")


def three_albums():
    b = t(400, 62, "GTA VI'S THIRD ALBUM", 34)
    cols = [("THE ALBUM", ["34 SONGS", "OUT NOV 20"], GOOD),
            ("JUSTICE SCORE", ["30 TRACKS", "OUT DEC 11"], PINK),
            ("VC DREAMIN'", ["CIRCOLOCO RADIO", "MARCH 2027"], SUN)]
    for i, (h, sub, col) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 230, dashed=(i == 2))
        # a record
        b += f'<circle cx="{cx}" cy="186" r="52" fill="#0a0418" stroke="{col}" stroke-width="4"/>'
        b += f'<circle cx="{cx}" cy="186" r="34" fill="none" stroke="#ffffff" stroke-opacity=".15" stroke-width="2"/>'
        b += f'<circle cx="{cx}" cy="186" r="14" fill="{col}"/>'
        b += t(cx, 270, h, 23, INK, font=L)
        for j, line in enumerate(sub):
            b += t(cx, 298 + j * 24, line, 19, col, font=L)
    b += t(400, 368, "FIRST SINGLE OUT NOW: \"ADDICTED\" BY LARRY LATENIGHT", 19, MUTED, font=L)
    return fig(b, "GTA VI's three official albums: The Album, 34 songs out November 20; Justice's Original Score, 30 tracks out December 11; and Vice City Dreamin', the CircoLoco Records Radio album, due March 2027, whose first single Addicted by Larry Latenight is out now")


def bafta_longlist():
    b = t(400, 62, "BAFTA GAMES AWARDS 2027 LONGLIST", 34)
    rows = [("GTA VI", 12), ("007 FIRST LIGHT", 11), ("STAR WARS: GALACTIC RACER", 10), ("CONTROL RESONANT", 9), ("RE REQUIEM", 8)]
    for i, (name, n) in enumerate(rows):
        y = 96 + i * 52
        col = SUN if i == 0 else INK
        b += t(40, y + 32, name, 22, col, anchor="start", font=L)
        w = n * 28
        b += f'<rect x="372" y="{y + 8}" width="{w}" height="34" rx="8" fill="url(#aBar)" fill-opacity="{1 if i == 0 else .55}"/>'
        b += t(372 + w + 14, y + 35, str(n), 28, col, anchor="start")
    b += t(400, 376, "NOMINATIONS MARCH 11 · CEREMONY APRIL 14, 2027", 21, SUN, font=L)
    return fig(b, "Bar chart of the 2027 BAFTA Games Awards longlist entries: GTA VI 12, 007 First Light 11, Star Wars: Galactic Racer 10, Control Resonant 9, Resident Evil Requiem 8. Nominations are announced March 11 and the ceremony is April 14, 2027")


def stash_patched():
    b = t(400, 62, "STASH BAG GLITCH: PATCHED", 34)
    cols = [("NOV 29", "WORKS", "FOUND", GOOD), ("NOV 30", "WORKS", "01.003.000", GOOD), ("DEC 8", "FIXED", "01.003.001", PINK)]
    for i, (d, state, ver, col) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 100, 224, 230, dashed=(i == 2))
        b += t(cx, 150, d, 26, SUN, font=L)
        b += f'<text x="{cx}" y="236" font-family="{D}" font-size="58" fill="{col}" text-anchor="middle" letter-spacing="1">{state}</text>'
        b += t(cx, 292, ver, 22, MUTED, font=L)
    b += t(400, 372, "NOT IN ROCKSTAR'S PATCH NOTES · 19 DAYS AFTER LAUNCH", 20, MUTED, font=L)
    return fig(b, "Timeline of GTA VI's stash bag duplication glitch: found November 29, still working after update 01.003.000 on November 30, and fixed by update 01.003.001 on December 8, although Rockstar's patch notes don't mention it")


def radio_message():
    b = t(400, 58, "A VOICE INSIDE THE SONG", 36)
    b += panel(40, 88, 720, 150)
    # waveform of a track with a marked section at about 1:48
    import random
    rnd = random.Random(7)
    for k in range(60):
        x = 64 + k * 11.2
        mark = 26 <= k <= 31
        h = rnd.randint(14, 70) if not mark else rnd.randint(6, 22)
        col = PINK if mark else SUN
        b += f'<rect x="{x:.1f}" y="{163 - h / 2:.0f}" width="6" height="{h}" rx="3" fill="{col}" fill-opacity="{1 if mark else .55}"/>'
    b += f'<rect x="352" y="100" width="76" height="126" rx="10" fill="none" stroke="{PINK}" stroke-width="3" stroke-dasharray="8 6"/>'
    rows = [("1:48", "INTO THE TRACK", SUN), ("CIRCOLOCO", "RECORDS RADIO", GOOD), ("UNSOLVED", "TOWN NOT FOUND", PINK)]
    for i, (a, s, c) in enumerate(rows):
        cx = 152 + i * 248
        b += panel(cx - 112, 258, 224, 108)
        b += t(cx, 306, a, 32 if len(a) < 8 else 28, c) + t(cx, 344, s, 20, INK, font=L)
    return fig(b, "Original illustration of a song's waveform with a quiet section marked about 1 minute 48 seconds in, where a distorted voice speaks over Michael Bibi's Rhythm of the Night on GTA VI's CircoLoco Records Radio. The mystery is unsolved.")


def weather_stuck():
    b = t(400, 58, "STILL WAITING FOR RAIN", 36)
    cols = [("NOV 23", "01.002.002", "FIX 1", GOOD), ("NOV 30", "01.003.000", "FIX 2", GOOD), ("DEC 8", "01.003.001", "NO FIX", PINK)]
    for i, (d, ver, state, col) in enumerate(cols):
        cx = 152 + i * 248
        b += panel(cx - 112, 92, 224, 210, dashed=(i == 2))
        b += t(cx, 136, d, 26, SUN, font=L)
        if i < 2:
            for k in range(5):
                x = cx - 44 + k * 22
                b += f'<line x1="{x}" y1="186" x2="{x - 8}" y2="210" stroke="{INK}" stroke-opacity=".75" stroke-width="4" stroke-linecap="round"/>'
            b += f'<ellipse cx="{cx}" cy="170" rx="58" ry="20" fill="{MUTED}" fill-opacity=".55"/>'
        else:
            b += f'<circle cx="{cx}" cy="190" r="22" fill="{SUN}"/>'
            for k in range(8):
                a = math.radians(k * 45)
                b += f'<line x1="{cx + 29 * math.cos(a):.0f}" y1="{190 + 29 * math.sin(a):.0f}" x2="{cx + 38 * math.cos(a):.0f}" y2="{190 + 38 * math.sin(a):.0f}" stroke="{SUN}" stroke-width="5" stroke-linecap="round"/>'
        b += t(cx, 256, state, 30, col)
        b += t(cx, 288, ver, 20, MUTED, font=L)
    b += t(400, 346, "PLAYERS STILL REPORT DAYS OF CLEAR SKY", 22, INK, font=L)
    b += t(400, 380, "ROCKSTAR HASN'T COMMENTED", 18, MUTED, font=L)
    return fig(b, "Timeline of GTA VI's weather fixes: update 01.002.002 on November 23 and 01.003.000 on November 30 both fixed weather that stayed the same for too long; 01.003.001 on December 8 lists no weather fix, and players still report long stretches of clear sky")


def iraq_ban():
    b = t(400, 58, "BANNED IN IRAQ", 36)
    rows = [("DEC 9", "ANNOUNCED", SUN), ("IQD 30M", "FINE PER BREACH", PINK), ("ABOUT $20K", "AT OFFICIAL RATE", GOOD)]
    for i, (a, s, c) in enumerate(rows):
        cx = 152 + i * 248
        b += panel(cx - 112, 92, 224, 170)
        b += t(cx, 176, a, 40 if len(a) < 8 else 34, c)
        b += t(cx, 222, s, 20, INK, font=L)
    b += panel(40, 284, 720, 62, dashed=True)
    b += t(400, 324, "NO SALES OR DISTRIBUTION IN IRAQ", 22, INK, font=L)
    b += t(400, 382, "ISSUED BY THE COMMUNICATIONS AND MEDIA COMMISSION", 18, MUTED, font=L)
    return fig(b, "Original graphic summarising Iraq's ban on GTA VI: announced December 9, 2026 by the Communications and Media Commission, with a fine of 30 million Iraqi dinars, about 20,000 US dollars, for each recorded violation by anyone selling or distributing the game")


def hot100_debut():
    b = t(400, 58, "A 2015 SONG'S FIRST HOT 100", 34)
    b += panel(40, 88, 300, 270)
    b += f'<text x="190" y="238" font-family="{D}" font-size="118" fill="url(#aNum)" text-anchor="middle">#89</text>'
    b += t(190, 290, "BILLBOARD HOT 100", 22, INK, font=L) + t(190, 322, "CHART DATED DEC 12", 20, MUTED, font=L)
    rows = [("3.4M", "US STREAMS IN A WEEK", SUN), ("+89%", "ON THE WEEK BEFORE", GOOD), ("2 WEEKS", "THE ALBUM AT NO. 1", PINK)]
    for i, (a, s, c) in enumerate(rows):
        y = 88 + i * 92
        b += panel(366, y, 394, 78)
        b += t(380, y + 52, a, 36, c, anchor="start")
        b += t(744, y + 48, s, 19, INK, anchor="end", font=L)
    b += t(400, 388, "CARLY RAE JEPSEN · RUN AWAY WITH ME", 18, MUTED, font=L)
    return fig(b, "Original graphic: Carly Rae Jepsen's 2015 song Run Away With Me debuted at number 89 on the Billboard Hot 100 dated December 12, 2026, after 3.4 million US streams in a week, up 89 percent, while Grand Theft Auto VI: The Album spent a second week at number 1 on the Billboard 200")


def online_wait():
    b = t(400, 58, "HOW LONG UNTIL ONLINE?", 36)
    rows = [("GTA V", "2013", "14 DAYS", GOOD), ("RDR 2", "2018", "ABOUT 1 MONTH (BETA)", SUN), ("GTA VI", "2026", "SUMMER 2027 AT THE EARLIEST?", PINK)]
    for i, (g, y, s, c) in enumerate(rows):
        yy = 90 + i * 88
        b += panel(40, yy, 720, 74, dashed=(i == 2))
        b += t(62, yy + 50, g, 34, c, anchor="start")
        b += t(196, yy + 48, y, 22, MUTED, anchor="start", font=L)
        b += t(738, yy + 48, s, 22, INK, anchor="end", font=L)
    b += t(400, 382, "GTA VI FIGURE: KOTAKU'S SOURCES, NOT ROCKSTAR. NOTHING IS ANNOUNCED", 17, MUTED, font=L)
    return fig(b, "Original graphic comparing how long Rockstar's online modes took after each game's launch: GTA Online arrived 14 days after GTA V in 2013, Red Dead Online's beta about a month after Red Dead Redemption 2 in 2018, and for GTA VI Kotaku's sources point to summer 2027 at the earliest. Rockstar hasn't announced an online mode.")


def wyman_cars():
    b = t(400, 58, "WYMAN'S CLASSIC CARS", 36)
    rows = [("'67 TRANSGRESSOR", 3), ("'70 RIATA", 3), ("'64 MAMBA GT", 4), ("REYNOLDS KIT CAR", 5), ("'72 DEVIANT", 0)]
    for i, (n, k) in enumerate(rows):
        yy = 84 + i * 56
        b += panel(40, yy, 720, 48, dashed=(k == 0))
        b += t(60, yy + 34, n, 24, INK, anchor="start", font=L)
        if k:
            for j in range(k):
                b += f'<rect x="{520 + j * 44}" y="{yy + 12}" width="32" height="24" rx="5" fill="{SUN}"/>'
        else:
            b += t(740, yy + 34, "WYMAN CALLS YOU", 22, PINK, anchor="end", font=L)
    b += t(400, 388, "BOXES = WRECKS TO SCAN · ULTIMATE EDITION ONLY", 18, MUTED, font=L)
    return fig(b, "Original graphic listing Wyman's five classic cars in GTA VI and how many wrecks you scan for each: '67 Transgressor 3, '70 Riata 3, '64 Mamba GT 4, Reynolds Kit Car 5, and the '72 Deviant none, since Wyman calls you once the other four are done. The collection is part of the Ultimate Edition.")


def stash_handover():
    b = t(400, 58, "STASH BAG GLITCH: ROUND TWO", 36)
    steps = [("1", "HAND OVER", "D-PAD RIGHT + O/B"), ("2", "TAKE COVER", "R1/RB AT A WALL"), ("3", "HAND OVER", "AGAIN, BEFORE IT ENDS")]
    for i, (n, a, k) in enumerate(steps):
        cx = 152 + i * 248
        b += panel(cx - 112, 92, 224, 220, dashed=(i == 2))
        b += f'<text x="{cx}" y="178" font-family="{D}" font-size="64" fill="{SUN}" text-anchor="middle" letter-spacing="1">{n}</text>'
        b += t(cx, 232, a, 26, INK, font=L)
        b += t(cx, 272, k, 15, MUTED, font=L)
    b += t(400, 352, "JASON AND LUCIA TOGETHER · THE BAG'S VALUE SHOULD DOUBLE", 19, GOOD, font=L)
    b += t(400, 384, "FOUND AFTER 01.003.001 · TIMING IS FIDDLY · EXPECT A PATCH", 16, MUTED, font=L)
    return fig(b, "Original graphic showing the three steps of GTA VI's new stash bag glitch reported on December 10: start handing a stash bag to your partner, go into cover against a wall straight away, then start the hand-over again before the first one finishes. Jason and Lucia have to be together, and the bag's value should double. It works after update 01.003.001, but the timing is fiddly and a patch is expected.")


def twist_kept():
    b = t(400, 58, "THE TWIST ROCKSTAR KEPT", 36)
    b += panel(40, 88, 340, 230, dashed=True)
    b += t(210, 150, "THE QUESTION", 22, MUTED, font=L)
    b += f'<text x="210" y="226" font-family="{D}" font-size="44" fill="{PINK}" text-anchor="middle" letter-spacing="1">CHANGE IT?</text>'
    b += t(210, 280, "ASKED AGAIN AND AGAIN", 18, MUTED, font=L)
    b += panel(420, 88, 340, 230)
    b += t(590, 150, "THE ANSWER", 22, MUTED, font=L)
    b += f'<text x="590" y="226" font-family="{D}" font-size="44" fill="{GOOD}" text-anchor="middle" letter-spacing="1">KEEP IT</text>'
    b += t(590, 280, "SOFTENED, NOT CUT", 18, MUTED, font=L)
    b += t(400, 370, "ROB NELSON TO EUROGAMER · STORY DETAILS HIDDEN IN THE POST", 18, MUTED, font=L)
    return fig(b, "Original spoiler-free graphic: during development Rockstar staff repeatedly asked whether GTA VI's big early story reveal should be changed, and the answer was to keep it and soften it rather than cut it, according to Rob Nelson's interview with Eurogamer.")
