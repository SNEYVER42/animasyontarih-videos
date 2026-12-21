"""Louisiana Satışı (1803) — us/fr countryball, New Orleans, Napolyon, ~2.14M km², 15M $, yerli halklar."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s123_louisiana")
US, FR, GOLD, RED = (32, 62, 132), (34, 68, 162), (222, 180, 68), (192, 42, 40)
NO, STL, LA_C = (-90.07, 29.95), (-90.20, 38.63), (-98.0, 41.0)
MAP = T.color_map(-132, -56, 12, 66, 40, seed=123, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((22, 32, 54), (36, 48, 78))
    Q.cball(im, 290, 1080, 112, "fr", look=0.5, t=t)
    Q.cball(im, 790, 1080, 112, "us", look=-0.5, t=t + 1)
    T.year_card(im, W / 2, 520, "1803", "HARİTAYI İKİYE KATLAYAN İMZA", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_orleans(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(NO), a + 0.1, t, col=GOLD, r=18)
        T.tag(im, tuple(P(NO) + (0, -68)), "NEW ORLEANS", bg=US, size=26)
        T.tag(im, (W / 2, 430), "İLK HEDEF: STRATEJİK LİMAN", bg=US, size=32)
    return mp(t, [(a, -90.0, 31.0, 20), (b, -90.0, 31.0, 16)], ex)

def sc_napoleon(t, a, b):
    im = K.bg((38, 28, 30), (68, 42, 42))
    Q.cball(im, W / 2, 1080, 118, "fr", look=0.2, angry=True, t=t)
    Q.sweat(im, W / 2 + 76, 986, 1.0, 0.9)
    Q.coin_rain(im, t, a + 0.1, n=32, a=0.75)
    T.tag(im, (W / 2, 430), "AVRUPA SAVAŞLARI · ACİL NAKİT", bg=RED, size=32)
    return im

def sc_offer(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.1, b - 0.1))
        T.arrow(im, [P(NO), P(STL), P(LA_C)], u, col=GOLD, w=20)
        Q.marker(im, P(LA_C), a + 0.2, t, col=GOLD, r=16)
        T.tag(im, tuple(P(LA_C) + (0, -68)), "LOUISIANA BÖLGESİ", bg=FR, size=26)
        T.tag(im, (W / 2, 430), "MİSSİSSİPPİ'NİN BATISI TEKLİF EDİLDİ", bg=FR, size=30)
    return mp(t, [(a, -94.0, 38.0, 26), (b, -95.0, 39.0, 24)], ex)

def sc_area(t, a, b):
    im = K.bg((24, 34, 54), (36, 54, 82))
    Q.counter(im, (W / 2, 540), "~2.14M", "KİLOMETREKARE TOPRAK", ease(prog(t, a + 0.1, a + 0.45)), size=108)
    Q.vs_card(im, "FRANSA", "ABD", FR, US, a=ease(prog(t, a + 0.2, a + 0.6)), y=960, lsub="30 NİSAN 1803", rsub="YENİ EGEMENLİK", size=92)
    return im

def sc_price(t, a, b):
    im = K.bg((24, 30, 44), (42, 48, 66))
    T.year_card(im, W / 2, 540, "15 MN $", "30 NİSAN 1803 · SATIŞ BEDELİ", ease(prog(t, a + 0.1, a + 0.45)))
    Q.coin_rain(im, t, a + 0.1, n=48, a=0.85)
    Q.vs_card(im, "1X", "2X", (160, 168, 180), GOLD, a=ease(prog(t, a + 0.25, a + 0.6)), y=980, lsub="ÖNCEKİ ABD", rsub="YÜZÖLÇÜMÜ", size=120)
    return im

def sc_jefferson(t, a, b):
    im, d = Q.room(wall=(218, 206, 180), floor=(124, 92, 58))
    Q.person(im, 540, 1430, 1.08, US, beard=None, arm=0.3)
    Q.bubble(im, (W / 2, 560), "ANAYASAL YETKİM VAR MI?", ease(prog(t, a + 0.1, a + 0.45)), w=680, size=42)
    return im

def sc_indigenous(t, a, b):
    im = K.bg((44, 34, 24), (78, 56, 36)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1220, W, H), fill=(118, 92, 58))
    for i, tx in enumerate((260, 540, 820)):
        d.polygon([(tx - 90, 1220), (tx, 960 - (i % 2) * 40), (tx + 90, 1220)], fill=(214, 186, 142), outline=(92, 64, 36), width=4)
    T.tag(im, (W / 2, 430), "BOŞ DEĞİL · YERLİ HALKLARIN YURDU", bg=(156, 88, 38), size=30)
    return im

def sc_conflict(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((-86.0, 39.0)), P((-106.0, 41.0))], ease(prog(t, a + 0.15, b - 0.15)), col=RED, w=20)
        Q.marker(im, P((-106.0, 41.0)), a + 0.3, t, col=RED, r=16)
        T.tag(im, (W / 2, 430), "BATIYA GENİŞLEME VE ÇATIŞMALAR", bg=RED, size=32)
    return mp(t, [(a, -96.0, 39.0, 26), (b, -99.0, 40.0, 24)], ex)

def sc_end(t, a, b):
    im = K.bg((20, 28, 48), (34, 48, 78))
    Q.cball(im, W / 2, 1080, 124, "us", look=0.0, t=t)
    K.big_text(im, (W / 2, 500), "LOUISIANA 1803", size=90, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "KITA ÖLÇEĞİNDE YENİ GÜÇ", bg=US, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_orleans), (2, sc_napoleon), (3, sc_offer), (4, sc_area),
        (5, sc_price), (6, sc_jefferson), (7, sc_indigenous), (8, sc_conflict), (9, sc_end)]
heads = {0: ("1803", "Louisiana Satışı", "ABD · FR"), 4: ("2.14M KM²", "15 Milyon $", "ANLAŞMA"),
         7: ("GERÇEK", "Yerli Halklar", ""), 9: ("1803", "Louisiana", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 68), 0.09); m.bed(K.wind(dur, 105, fc=440), 0.05)
    m.add(ep.s(5), K.hit(130, 160, 0.35), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
