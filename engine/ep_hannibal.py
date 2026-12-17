"""Hannibal MÖ 218 — filler, Alpler, rota haritası, kayıplar, Trebia, kış."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s53_hannibal")
CAR, ROM = (150, 70, 160), (180, 40, 36)
CARTH, ROME, CNOVA, PYR, RHO, ALP, PO, TREB = (10.3, 36.85), (12.5, 41.9), (-0.98, 37.6), (2.0, 42.5), (4.8, 44.0), (6.9, 45.2), (8.8, 45.1), (9.6, 45.0)
MAP = T.color_map(-8, 20, 33, 48, 90, seed=91, kx=0.78)
ELE = (130, 130, 136)

def elephant(d, x, y, s, t=0.0, col=ELE, a=255, rider=True):
    g = math.sin(t * 5 + x * 0.03)
    for k, lx in enumerate((-40, -20, 24, 44)):
        sw = math.sin(t * 5 + k * 1.6 + x * 0.03) * 8
        d.rounded_rectangle((x + (lx - 9 + sw) * s, y - 10 * s, x + (lx + 9 + sw) * s, y + 40 * s), int(4 * s), fill=tuple(int(c * 0.85) for c in col) + (a,))
    d.ellipse((x - 62 * s, y - 70 * s + g * s, x + 62 * s, y + 14 * s + g * s), fill=col + (a,))
    d.ellipse((x + 40 * s, y - 80 * s + g * s, x + 92 * s, y - 24 * s + g * s), fill=col + (a,))
    d.ellipse((x + 30 * s, y - 72 * s + g * s, x + 58 * s, y - 30 * s + g * s), fill=tuple(int(c * 0.8) for c in col) + (a,))
    d.line([(x + 88 * s, y - 44 * s + g * s), (x + 100 * s, y - 10 * s), (x + 92 * s, y + 18 * s)], fill=col + (a,), width=max(2, int(12 * s)))
    d.line([(x + 80 * s, y - 34 * s + g * s), (x + 104 * s, y - 30 * s)], fill=(250, 246, 232, a), width=max(2, int(5 * s)))
    d.ellipse((x + 70 * s, y - 64 * s + g * s, x + 76 * s, y - 58 * s + g * s), fill=(20, 20, 20, a))
    if rider:
        d.rectangle((x - 30 * s, y - 86 * s + g * s, x + 20 * s, y - 66 * s + g * s), fill=CAR + (a,))
        d.ellipse((x - 4 * s, y - 112 * s + g * s, x + 12 * s, y - 92 * s + g * s), fill=(200, 160, 120, a)); d.rectangle((x - 6 * s, y - 94 * s + g * s, x + 14 * s, y - 84 * s + g * s), fill=(220, 190, 90, a))

def alps(t, snow=1.0, tint=(160, 190, 220)):
    im = K.bg(tint, (236, 236, 240)); d = ImageDraw.Draw(im)
    K.mountains(d, 900, 380, (150, 160, 180), seed=2, peaks=4, snow=(250, 250, 255))
    K.mountains(d, 1200, 360, (110, 120, 140), seed=5, peaks=5, snow=(240, 244, 250))
    d.rectangle((0, 1300, W, H), fill=(220, 226, 236) if snow else (120, 130, 100))
    d.polygon([(0, 1420), (W, 1300), (W, 1380), (0, 1520)], fill=(180, 170, 160))  # patika
    return im, d

def sc_hook(t, a, b):
    im, d = alps(t)
    for k in range(5):
        x = -100 + (t - a) * 60 + k * 240; y = 1470 - x * 0.1
        elephant(d, x, y, 1.3, t + k)
    K.snowfall(im, t, 120, 0.8)
    T.tag(im, (W / 2, 520), "37 SAVAŞ FİLİ", bg=CAR, size=50, a=ease(prog(t, ep.at("otuz"), ep.at("otuz") + 0.4)))
    T.tag(im, (W / 2, 640), "KARLI ALPLER", bg=(60, 80, 110), size=38, a=ease(prog(t, ep.at("alplerden"), ep.at("alplerden") + 0.4)))
    return im

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_rivals(t, a, b):
    def ex(im, P, t):
        T.tag(im, tuple(P(CARTH) + (0, 70)), "KARTACA", bg=CAR, size=34)
        T.tag(im, tuple(P(ROME) + (0, -70)), "ROMA", bg=ROM, size=34)
        K.big_text(im, (W / 2, 560), "MÖ 218", size=120, a=fade(t, a + 0.2, ep.s(2) + 0.4))
        T.tag(im, (W / 2, 560), "HANNIBAL", bg=CAR, size=50, a=ease(prog(t, ep.at("hannibal"), ep.at("hannibal") + 0.4)) if t > ep.s(2) + 0.4 else 0)
        if t > ep.s(2): T.arrow(im, [P(CARTH), P((11.5, 39.5)), P(ROME)], ease(prog(t, ep.at("vurmaya"), ep.at("vurmaya") + 1)), col=CAR, w=24)
    return mp(t, [(a, 9, 39, 18), (b, 10, 39.5, 15)], ex)

def sc_sea(t, a, b):
    def ex(im, P, t):
        K.fleet(im, P((10, 39)), 8, 64, ROM, t, oars=True, seed=3, spread=(500, 300))
        T.tag(im, (W / 2, 560), "DENİZ ROMA'NIN", bg=ROM, size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
        T.tag(im, (W / 2, 680), "KARADAN GİTTİ", bg=CAR, size=40, a=ease(prog(t, ep.at("karadan"), ep.at("karadan") + 0.4)))
        T.tag(im, tuple(P(CNOVA) + (0, 70)), "İSPANYA", bg=CAR, size=28)
    return mp(t, [(a, 6, 39.5, 22), (b, 4, 40, 21)], ex)

def route_map(t, a, b, upto_pts, keys, extra=None):
    def ex(im, P, t):
        T.arrow(im, [P(p) for p in upto_pts[0]], upto_pts[1](t), col=CAR, w=28)
        if extra: extra(im, P, t)
    return mp(t, keys, ex)

def sc_route(t, a, b):
    pts = [CNOVA, (0.5, 40), PYR, (3.5, 43.5), RHO, ALP]
    def ex(im, P, t):
        for nm, p, w_ in (("PİRENELER", PYR, "pireneleri"), ("RHONE", RHO, "rhone")):
            T.tag(im, tuple(P(p) + (70, -40)), nm, bg=(60, 80, 110), size=26, a=ease(prog(t, ep.at(w_), ep.at(w_) + 0.4)))
        u = ep.at("rhone")
        if t > u:
            q = P(RHO); d = ImageDraw.Draw(im); d.rectangle((q[0] - 50, q[1] + 30, q[0] + 50, q[1] + 44), fill=(140, 100, 60)); elephant(d, q[0], q[1] + 30, 0.5, t)
    return route_map(t, a, b, (pts, lambda t: ease(prog(t, a + 0.3, b - 0.3)) * 0.95), [(a, 1, 40.5, 13), (b, 3.5, 43, 10)], ex)

def sc_climb(t, a, b):
    im, d = alps(t, tint=(130, 150, 180))
    for k in range(4):
        x = 140 + (t - a) * 40 + k * 230; y = 1470 - x * 0.1; elephant(d, x, y, 1.1, t + k)
        T.army(im, (x - 120, y + 20), CAR, CAR, n=(2, 1), s=1.6, t=t, march=True)
    K.snowfall(im, t, 260, 1.0, speed=1.4)
    tk = ep.at("saldıran")
    if t > tk:  # kabileler kayalardan taş atıyor
        for k, x in enumerate((180, 520, 860)):
            T.soldier(d, x, 1050, 2.0, (100, 80, 60), "fur")
            ph = ((t - tk) * 0.8 + k * 0.3) % 1; d.ellipse((x + 40 + ph * 60 - 14, 1050 + ph * 380 - 14, x + 40 + ph * 60 + 14, 1050 + ph * 380 + 14), fill=(110, 100, 90))
    T.tag(im, (W / 2, 520), "SONBAHARIN SONU", bg=(60, 80, 110), size=42, a=ease(prog(t, a + 0.2, a + 0.6)))
    for k, (w_, s_) in enumerate((("dar", "DAR PATİKALAR"), ("kar", "KAR"), ("kayalar", "KAYALAR"), ("saldıran", "SALDIRAN KABİLELER"))):
        if t > ep.s(6): T.tag(im, (W / 2, 640 + 0 * k), s_, bg=CAR, size=36, a=fade(t, ep.at(w_, ep.s(6)), ep.at(w_, ep.s(6)) + 1.1, 0.2) if k < 3 else ease(prog(t, ep.at(w_), ep.at(w_) + 0.3)))
    return im

def sc_over(t, a, b):
    pts = [CNOVA, (0.5, 40), PYR, (3.5, 43.5), RHO, ALP, PO]
    def ex(im, P, t):
        T.tag(im, tuple(P(ALP) + (0, -80)), "ALPLER", bg=(60, 80, 110), size=30)
        T.tag(im, (W / 2, 560), "≈ 15 GÜNDE AŞTI", bg=CAR, size=44, a=ease(prog(t, ep.at("yaklaşık"), ep.at("yaklaşık") + 0.4)))
        T.tag(im, tuple(P(PO) + (60, 60)), "İTALYA", bg=ROM, size=30, a=ease(prog(t, b - 1, b - 0.6)))
    return route_map(t, a, b, (pts, lambda t: 0.8 + 0.2 * ease(prog(t, a, b - 0.2))), [(a, 6.5, 44.6, 7), (b, 7.5, 45, 6)], ex)

def sc_loss(t, a, b):
    im = K.bg((232, 236, 240), (190, 200, 214)); d = ImageDraw.Draw(im)
    u = ease(prog(t, ep.at("yarısı"), ep.at("yarısı") + 1.2))
    lay = K.layer(); K.people(ImageDraw.Draw(lay), 110, 640, 100, cols=25, s=1.0, col=CAR, gone=int(48 * u), gone_col=(190, 196, 206)); im.alpha_composite(lay)
    d.text((W / 2, 520), "ORDU", font=T.font("sans_b", 52), fill=CAR, anchor="mm")
    T.tag(im, (W / 2, 960), "NEREDEYSE YARISI GİTTİ", bg=(40, 40, 60), size=40, a=u)
    v = ease(prog(t, ep.s(9), ep.s(9) + 0.8))
    if v:
        d.text((W / 2, 1100), "FİLLER", font=T.font("sans_b", 52), fill=(90, 90, 100, int(255 * v)), anchor="mm")
        for k in range(8): elephant(d, 140 + k * 116, 1300 + (k % 2) * 10, 0.62, t, a=int(255 * v), rider=False)
        T.tag(im, (W / 2, 1460), "ÇOĞU SAĞ ÇIKTI", bg=(60, 110, 60), size=40, a=v)
    return im

def sc_trebia(t, a, b):
    im = K.bg((170, 190, 210), (232, 226, 210)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1000, W, H), fill=(196, 200, 190)); d.polygon([(0, 1150), (W, 1100), (W, 1220), (0, 1270)], fill=(90, 130, 170))
    u = ease(prog(t, a + 0.5, b))
    T.army(im, (540, 1330 - 60 * u), ROM, ROM, n=(12, 3), s=2.8, t=t, label="ROMA")
    for k in range(3): elephant(d, 180 + k * 360, 1540 - 80 * u, 1.0, t + k)
    for k in range(2): T.rider(d, 100 + k * 880, 1300 - 60 * u, 1.4, coat=CAR, horse=(110, 80, 60), wings=False, t=t + k)
    K.snowfall(im, t, 80, 0.6)
    T.tag(im, (W / 2, 520), "TREBIA · ARALIK MÖ 218", bg=CAR, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "ROMA'YA AĞIR YENİLGİ", bg=ROM, size=38, a=ease(prog(t, ep.at("yenilgiye"), ep.at("yenilgiye") + 0.4)))
    return im

def sc_winter(t, a, b):
    im = K.bg((90, 110, 140), (200, 210, 224)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1100, W, H), fill=(230, 236, 244))
    td = ep.at("filleri"); n = int(round(37 - 36 * ease(prog(t, td, ep.at("kaldı", ep.s(13)) + 0.2))))
    for k in range(37):
        x = 110 + (k % 7) * 145; y = 1220 + (k // 7) * 110; alive = k < n
        elephant(d, x, y, 0.5, t if alive else 0, col=ELE if alive else (200, 206, 216), a=255 if alive else 120, rider=False)
    K.snowfall(im, t, 300, 1.0, speed=1.3)
    d.text((W / 2, 760), f"{n}", font=T.font("num", 200), fill=(40, 50, 70), anchor="mm")
    d.text((W / 2, 900), "FİL", font=T.font("sans_b", 50), fill=(40, 50, 70), anchor="mm")
    T.tag(im, (W / 2, 520), "KIŞ GELDİ", bg=(60, 80, 110), size=46, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_italy(t, a, b):
    def ex(im, P, t):
        r = P(ROME); lay = K.layer(); dl = ImageDraw.Draw(lay)
        dl.ellipse((r[0] - 50, r[1] - 50, r[0] + 50, r[1] + 50), fill=ROM + (230,), outline=(255, 255, 255, 230), width=5); im.alpha_composite(lay)
        for k, src in enumerate(((10, 44.8), (13, 43.5), (15.5, 41), (16.2, 40.2))):
            T.arrow(im, [P(src), P(((src[0] + ROME[0]) / 2 + 0.6, (src[1] + ROME[1]) / 2))], ease(prog(t, a + 0.4 + k * 0.6, a + 1.4 + k * 0.6)), col=CAR, w=18)
        T.tag(im, (W / 2, 560), "İTALYA'DA 15 YIL", bg=CAR, size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
        T.tag(im, tuple(r + (0, 90)), "ROMA ALINAMADI", bg=ROM, size=32, a=ease(prog(t, ep.at("alamadı"), ep.at("alamadı") + 0.4)))
    return mp(t, [(a, 12.5, 42.5, 10), (b, 12.5, 42, 9)], ex)

def sc_end(t, a, b):
    im, d = alps(t, tint=(80, 96, 130))
    elephant(d, 540, 1420, 2.2, t * 0.3)
    K.snowfall(im, t, 260, 1.0)
    K.big_text(im, (W / 2, 600), "37 → 1", size=120, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 740), "İTALYA KIŞINI AŞAMADI", bg=(60, 80, 110), size=40, a=ease(prog(t, ep.at("kışını"), ep.at("kışını") + 0.4)))
    return im

cuts = [(0, sc_hook), (1, sc_rivals), (3, sc_sea), (4, sc_route), (5, sc_climb), (7, sc_over), (8, sc_loss), (10, sc_trebia), (11, sc_winter),
        (14, sc_italy), (15, sc_end)]
heads = {0: ("MÖ 218", "Hannibal", "ALPLER"), 1: ("MÖ 218", "Kartaca ve Roma", "AKDENİZ"), 3: ("MÖ 218", "Deniz", "AKDENİZ"), 4: ("MÖ 218", "Yürüyüş", "İSPANYA → GALYA"),
         5: ("MÖ 218", "Alpler", "SONBAHAR"), 7: ("MÖ 218", "Geçiş", "ALPLER"), 8: ("MÖ 218", "Bedel", ""), 10: ("ARALIK MÖ 218", "Trebia", "İTALYA"),
         11: ("MÖ 218-217", "Kış", "İTALYA"), 14: ("MÖ 218-203", "15 yıl", "İTALYA"), 15: ("MÖ 218", "Hannibal", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 91, 900), 0.25)
    for k in range(int(dur / 1.1)): m.add(k * 1.1, K.hit(k, 60, 0.4), 0.15)  # ağır fil adımları
    m.add(ep.s(10), K.gallop(4, 2, 300), 0.25)
    m.add(ep.s(11), K.wind(8, 95, 1500), 0.3)
    m.add(ep.s(15), K.bell(262, 3), 0.12)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
