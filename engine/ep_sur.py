"""Sur Kuşatması (MÖ 332) — T1 sade harita & bilgi kartları + zaman atlamalı set + ateş gemisi + kızgın kum + tombolo."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s58_sur")
k = lambda f, i: Q.k(ep, f, i)
MAC, TYR, GOLD = (196, 52, 40), (48, 86, 146), (214, 170, 82)
SUR, CYP, SID = (35.2, 33.27), (33.4, 35.1), (35.38, 33.56)
MAP = T.Map(18, 46, 22, 43, 64, seed=58, grid=5, kx=0.85, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def coast_view(t, mole=0.0, tombolo=0.0):
    """Kıyı (sağ) - deniz - Sur adası (sol) kuşbakışı/perspektif harita."""
    im = Image.fromarray(T.sea_bg(58, top=(74, 142, 166), bot=(34, 96, 126))).convert("RGBA"); d = ImageDraw.Draw(im)
    # sağda anakara kıyısı
    d.polygon([(780, 0), (W, 0), (W, H), (750, H), (800, 1400), (770, 960), (810, 500)], fill=(216, 198, 154))
    d.line([(780, 0), (810, 500), (770, 960), (800, 1400), (750, H)], fill=(140, 120, 86), width=8)
    # biriken kum (tombolo)
    if tombolo > 0:
        w = 40 + 210 * tombolo
        d.polygon([(380, 1020 - w * 0.4), (790, 1020 - w), (790, 1020 + w), (380, 1020 + w * 0.4)], fill=(224, 206, 162))
    # taş ve tahta set
    if mole > 0:
        x1 = 790; x0 = 790 - 410 * mole
        d.rectangle((x0, 995, x1, 1045), fill=(150, 134, 108), outline=(100, 88, 70), width=4)
        for sx in range(int(x0), x1, 28): d.line([(sx, 995), (sx, 1045)], fill=(110, 84, 56), width=4)
    # Sur adası ve surları
    d.ellipse((150, 820, 440, 1240), fill=(210, 192, 150), outline=(140, 120, 86), width=6)
    d.rounded_rectangle((190, 870, 400, 1180), 40, fill=(196, 178, 142), outline=(120, 100, 76), width=10)
    for ay in range(885, 1170, 34):
        d.rectangle((392, ay, 412, ay + 18), fill=(160, 144, 116))
    return im

def sc_hook(t, a, b):
    im = coast_view(t, mole=ease(prog(t, a + 0.3, b - 0.3)))
    Q.person(im, 910, 1480, 0.95, (150, 36, 36), head="greek", arm=0.6, a=1.0)
    T.chip(im, (W / 2, 420), "DENİZİ DOLDURAN İSKENDER", a=ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (295, 1020), "SUR ADASI", bg=TYR, size=30)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(SUR), a + 0.2, t, col=TYR, r=15)
        T.label(im, tuple(P(SUR) + (-70, -40)), "SUR", size=34, col=TYR)
        T.label(im, tuple(P(CYP) + (0, -50)), "KIBRIS", size=28, col=(70, 60, 46))
        T.chip(im, (W / 2, 1340), "KIYIDAN ≈ 800 METRE AÇIKTA", a=ease(prog(t, k("sekiz", 1), k("sekiz", 1) + 0.4)))
        T.year_card(im, W / 2, 580, "MÖ 332", "FENİKE KIYISI", fade(t, a + 0.1, k("sekiz", 1)))
    return mp(t, [(a, 33.5, 34.4, 13), (b, 34.9, 33.5, 7)], ex)

def sc_gates(t, a, b):
    im = K.sea_side(t, hz=1080, sky=((130, 190, 226), (246, 226, 186)), water=((40, 140, 170), (20, 80, 110)))
    d = ImageDraw.Draw(im)
    Q.wall_seg(d, 100, W - 100, 1120, 440, col=(212, 192, 152))
    # büyük sur kapısı kapanıyor
    u = ease(prog(t, a + 0.2, a + 1.2))
    d.rounded_rectangle((420, 820, 660, 1120), 60, fill=(40, 32, 26))
    d.rectangle((426, 840, 426 + 116 * u, 1120), fill=(120, 80, 46), outline=(80, 54, 30), width=4)
    d.rectangle((654 - 116 * u, 840, 654, 1120), fill=(120, 80, 46), outline=(80, 54, 30), width=4)
    Q.flag(im, 540, 520, TYR, s=1.1, t=t)
    T.chip(im, (W / 2, 420), "KAPILAR KAPANDI", a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_mole(t, a, b):
    u = ease(prog(t, a + 0.2, b - 0.2))
    im = coast_view(t, mole=u)
    d = ImageDraw.Draw(im)
    # çalışan askerler / taş bloklar
    for j in range(5):
        px = 780 - 380 * u * (j / 4); d.rectangle((px - 16, 1008, px + 16, 1034), fill=(180, 166, 140))
    T.chip(im, (W / 2, 420), "TAŞ VE TAHTADAN DEV SET", a=ease(prog(t, a + 0.2, a + 0.6)))
    Q.counter(im, (W / 2, 620), f"{int(800 * u)} m", "DENİZ İÇİNE YOL", a=ease(prog(t, a + 0.3, a + 0.7)), size=120)
    return im

def sc_fire(t, a, b):
    im = K.sea_side(t, hz=1020, sky=((140, 170, 196), (240, 190, 140)), water=((40, 120, 146), (18, 66, 94)))
    d = ImageDraw.Draw(im)
    d.rectangle((620, 1020, W, 1120), fill=(156, 138, 110))
    burn = ease(prog(t, k("kuşatma", 4), b))
    Q.siege_tower(d, 740, 1025, 0.9, burn=burn); Q.siege_tower(d, 930, 1025, 0.85, burn=burn)
    u = ease(prog(t, a + 0.1, k("kuşatma", 4)))
    Q.trireme(im, 140 + 420 * u, 1260, 560, t=t, col=(140, 54, 40), fire=1.0)
    if burn > 0.1:
        lay = Q.layer(); dl = ImageDraw.Draw(lay)
        for j in range(5): K.fire(dl, 720 + j * 55, 760 + (j % 2) * 140, 1.3 * burn, t, seed=j)
        im.alpha_composite(lay); K.smoke(im, [(740, 680), (920, 680)], t, k("kuşatma", 4), col=(80, 74, 70), rise=320)
    T.tag(im, (W / 2, 430), "ATEŞ GEMİSİ", bg=MAC, size=44, a=ease(prog(t, k("ateşe", 4), k("ateşe", 4) + 0.4)))
    return im

def sc_sand(t, a, b):
    im = K.bg((160, 196, 220), (246, 224, 180)); d = ImageDraw.Draw(im)
    Q.wall_seg(d, 0, 560, 1740, 980, col=(204, 184, 146))
    # kalkanlardan dökülen kızgın kum
    d.ellipse((460, 700, 600, 780), fill=(180, 120, 60), outline=(120, 80, 40), width=4)
    u = prog(t, k("kızgın", 5), b)
    if u > 0:
        r = np.random.default_rng(5)
        for j in range(60):
            ph = (u * 1.8 + r.random()) % 1.0; sx = 540 + (r.random() - 0.3) * 140 + ph * 80; sy = 760 + ph * 820
            d.ellipse((sx - 6, sy - 6, sx + 6, sy + 6), fill=(250, 140, 40))
    Q.person(im, 410, 760, 0.72, TYR, head="turban", look=1, arm=0.8)
    Q.person(im, 720, 1660, 0.9, MAC, head="greek", look=-1, arm=0.2, mouth=0.7)
    T.tag(im, (W / 2, 420), "KIZGIN KUM", bg=(210, 90, 30), size=48, a=ease(prog(t, k("kızgın", 5), k("kızgın", 5) + 0.4)))
    return im

def sc_fleet(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.2, b - 0.2))
        for pt in ((33.8, 34.3), (35.0, 33.9)):
            T.arrow(im, [P(pt), P(((pt[0] + SUR[0]) / 2, (pt[1] + SUR[1]) / 2 - 0.3)), P(SUR)], u, col=MAC, w=20)
            p = P(pt) + (P(SUR) - P(pt)) * u; Q.trireme(im, p[0], p[1], 190, t=t, col=MAC, flip=pt[0] > SUR[0])
        Q.marker(im, P(SUR), a + 0.1, t, col=TYR, r=14)
        Q.counter(im, (W / 2, 560), "200+", "FENİKE VE KIBRIS GEMİSİ", a=ease(prog(t, k("iki", 6), k("iki", 6) + 0.4)), size=140)
    return mp(t, [(a, 34.4, 34.3, 8.5), (b, 35.0, 33.4, 5.5)], ex)

def sc_breach(t, a, b):
    im = K.sea_side(t, hz=1060, sky=((140, 186, 214), (242, 222, 186)), water=((36, 130, 160), (16, 70, 100)))
    d = ImageDraw.Draw(im)
    hit_t = k("surları", 7)
    Q.wall_seg(d, 560, W, 1120, 440, col=(208, 188, 150))
    if t > hit_t:  # surda gedik
        d.polygon([(560, 820), (680, 960), (650, 1120), (560, 1120)], fill=(50, 42, 36))
        K.smoke(im, [(610, 960)], t, hit_t, col=(180, 166, 146), rise=240)
    ram = 60 * math.sin(min(1.0, prog(t, a + 0.4, hit_t + 0.2)) * math.pi)
    Q.trireme(im, 330 + ram, 1180, 620, t=t, col=MAC)
    d.line([(360 + ram, 1040), (600 + ram, 1040)], fill=(100, 64, 36), width=26)  # gemi üstü koçbaşı
    Q.counter(im, (W / 2, 520), "7 AY", "KUŞATMA SONUNDA DÜŞTÜ", a=fade(t, a + 0.1, hit_t + 0.8), size=150)
    T.tag(im, (W / 2, 520), "GEMİLERDEN KOÇBAŞI", bg=MAC, size=40, a=ease(prog(t, hit_t, hit_t + 0.4)))
    return im

def sc_tombolo(t, a, b):
    u = ease(prog(t, a + 0.3, b - 0.1))
    im = coast_view(t, mole=1.0, tombolo=u)
    T.chip(im, (W / 2, 420), "BİRİKEN KUM HARİTAYI DEĞİŞTİRDİ", a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (580, 1280), "KUM BİRİKİMİ (TOMBOLO)", bg=(150, 110, 60), size=32, a=u)
    return im

def sc_end(t, a, b):
    im = coast_view(t, mole=1.0, tombolo=1.0); d = ImageDraw.Draw(im)
    # setin altındaki gömülü iz (kesikli çizgi)
    for x in range(410, 770, 44): d.rectangle((x, 1005, x + 26, 1035), fill=(130, 104, 72))
    T.chip(im, (W / 2, 520), "BUGÜN BİR YARIMADA", a=ease(prog(t, a + 0.2, a + 0.6)), size=34)
    T.tag(im, (W / 2, 650), "İSKENDER'İN SETİ TOPRAĞIN ALTINDA", bg=MAC, size=34, a=ease(prog(t, k("altında", 9) - 0.8, k("altında", 9))))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_gates), (3, sc_mole), (4, sc_fire), (5, sc_sand), (6, sc_fleet), (7, sc_breach), (8, sc_tombolo), (9, sc_end)]
heads = {0: ("MÖ 332", "Sur Kuşatması", "FENİKE"), 1: ("MÖ 332", "Ada Şehri", "DOĞU AKDENİZ"), 3: ("OCAK MÖ 332", "Denizdeki Set", "SUR"),
         4: ("MÖ 332", "Direniş", "SUR"), 6: ("MÖ 332", "Abluka", "200+ GEMİ"), 7: ("TEMMUZ MÖ 332", "Şehir Düştü", "SUR"),
         8: ("YÜZYILLAR", "Değişen Harita", "LÜBNAN"), 9: ("BUGÜN", "Sur Yarımadası", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 58), 0.22); m.bed(K.crackle(dur, 12, rate=6), 0.04)
    # antik lir benzeri yumuşak tonlar
    notes = [220, 261.6, 293.7, 329.6, 293.7, 261.6]
    for j in range(int(dur / 1.4)): m.add(j * 1.4, K.tone(notes[j % len(notes)], 1.3, 0.04, 0.7), 0.07)
    m.add(ep.s(4), K.boom(1.4, 1, 52), 0.28)
    m.add(k("surları", 7), K.boom(1.8, 2, 42), 0.45)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
