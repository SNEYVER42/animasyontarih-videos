"""Navajo Kod Konuşucuları (1942–1945) — T3 Pasifik countryball + telsiz dalgaları + doğadan kod sözlüğü."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s74_navajo")
k = lambda f, i: Q.k(ep, f, i)
US, JP, GOLD = (30, 56, 130), (200, 30, 40), (220, 176, 60)

def sc_hook(t, a, b):
    im = K.bg((26, 36, 52), (48, 66, 94))
    Q.waves_ring(im, W / 2, 1020, (t - a) * 0.6, col=(110, 210, 240), max_r=460)
    Q.cball(im, W / 2, 1020, 140, "us", t=t)
    T.tag(im, (W / 2, 440), "KIRILAMAYAN ŞİFRE: BİR ANA DİL", bg=US, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_1942(t, a, b):
    im, d = Q.room(wall=(194, 198, 186), floor=(108, 82, 56))
    Q.cball(im, 320, 1280, 115, "us", look=0.5, t=t); Q.cball(im, 760, 1280, 115, "jp", look=-0.5, angry=True, t=t)
    T.year_card(im, W / 2, 540, "1942", "PASİFİK TELSİZLERİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_syntax(t, a, b):
    im = K.bg((28, 40, 56), (44, 62, 84))
    Q.cball(im, 780, 1220, 120, "jp", look=-0.5, scared=True, t=t)
    Q.waves_ring(im, 280, 1020, (t - a) * 0.5, col=(240, 180, 70), max_r=360)
    T.tag(im, (W / 2, 460), "KARMAŞIK SÖZDİZİMİ GEÇİT VERMEDİ", bg=US, size=32)
    return im

def sc_words(t, a, b):
    im = K.paper(base=(224, 206, 166))
    T.card(im, (130, 500, W - 130, 1220), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 590), "NAVAJO KOD SÖZLÜĞÜ", font=T.font("sans_b", 36), fill=GOLD, anchor="mm")
    for j, (l, r) in enumerate([("DENİZALTI", "DEMİR BALIK"), ("UÇAK", "BALİNA / KUŞ"), ("TANK", "KAPLUMBAĞA")]):
        yy = 740 + j * 150
        dl.text((220, yy), l, font=T.font("sans_b", 36), fill=(246, 238, 218), anchor="lm")
        dl.text((520, yy), "→", font=T.font("sans_b", 40), fill=GOLD, anchor="mm")
        dl.text((860, yy), r, font=T.font("serif_b", 42), fill=(110, 220, 170), anchor="rm")
    im.alpha_composite(lay)
    return im

def sc_train(t, a, b):
    im, d = Q.room(wall=(212, 198, 168), floor=(124, 88, 56))
    for j, x in enumerate((260, 540, 820)): Q.person(im, x, 1480, 0.85, (74, 92, 68), head="cap", arm=0.4)
    T.tag(im, (W / 2, 460), "YÜZLERCE TERİM EZBERLENDİ", bg=US, size=36)
    return im

def sc_fast(t, a, b):
    im = K.bg((24, 34, 48), (44, 62, 84))
    Q.waves_ring(im, 260, 1120, (t - a) * 0.8, col=(80, 220, 160), max_r=380)
    Q.cball(im, 260, 1120, 105, "us", look=0.6, t=t); Q.cball(im, 820, 1120, 105, "us", look=-0.6, t=t)
    T.arrow(im, [(380, 1120), (700, 1120)], 1.0, col=(80, 220, 160), w=16)
    T.tag(im, (W / 2, 480), "GECİKME YOK · ANINDA İLETİM", bg=(30, 130, 90), size=34)
    return im

def sc_island(t, a, b):
    im = K.sea_side(t, hz=940, sky=((140, 186, 218), (244, 222, 184)), water=((34, 122, 152), (16, 68, 96)))
    d = ImageDraw.Draw(im); d.polygon([(660, 940), (W, 840), (W, 1080), (600, 1080)], fill=(154, 166, 98))
    Q.warship(im, 260, 1360, 520, (108, 114, 122), "us", t, kind="cruiser")
    Q.plane(im, 580, 680, 180, ang=-8)
    T.tag(im, (W / 2, 440), "ADA ÇIKARMALARINDA HAYATİ HIZ", bg=US, size=34)
    return im

def sc_secret(t, a, b):
    im = K.paper(base=(46, 50, 58))
    T.card(im, (160, 520, W - 160, 1180), 1.0, bg=(214, 196, 154), border=(110, 88, 56))
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.rectangle((280, 760, 800, 920), outline=(190, 28, 36), width=10)
    dl.text((W / 2, 840), "YILLARCA GİZLİ", font=T.font("sans_b", 52), fill=(190, 28, 36), anchor="mm")
    im.alpha_composite(lay.rotate(-8, center=(W / 2, 840)))
    return im

def sc_honor(t, a, b):
    im = K.bg((30, 44, 72), (56, 78, 114)); d = ImageDraw.Draw(im)
    d.ellipse((420, 860, 660, 1100), fill=GOLD, outline=(150, 110, 30), width=10)
    d.rectangle((490, 680, 590, 870), fill=US)
    T.tag(im, (W / 2, 480), "RESMİ ONURLARLA ANILDILAR", bg=GOLD, fg=(24, 22, 20), size=34)
    return im

def sc_end(t, a, b):
    im = K.bg((24, 34, 52), (44, 62, 92))
    Q.cball(im, W / 2, 1160, 160, "us", t=t)
    K.big_text(im, (W / 2, 520), "NAVAJO KODU", size=115, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "UNUTULMUŞ DİLLE KORUNAN TELSİZ", bg=US, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1942), (2, sc_syntax), (3, sc_words), (4, sc_train), (5, sc_fast), (6, sc_island), (7, sc_secret), (8, sc_honor), (9, sc_end)]
heads = {0: ("1942-1945", "Navajo Kod Konuşucuları", "PASİFİK"), 3: ("SÖZLÜK", "Doğadan Kodlar", "NAVAJO"), 6: ("ÇIKARMA", "Hızlı Emir", "PASİFİK"),
         7: ("GİZLİLİK", "Yıllarca Saklandı", "ABD"), 9: ("1942-1945", "Navajo", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 74, fc=440), 0.14)
    for j in range(int(dur / 0.85)): m.add(j * 0.85, K.tone(960 if j % 2 else 1180, 0.05, 0.005, 0.015), 0.025)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
