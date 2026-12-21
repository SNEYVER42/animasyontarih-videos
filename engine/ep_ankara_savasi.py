"""Ankara Savaşı (1402) — Çubuk Ovası, Bayezid vs Timur, savaş filleri, saf değiştirme, Fetret Devri."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s121_ankara_savasi")
OTT, TIM, GOLD, SAND = (186, 36, 40), (40, 88, 138), (222, 180, 68), (206, 174, 120)
ANK, IST, EAST = (32.86, 39.93), (28.98, 41.01), (42.5, 39.8)
MAP = T.color_map(18, 52, 26, 54, 40, seed=121, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def draw_elephant(d, x, y, s=1.0, col=(108, 104, 100)):
    d.ellipse((x - 58 * s, y - 42 * s, x + 58 * s, y + 26 * s), fill=col)
    d.ellipse((x - 86 * s, y - 48 * s, x - 34 * s, y + 2 * s), fill=col)
    d.line([(x - 80 * s, y - 10 * s), (x - 94 * s, y + 36 * s)], fill=col, width=max(3, int(14 * s)))
    d.polygon([(x - 74 * s, y - 6 * s), (x - 108 * s, y + 10 * s), (x - 70 * s, y + 8 * s)], fill=(244, 236, 214))
    for lx in (-38, -14, 18, 42): d.rectangle((x + lx * s - 8 * s, y + 12 * s, x + lx * s + 8 * s, y + 54 * s), fill=col)
    d.rectangle((x - 28 * s, y - 74 * s, x + 28 * s, y - 34 * s), fill=TIM, outline=GOLD, width=3)

def sc_hook(t, a, b):
    im = K.bg((38, 22, 24), (72, 32, 30))
    Q.person(im, 320, 1430, 0.96, OTT, head="turban", beard=(52, 40, 32), arm=0.2)
    Q.person(im, 760, 1430, 0.96, TIM, head="turban", beard=(124, 112, 98), arm=0.5)
    T.year_card(im, W / 2, 520, "1402", "TEK GÜNDE DÖNEN TAHT", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_leaders(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(IST), P(ANK)], u, col=OTT, w=18)
        T.arrow(im, [P(EAST), P(ANK)], u, col=TIM, w=18)
        Q.marker(im, P(ANK), a + 0.2, t, col=GOLD, r=18)
        T.tag(im, tuple(P(ANK) + (0, 68)), "ANKARA", bg=GOLD, size=26)
        T.tag(im, (W / 2, 430), "BAYEZİD VE EMİR TİMUR", bg=TIM, size=34)
    return mp(t, [(a, 34.5, 40.0, 14), (b, 33.8, 40.0, 12)], ex)

def sc_tension(t, a, b):
    im = K.bg((28, 32, 42), (52, 46, 40))
    Q.vs_card(im, "OSMANLI", "TİMUR", OTT, TIM, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ANADOLU HÂKİMİYETİ", rsub="ORTA ASYA GÜCÜ", size=92)
    T.tag(im, (W / 2, 430), "ANADOLU BEYLİKLERİ GERİLİMİ", bg=GOLD, size=32)
    return im

def sc_cubuk(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P((33.03, 40.24)), a + 0.1, t, col=OTT, r=18)
        T.tag(im, tuple(P((33.03, 40.24)) + (0, -68)), "ÇUBUK OVASI", bg=OTT, size=28)
        T.year_card(im, W / 2, 520, "28 TEM", "1402 · ÇUBUK OVASI", ease(prog(t, a + 0.1, a + 0.45)))
    return mp(t, [(a, 33.0, 40.2, 10), (b, 33.0, 40.2, 8.5)], ex)

def sc_elephants(t, a, b):
    im = K.bg((148, 186, 218), (236, 212, 168)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, H), fill=SAND)
    u = ease(prog(t, a + 0.05, b - 0.05))
    draw_elephant(d, 740 - u * 160, 1200, 1.35)
    draw_elephant(d, 860 - u * 130, 1340, 1.1)
    T.army(im, (260, 1280), OTT, OTT, n=(4, 3), s=2.1, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "SÜVARİ VE SAVAŞ FİLLERİ", bg=TIM, size=34)
    return im

def sc_defection(t, a, b):
    im = K.bg((154, 186, 212), (232, 206, 164)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, H), fill=SAND)
    u = ease(prog(t, a + 0.1, b - 0.15))
    T.army(im, (240, 1280), OTT, OTT, n=(3, 3), s=2.0, hat="shako", t=t)
    T.army(im, (820, 1280), TIM, TIM, n=(3, 3), s=2.0, hat="shako", t=t)
    T.arrow(im, [(420, 1080), (700, 1080)], u, col=GOLD, w=18)
    T.tag(im, (W / 2, 430), "BAZI BEYLİKLER SAF DEĞİŞTİRDİ", bg=GOLD, size=32)
    return im

def sc_center(t, a, b):
    im = K.bg((138, 124, 112), (208, 174, 132)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1160, W, H), fill=(184, 150, 104))
    T.army(im, (W / 2, 1280), OTT, GOLD, n=(5, 3), s=2.2, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "YENİÇERİLER VE SIRP MÜTTEFİKLER", bg=OTT, size=30)
    return im

def sc_capture(t, a, b):
    im = K.bg((34, 24, 24), (58, 30, 28))
    Q.cball(im, W / 2, 1080, 116, "ott", look=-0.2, scared=True, hat="fez", t=t)
    Q.sweat(im, W / 2 + 74, 990, 1.0, 0.9)
    T.tag(im, (W / 2, 430), "BAYEZİD ESİR DÜŞTÜ (1402)", bg=OTT, size=34)
    return im

def sc_fetret(t, a, b):
    im = K.bg((28, 30, 40), (54, 38, 36))
    T.year_card(im, W / 2, 540, "~11 YIL", "1402-1413 · FETRET DEVRİ", ease(prog(t, a + 0.1, a + 0.45)))
    Q.chart(im, (180, 880, W - 180, 1300), [0.9, 0.7, 0.42, 0.25, 0.35, 0.55], ease(prog(t, a + 0.2, b - 0.1)), col=OTT, label="DEVLET BÜTÜNLÜĞÜ", ylab=("1402", "1413"))
    return im

def sc_end(t, a, b):
    im = K.bg((36, 20, 22), (68, 28, 30))
    K.big_text(im, (W / 2, 520), "ANKARA 1402", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "MEHMED ÇELEBİ İLE YENİDEN BİRLİK", bg=OTT, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_leaders), (2, sc_tension), (3, sc_cubuk), (4, sc_elephants),
        (5, sc_defection), (6, sc_center), (7, sc_capture), (8, sc_fetret), (9, sc_end)]
heads = {0: ("1402", "Ankara Savaşı", "ANADOLU"), 4: ("MEYDAN", "Çubuk Ovası", "FİLLER"),
         8: ("1402-1413", "Fetret Devri", "KRİZ"), 9: ("1402", "Ankara Savaşı", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 56), 0.1); m.bed(K.wind(dur, 120, fc=460), 0.08)
    m.add(ep.s(4), K.hit(92, 118, 0.45), 0.22)
    m.add(ep.s(7), K.hit(80, 100, 0.5), 0.24)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
