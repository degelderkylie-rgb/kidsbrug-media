import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from holasmile_style import *

# Kroon, facing of vulling: kan ik bleken? (vrijdag 4 dec, 12:30). Wens strateeg: eerlijke uitleg over kronen en facings.
# Opzet als koffie-tips-v2: volledige 4:5, grote beelden. Bovenaan groot sfeerbeeld (lachende mensen), onderaan nummer + punt.
# Omslag met groot sfeerbeeld, afsluiter met groot echt NA-beeld (klant06, reel van 3 dec). Geen prijzen, geen totale duur, geen medische beloftes.
# Sfeerbeelden (AI/Canva) staan niet in git: holasmile/sfeer-lokaal/. Post krijgt het AI-label.
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
NA = os.path.join(ROOT, "fotos", "klant06-na.jpg")
S = lambda n: os.path.join(ROOT, "sfeer-lokaal", n)
T = 6
POINTS = [
    ("Bleken werkt op je eigen tanden", "Het bleekmiddel werkt op natuurlijk tandglazuur. Daar zie je het verschil.", S("canva-duo-warm.png"), (0.0, 0.24, 1.0, 0.62)),
    ("Kronen en facings kleuren niet mee", "Ook vullingen blijven dezelfde kleur. Je eigen tanden worden lichter, het werkstuk niet.", S("koppel-kerst.png"), (0.04, 0.04, 0.62, 0.70)),
    ("Dat kan opvallen", "Zeker bij een voortand kan er kleurverschil ontstaan. Daarom is het fijn dat je het vooraf weet.", S("canva-duo-close.png"), (0.0, 0.32, 1.0, 0.70)),
    ("Vertel het ons vooraf", "Zeg bij je afspraak waar je een kroon, facing of vulling hebt. Dan kijken we samen eerlijk wat je kunt verwachten.", S("vrouw-goud.png"), (0.50, 0.24, 1.0, 0.44)),
]
PH = 730  # hoogte fotovlak bovenaan


def top_photo(im, path, box, h=PH):
    """box = (x0, y0, x1, y1) als fractie van de foto; daarna passend gemaakt op CW x h."""
    ph = Image.open(path).convert("RGB"); W0, H0 = ph.size
    ph = ph.crop((int(box[0] * W0), int(box[1] * H0), int(box[2] * W0), int(box[3] * H0)))
    ph = ImageOps.fit(ph, (CW, h), Image.LANCZOS, centering=(0.5, 0.5))
    im.paste(ph, (0, 0))
    # zachte overgang naar donker
    g = Image.new("L", (1, 160)); [g.putpixel((0, i), int(255 * i / 159)) for i in range(160)]
    g = g.resize((CW, 160)); dark = Image.new("RGB", (CW, 160), BG); im.paste(dark, (0, h - 160), g)


def foot(d, n):
    d.text((80, CH - 60), "Hola Smile Clinic", font=serif(30), fill=GOLD, anchor="lm")
    d.text((CW - 80, CH - 60), f"{n}/{T}", font=sans(26, "Medium"), fill=MUTED, anchor="rm")


def s_cover():
    im = Image.new("RGB", (CW, CH), BG); top_photo(im, S("canva-groep.png"), (0.0, 0.30, 1.0, 0.86), h=860); d = ImageDraw.Draw(im)
    kicker(d, 800, "Vraag die we vaak krijgen", cx=CW / 2)
    ctext(d, 880, "Kroon of facing?\nKan ik dan bleken?", serif(80, "SemiBold"), maxw=980, cx=CW / 2)
    d.text((CW / 2, CH - 60), "Eerlijk antwoord  ·  Swipe  ›", font=sans(32, "Medium"), fill=GOLD_L, anchor="mm")
    return im


def s_point(n, num, title, body, path, box):
    im = Image.new("RGB", (CW, CH), BG); top_photo(im, path, box); d = ImageDraw.Draw(im)
    y = PH - 40
    d.ellipse((80, y, 200, y + 120), fill=BG, outline=GOLD, width=5)
    d.text((140, y + 60), str(num), font=serif(66, "SemiBold"), fill=GOLD_L, anchor="mm")
    y = cwrap_text(d, 80, y + 150, title, serif(78, "SemiBold"), maxw=920, gap=1.12)
    cwrap_text(d, 80, y + 20, body, sans(44), fill=MUTED, maxw=920, gap=1.4)
    foot(d, n); return im


def s_closing():
    im = Image.new("RGB", (CW, CH), BG); d = ImageDraw.Draw(im)
    ctext(d, 60, "Twijfel je?", serif(80, "SemiBold"), maxw=980, cx=CW / 2)
    ctext(d, 165, "Stel je vraag gerust vooraf, we denken mee.", serif_i(46), fill=GOLD_L, maxw=980, cx=CW / 2)
    w = 980; h = int(w * 608 / 1080); x = (CW - w) // 2
    photo_frame(im, NA, (x, 260, x + w, 260 + h), label="NA", r=30); d = ImageDraw.Draw(im)
    ctext(d, 260 + h + 22, "Echte klant · geen filter · resultaten verschillen per persoon", sans(28), fill=MUTED, cx=CW / 2)
    d.rounded_rectangle((170, 940, 910, 1060), 60, fill=GOLD)
    d.text((CW / 2, 1000), "Boek via de link in bio", font=sans(46, "Medium"), fill=BG, anchor="mm")
    d.text((CW / 2, 1120), "of stuur ons SMILE in een DM", font=sans(36), fill=CREAM, anchor="mm")
    foot(d, T); return im


slides = [s_cover] + [lambda i=i, p=p: s_point(i + 2, i + 1, *p) for i, p in enumerate(POINTS)] + [s_closing]

if __name__ == "__main__":
    paths = save_carousel(slides, sys.argv[1])
    if len(sys.argv) > 2: carousel_sheet(paths, sys.argv[2])
    print("\n".join(paths))
