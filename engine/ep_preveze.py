"""Preveze 1538 — renkli Akdeniz haritası, yakın plan kadırga/kalyon, rüzgârın kesilmesi, kuşatma."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s47_preveze")
RED, RED_F = (176, 36, 36), (200, 30, 30)       # Osmanlı
BLU = (40, 70, 150)                              # İttifak
PREV, VEN, ROMA, SPA, IST = (20.75, 38.95), (12.33, 45.44), (12.5, 41.9), (-3.7, 40.4), (28.98, 41.0)
MAP = T.color_map(-8, 32, 30, 47, 90, seed=21, kx=0.8)

def mapv(t, a, b, keys, extra=None):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); P = cam.p
    if extra: extra(im, P, t)
    return im

def sc_hook(t, a, b):  # 300 gemi rüzgârsız
    im = K.sea_side(t, hz=880, swell=0.4, speed=0.4)
    for i, (x, y, L) in enumerate(((180, 960, 300), (520, 990, 360), (880, 950, 300), (330, 1180, 560), (860, 1240, 640))):
        T.galleon(im, x + (t - a) * 6, y, L, cross=(200, 40, 40), flag=BLU, t=t + i, slack=1.0)
    T.tag(im, (W / 2, 640), "≈ 300 GEMİ", bg=BLU, size=52, a=ease(prog(t, a + 0.3, a + 0.8)))
    T.tag(im, (W / 2, 760), "RÜZGÂR: YOK", bg=(90, 90, 96), size=36, a=ease(prog(t, ep.at("rüzgâr"), ep.at("rüzgâr") + 0.4)))
    return im

def sc_alliance(t, a, b):
    def ex(im, P, t):
        for i, (nm, p, d0) in enumerate((("PAPA", ROMA, 0), ("VENEDİK", VEN, 1), ("İSPANYA", SPA, 2))):
            u = ease(prog(t, a + 0.6 + d0 * 0.9, a + 1.4 + d0 * 0.9))
            if u <= 0: continue
            K.fleet(im, P(p) + (0, 30), 4, 70, BLU, t, a=u, seed=i)
            T.tag(im, tuple(P(p) + (0, -70)), nm, bg=BLU, size=30, a=u)
            T.arrow(im, [P(p), P((p[0] * 0.5 + 18 * 0.5, p[1] * 0.5 + 38 * 0.5)), P((18.5, 38.6))], ease(prog(t, ep.s(2), ep.s(2) + 1.6)), col=BLU, w=16)
        if t > ep.s(2):
            T.tag(im, tuple(P((19, 35.5))), "HEDEF: AKDENİZ", bg=(150, 30, 30), size=40, a=ease(prog(t, ep.s(2), ep.s(2) + 0.4)))
    return mapv(t, a, b, [(a, 10, 39, 30), (b, 13, 39.5, 26)], ex)

def sc_doria(t, a, b):
    im = K.sea_side(t, hz=1000, sky=((96, 150, 200), (224, 206, 170)))
    T.galleon(im, 560 - (t - a) * 18, 1300, 900, flag=BLU, t=t)
    T.tag(im, (W / 2, 520), "ANDREA DORIA", bg=BLU, size=48, a=ease(prog(t, a + 0.2, a + 0.7)))
    T.tag(im, (W / 2, 620), "KUTSAL İTTİFAK AMİRALİ", bg=(40, 40, 50), size=30, a=ease(prog(t, a + 0.7, a + 1.1)))
    return im

def sc_barbaros(t, a, b):
    im = K.sea_side(t, hz=1000, sky=((210, 150, 110), (246, 220, 170)), water=((40, 120, 140), (16, 58, 80)))
    for k, (x, y, L) in enumerate(((240, 1080, 360), (860, 1100, 380), (520, 1360, 820))):
        T.galleon(im, x + (t - a) * 30, y, L, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=RED_F, t=t * 1.2 + k, oars=True)
    T.tag(im, (W / 2, 520), "BARBAROS HAYREDDİN", bg=RED, size=48, a=ease(prog(t, a + 0.2, a + 0.7)))
    T.tag(im, (W / 2, 640), "≈ 120 GEMİ", bg=RED, size=40, a=ease(prog(t, ep.at("yaklaşık"), ep.at("yaklaşık") + 0.4)))
    return im

def gulf(t, a, b):
    def ex(im, P, t):
        g = P(PREV); u = ease(prog(t, a + 0.3, a + 1.8))
        K.fleet(im, g + (40, 10), 7, 60, RED, t, a=u, oars=True, seed=3, spread=(160, 90))
        T.tag(im, tuple(g + (40, -90)), "OSMANLI", bg=RED, size=30, a=u)
        v = ease(prog(t, ep.s(6), ep.s(6) + 0.8))
        K.fleet(im, g + (-260, 140), 10, 60, BLU, t, a=v, seed=5, spread=(220, 180))
        T.tag(im, tuple(g + (-260, 30)), "İTTİFAK", bg=BLU, size=30, a=v)
        T.tag(im, tuple(g + (60, 140)), "PREVEZE KÖRFEZİ", bg=(60, 50, 40), size=28, a=u)
    return mapv(t, a, b, [(a, 19.5, 39.5, 9), (a + 2.5, 20.2, 39.0, 4.5), (b, 20.2, 39.0, 4.2)], ex)

def sc_dawn(t, a, b):  # 28 Eylül sabahı kadırgalar çıkıyor
    im = K.sea_side(t, hz=920, sky=((250, 170, 120), (255, 226, 180)), water=((60, 110, 140), (20, 50, 76)))
    lay = K.layer(); d = ImageDraw.Draw(lay); d.ellipse((760, 760, 960, 960), fill=(255, 230, 160, 220)); im.alpha_composite(lay)
    for k in range(5):
        x = -400 + (t - a) * 240 + k * 300; y = 1000 + (k % 2) * 260
        T.galleon(im, x, y, 360 + (k % 2) * 220, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=RED_F, t=t * 1.4 + k, oars=True)
    return im

def sc_galleons(t, a, b):  # büyük yelkenliler, sonra rüzgâr kesiliyor
    tc = ep.at("kesildi"); s = ease(prog(t, tc - 0.3, tc + 1.2))
    im = K.sea_side(t, hz=900, swell=1 - 0.8 * s, speed=1 - 0.8 * s)
    if s < 1:  # rüzgâr çizgileri
        lay = K.layer(); d = ImageDraw.Draw(lay)
        for i in range(9):
            y = 380 + i * 60; x = (t * 700 + i * 260) % (W + 600) - 300
            d.line([(x, y), (x + 220, y - 6)], fill=(255, 255, 255, int(160 * (1 - s))), width=4)
        im.alpha_composite(lay)
    T.galleon(im, 540 + (t - a) * 40 * (1 - s), 1320, 980, flag=BLU, t=t, slack=s)
    T.tag(im, (W / 2, 520), "BÜYÜK YELKENLİLER", bg=BLU, size=44, a=fade(t, a + 0.2, tc))
    T.tag(im, (W / 2, 520), "RÜZGÂR KESİLDİ", bg=(90, 90, 96), size=48, a=ease(prog(t, tc, tc + 0.4)))
    if t > ep.s(10): T.tag(im, (W / 2, 640), "KIPIRDAYAMIYOR", bg=(150, 30, 30), size=36, a=ease(prog(t, ep.s(10) + 1, ep.s(10) + 1.4)))
    return im

def sc_attack(t, a, b):  # kadırgalar kuşatıyor
    im = K.sea_side(t, hz=900, swell=0.25, speed=0.3)
    T.galleon(im, 540, 1180, 760, flag=BLU, t=t * 0.3, slack=1.0)
    u = ease(prog(t, a, a + 2.6))
    for k, (x0, x1, y, L, fl) in enumerate(((-500, 150, 1420, 520, 0), (1600, 930, 1440, 520, 1), (-400, 230, 1000, 340, 0), (1500, 860, 1010, 340, 1))):
        x = x0 + (x1 - x0) * u
        T.galleon(im, x, y, L, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=RED_F, t=t * 1.6 + k, oars=True)
    tf = [ep.at("tek") + i * 0.35 for i in range(5)]
    pts = [(300, 1330), (780, 1340), (420, 950), (700, 960), (540, 1250)]
    K.flash(im, pts, t, tf); K.smoke(im, pts[:4], t, tf[0], seed=2)
    T.tag(im, (W / 2, 520), "KÜREKLE YAKLAŞAN KADIRGALAR", bg=RED, size=38, a=ease(prog(t, a + 0.3, a + 0.8)))
    return im

def sc_retreat(t, a, b):
    night = ease(prog(t, ep.s(13), ep.s(13) + 1.5))
    def ex(im, P, t):
        g = P(PREV)
        if night:
            lay = K.layer(); ImageDraw.Draw(lay).rectangle((0, 0, W, H), fill=(10, 16, 46, int(140 * night))); im.alpha_composite(lay)
        K.fleet(im, g + (30, 10), 7, 60, RED, t, oars=True, seed=3, spread=(160, 90))
        u = ease(prog(t, a + 0.5, a + 3.5)); c = g + (-260, 140) + np.array((-420, 160)) * u
        K.fleet(im, c, 10 - int(4 * u), 60, BLU, t, seed=5, spread=(220 + 300 * u, 180 + 200 * u), a=1 - 0.3 * u)
        T.arrow(im, [g + (-200, 120), g + (-520, 250), g + (-760, 330)], ease(prog(t, a + 0.3, a + 1.6)), col=BLU, w=22)
        T.tag(im, (W / 2, 560), "GERİ ÇEKİL!", bg=BLU, size=46, a=fade(t, a + 0.3, ep.s(13) - 0.1))
        T.tag(im, (W / 2, 560), "İTTİFAK DAĞILDI", bg=(40, 40, 60), size=46, a=ease(prog(t, ep.s(13) + 1, ep.s(13) + 1.4)))
    return mapv(t, a, b, [(a, 19.6, 39.1, 5), (b, 19.0, 38.9, 6.5)], ex)

def sc_loss(t, a, b):
    im = K.bg((246, 238, 220), (214, 200, 170)); d = ImageDraw.Draw(im)
    d.text((W / 2, 560), "GEMİ KAYBI", font=T.font("sans_b", 56), fill=(40, 34, 30), anchor="mm")
    u = ease(prog(t, a + 0.3, a + 1.2))
    for k, (lbl, col, n, lost) in enumerate((("OSMANLI", RED, 12, 0), ("İTTİFAK", BLU, 30, 10))):
        y = 760 + k * 420; d.text((120, y), lbl, font=T.font("sans_b", 44), fill=col, anchor="lm")
        for i in range(n):
            x = 160 + (i % 10) * 82; yy = y + 90 + (i // 10) * 90
            K.ship_icon(im, (x, yy), 56, col=col, a=u * (0.3 if i < lost * u else 1), oars=(k == 0))
    T.tag(im, (W / 2, 1420), "NEREDEYSE HİÇ", bg=RED, size=52, a=ease(prog(t, ep.at("hiç"), ep.at("hiç") + 0.4)))
    return im

def sc_after(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.5, a + 3.0)); lay = K.layer(); d = ImageDraw.Draw(lay)
        cx, cy = P((18, 35.5)); r = 140 + 900 * u
        d.ellipse((cx - r * 1.4, cy - r * 0.6, cx + r * 1.4, cy + r * 0.6), fill=RED + (int(70 * u),)); im.alpha_composite(lay)
        T.tag(im, (W / 2, 560), "1538 → 1571", bg=RED, size=52, a=ease(prog(t, a + 0.8, a + 1.2)))
        T.tag(im, (W / 2, 680), "OTUZ YILI AŞKIN", bg=(40, 30, 30), size=36, a=ease(prog(t, ep.at("otuz"), ep.at("otuz") + 0.4)))
        K.fleet(im, P((20, 36)), 6, 64, RED, t, oars=True, seed=9, spread=(500, 200), a=u)
    return mapv(t, a, b, [(a, 15, 37.5, 34), (b, 15, 37.5, 30)], ex)

def sc_end(t, a, b):
    im = K.sea_side(t, hz=860, sky=((240, 160, 110), (255, 222, 170)), water=((50, 120, 140), (18, 56, 80)))
    T.galleon(im, 1300 - (t - a) * 30, 1000, 340, flag=BLU, t=t * 0.3, slack=1.0)
    T.galleon(im, 120 + (t - a) * 60, 1320, 980, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=RED_F, t=t * 1.6, oars=True)
    K.big_text(im, (W / 2, 620), "KÜREK", size=150, a=ease(prog(t, ep.at("kürekti"), ep.at("kürekti") + 0.4)))
    return im

cuts = [(0, sc_hook), (1, sc_alliance), (3, sc_doria), (4, sc_barbaros), (5, gulf), (7, sc_dawn), (8, sc_galleons), (11, sc_attack),
        (12, sc_retreat), (14, sc_loss), (15, sc_after), (16, sc_end)]
heads = {0: ("1538", "Preveze", "AKDENİZ"), 1: ("1538", "Kutsal İttifak", "AKDENİZ"), 3: ("1538", "Andrea Doria", "İTTİFAK"), 4: ("1538", "Barbaros", "OSMANLI"),
         5: ("EYLÜL 1538", "Preveze Körfezi", "YUNANİSTAN"), 7: ("28 EYLÜL 1538", "Sabah", "PREVEZE"), 11: ("28 EYLÜL 1538", "Kuşatma", "PREVEZE"),
         12: ("28 EYLÜL 1538", "Geri çekilme", "PREVEZE"), 14: ("1538", "Bilanço", ""), 15: ("1538-1571", "Akdeniz", "OSMANLI"), 16: ("1538", "Preveze", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 4), 0.35)
    tc = ep.at("kesildi"); m.add(0, K.wind(tc, 5) * np.minimum(1, (tc - np.arange(int(tc * K.SR)) / K.SR) / 1.5), 0.25)
    for k in range(30): m.add(ep.s(7) + k * 0.9, K.hit(k, 220, 0.18), 0.12)  # kürek vuruşları
    for k in range(5): m.add(ep.at("tek") + k * 0.35, K.boom(1.4, k, 46), 0.5)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
