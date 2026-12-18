"""Westphalia Barışı (1648) — T1 Avrupa haritası + Münster & Osnabrück + 109 heyet + egemenlik."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s84_westphalia")
k = lambda f, i: Q.k(ep, f, i)
FR, SE, NL, GOLD = (36, 70, 160), (24, 98, 168), (196, 52, 40), (214, 170, 82)
MUN, OSN = (7.62, 51.96), (8.05, 52.28)
MAP = T.Map(-16, 36, 24, 76, 30, seed=84, grid=10, kx=0.72, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(MUN), a + 0.1, t, col=FR, r=16); Q.marker(im, P(OSN), a + 0.2, t, col=SE, r=16)
        T.chip(im, (W / 2, 430), "EGEMENLİK KURALINI DEĞİŞTİREN BARIŞ", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return mp(t, [(a, 8, 51, 24), (b, 8, 52, 18)], ex)

def sc_1648(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(MUN), a, t, col=FR, r=16); Q.marker(im, P(OSN), a, t, col=SE, r=16)
        T.label(im, tuple(P(MUN) + (-70, 40)), "MÜNSTER", size=26, col=FR)
        T.label(im, tuple(P(OSN) + (70, -40)), "OSNABRÜCK", size=26, col=SE)
        T.year_card(im, W / 2, 540, "1648", "İKİ AYRI MASA", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 7.8, 52.1, 8), (b, 7.8, 52.1, 6)], ex)

def sc_twocities(t, a, b):
    im, d = Q.room(wall=(224, 206, 170), floor=(132, 92, 58))
    d.rectangle((80, 1220, 480, 1440), fill=(116, 78, 46)); d.rectangle((600, 1220, 1000, 1440), fill=(116, 78, 46))
    Q.person(im, 280, 1480, 0.88, FR, head=None, arm=0.5)
    Q.person(im, 800, 1480, 0.88, SE, head=None, arm=0.5)
    T.chip(im, (W / 2, 440), "GÜVENLİK İÇİN İKİ AYRI KENT", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_109(t, a, b):
    im = K.bg((34, 40, 52), (56, 68, 88)); d = ImageDraw.Draw(im)
    T.card(im, (140, 740, W - 140, 1280), 1.0)
    K.people(d, 220, 860, 40, cols=10, s=1.8, col=GOLD)
    Q.counter(im, (W / 2, 520), "109 HEYET", "YILLAR SÜREN PAZARLIK", a=ease(prog(t, a + 0.1, a + 0.4)), size=125)
    return im

def sc_faith(t, a, b):
    im = K.paper(base=(226, 210, 174))
    T.card(im, (150, 500, W - 150, 1140), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 620), "MEZHEP GÜVENCELERİ", font=T.font("serif_b", 52), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 780), "KATOLİK · LUTHERAN · KALVİNİST", font=T.font("sans_b", 32), fill=GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_princes(t, a, b):
    def ex(im, P, t):
        for pt in ((9, 49), (11, 51), (13, 52), (10, 53)): Q.marker(im, P(pt), a + 0.1, t, col=GOLD, r=13)
        T.chip(im, (W / 2, 440), "PRENSLERİN YETKİSİ GENİŞLEDİ", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, 10, 50.5, 16), (b, 10.5, 51, 14)], ex)

def sc_winners(t, a, b):
    def ex(im, P, t):
        Q.flag(im, *(P((2.3, 48.8)) + (-60, -80)), "fr", s=1.0, t=t)
        Q.flag(im, *(P((16.0, 59.0)) + (-60, -40)), "se", s=1.0, t=t)
        T.chip(im, (W / 2, 440), "FRANSA VE İSVEÇ GÜÇLENDİ", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, 8, 52, 34), (b, 9, 53, 30)], ex)

def sc_absent(t, a, b):
    im = K.bg((40, 42, 48), (68, 72, 82))
    T.card(im, (160, 500, W - 160, 1140), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 620), "MASADA OLMAYANLAR", font=T.font("sans_b", 36), fill=GOLD, anchor="mm")
    dl.text((W / 2, 800), "İNGİLTERE · RUSYA · OSMANLI", font=T.font("serif_b", 46), fill=(246, 236, 210), anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_sov(t, a, b):
    def ex(im, P, t):
        Q.flag(im, *(P((5.2, 52.2)) + (-50, -60)), "nl", s=0.9, t=t)
        Q.flag(im, *(P((8.2, 46.8)) + (-50, -40)), "ch", s=0.9, t=t)
        T.chip(im, (W / 2, 440), "SINIR İÇİ EGEMENLİK İLKESİ", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, 7, 49, 24), (b, 7, 49.5, 20)], ex)

def sc_end(t, a, b):
    def ex(im, P, t):
        K.big_text(im, (W / 2, 520), "WESTPHALIA 1648", size=100, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.chip(im, (W / 2, 660), "MODERN DİPLOMASİNİN İLK ÇERÇEVESİ", a=ease(prog(t, a + 0.3, a + 0.7)), size=26)
    return mp(t, [(a, 8, 50, 34), (b, 9, 50, 30)], ex)

cuts = [(0, sc_hook), (1, sc_1648), (2, sc_twocities), (3, sc_109), (4, sc_faith), (5, sc_princes), (6, sc_winners), (7, sc_absent), (8, sc_sov), (9, sc_end)]
heads = {0: ("1648", "Westphalia Barışı", "AVRUPA"), 1: ("1648", "Münster ve Osnabrück", "ALMANYA"), 4: ("HUKUK", "Mezhep Güvencesi", "AVRUPA"),
         7: ("TEMSİL", "Dışarıda Kalanlar", "DİPLOMASİ"), 9: ("1648", "Westphalia", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 84, fc=440), 0.15)
    notes = [261.6, 293.7, 329.6, 392.0]
    for j in range(int(dur / 1.3)): m.add(j * 1.3, K.tone(notes[j % len(notes)], 1.1, 0.03, 0.6), 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
