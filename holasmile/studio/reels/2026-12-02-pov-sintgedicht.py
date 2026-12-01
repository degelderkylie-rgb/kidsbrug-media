import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from holasmile_motion import *

# Reeks: Humor (POV), MET BEWEGING. Strateeg: Sint-/feestdagenreel met humor vóór pakjesavond, haak in de eerste seconde.
# Opbouw: POV je moet nog een Sinterklaasgedicht schrijven (paniek-berichtjes ploppen binnen) -> jij om 23:00 begint te dichten
# -> de clou: een stralende lach (kleurwaaier schuift naar wit) -> uitleg één afspraak -> afsluiter.
# Elke tekst minstens 2,5 s in beeld (alle tekst staat er uiterlijk 0,9 s na de start van een scene). Geen sfeerbeeld.
SP = [(170, 330, 22), (910, 360, 16), (920, 1520, 18), (150, 1460, 14)]


def popk(t, start): return 0 if t < start else pop(min(1, (t - start) / 0.25))


def speech(d, x, y, text, s=1.0, right=False):
    """Tekstballon; s = schaal voor het binnenploppen."""
    if s <= 0: return
    ft = sans(int(44 * s), "Medium")
    w = d.textlength(text, font=ft) + 80 * s; h = 110 * s
    x0 = x - w if right else x
    d.rounded_rectangle((x0, y, x0 + w, y + h), int(40 * s), fill=BG2, outline=GOLD, width=3)
    tx = x0 + (w - 70 * s if right else 60 * s)
    d.polygon([(tx - 18 * s, y + h - 2), (tx + 18 * s, y + h - 2), (tx + (22 if right else -22) * s, y + h + 34 * s)], fill=BG2)
    d.text((x0 + 40 * s, y + h / 2), text, font=ft, fill=CREAM, anchor="lm")


def paper(d, y0, y1):
    """Gedichtblaadje."""
    d.rounded_rectangle((120, y0, W - 120, y1), 40, fill=CARD, outline=GOLD, width=4)
    for yy in range(y0 + 90, y1 - 40, 95):
        d.line((180, yy, W - 180, yy), fill=(70, 58, 40), width=2)


def s1(t, p):  # haak meteen in beeld
    im, d = base()
    kicker(d, 250, "POV")
    big_text(d, 380, "Je moet nog een\nSinterklaasgedicht\nschrijven", 96, scale=pop(min(1, t / 0.3)))
    speech(d, 130, 960, "Heb jij al een rijm?", popk(t, 0.3))
    speech(d, W - 130, 1200, "Pakjesavond komt eraan!", popk(t, 0.6), right=True)
    speech(d, 130, 1440, "Iets met… sokken?", popk(t, 0.9))
    twinkle(d, t, SP[:2]); wordmark(d); return im


def s2(t, p):  # jij, laat op de avond, begint te dichten
    im, d = base()
    dx = int((1 - ease(t / 0.35)) * 500)
    ctext(d, 300, "Jij, om 23:00:", serif_i(76, "Medium"), fill=GOLD_L, cx=W / 2 + dx)
    paper(d, 520, 1320)
    ctext(d, 640, "“Sint keek in zijn\ngrote boek", serif_i(70, "Medium"), fill=CREAM, maxw=820)
    if t > 0.5:
        ctext(d, 960, "en zocht naar iets\nwat jij nog zoekt…”", serif_i(70, "Medium"), fill=CREAM, maxw=820)
    sparkle(d, W / 2, 1500, 26 + 8 * math.sin(t * 6))
    twinkle(d, t, SP); wordmark(d); return im


def s3(t, p):  # de clou: kleurwaaier schuift naar wit
    im, d = base()
    big_text(d, 280, "“Geen sokken,\ngeen sjaal, geen das:", 84, scale=pop(min(1, t / 0.3)), italic=True)
    if t > 0.35:
        big_text(d, 590, "een stralende lach,\ndat is pas klas!”", 84, fill=GOLD_L, scale=pop(min(1, (t - 0.35) / 0.3)), italic=True)
    shade_slider(d, 1000, 0.5 + 5.5 * ease((t - 0.5) / 1.4))
    if t > 0.6:
        ctext(d, 1410, "Resultaten verschillen per persoon.", sans(42), fill=MUTED)
    twinkle(d, t, SP[2:]); wordmark(d); return im


def shade_slider(d, y, pos, w=820, cx=W / 2):
    n = len(SHADES); gap = 16; tw = (w - gap * (n - 1)) / n; x0 = cx - w / 2
    for i, c in enumerate(SHADES):
        x = x0 + i * (tw + gap)
        d.rounded_rectangle((x, y, x + tw, y + 190), int(tw / 2), fill=c)
    x = x0 + pos * (tw + gap)
    d.rounded_rectangle((x - 6, y - 6, x + tw + 6, y + 196), int(tw / 2) + 6, outline=GOLD_L, width=6)
    mx = x + tw / 2
    d.polygon([(mx - 18, y + 250), (mx + 18, y + 250), (mx, y + 222)], fill=GOLD_L)


def s4(t, p):
    im, d = base()
    kicker(d, 260, "Cadeautip van de Sint")
    big_text(d, 390, "Tanden bleken\nin één afspraak.", 96, scale=pop(min(1, t / 0.3)))
    shade_guide(d, 820, active=5, w=820, labels=False)
    if t > 0.4:
        ctext(d, 1160, "Rondes van 20 minuten\nonder de nieuwste LED-lamp.", sans(50), fill=MUTED, maxw=900)
    twinkle(d, t, SP[:2]); wordmark(d); return im


scenes = [(3.4, s1), (3.2, s2), (3.2, s3), (3.0, s4), (3.2, cta_motion)]

COVER = lambda: cover("Het Sinterklaasgedicht", sub="Geen sokken,\ngeen sjaal…", kick="POV", shade=5)

if __name__ == "__main__":
    work = sys.argv[1]; out = sys.argv[2]
    COVER().save(out.replace(".mp4", "-cover.jpg") if out.endswith(".mp4") else f"{work}/cover.jpg", "JPEG", quality=90)
    if "--sheet" in sys.argv:
        os.makedirs(work, exist_ok=True)
        still_sheet(scenes, [(0, 0.0), (0, 0.2), (0, 1), (1, 0.1), (1, 1), (2, 0.1), (2, 1), (3, 1), (4, 1)], f"{work}/sheet.png")
    else: render_motion(scenes, out, work)
