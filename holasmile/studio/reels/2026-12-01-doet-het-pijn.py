import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from holasmile_motion import *

# Reeks: Vraag van een klant, MET BEWEGING. Onderwerp: "Doet het pijn?" (nog niet aan bod in de laatste 14 dagen).
# Opbouw: vraag knalt erin -> eerlijk antwoord + kleurwaaier schuift binnen -> 'Zo houden we het fijn' punten één voor één -> afsluiter.
# Geen medische beloftes: we zeggen niet dat het nooit iets doet. Elke tekst minstens 2,5 s in beeld. Geen sfeerbeeld, geen gezichten.
SP = [(170, 330, 22), (910, 360, 16), (920, 1520, 18), (150, 1460, 14)]


def s1(t, p):  # haak: de vraag knalt meteen in beeld
    im, d = base()
    kicker(d, 300, "Vraag van een klant")
    s = pop(min(1, t / 0.3))
    f = serif_i(int(92 * s), "Medium")
    ctext(d, 580, "“Doet tanden\nbleken pijn?”", f, maxw=900)
    if t > 0.8:
        k = ease((t - 0.8) / 0.4)
        ctext(d, 1050 + int((1 - k) * 80), "Eerlijk antwoord", serif(70, "SemiBold"), fill=GOLD_L)
        ctext(d, 1180 + int((1 - k) * 80), "komt eraan.", sans(46), fill=MUTED)
    twinkle(d, t, SP); wordmark(d); return im


def s2(t, p):  # iedereen ervaart het anders
    im, d = base()
    big_text(d, 380, "Iedereen ervaart\nhet anders.", 92, scale=pop(min(1, t / 0.3)))
    k = ease((t - 0.3) / 0.6)
    if k > 0:
        shade_guide(d, 880, active=min(6, int(k * 6)), w=760, cx=W / 2 + int((1 - k) * 800), labels=False)
    if t > 0.7:
        ctext(d, 1180, "Daarom bespreken we\nalles vooraf met jou.", serif_i(62), fill=GOLD_L)
    twinkle(d, t, SP[2:]); wordmark(d); return im


def s3(t, p):  # zo houden we het fijn, punten één voor één
    im, d = base()
    kicker(d, 300, "Zo houden we het fijn")
    items = ["Je ligt in een luxe massagestoel", "Rondes van 20 minuten onder de LED-lamp",
             "Voel je iets? Zeg het gerust, we kijken samen wat past"]
    y = 470
    for i, it in enumerate(items):
        if t <= i * 0.3: break
        dx = int((1 - ease((t - i * 0.3) / 0.3)) * 600)
        f = serif(50); lines = wrap(d, it, f, 700); h = max(110, int(40 + len(lines) * f.size * 1.25))
        x = 110 + dx; cy = y + h / 2
        d.ellipse((x, cy - 45, x + 90, cy + 45), outline=GOLD, width=3)
        d.text((x + 45, cy), str(i + 1), font=serif(46, "SemiBold"), fill=GOLD_L, anchor="mm")
        ty = cy - len(lines) * f.size * 1.25 / 2
        for j, l in enumerate(lines): d.text((x + 130, ty + j * f.size * 1.25), l, font=f, fill=CREAM, anchor="la")
        y += h + 50
    if t > 0.9:
        shade_guide(d, 1200, active=5, w=700, labels=False)
    twinkle(d, t, SP[2:]); wordmark(d); return im


scenes = [(3.4, s1), (3.4, s2), (3.8, s3), (3.4, cta_motion)]

COVER = lambda: cover("Doet tanden bleken\npijn?", sub="ons eerlijke antwoord", kick="Vraag van een klant", shade=5)

if __name__ == "__main__":
    work = sys.argv[1]; out = sys.argv[2]
    COVER().save(out.replace(".mp4", "-cover.jpg") if out.endswith(".mp4") else f"{work}/cover.jpg", "JPEG", quality=90)
    if "--sheet" in sys.argv:
        os.makedirs(work, exist_ok=True)
        still_sheet(scenes, [(0, 0.0), (0, 0.15), (0, 1), (1, 0.1), (1, 1), (2, 0.1), (2, 1), (3, 1)], f"{work}/sheet.png")
    else: render_motion(scenes, out, work)
