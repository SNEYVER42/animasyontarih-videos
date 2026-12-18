"""Tsushima (1905) — T2 T.Globe dünya rotası + yakın plan zırhlılar + T8 Dogger Bank gecesi + T-manevrası."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s61_tsushima")
k = lambda f, i: Q.k(ep, f, i)
RU, JP, UK = (40, 74, 170), (200, 30, 40), (30, 54, 126)
CAPE = [(21, 56.5), (10, 57), (2, 54.5), (-5, 48), (-16, 26), (-18, 12), (-10, -5), (12, -26), (19, -35), (34, -30), (48, -13), (75, 4), (104, 1.3), (118, 18), (129.3, 34.4)]
SUEZ = [(2, 54.5), (-6, 36), (14, 36), (32.5, 30), (43, 12.6), (48, -13)]
G = T.Globe(tex_ppd=10, seed=61)
MAP = T.color_map(112, 138, 26, 44, 75, seed=61, kx=0.8)
PA, TSU = (121.25, 38.8), (129.3, 34.4)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def globe_scene(t, a, b, lon0, lat0, u_cape, u_suez=0.0):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=61, ymax=H)
    im = Q.globe_img(G, lon0, lat0, 560, W / 2, 1020, bg)
    p, vis = Q.globe_route(im, CAPE, u_cape, lon0, lat0, 560, W / 2, 1020, col=(210, 44, 44), w=14)
    if u_suez > 0: Q.globe_route(im, SUEZ, u_suez, lon0, lat0, 560, W / 2, 1020, col=(240, 180, 60), w=9)
    if vis: Q.warship(im, p[0], p[1], 170, (92, 96, 104), "runavy", t, kind="battle", smoke=False)
    return im

def sc_hook(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = globe_scene(t, a, b, -10 + 110 * u, 16 - 10 * math.sin(u * math.pi), u)
    T.tag(im, (W / 2, 420), "DÜNYANIN YARISI", bg=RU, size=44, a=ease(prog(t, a + 0.15, a + 0.5)))
    return im

def sc_pa(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(PA), a + 0.1, t, col=RU, r=15)
        for j in range(3): Q.warship(im, *(P((121.6, 38.2)) + (j * 55, j * 30)), 160, (190, 194, 200), "jpnavy", t + j, kind="battle", flip=True)
        T.tag(im, tuple(P(PA) + (0, -90)), "PORT ARTHUR", bg=RU, size=30)
        T.year_card(im, W / 2, 560, "1904", "UZAK DOĞU", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 124, 37, 16), (b, 122, 38.4, 10)], ex)

def sc_baltic(t, a, b):
    im = K.sea_side(t, hz=900, sky=((120, 160, 196), (220, 224, 228)), water=((36, 106, 138), (18, 60, 88)))
    u = (t - a) * 24
    Q.warship(im, 320 + u, 1320, 740, (70, 76, 86), "runavy", t, kind="battle")
    Q.warship(im, 820 + u * 0.8, 1180, 560, (76, 82, 92), "runavy", t + 1, kind="cruiser")
    Q.cball(im, 820, 620, 110, "ru", look=0.6, angry=True, t=t)
    T.tag(im, (W / 2, 430), "BALTIK FİLOSU YOLA ÇIKTI", bg=RU, size=34, a=ease(prog(t, a + 0.15, a + 0.5)))
    return im

def sc_dogger(t, a, b):
    im = K.sea_side(t, hz=920, sky=((20, 28, 46), (40, 54, 80)), water=((18, 48, 70), (10, 24, 40)), night=0.75)
    ang = 0.25 + 0.18 * math.sin(t * 2.5)
    Q.searchlight(im, 760, 1210, math.pi - ang, L=1200, a=0.7)
    Q.warship(im, 820, 1300, 620, (70, 76, 86), "runavy", t, kind="battle", flip=True)
    Q.warship(im, 250, 1460, 460, (130, 70, 40), "uk", t + 1, kind="fishing")
    for j in range(4): Q.gunflash(im, 640, 1280, t, k("ateş", 3) + j * 0.35, 62); Q.splash(im, 320 + j * 60, 1480, t, k("ateş", 3) + 0.2 + j * 0.35)
    T.tag(im, (W / 2, 520), "KUZEY DENİZİ · GECE PANİĞİ", bg=(40, 36, 34), size=34, a=ease(prog(t, a + 0.15, a + 0.5)))
    T.tag(im, (260, 1240), "İNGİLİZ BALIKÇILARI", bg=UK, size=26, a=ease(prog(t, k("ingiliz", 3), k("ingiliz", 3) + 0.4)))
    return im

def sc_aurora(t, a, b):
    im = K.sea_side(t, hz=920, sky=((24, 32, 50), (48, 60, 86)), water=((20, 50, 72), (10, 26, 44)), night=0.7)
    Q.warship(im, 340, 1420, 760, (76, 82, 92), "runavy", t, kind="cruiser", fire=0.8)
    Q.gunflash(im, 420, 1380, t, a + 0.3, 90); K.smoke(im, [(380, 1300)], t, a + 0.3, col=(80, 74, 70), rise=260)
    Q.cball(im, 820, 620, 140, "uk", look=-0.6, angry=True, t=t)
    T.tag(im, (340, 1180), "KENDİ KRUVAZÖRÜ: AURORA", bg=RU, size=28)
    T.tag(im, (W / 2, 430), "İNGİLTERE İLE SAVAŞ EŞİĞİ", bg=UK, size=36, a=ease(prog(t, k("ingiltere", 4), k("ingiltere", 4) + 0.4)))
    return im

def sc_africa(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = globe_scene(t, a, b, 10 + 54 * u, -24 + 28 * u, 0.32 + 0.56 * u, u_suez=min(1.0, u * 1.4))
    Q.counter(im, (W / 2, 480), f"{int(1 + 220 * u)} GÜN", "AFRİKA + SÜVEYŞ ROTASI", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_fallen(t, a, b):
    im = K.sea_side(t, hz=980, sky=((120, 110, 110), (220, 150, 100)), water=((36, 94, 116), (18, 48, 68)))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 820), (300, 700), (680, 800), (1080, 720), (1080, 1000), (0, 1000)], fill=(120, 108, 96))
    for j in range(5): K.fire(d, 200 + j * 180, 960, 1.3, t, seed=j)
    K.smoke(im, [(260, 840), (640, 840)], t, a + 0.1, col=(70, 64, 60), rise=320)
    Q.flag(im, 540, 640, "jp", s=1.2, t=t)
    T.tag(im, (W / 2, 500), "OCAK 1905 · PORT ARTHUR DÜŞTÜ", bg=JP, size=34, a=ease(prog(t, a + 0.15, a + 0.5)))
    return im

def sc_togo(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.2, b - 0.2))
        T.arrow(im, [P((126.5, 29.0)), P((128.2, 32.0)), P(TSU)], u, col=RU, w=22)
        for j in range(4): Q.warship(im, *(P((128.9 + j * 0.35, 34.3))), 180, (190, 194, 200), "jpnavy", t + j, kind="battle", flip=True)
        T.tag(im, tuple(P(TSU) + (0, 90)), "TSUSHİMA BOĞAZI", bg=JP, size=30)
        T.year_card(im, W / 2, 560, "1905", "MAYIS · AMİRAL TOGO", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 127.5, 32.5, 11), (b, 129.0, 34.2, 7.5)], ex)

def sc_battle(t, a, b):
    im = K.sea_side(t, hz=900, sky=((160, 150, 144), (240, 190, 140)), water=((30, 100, 130), (14, 52, 78)), swell=1.5)
    sink = ease(prog(t, k("battı", 8), b))
    Q.warship(im, 320, 1120, 520, (186, 190, 196), "jpnavy", t, kind="battle")
    Q.warship(im, 820, 1120, 440, (186, 190, 196), "jpnavy", t + 1, kind="cruiser")
    Q.warship(im, 360, 1460 + 110 * sink, 640, (70, 76, 86), "runavy", t, kind="battle", tilt=0.28 * sink, fire=1.0)
    Q.warship(im, 820, 1560 + 80 * sink, 540, (70, 76, 86), "runavy", t + 1, kind="battle", tilt=-0.22 * sink, fire=0.8)
    for j in range(5): Q.gunflash(im, 340 + j * 80, 1100, t, a + 0.2 + j * 0.4, 64); Q.splash(im, 420 + j * 110, 1480, t, a + 0.4 + j * 0.4)
    T.tag(im, (W / 2, 540), "T-MANEVRASI · 2 GÜNDE İMHA", bg=JP, size=38, a=ease(prog(t, a + 0.15, a + 0.5)))
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=900, sky=((120, 170, 210), (242, 224, 190)), water=((34, 118, 148), (16, 66, 94)))
    Q.warship(im, 540, 1480, 780, (70, 76, 86), "runavy", t, kind="battle", tilt=0.35, fire=0.7)
    Q.vs_card(im, "33 BİN", "2", RU, JP, a=ease(prog(t, a + 0.1, a + 0.4)), y=620, lsub="KİLOMETRE YOL", rsub="GÜNDE BİTTİ", size=125)
    return im

cuts = [(0, sc_hook), (1, sc_pa), (2, sc_baltic), (3, sc_dogger), (4, sc_aurora), (5, sc_africa), (6, sc_fallen), (7, sc_togo), (8, sc_battle), (9, sc_end)]
heads = {0: ("1904-1905", "Dünyayı Dolaşan Filo", "RUSYA"), 1: ("1904", "Port Arthur", "UZAK DOĞU"), 3: ("EKİM 1904", "Dogger Bank", "KUZEY DENİZİ"),
         5: ("7+ AY", "33.000 km Rota", "AFRİKA"), 6: ("OCAK 1905", "Port Arthur Düştü", "MANÇURYA"), 7: ("MAYIS 1905", "Tsushima", "JAPON DENİZİ"), 9: ("1905", "Tsushima", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 61), 0.25)
    m.add(0.4, K.tone(110, 1.8, 0.1, 0.6), 0.12); m.add(ep.s(5), K.tone(98, 2.0, 0.1, 0.7), 0.10)  # gemi düdüğü
    for j in range(4): m.add(k("ateş", 3) + j * 0.35, K.boom(1.0, j, 52), 0.28)
    for j in range(6): m.add(ep.s(8) + j * 0.45, K.boom(1.3, j + 20, 44), 0.36)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
