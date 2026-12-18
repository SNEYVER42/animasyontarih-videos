"""İlk Kıtalararası Demiryolu (1869) — T1 ABD haritası + iki hat + Q.train + Promontory 1869."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s79_demiryolu")
k = lambda f, i: Q.k(ep, f, i)
US, GOLD = (30, 56, 130), (214, 170, 62)
OMA, PRO, SAC = (-95.9, 41.25), (-112.5, 41.6), (-121.5, 38.6)
MAP = T.Map(-135, -62, 18, 56, 22, seed=79, grid=10, kx=0.82, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def tracks_bg(t):
    im = K.bg((134, 186, 224), (246, 224, 182)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(176, 150, 96))
    d.line([(0, 1360), (W, 1360)], fill=(90, 74, 56), width=14)
    for rx in range(20, W, 56): d.rectangle((rx, 1352, rx + 18, 1384), fill=(96, 62, 34))
    return im, d

def sc_hook(t, a, b):
    im, d = tracks_bg(t)
    Q.train(im, 420 + (t - a) * 50, 1355, 760, t=t)
    Q.vs_card(im, "6 AY", "2 HAFTA", (180, 44, 40), US, a=ease(prog(t, a + 0.1, a + 0.45)), y=540, lsub="ESKİ KARA YOLU", rsub="TRENLE YOLCULUK", size=115)
    return im

def sc_act(t, a, b):
    im, d = Q.room(wall=(224, 212, 186), floor=(132, 92, 58))
    Q.cball(im, 280, 1300, 115, "us", look=0.5, t=t); Q.cball(im, 800, 1300, 115, "us", look=-0.5, t=t)
    T.year_card(im, W / 2, 520, "1862", "DEMİRYOLU YASASI", ease(prog(t, a + 0.1, a + 0.5)), sub="İki şirket yarıştı")
    return im

def sc_race(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(OMA), P(PRO)], u, col=US, w=20)
        T.arrow(im, [P(SAC), P(PRO)], u, col=(196, 44, 38), w=20)
        T.label(im, tuple(P(OMA) + (0, -40)), "DOĞU HATTI", size=24, col=US)
        T.label(im, tuple(P(SAC) + (20, -40)), "BATI HATTI", size=24, col=(196, 44, 38))
    return mp(t, [(a, -108, 40, 44), (b, -110, 40, 38)], ex)

def sc_workers(t, a, b):
    im, d = tracks_bg(t)
    K.mountains(d, 1280, 280, (140, 124, 108), seed=79, peaks=4, snow=(240, 240, 240))
    for j in range(4): Q.person(im, 200 + j * 220, 1440, 0.72, (74, 92, 118), head="cap", arm=0.6)
    T.chip(im, (W / 2, 440), "ZORLU DAĞ VE İKLİMDE RAY DÖŞENDİ", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return im

def sc_utah(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(OMA), P(PRO)], 1.0, col=US, w=18); T.arrow(im, [P(SAC), P(PRO)], 1.0, col=(196, 44, 38), w=18)
        Q.marker(im, P(PRO), a + 0.1, t, col=GOLD, r=18)
        T.tag(im, tuple(P(PRO) + (0, -70)), "PROMONTORY, UTAH", bg=US, size=28)
        T.year_card(im, W / 2, 540, "1869", "10 MAYIS · BİRLEŞME", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -111, 40.5, 28), (b, -112.5, 41.2, 20)], ex)

def sc_speed(t, a, b):
    im, d = tracks_bg(t)
    Q.train(im, ((t - a) * 320) % (W + 400) - 200, 1355, 760, t=t * 1.5)
    T.chip(im, (W / 2, 460), "GÖÇ · POSTA · YÜK HIZLANDI", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_impact(t, a, b):
    im, d = tracks_bg(t)
    d.polygon([(0, 1140), (300, 1080), (680, 1160), (W, 1100), (W, 1280), (0, 1280)], fill=(150, 136, 94))
    Q.person(im, 320, 1460, 0.9, (140, 86, 54), head="fez" if False else None, look=1)
    T.card(im, (200, 440, W - 200, 700), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 540), "AĞIR ETKİ", font=T.font("serif_b", 52), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 630), "YEREL HALKLAR VE YABAN HAYATI", font=T.font("sans_b", 28), fill=GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_market(t, a, b):
    im, d = Q.room(wall=(34, 40, 48), floor=(24, 28, 34), y=1560)
    Q.chart(im, (180, 560, 900, 1060), [0.16, 0.28, 0.46, 0.72, 0.94], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, label="İÇ PAZAR VE EKONOMİK ÖLÇEK", ylab=("1862", "1870+"))
    return im

def sc_network(t, a, b):
    def ex(im, P, t):
        for p0, p1 in ((OMA, PRO), (SAC, PRO), ((-87.6, 41.8), OMA), ((-74.0, 40.7), (-87.6, 41.8)), ((-96.8, 32.8), OMA)):
            T.arrow(im, [P(p0), P(p1)], ease(prog(t, a + 0.1, b - 0.1)), col=US, w=14)
        T.chip(im, (W / 2, 440), "AĞ KITANIN GENELİNE YAYILDI", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -98, 39, 54), (b, -96, 39, 50)], ex)

def sc_end(t, a, b):
    im, d = tracks_bg(t)
    Q.train(im, 540, 1355, 820, t=t)
    K.big_text(im, (W / 2, 520), "10 MAYIS 1869", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.chip(im, (W / 2, 660), "MESAFEYİ KÜÇÜLTEN ÇELİK RAYLAR", a=ease(prog(t, a + 0.3, a + 0.7)), size=28)
    return im

cuts = [(0, sc_hook), (1, sc_act), (2, sc_race), (3, sc_workers), (4, sc_utah), (5, sc_speed), (6, sc_impact), (7, sc_market), (8, sc_network), (9, sc_end)]
heads = {0: ("1869", "Kıtalararası Demiryolu", "ABD"), 2: ("1862-1869", "İki Şirketin Yarışı", "KUZEY AMERİKA"), 4: ("10 MAYIS 1869", "Birleşme", "UTAH"),
         7: ("EKONOMİ", "Bağlanan Pazarlar", "ABD"), 9: ("1869", "Demiryolu", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 79, fc=480), 0.14)
    for j in range(int(dur / 0.45)): m.add(j * 0.45, K.hit(j, 140 if j % 2 == 0 else 180, 0.10), 0.08 if j % 2 == 0 else 0.05)  # tren rayı ritmi
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
