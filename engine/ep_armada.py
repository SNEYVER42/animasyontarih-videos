"""İspanyol Armadası 1588 — fırtına, Manş haritası, hızlı İngiliz gemileri, ateş gemileri, Gravelines, İskoçya-İrlanda dönüşü."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s54_armada")
SPA, ENG, GOLD = (190, 40, 40), (40, 70, 150), (220, 176, 80)
LIS, CAL, GRA, PLY, FLA, LON = (-9.1, 38.7), (1.86, 50.95), (2.13, 51.0), (-4.14, 50.37), (4.0, 51.3), (-0.12, 51.5)
MAP = T.color_map(-16, 12, 35, 61, 80, seed=101, kx=0.62)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def lightning(im, t, times):
    for t0 in times:
        u = (t - t0) / 0.35
        if 0 <= u < 1:
            lay = K.layer(); d = ImageDraw.Draw(lay); d.rectangle((0, 0, W, H), fill=(230, 236, 255, int(110 * (1 - u))))
            x = 300 + (int(t0 * 7) % 5) * 120; pts = [(x, 200)]
            for k in range(7): pts.append((pts[-1][0] + ((k * 37) % 70 - 35), pts[-1][1] + 110))
            d.line(pts, fill=(255, 255, 255, int(255 * (1 - u))), width=6); im.alpha_composite(lay)

def storm_sea(t, rocks=False):
    im = K.sea_side(t, hz=880, sky=((30, 36, 50), (80, 86, 100)), water=((40, 60, 76), (10, 20, 30)), swell=2.2, speed=1.6)
    if rocks:
        d = ImageDraw.Draw(im); d.polygon([(0, 1300), (120, 1080), (260, 1180), (380, 1040), (460, 1400), (0, 1500)], fill=(50, 50, 56))
        d.polygon([(700, 1500), (820, 1260), (940, 1320), (W, 1200), (W, 1600)], fill=(44, 44, 50))
    lay = K.layer(); d = ImageDraw.Draw(lay)
    for k in range(160):  # yağmur
        x = (k * 67 + t * 900) % (W + 200) - 100; y = (k * 131 + t * 1600) % H
        d.line([(x, y), (x - 30, y + 70)], fill=(200, 210, 230, 120), width=2)
    im.alpha_composite(lay); return im

def sc_hook(t, a, b):
    im = storm_sea(t); T.galleon(im, 540, 1300, 900, flag=SPA, t=t * 1.5, tilt=0.12 * math.sin(t * 1.2))
    lightning(im, t, [a + 0.8, a + 2.6])
    K.big_text(im, (W / 2, 560), "YENİLMEZ ARMADA", size=86, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 690), "SADECE FIRTINA MI?", bg=(40, 40, 60), size=38, a=ease(prog(t, ep.at("fırtına"), ep.at("fırtına") + 0.4)))
    return im

def sc_sail(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.4, b))
        c = P(LIS) + (P((-5, 49)) - P(LIS)) * u
        K.fleet(im, c, 14, 54, SPA, t, seed=2, spread=(300, 200))
        T.tag(im, tuple(P(LIS) + (0, 70)), "İSPANYA", bg=SPA, size=28)
        T.tag(im, tuple(P(LON) + (0, -50)), "İNGİLTERE", bg=ENG, size=28)
        T.tag(im, (W / 2, 560), "1588 · KRAL II. FELİPE", bg=SPA, size=38, a=ease(prog(t, a + 0.2, a + 0.6)))
        T.tag(im, (W / 2, 680), "≈ 130 GEMİ", bg=(40, 36, 34), size=44, a=ease(prog(t, ep.at("yaklaşık"), ep.at("yaklaşık") + 0.4)))
    return mp(t, [(a, -6, 45, 26), (b, -3, 48, 22)], ex)

def sc_plan(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((-5, 49)), P((-2, 50.2)), P(CAL)], ease(prog(t, a + 0.3, ep.at("hollanda'daki"))), col=SPA, w=24)
        T.army(im, tuple(P(FLA) + (40, 60)), (200, 150, 40), SPA, n=(4, 2), s=2.0, t=t, label="PARMA ORDUSU", a=ease(prog(t, ep.at("hollanda'daki"), ep.at("hollanda'daki") + 0.4)))
        T.arrow(im, [P(FLA), P((2, 51.6)), P(LON)], ease(prog(t, ep.at("alarak"), ep.at("alarak") + 1.2)), col=(200, 150, 40), w=20)
        T.tag(im, (W / 2, 560), "PLAN", bg=SPA, size=48, a=ease(prog(t, a + 0.2, a + 0.6)))
        T.tag(im, tuple(P((-2, 50.2)) + (0, 70)), "MANŞ", bg=(30, 90, 130), size=28)
    return mp(t, [(a, -1, 50.5, 14), (b, 0.5, 51, 11)], ex)

def sc_harass(t, a, b):
    im = K.sea_side(t, hz=900, sky=((140, 170, 200), (226, 220, 200)))
    for k, (x, y, L) in enumerate(((220, 1080, 420), (720, 1060, 440))): T.galleon(im, x + (t - a) * 10, y, L, flag=SPA, t=t + k)
    for k in range(4):
        x = (1300 - (t - a) * 220 + k * 320) % (W + 600) - 200; y = 1420 + (k % 2) * 160
        T.galleon(im, x, y, 300, hull=(90, 70, 50), sail=(250, 250, 246), cross=None, flag=ENG, t=t * 1.8 + k)
    tf = [ep.at("toplarla") + k * 0.4 for k in range(6)]; pts = [(200 + k * 150, 1360 + (k % 2) * 140) for k in range(6)]
    K.flash(im, pts, t, tf, 40); K.smoke(im, pts, t, tf[0], seed=1, rise=160, a=0.6)
    T.tag(im, (W / 2, 520), "KÜÇÜK VE HIZLI", bg=ENG, size=44, a=ease(prog(t, ep.at("küçük"), ep.at("küçük") + 0.4)))
    T.tag(im, (W / 2, 640), "UZAKTAN TOP ATIŞI", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("uzaktan"), ep.at("uzaktan") + 0.4)))
    return im

def sc_calais(t, a, b):
    def ex(im, P, t):
        K.fleet(im, P(CAL) + (-30, -70), 14, 50, SPA, t * 0.2, seed=4, spread=(240, 110))
        T.tag(im, tuple(P(CAL) + (60, 50)), "CALAIS", bg=(60, 50, 40), size=30)
        T.tag(im, (W / 2, 560), "DEMİR ATTILAR", bg=SPA, size=44, a=ease(prog(t, ep.at("demir"), ep.at("demir") + 0.4)))
    return mp(t, [(a, 0.5, 51, 8), (b, 1.5, 51, 5.5)], ex)

def sc_fireships(t, a, b):
    im = K.sea_side(t, hz=900, sky=((10, 14, 30), (40, 40, 60)), water=((20, 40, 60), (6, 12, 24)), night=0.3)
    K.stars(im, 0.6)
    tp = ep.s(7); flee = ease(prog(t, tp, b))
    for k, (x, y, L) in enumerate(((240, 1020, 360), (620, 1000, 380), (900, 1060, 320))):
        T.galleon(im, x + (k - 1) * 400 * flee, y - 60 * flee, L, flag=SPA, t=t + k, sail=(150, 140, 130))
    u = ease(prog(t, a + 0.3, b)); lay = K.layer(); d = ImageDraw.Draw(lay)
    for k in range(4):
        x = 140 + k * 260; y = 1650 - 420 * u
        T.galleon(im, x, y, 260, hull=(60, 40, 30), sail=(60, 50, 40), cross=None, t=t)
        for j in range(4): K.fire(d, x - 90 + j * 60, y - 30 - (j % 2) * 40, 1.0, t, seed=k * 4 + j)
    lay2 = K.layer(); dl = ImageDraw.Draw(lay2)
    for k in range(4):
        x = 140 + k * 260; y = 1650 - 420 * u
        for j in range(6): dl.ellipse((x - 150 - j * 30, y - 220 - j * 30, x + 150 + j * 30, y + 60 + j * 30), fill=(255, 140, 60, 10))
    im.alpha_composite(lay2); im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "ATEŞ GEMİLERİ", bg=(200, 90, 30), size=48, a=ease(prog(t, ep.at("ateşe"), ep.at("ateşe") + 0.4)))
    T.tag(im, (W / 2, 640), "PANİK: HALATLAR KESİLDİ", bg=SPA, size=36, a=ease(prog(t, ep.at("panik"), ep.at("panik") + 0.4)))
    return im

def sc_gravelines(t, a, b):
    im = K.sea_side(t, hz=900, sky=((120, 140, 160), (210, 200, 180)), swell=1.4)
    dmg = ease(prog(t, ep.at("toparlanamadı"), ep.at("toparlanamadı") + 1.2))
    T.galleon(im, 540, 1200, 760, flag=SPA, t=t, tilt=0.1 * dmg, sail=(200, 190, 170))
    for k in range(3):
        x = 140 + k * 400 + math.sin(t + k) * 40; T.galleon(im, x, 1560, 340, hull=(90, 70, 50), sail=(250, 250, 246), cross=None, flag=ENG, t=t * 1.6 + k)
    tf = [ep.at("yakından") + k * 0.3 for k in range(8)] + [ep.s(8) + 0.5 + k * 0.5 for k in range(5)]
    pts = [(140 + (k % 3) * 400 + 120, 1500) for k in range(8)] + [(300 + k * 120, 1150) for k in range(5)]
    K.flash(im, pts, t, tf, 50); K.smoke(im, pts[:6], t, ep.s(8), seed=3, rise=260)
    T.tag(im, (W / 2, 520), "GRAVELINES", bg=ENG, size=48, a=ease(prog(t, ep.at("gravelines"), ep.at("gravelines") + 0.4)))
    T.tag(im, (W / 2, 640), "ASIL ÇATIŞMA", bg=(40, 36, 34), size=38, a=ease(prog(t, ep.at("asıl"), ep.at("asıl") + 0.4)))
    T.tag(im, (W / 2, 760), "YAKIN MESAFE TOP ATEŞİ", bg=ENG, size=34, a=ease(prog(t, ep.at("yakından"), ep.at("yakından") + 0.4)))
    return im

def sc_north(t, a, b):
    pts = [GRA, (3, 54), (1, 57.5), (-2, 59.5), (-6, 59), (-10, 56), (-11.5, 52), (-10, 47), LIS]
    def ex(im, P, t):
        T.arrow(im, [P(p) for p in pts], ease(prog(t, a + 0.3, b - 0.5)), col=SPA, w=24)
        T.tag(im, tuple(P((3.5, 55)) + (60, 0)), "RÜZGÂR → KUZEY", bg=(30, 90, 130), size=26, a=ease(prog(t, a + 0.2, a + 0.6)))
        T.tag(im, tuple(P((-4, 57)) + (0, 0)), "İSKOÇYA", bg=ENG, size=26, a=ease(prog(t, ep.at("iskoçya"), ep.at("iskoçya") + 0.4)))
        T.tag(im, tuple(P((-8, 53.2))), "İRLANDA", bg=(40, 110, 60), size=26, a=ease(prog(t, ep.at("irlanda'nın"), ep.at("irlanda'nın") + 0.4)))
        T.tag(im, (W / 2, 470), "EVE DÖNMENİN TEK YOLU", bg=SPA, size=36, a=ease(prog(t, ep.at("eve"), ep.at("eve") + 0.4)))
    return mp(t, [(a, -2, 53, 24), (b, -4, 51, 26)], ex)

def sc_rocks(t, a, b):
    im = storm_sea(t, rocks=True)
    tc = ep.at("kayalara"); c = ease(prog(t, tc - 0.6, tc + 0.6))
    T.galleon(im, 700 - 260 * c, 1240 + 60 * c, 620, flag=SPA, t=t * 1.5, tilt=-0.35 * c, sail=(180, 170, 150))
    lightning(im, t, [a + 0.5, tc - 0.1, b - 1])
    T.tag(im, (W / 2, 520), "SONBAHAR FIRTINALARI", bg=(40, 40, 60), size=42, a=ease(prog(t, ep.at("sonbahar"), ep.at("sonbahar") + 0.4)))
    T.tag(im, (W / 2, 640), "ONLARCA GEMİ KAYALARDA", bg=SPA, size=36, a=ease(prog(t, ep.at("onlarca"), ep.at("onlarca") + 0.4)))
    return im

def sc_end(t, a, b):
    im = K.bg((40, 50, 70), (120, 110, 100)); d = ImageDraw.Draw(im)
    u = ease(prog(t, ep.at("önce"), ep.at("önce") + 0.5)); v = ease(prog(t, ep.at("fırtına", ep.s(13)), ep.at("fırtına", ep.s(13)) + 0.5))
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    # 1: top
    dl.rounded_rectangle((80, 760, 520, 1300), 30, fill=ENG + (int(230 * u),))
    dl.ellipse((180, 1080, 260, 1160), fill=(40, 30, 20, int(255 * u))); dl.rounded_rectangle((200, 1030, 430, 1080), 18, fill=(60, 60, 64, int(255 * u)))
    dl.text((300, 840), "1", font=T.font("num", 100), fill=(255, 255, 255, int(255 * u)), anchor="mm"); dl.text((300, 1230), "TOPLAR", font=T.font("sans_b", 44), fill=(255, 255, 255, int(255 * u)), anchor="mm")
    # 2: fırtına
    dl.rounded_rectangle((560, 760, 1000, 1300), 30, fill=(60, 64, 80, int(230 * v)))
    dl.ellipse((640, 960, 840, 1060), fill=(200, 206, 220, int(255 * v))); dl.ellipse((720, 920, 920, 1040), fill=(220, 226, 236, int(255 * v)))
    dl.line([(780, 1060), (740, 1120), (790, 1120), (750, 1180)], fill=(255, 230, 120, int(255 * v)), width=8)
    dl.text((780, 840), "2", font=T.font("num", 100), fill=(255, 255, 255, int(255 * v)), anchor="mm"); dl.text((780, 1230), "FIRTINA", font=T.font("sans_b", 44), fill=(255, 255, 255, int(255 * v)), anchor="mm")
    im.alpha_composite(lay)
    K.big_text(im, (W / 2, 560), "1588", size=110, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

cuts = [(0, sc_hook), (1, sc_sail), (2, sc_plan), (3, sc_harass), (5, sc_calais), (6, sc_fireships), (8, sc_gravelines), (10, sc_north), (12, sc_rocks), (13, sc_end)]
heads = {0: ("1588", "Armada", "İSPANYA"), 1: ("1588", "Sefer", "İSPANYA"), 2: ("1588", "Plan", "MANŞ"), 3: ("TEMMUZ 1588", "Manş'ta", "İNGİLTERE"),
         5: ("AĞUSTOS 1588", "Calais", "FRANSA"), 6: ("AĞUSTOS 1588", "Gece", "CALAIS"), 8: ("AĞUSTOS 1588", "Gravelines", "FLANDRE"), 10: ("1588", "Dönüş", "KUZEY DENİZİ"),
         12: ("EYLÜL 1588", "Fırtına", "İRLANDA"), 13: ("1588", "Armada", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 21), 0.3)
    m.add(0, K.wind(4, 22, 1200), 0.35)
    for k in range(6): m.add(ep.at("toplarla") + k * 0.4, K.boom(1.0, k, 52), 0.3)
    m.add(ep.s(6), K.crackle(5, 6, 30), 0.25)
    for k in range(13): m.add(ep.s(8) + 0.5 + k * 0.4, K.boom(1.2, k + 20, 46), 0.4)
    m.add(ep.s(12), K.wind(5.5, 24, 1500), 0.45); m.add(ep.at("kayalara"), K.boom(2, 40, 36), 0.5)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
