"""Mansa Musa (1324) — T1 Sahra kervan rotası + T8 Kahire çarşısı + düşen altın grafiği + 1375 Katalan Atlası."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s60_mansa_musa")
k = lambda f, i: Q.k(ep, f, i)
GOLD, CRIM, MALI, EGY = (214, 170, 52), (170, 40, 36), (186, 130, 40), (48, 108, 90)
DARK_SKIN = (106, 68, 44)
NIANI, TIMB, CAIRO, MECCA = (-11.5, 11.4), (-3.0, 16.8), (31.24, 30.04), (39.8, 21.4)
MAP = T.Map(-32, 58, -16, 48, 32, seed=60, grid=10, kx=0.92, relief=True, land=(230, 212, 170), sea=(170, 194, 200))

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def desert(t):
    im = K.bg((146, 196, 230), (248, 224, 172)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1120), (260, 1050), (620, 1140), (900, 1060), (W, 1120), (W, H), (0, H)], fill=(224, 188, 126))
    d.polygon([(0, 1320), (420, 1240), (W, 1350), (W, H), (0, H)], fill=(210, 170, 104))
    return im, d

def sc_hook(t, a, b):
    im, d = desert(t)
    Q.person(im, 540, 1520, 1.05, (236, 190, 60), head="mali", skin=DARK_SKIN, beard=(30, 24, 20), arm=0.5, robe2=(170, 40, 36))
    Q.coin_rain(im, t, a + 0.1, n=48, a=0.95, y_end=1540)
    T.chip(im, (W / 2, 430), "ALTININ DEĞERİNİ DÜŞÜREN YOLCULUK", a=ease(prog(t, a + 0.15, a + 0.5)), size=28)
    return im

def sc_mali(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(NIANI), a + 0.2, t, col=MALI, r=16)
        T.label(im, tuple(P(NIANI) + (10, -50)), "MALİ İMPARATORLUĞU", size=30, col=CRIM)
        T.label(im, tuple(P(CAIRO) + (-20, -40)), "KAHİRE", size=28, col=EGY)
        T.year_card(im, W / 2, 560, "1324", "HAC YOLCULUĞU", ease(prog(t, a + 0.1, a + 0.5)), sub="Mansa Musa")
    return mp(t, [(a, 4, 20, 56), (b, -2, 16, 36)], ex)

def sc_caravan(t, a, b):
    im, d = desert(t)
    u = (t - a) * 55
    for j in range(5): Q.camel(d, -80 + ((j * 260 + u) % 1300), 1460 + (j % 2) * 90, 1.15, t=t)
    T.chip(im, (W / 2, 440), "BİNLERCE KİŞİ · DEVASA ALTIN YÜKÜ", a=ease(prog(t, a + 0.2, a + 0.6)), size=28)
    return im

def sc_sahara(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        pts = [P(NIANI), P(TIMB), P((10, 23.5)), P((21, 27.5)), P(CAIRO)]
        T.arrow(im, pts, u, col=GOLD, w=24)
        idx = min(3, int(u * 4)); q = pts[idx] + (pts[idx + 1] - pts[idx]) * (u * 4 - idx)
        Q.marker(im, q, a, t, col=CRIM, r=14)
        T.label(im, tuple(P((10, 22)) + (0, -40)), "SAHRA ÇÖLÜ", size=34, col=(120, 86, 48))
        T.label(im, tuple(P(CAIRO) + (-20, -44)), "KAHİRE", size=30, col=EGY)
    return mp(t, [(a, 10, 22, 52), (b, 20, 26, 40)], ex)

def sc_bazaar(t, a, b):
    im, d = Q.room(wall=(236, 212, 166), floor=(190, 152, 100), y=1440)
    # çarşı kemerleri ve kubbeler
    for x in (180, 540, 900): d.pieslice((x - 160, 440, x + 160, 860), 180, 360, fill=(214, 184, 134)); d.rectangle((x - 160, 650, x + 160, 1440), fill=(214, 184, 134))
    for x in (200, 880): d.rectangle((x - 120, 1280, x + 120, 1440), fill=(140, 96, 56))
    Q.person(im, 200, 1450, 0.78, EGY, head="turban", beard=(50, 40, 30), look=1)
    Q.person(im, 880, 1450, 0.78, (110, 76, 120), head="hood", look=-1)  # kapalı kıyafetli
    Q.person(im, 540, 1490, 0.96, (236, 190, 60), head="mali", skin=DARK_SKIN, arm=0.7)
    Q.coin_rain(im, t, k("altın", 4), n=36, a=0.9, x0=200, x1=880, y_end=1430)
    T.chip(im, (W / 2, 420), "KAHİRE ÇARŞISINDA BOL HARCAMA", a=ease(prog(t, a + 0.15, a + 0.5)), size=28)
    return im

def sc_drop(t, a, b):
    im, d = Q.room(wall=(44, 40, 36), floor=(32, 28, 24), y=1560)
    u = ease(prog(t, a + 0.2, b - 0.2))
    Q.chart(im, (180, 560, 900, 1060), [0.88, 0.85, 0.42, 0.26, 0.22], u, col=CRIM, label="KAHİRE'DE ALTIN DEĞERİ", ylab=("ÖNCE", "SONRA"))
    Q.coin_rain(im, t, a + 0.1, n=42, a=0.8, y_end=1600)
    T.tag(im, (W / 2, 1240), "PİYASA ALTINLA DOLDU · DEĞER DÜŞTÜ", bg=CRIM, size=32, a=ease(prog(t, k("değeri", 5), k("değeri", 5) + 0.4)))
    return im

def sc_omeri(t, a, b):
    im, d = Q.room(wall=(222, 198, 158), floor=(136, 94, 62))
    d.rectangle((480, 1240, 940, 1460), fill=(120, 80, 48))  # masa
    d.rectangle((560, 1180, 800, 1240), fill=(246, 236, 210))
    Q.person(im, 320, 1480, 0.95, (76, 96, 120), head="turban", beard=(210, 204, 196), look=1, arm=0.5)
    T.year_card(im, W / 2, 620, "12 YIL", "EL-ÖMERÎ'NİN KAYDI", ease(prog(t, k("on", 6), k("on", 6) + 0.4)), sub="Altın eski değerine dönmedi")
    return im

def sc_debt(t, a, b):
    im, d = Q.room(wall=(222, 196, 156), floor=(144, 102, 68))
    d.rectangle((140, 1320, 340, 1440), fill=(110, 74, 44)); d.rectangle((140, 1320, 340, 1350), fill=(70, 46, 26))  # boş sandık
    Q.person(im, 320, 1490, 0.95, (236, 190, 60), head="mali", skin=DARK_SKIN, look=1, arm=0.2)
    Q.person(im, 760, 1490, 0.95, EGY, head="turban", beard=(40, 36, 30), look=-1, arm=0.6)
    ac = ease(prog(t, a + 0.15, a + 0.5))
    T.card(im, (220, 460, 860, 780), ac)
    lay = Q.layer(); dl = ImageDraw.Draw(lay); A = int(255 * ac)
    dl.text((W / 2, 560), "BORÇ SENEDİ", font=T.font("serif_b", 54), fill=(246, 236, 210, A), anchor="mm")
    dl.text((W / 2, 670), "YÜKSEK FAİZLE BORÇ ALDI", font=T.font("sans_b", 32), fill=GOLD + (A,), anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_atlas(t, a, b):
    im = K.paper(base=(230, 206, 154)); d = ImageDraw.Draw(im)
    # Katalan Atlası minyatür çerçevesi & rüzgâr gülü hatları
    d.rectangle((80, 340, W - 80, 1540), outline=(140, 90, 44), width=8)
    for j in range(12):
        ang = j * math.pi / 6; d.line([(540, 960), (540 + 440 * math.cos(ang), 960 + 440 * math.sin(ang))], fill=(180, 130, 80, 140), width=2)
    d.rectangle((420, 1080, 660, 1380), fill=(176, 126, 44), outline=(110, 70, 24), width=6)  # taht
    Q.person(im, 540, 1380, 1.05, (48, 86, 146), head="mali", skin=DARK_SKIN, arm=0.8)
    d.ellipse((620, 1070, 690, 1140), fill=(246, 200, 44), outline=(150, 100, 20), width=5)  # elindeki altın
    T.year_card(im, W / 2, 540, "1375", "KATALAN ATLASI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        pts = [P(NIANI), P(TIMB), P((10, 23.5)), P(CAIRO), P(MECCA)]
        T.arrow(im, pts, ease(prog(t, a + 0.1, a + 1.4)), col=GOLD, w=24)
        for pt, nm in ((NIANI, "MALİ"), (CAIRO, "KAHİRE"), (MECCA, "HİCAZ")): T.tag(im, tuple(P(pt) + ((-50 if pt == MECCA else 0), -50)), nm, bg=CRIM, size=24)
        K.big_text(im, (W / 2, 560), "MANSA MUSA", size=110, col=(250, 232, 160), a=ease(prog(t, a + 0.15, a + 0.5)))
        T.chip(im, (W / 2, 680), "TEK YOLCULUKLA DALGALANAN PİYASA", a=ease(prog(t, a + 0.3, a + 0.7)), size=28)
    return mp(t, [(a, 16, 21, 58), (b, 20, 22, 54)], ex)

cuts = [(0, sc_hook), (1, sc_mali), (2, sc_caravan), (3, sc_sahara), (4, sc_bazaar), (5, sc_drop), (6, sc_omeri), (7, sc_debt), (8, sc_atlas), (9, sc_end)]
heads = {0: ("1324", "Altın Dağıtan Hükümdar", "MALİ"), 2: ("1324", "Kervan", "SAHRA"), 4: ("1324", "Kahire Çarşısı", "MISIR"),
         6: ("EL-ÖMERÎ", "12 Yıl Sonra", "KAHİRE"), 7: ("DÖNÜŞ YOLU", "Borç", "KAHİRE"), 8: ("1375", "Katalan Atlası", "AVRUPA"), 9: ("1324", "Mansa Musa", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 60, fc=520), 0.20)
    # Batı Afrika kora benzeri pentatonik telli notalar
    scale = [293.7, 329.6, 392.0, 440.0, 523.3, 440.0, 392.0]
    for j in range(int(dur / 0.85)):
        m.add(j * 0.85, K.tone(scale[(j * 3) % len(scale)], 0.9, 0.015, 0.55), 0.08)
    for j in range(5): m.add(ep.s(4) + 0.3 + j * 0.35, K.bell(1400 + j * 180, 0.4), 0.04)  # sikke tınısı
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
