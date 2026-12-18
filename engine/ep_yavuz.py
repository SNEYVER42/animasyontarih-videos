"""Yavuz ve Midilli (1914) — T3 countryball haritası + yakın plan büyük zırhlılar + liman/fes sahneleri."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s57_yavuz_midilli")
k = lambda f, i: Q.k(ep, f, i)
DE, UK, OTT, RU = (40, 40, 44), (30, 50, 120), (190, 24, 36), (40, 70, 170)
GREY = (104, 108, 116)
BONE, MES, MAL, MAT, AEG, DARD, IST = (7.5, 36.9), (15.55, 38.2), (14.5, 35.9), (22.5, 36.0), (25.2, 38.3), (26.4, 40.1), (29.0, 41.05)
ODE, SEV, NOV, FEO = (30.7, 46.45), (33.5, 44.6), (37.8, 44.7), (35.4, 45.0)
MAP = T.color_map(-2, 44, 28, 48, 90, seed=57, kx=0.8)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sea(t, sky=((130, 190, 232), (250, 232, 196)), hz=900, night=0.0):
    return K.sea_side(t, hz=hz, sky=sky, water=((40, 140, 170), (16, 70, 104)), night=night)

def sc_hook(t, a, b):
    im = sea(t)
    u = (t - a)
    Q.warship(im, 720 - u * 12, 1080, 760, GREY, "uk", t, kind="battle", a=0.9)
    Q.warship(im, 260 - u * 8, 1000, 520, GREY, "uk", t + 1, kind="cruiser", a=0.8)
    Q.warship(im, 520 + u * 30, 1420, 900, (92, 96, 104), "de", t, kind="battle")
    Q.warship(im, 120 + u * 34, 1600, 620, (98, 102, 110), "de", t + 2, kind="cruiser")
    for j, t0 in enumerate([a + 0.8, a + 1.6, a + 2.5, a + 3.3]): Q.splash(im, 300 + j * 190, 1500 + (j % 2) * 140, t, t0)
    Q.cball(im, 880, 520, 120, "de", look=-0.6, scared=True, t=t); Q.sweat(im, 980, 440, 1.6)
    Q.cball(im, 190, 560, 100, "uk", look=0.8, angry=True, t=t, a=ease(prog(t, k("ingiliz", 0), k("ingiliz", 0) + 0.4)))
    T.tag(im, (W / 2, 760), "AĞUSTOS 1914", bg=(40, 36, 34), size=44, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_algeria(t, a, b):
    tb = k("bombalayıp", 1)
    def ex(im, P, t):
        for j in range(5): Q.gunflash(im, *(P(BONE) + (j * 30 - 60, 10)), t, tb + j * 0.25, 60)
        u = ease(prog(t, tb + 0.6, b))
        T.arrow(im, [P(BONE), P((10, 37.6)), P(MES)], u, col=DE, w=26)
        p = P(BONE) + (P(MES) - P(BONE)) * u
        Q.warship(im, p[0] - 60, p[1] + 50, 230, (92, 96, 104), "de", t, kind="battle"); Q.warship(im, p[0] + 90, p[1] + 110, 170, (98, 102, 110), "de", t + 1, kind="cruiser")
        Q.cball(im, P(BONE)[0], P(BONE)[1] + 330, 95, ((246, 246, 246)), look=0.5, scared=True, t=t)
        T.tag(im, tuple(P(BONE) + (0, 200)), "CEZAYİR KIYISI", bg=(150, 110, 60), size=28)
        T.tag(im, (W / 2, 560), "GOEBEN", bg=DE, size=44, a=ease(prog(t, k("goeben", 1), k("goeben", 1) + 0.4)))
        T.tag(im, (W / 2, 660), "BRESLAU", bg=DE, size=40, a=ease(prog(t, k("breslau", 1), k("breslau", 1) + 0.4)))
    return mp(t, [(a, 9, 37.6, 15), (b, 11.5, 37.6, 13)], ex)

def sc_messina(t, a, b):
    im = Image.fromarray(np.clip(T.vgrad((140, 196, 230), (250, 226, 190)), 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    for j in range(7): d.rectangle((j * 160 - 20, 760 - (j % 3) * 60, j * 160 + 130, 1000), fill=(226, 206, 170)); d.rectangle((j * 160 + 20, 820 - (j % 3) * 60, j * 160 + 50, 870 - (j % 3) * 60), fill=(120, 90, 70))
    d.polygon([(0, 700), (300, 560), (560, 680), (820, 540), (1080, 660), (1080, 780), (0, 780)], fill=(150, 160, 120))
    d.rectangle((0, 1000, W, H), fill=(40, 130, 160)); d.rectangle((0, 980, W, 1010), fill=(120, 110, 100))
    Q.warship(im, 360, 1260, 820, (92, 96, 104), "de", t, kind="battle", smoke=False)
    Q.warship(im, 900, 1400, 560, (60, 56, 52), (20, 20, 20), t + 1, kind="fishing", smoke=False, flip=True)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for j in range(5):  # kömür yığını + kürekle taşıyan denizciler
        ph = (t * 1.2 + j * 0.37) % 1; x = 840 - ph * 360; y = 1200 - math.sin(ph * math.pi) * 120
        dl.ellipse((x - 16, y - 12, x + 16, y + 12), fill=(30, 30, 32, 255))
    im.alpha_composite(lay)
    for j, x in enumerate((560, 700, 840)):
        Q.person(im, x, 1250, 0.55, (30, 40, 70), head="cap", skin=(230, 190, 156), arm=0.5 + 0.5 * math.sin(t * 5 + j), a=1)
    tc = k("kural", 2); tg = k("bir", 2)
    Q.counter(im, (W / 2, 560), "24 SAAT", "TARAFSIZ LİMAN KURALI", a=fade(t, tc, tg + 0.3))
    Q.counter(im, (W / 2, 560), "≈ 36 SAAT", "MESSİNA'DA KALDILAR", a=ease(prog(t, tg, tg + 0.4)))
    Q.cball(im, 160, 860, 80, "it", look=0.6, t=t)
    T.tag(im, (W / 2, 760), "KÖMÜR ALMAN GEMİLERİNDEN, ELLE", bg=DE, size=32, a=ease(prog(t, k("kömürü", 2), k("kömürü", 2) + 0.4)))
    return im

def sc_slip(t, a, b):
    def ex(im, P, t):
        for j, c in enumerate(((17.5, 39.6), (19.0, 39.9), (12.5, 37.6))): Q.warship(im, *P(c), 190, GREY, "uk", t + j, kind="battle" if j % 2 == 0 else "cruiser")
        Q.cball(im, *(P((18.2, 40.6))), 90, "uk", look=-0.5, angry=True, t=t)
        T.tag(im, tuple(P((18.2, 40.6)) + (0, -140)), "İNGİLİZLER KUZEYDE BEKLİYOR", bg=UK, size=26)
        u = ease(prog(t, k("ama", 3), b - 0.1)); pts = [P(MES), P((17.5, 37.0)), P(MAT), P(AEG)]
        T.arrow(im, pts, u, col=DE, w=26)
        idx = min(2, int(u * 3)); q = pts[idx] + (pts[idx + 1] - pts[idx]) * (u * 3 - idx)
        Q.warship(im, q[0], q[1] + 40, 220, (92, 96, 104), "de", t, kind="battle")
        T.tag(im, tuple(P(AEG) + (0, 90)), "EGE", bg=(40, 110, 140), size=30, a=ease(prog(t, k("ege'ye", 3), k("ege'ye", 3) + 0.4)))
    return mp(t, [(a, 18, 38.4, 15), (b, 21, 38.0, 14)], ex)

def sc_dard(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.3, b - 0.2)); pts = [P((25.6, 39.6)), P((26.2, 40.05)), P((26.7, 40.25)), P((27.4, 40.5))]
        T.arrow(im, pts, u, col=DE, w=22)
        q = pts[min(2, int(u * 3))]; Q.warship(im, q[0], q[1] - 20, 260, (92, 96, 104), "de", t, kind="battle")
        Q.cball(im, *(P((27.6, 39.75))), 100, "ott", look=-0.5, scared=u < 0.6, t=t)
        T.tag(im, tuple(P((26.4, 40.1)) + (-150, 150)), "ÇANAKKALE BOĞAZI", bg=OTT, size=28)
        T.year_card(im, W / 2, 580, "10", "AĞUSTOS 1914", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 26.2, 40.0, 4.5), (b, 26.6, 40.2, 3.2)], ex)

def sc_seized(t, a, b):
    im = sea(t, sky=((170, 186, 200), (226, 220, 210)))
    d = ImageDraw.Draw(im); d.rectangle((0, 820, 340, 920), fill=(110, 100, 96)); d.rectangle((40, 640, 120, 820), fill=(90, 84, 80))
    tf = k("el", 5); sw = tf > t
    Q.warship(im, 560, 1180, 820, (110, 114, 120), "ott" if t < tf else "uk", t, kind="battle", smoke=False)
    Q.warship(im, 520, 1520, 760, (104, 108, 114), "ott" if t < tf + 0.3 else "uk", t + 1, kind="battle", smoke=False)
    T.tag(im, (560, 950), "SULTAN OSMAN-I EVVEL", bg=OTT, size=26); T.tag(im, (520, 1290), "REŞADİYE", bg=OTT, size=26)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for j in range(16): Q.coin(dl, 140 + (j % 8) * 110, 420 + (j // 8) * 80 + ((t * 300 + j * 40) % 160) * 0, 22, int(255 * fade(t, a + 0.2, tf)), spin=t * 5 + j)
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 610), "PARASI HALKIN BAĞIŞIYLA ÖDENDİ", bg=(150, 110, 60), size=32, a=ease(prog(t, k("halkın", 5), k("halkın", 5) + 0.4)))
    Q.cball(im, 880, 760, 110, "uk", look=-0.6, angry=True, t=t, a=ease(prog(t, tf - 0.2, tf + 0.2)))
    T.tag(im, (W / 2, 720), "İNGİLTERE EL KOYDU", bg=UK, size=40, a=ease(prog(t, tf, tf + 0.4)))
    return im

def sc_contract(t, a, b):
    im = K.paper(base=(222, 200, 160)); d = ImageDraw.Draw(im)
    T.card(im, (170, 520, 910, 1320), 1.0, bg=(246, 236, 210), border=(150, 110, 60))
    d.text((W / 2, 600), "SATIŞ SENEDİ", font=T.font("serif_b", 62), fill=(60, 44, 30), anchor="mm")
    for j in range(9): d.line([(230, 700 + j * 55), (850 - (j % 3) * 60, 700 + j * 55)], fill=(150, 130, 110), width=5)
    us = ease(prog(t, k("kâğıt", 6), k("kâğıt", 6) + 0.5))
    if us > 0:
        lay = K.layer(); dl = ImageDraw.Draw(lay); r = 120 + 100 * (1 - us)
        dl.ellipse((W / 2 + 140 - r, 1180 - r, W / 2 + 140 + r, 1180 + r), outline=(190, 30, 40, int(230 * us)), width=10)
        dl.text((W / 2 + 140, 1180), "SATILDI", font=T.font("sans_b", 46), fill=(190, 30, 40, int(230 * us)), anchor="mm"); im.alpha_composite(lay.rotate(-12, center=(W / 2 + 140, 1180)))
    Q.cball(im, 230, 1500, 120, "ott", look=0.6, t=t); Q.cball(im, 850, 1500, 120, "de", look=-0.6, t=t)
    T.tag(im, (W / 2, 420), "TARAFSIZLIĞI AŞMAK İÇİN", bg=OTT, size=36, a=ease(prog(t, k("tarafsızlığı", 6), k("tarafsızlığı", 6) + 0.4)))
    return im

def sc_fez(t, a, b):
    im = sea(t, sky=((150, 200, 236), (250, 230, 190)))
    tr = k("yavuz", 7); tf = k("fes", 7)
    Q.warship(im, 540, 1000, 900, (92, 96, 104), "de" if t < tr else "ott", t, kind="battle")
    T.tag(im, (540, 1130), "GOEBEN" if t < tr else "YAVUZ SULTAN SELİM", bg=DE if t < tr else OTT, size=34)
    T.tag(im, (540, 1210), "BRESLAU" if t < k("midilli", 7) else "MİDİLLİ", bg=DE if t < k("midilli", 7) else OTT, size=30)
    for j, x in enumerate((260, 540, 820)):
        drop = ease(prog(t, tf + j * 0.15, tf + j * 0.15 + 0.45))
        Q.person(im, x, 1640, 0.95, (230, 232, 236), head="cap" if drop < 0.5 else "fez", skin=(240, 204, 172), belt=(30, 40, 70), arm=0.2, mouth=0.4 if drop > 0.9 else 0)
        if 0 < drop < 1:
            dd = ImageDraw.Draw(im); y = 900 + drop * 400; dd.polygon([(x - 38, y + 60), (x - 30, y), (x + 30, y), (x + 38, y + 60)], fill=(190, 20, 30))
    T.tag(im, (W / 2, 560), "ALMAN DENİZCİLER FES TAKIYOR", bg=OTT, size=34, a=ease(prog(t, tf, tf + 0.4)))
    return im

def sc_blacksea(t, a, b):
    tb = k("rus", 8)
    def ex(im, P, t):
        for j, c in enumerate((ODE, SEV, FEO, NOV)):
            u = ease(prog(t, a + 0.3 + j * 0.25, tb + j * 0.2)); T.arrow(im, [P((29.2, 41.3)), P(((29.2 + c[0]) / 2, (41.3 + c[1]) / 2 - 0.4)), P(c)], u, col=OTT, w=18)
            for m in range(3): Q.gunflash(im, *(P(c) + (m * 26 - 26, 0)), t, tb + j * 0.3 + m * 0.2, 46)
        for c, n in ((ODE, "ODESSA"), (SEV, "SİVASTOPOL"), (FEO, "FEODOSİYA"), (NOV, "NOVOROSİYSK")): T.tag(im, tuple(P(c) + (0, -60)), n, bg=RU, size=22)
        Q.warship(im, *(P((31.0, 42.6))), 220, (92, 96, 104), "ott", t, kind="battle")
        Q.cball(im, *(P((36.5, 47.4))), 95, "ru", look=-0.5, angry=t > tb + 0.5, scared=t <= tb + 0.5, t=t)
        T.year_card(im, W / 2, 640, "29", "EKİM 1914", ease(prog(t, a + 0.1, a + 0.5)) * (1 - ease(prog(t, tb - 0.2, tb + 0.2))))
    return mp(t, [(a, 33.2, 43.6, 12), (b, 33.4, 44.2, 10.5)], ex)

def sc_war(t, a, b):
    im = Image.fromarray(np.clip(T.vgrad((90, 40, 40), (200, 120, 70)), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for j in range(16): ang = j / 16 * 2 * math.pi + t * 0.2; d.polygon([(540, 1060), (540 + 1600 * math.cos(ang), 1060 + 1600 * math.sin(ang)), (540 + 1600 * math.cos(ang + 0.12), 1060 + 1600 * math.sin(ang + 0.12))], fill=(220, 140, 80))
    s = 1 + 0.06 * ease(prog(t, a, a + 0.5)); Q.cball(im, 540, 1120, 260 * s, "ru", angry=True, t=t)
    Q.bubble(im, (W / 2, 640), "SAVAŞ!", ease(prog(t, k("savaş", 9), k("savaş", 9) + 0.3)), w=520, size=90)
    T.year_card(im, W / 2, 1520, "2", "KASIM 1914", ease(prog(t, a + 0.2, a + 0.6)), sub="Rusya savaş ilan etti")
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        for c, f, lk in (((10, 51), "de", 0.4), ((2, 47), (40, 60, 160), 0.6), ((-2, 52.5), "uk", 0.8), ((37, 53), "ru", -0.6), ((33, 39.2), "ott", 0.3)):
            Q.cball(im, *P(c), 85, f, look=lk, angry=True, t=t)
        for c0, c1 in (((14, 50), (22, 50)), ((5, 49), (8, 49.5)), ((30, 41), (33, 43.5))):
            T.arrow(im, [P(c0), P(c1)], ease(prog(t, a + 0.5, a + 1.5)), col=(200, 40, 40), w=16)
        Q.warship(im, *(P((29.5, 42.8))), 200, (92, 96, 104), "ott", t, kind="battle")
        K.big_text(im, (W / 2, 560), "BİRİNCİ DÜNYA SAVAŞI", size=78, a=ease(prog(t, k("birinci", 10), k("birinci", 10) + 0.4)))
        T.tag(im, (W / 2, 680), "KAÇAN İKİ GEMİ", bg=OTT, size=38, a=ease(prog(t, a + 0.1, a + 0.5)))
    MAP2 = END_MAP
    cam = T.lerp_cam(MAP2, [(a, 18, 46, 40), (b, 20, 45, 34)], t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

END_MAP = T.color_map(-12, 50, 32, 62, 34, seed=58, kx=0.8)

cuts = [(0, sc_hook), (1, sc_algeria), (2, sc_messina), (3, sc_slip), (4, sc_dard), (5, sc_seized), (6, sc_contract), (7, sc_fez), (8, sc_blacksea), (9, sc_war), (10, sc_end)]
heads = {0: ("AĞUSTOS 1914", "Kaçan İki Gemi", "AKDENİZ"), 2: ("5-6 AĞUSTOS", "Messina", "İTALYA"), 3: ("AĞUSTOS 1914", "Kaçış", "AKDENİZ"),
         4: ("10 AĞUSTOS", "Çanakkale", "OSMANLI"), 5: ("AĞUSTOS 1914", "El Konan Gemiler", "İNGİLTERE"), 7: ("16 AĞUSTOS", "Yavuz ve Midilli", "İSTANBUL"),
         8: ("29 EKİM 1914", "Karadeniz Baskını", "KARADENİZ"), 9: ("2 KASIM 1914", "Savaş İlanı", "RUSYA"), 10: ("1914", "Kaçan İki Gemi", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 57), 0.22); m.bed(K.drone(dur, 49), 0.10)
    for kk in range(int(dur / 0.9)): m.add(kk * 0.9, K.hit(kk, 70, 0.25), 0.10 if kk % 2 == 0 else 0.05)  # gerilim davulu
    tb = k("bombalayıp", 1)
    for j in range(5): m.add(tb + j * 0.25, K.boom(1.0, j, 50), 0.3)
    tb2 = k("rus", 8)
    for j in range(10): m.add(tb2 + j * 0.25, K.boom(1.1, j + 20, 46), 0.32)
    m.add(ep.s(9), K.boom(2.0, 99, 38), 0.4)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
