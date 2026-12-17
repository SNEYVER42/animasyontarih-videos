"""Zigetvar 1566 — gece otağı, bataklıktaki kale, gizlenen ölüm, kapalı araba, takvim."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s49_zigetvar")
RED, GOLD, HUN = (170, 30, 34), (220, 176, 80), (40, 90, 60)
IST, SZI, BEL, KUT = (28.98, 41.01), (17.8, 46.08), (20.46, 44.8), (29.98, 39.42)
MAP = T.color_map(10, 36, 36, 50, 110, seed=41, kx=0.75)

def tent(d, cx, by, w, h, col=RED, trim=GOLD, door=True, glow=0.0):
    d.polygon([(cx - w / 2, by), (cx - w / 2, by - h * 0.55), (cx, by - h), (cx + w / 2, by - h * 0.55), (cx + w / 2, by)], fill=col)
    d.polygon([(cx - w / 2, by - h * 0.55), (cx, by - h), (cx + w / 2, by - h * 0.55)], fill=tuple(int(c * 0.8) for c in col))
    for k in range(5): d.line([(cx - w / 2, by - h * 0.55 + 6 + k * 3), (cx + w / 2, by - h * 0.55 + 6 + k * 3)], fill=trim, width=2) if k == 0 else None
    d.rectangle((cx - w / 2, by - h * 0.55, cx + w / 2, by - h * 0.55 + 18), fill=trim)
    if door: d.polygon([(cx - w * 0.12, by), (cx, by - h * 0.42), (cx + w * 0.12, by)], fill=(255, 210, 130) if glow else (60, 20, 20))
    d.line([(cx, by - h), (cx, by - h - 40)], fill=trim, width=5); d.ellipse((cx - 9, by - h - 56, cx + 9, by - h - 38), fill=trim)

def castle(d, cx, by, s=1.0, flag=HUN, wall=(196, 184, 160)):
    for k, (dx, w, h) in enumerate(((-260, 120, 300), (0, 200, 420), (260, 120, 300))):
        x0 = cx + dx * s - w * s / 2; d.rectangle((x0, by - h * s, x0 + w * s, by), fill=wall)
        for j in range(int(w / 30)): d.rectangle((x0 + j * 30 * s, by - h * s - 22 * s, x0 + j * 30 * s + 16 * s, by - h * s), fill=wall)
        d.rectangle((x0 + w * s / 2 - 12 * s, by - h * s + 60 * s, x0 + w * s / 2 + 12 * s, by - h * s + 100 * s), fill=(60, 50, 40))
    d.rectangle((cx - 420 * s, by - 180 * s, cx + 420 * s, by), fill=tuple(int(c * 0.92) for c in wall))
    for j in range(28): d.rectangle((cx - 420 * s + j * 30 * s, by - 200 * s, cx - 420 * s + j * 30 * s + 16 * s, by - 180 * s), fill=tuple(int(c * 0.92) for c in wall))
    d.line([(cx, by - 420 * s), (cx, by - 540 * s)], fill=(70, 60, 50), width=6); d.polygon([(cx, by - 540 * s), (cx + 90 * s, by - 515 * s), (cx, by - 490 * s)], fill=flag)

def marsh(t, night=0.0):
    im = K.bg((150, 184, 200), (230, 214, 176)) if not night else K.bg((16, 22, 48), (60, 50, 70)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, H), fill=(70, 110, 100) if not night else (30, 40, 50))
    for k in range(18):
        y = 1200 + k * 40; x = (t * 15 + k * 80) % 200 - 100
        d.line([(x, y), (W, y + 4)], fill=(120, 160, 150, 120) if not night else (60, 70, 90), width=2)
    for k in range(60):  # sazlar
        x = (k * 97) % W; y = 1300 + (k * 53) % 500; h = 60 + (k % 5) * 20; sw = math.sin(t * 1.5 + k) * 6
        d.line([(x, y), (x + sw, y - h)], fill=(90, 120, 60) if not night else (40, 56, 40), width=4)
    return im

def map_scene(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((10, 14, 40), (50, 40, 70)); K.stars(im, 1); K.moon(im, 820, 380, 54); d = ImageDraw.Draw(im)
    d.rectangle((0, 1250, W, H), fill=(30, 34, 30))
    for k, (x, w, h) in enumerate(((140, 220, 260), (900, 240, 280), (300, 160, 180), (780, 160, 180))): tent(d, x, 1260 + (k > 1) * -40, w, h, col=(90, 30, 34), door=False)
    tent(d, 540, 1380, 560, 600, glow=1)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(7): dl.ellipse((540 - 80 - k * 40, 1250 - 80 - k * 40, 540 + 80 + k * 40, 1250 + 80 + k * 40), fill=(255, 190, 100, 14))
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 560), "SULTAN ÖLDÜ", bg=(20, 20, 24), size=48, a=ease(prog(t, ep.at("öldü"), ep.at("öldü") + 0.4)))
    T.tag(im, (W / 2, 680), "ORDU BİLMEDİ", bg=RED, size=40, a=ease(prog(t, ep.at("bilmedi"), ep.at("bilmedi") + 0.4)))
    return im

def sc_march(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.4, ep.s(2) + 1.5))
        T.arrow(im, [P(IST), P((24, 42.5)), P(BEL), P(SZI)], u, col=RED, w=30)
        T.army(im, tuple(P(IST) + (0, 110)), RED, RED, n=(5, 3), s=2.6, hat="turban", t=t, label="KANUNİ")
        T.tag(im, tuple(P(IST) + (0, -70)), "İSTANBUL", bg=(60, 50, 40), size=26)
        T.tag(im, (W / 2, 560), "70 YAŞINI GEÇMİŞ", bg=RED, size=40, a=fade(t, ep.at("yetmiş"), ep.s(2)))
        T.tag(im, (W / 2, 560), "SON SEFER", bg=RED, size=46, a=fade(t, ep.at("son"), ep.s(2), 0.3) if False else 0)
        if t > ep.s(2): T.tag(im, tuple(P(SZI) + (0, -70)), "ZİGETVAR", bg=HUN, size=34, a=ease(prog(t, ep.at("zigetvar"), ep.at("zigetvar") + 0.4)))
    return map_scene(t, [(a, 25, 43.5, 22), (ep.s(2), 21.5, 44.5, 18), (b, 19, 45.5, 12)], ex)

def sc_castle(t, a, b):
    im = marsh(t); d = ImageDraw.Draw(im); castle(d, 540, 1200, 1.0)
    T.tag(im, (W / 2, 520), "ZİGETVAR KALESİ", bg=HUN, size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "NİKOLA ZRİNSKİ", bg=(40, 50, 80), size=36, a=ease(prog(t, ep.at("nikola"), ep.at("nikola") + 0.4)))
    T.tag(im, (W / 2, 1620), "BATAKLIK", bg=(60, 90, 70), size=34, a=ease(prog(t, ep.at("bataklıklarla"), ep.at("bataklıklarla") + 0.4)))
    if t > ep.s(4):
        tf = [ep.s(4) + 0.4 + k * 0.6 for k in range(6)]; pts = [(140, 1500), (940, 1480), (240, 1560), (840, 1580), (380, 1520), (700, 1510)]
        for x, y in pts[:4]: d.rectangle((x - 40, y - 14, x + 30, y + 10), fill=(50, 40, 34))
        K.flash(im, pts, t, tf, 40); K.smoke(im, pts[:4], t, tf[0], seed=4, rise=200)
        T.tag(im, (W / 2, 760), "1 AYDAN UZUN DİRENİŞ", bg=(150, 30, 30), size=34, a=ease(prog(t, ep.at("aydan"), ep.at("aydan") + 0.4)))
    return im

def sc_inside(t, a, b):
    im = K.bg((40, 14, 16), (90, 40, 30)); d = ImageDraw.Draw(im)
    for k in range(9): d.line([(k * 135, 380), (540, 200)], fill=(110, 40, 40), width=6)
    d.rectangle((0, 1250, W, H), fill=(110, 40, 40))
    for k in range(8): d.rectangle((k * 140 + 10, 1260, k * 140 + 120, 1290), fill=GOLD)
    d.rounded_rectangle((180, 1080, 900, 1260), 30, fill=(220, 200, 170)); d.rounded_rectangle((200, 1030, 520, 1110), 30, fill=(240, 230, 210))
    d.polygon([(160, 700), (260, 700), (300, 1260), (120, 1260)], fill=(150, 50, 46)); d.polygon([(820, 700), (920, 700), (960, 1260), (780, 1260)], fill=(150, 50, 46))
    fl = 1 - 0.9 * ease(prog(t, ep.at("öldü"), ep.at("öldü") + 1.2))
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(7): dl.ellipse((980 - 30 - k * 50, 980 - 30 - k * 50, 980 + 30 + k * 50, 980 + 30 + k * 50), fill=(255, 190, 100, int(20 * fl)))
    dl.rectangle((960, 1000, 1000, 1080), fill=(240, 230, 210, 255)); dl.ellipse((968, 960 - 30 * fl, 992, 1000), fill=(255, 200, 90, int(255 * fl)))
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "6/7 EYLÜL GECESİ", bg=(30, 20, 30), size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "KANUNİ ÇADIRINDA ÖLDÜ", bg=(20, 20, 24), size=36, a=ease(prog(t, ep.at("öldü", a), ep.at("öldü", a) + 0.4)))
    return im

def vizier(d, x, y, s=1.0):
    d.polygon([(x - 120 * s, y + 400 * s), (x - 90 * s, y), (x + 90 * s, y), (x + 120 * s, y + 400 * s)], fill=(30, 80, 60))
    d.rectangle((x - 16 * s, y, x + 16 * s, y + 400 * s), fill=GOLD)
    d.ellipse((x - 50 * s, y - 110 * s, x + 50 * s, y), fill=(226, 186, 150))
    d.ellipse((x - 80 * s, y - 230 * s, x + 80 * s, y - 70 * s), fill=(246, 244, 236)); d.ellipse((x - 22 * s, y - 250 * s, x + 22 * s, y - 200 * s), fill=RED)
    d.polygon([(x - 40 * s, y - 30 * s), (x, y + 60 * s), (x + 40 * s, y - 30 * s)], fill=(90, 80, 70))

def sc_sokollu(t, a, b):
    im = K.bg((60, 30, 30), (140, 80, 50)); d = ImageDraw.Draw(im)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(8): dl.ellipse((540 - 120 - k * 60, 1000 - 120 - k * 60, 540 + 120 + k * 60, 1000 + 120 + k * 60), fill=(255, 200, 120, 12))
    im.alpha_composite(lay); vizier(d, 540, 1060, 1.3)
    T.tag(im, (W / 2, 520), "SADRAZAM SOKOLLU MEHMED PAŞA", bg=(30, 80, 60), size=34, a=ease(prog(t, ep.at("sokollu"), ep.at("sokollu") + 0.4)))
    K.big_text(im, (W / 2, 690), "ÖLÜM GİZLENECEK", size=78, a=ease(prog(t, ep.at("gizlenecekti"), ep.at("gizlenecekti") + 0.4)), col=(255, 226, 160))
    return im

def sc_camp(t, a, b):
    im = K.bg((14, 20, 46), (60, 46, 70)); K.stars(im, 0.8); d = ImageDraw.Draw(im)
    d.rectangle((0, 1100, W, H), fill=(34, 40, 34))
    for r in range(5):
        for k in range(8):
            x = (k * 150 + r * 70) % (W + 100) - 40; y = 1140 + r * 150; tent(d, x, y, 120 + r * 20, 120 + r * 26, col=(110 - r * 6, 40, 40), door=False)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(6): K.fire(dl, 100 + k * 180, 1700 - (k % 2) * 140, 0.6, t, seed=k)
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 560), "SEFERİN ORTASINDA", bg=RED, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 680), "HABER ORDUYU DAĞITABİLİRDİ", bg=(20, 20, 24), size=34, a=ease(prog(t, ep.at("orduyu"), ep.at("orduyu") + 0.4)))
    return im

def sc_fall(t, a, b):
    im = marsh(t); d = ImageDraw.Draw(im); tf = ep.at("düştü")
    castle(d, 540, 1200, 1.0, flag=RED if t > tf else HUN, wall=(170, 156, 136))
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k, (x, y) in enumerate(((250, 1000), (420, 1060), (700, 980), (860, 1040), (560, 820))): K.fire(dl, x, y, 1.2, t, seed=k, a=ease(prog(t, a, a + 1)))
    im.alpha_composite(lay); K.smoke(im, [(300, 900), (700, 860)], t, a, col=(70, 60, 56), seed=7)
    T.tag(im, (W / 2, 520), "7 EYLÜL: KALE DÜŞTÜ", bg=RED, size=44, a=ease(prog(t, tf, tf + 0.4)))
    T.tag(im, (W / 2, 640), "ZRİNSKİ SON ÇIKIŞTA ÖLDÜ", bg=(40, 50, 80), size=34, a=ease(prog(t, ep.at("zrinski", a), ep.at("zrinski", a) + 0.4)))
    return im

def sc_ferman(t, a, b):
    im = K.paper(base=(232, 214, 176)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((160, 560, 920, 1500), 20, fill=(244, 230, 196), outline=(150, 110, 60), width=6)
    u = prog(t, a + 0.2, b - 0.5)
    for k in range(int(14 * u)):
        y = 820 + k * 44; d.line([(220 + (k % 3) * 20, y), (860 - (k % 4) * 40, y)], fill=(60, 50, 80), width=6)
    # tuğra benzeri imza
    d.arc((300, 600, 620, 800), 180, 360, fill=(30, 50, 110), width=10); d.arc((380, 630, 700, 820), 180, 360, fill=(30, 50, 110), width=10)
    for x in (450, 500, 550): d.line([(x, 600), (x, 780)], fill=(30, 50, 110), width=9)
    st = ep.at("adıyla"); v = ease(prog(t, st, st + 0.3))
    if v: d.ellipse((620, 1300, 820, 1500), fill=(170, 30, 30)); d.text((720, 1400), "MÜHÜR", font=T.font("sans_b", 30), fill=(255, 230, 200), anchor="mm")
    T.tag(im, (W / 2, 470), "EMİRLER PADİŞAH ADIYLA", bg=(30, 50, 110), size=38, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

def sc_carriage(t, a, b):
    im = K.bg((150, 180, 206), (236, 214, 170)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1100), (400, 1040), (800, 1080), (W, 1030), (W, H), (0, H)], fill=(130, 150, 90)); d.rectangle((0, 1300, W, 1420), fill=(190, 166, 120))
    for k in range(3): T.army(im, (60 + k * 330 + (t - a) * 60, 1260), RED, RED, n=(4, 2), s=2.4, hat="turban", t=t, march=True)
    x = 540 + (t - a) * 40; y = 1330
    d.rounded_rectangle((x - 170, y - 220, x + 170, y - 20), 18, fill=(120, 30, 30)); d.rectangle((x - 180, y - 236, x + 180, y - 210), fill=GOLD)
    d.rectangle((x - 90, y - 180, x + 90, y - 70), fill=(200, 170, 110)); [d.line([(x - 90 + k * 30, y - 180), (x - 90 + k * 30, y - 70)], fill=(150, 110, 60), width=4) for k in range(7)]
    for wx in (x - 110, x + 110):
        r = 60; d.ellipse((wx - r, y - 40 - r + 40, wx + r, y - 40 + r + 40), outline=(70, 50, 30), width=10)
        ang = t * 4
        for k in range(4): d.line([(wx, y), (wx + math.cos(ang + k * 0.785) * r, y + math.sin(ang + k * 0.785) * r)], fill=(70, 50, 30), width=5)
    for k in range(2): T.rider(d, x + 300 + k * 120, y - 10, 1.1, coat=(240, 240, 230), horse=(90, 70, 50), wings=False, t=t + k)
    T.tag(im, (W / 2, 520), "DÖNÜŞ YOLU", bg=RED, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "ARABADA 'HASTA' PADİŞAH", bg=(20, 20, 24), size=36, a=ease(prog(t, ep.at("hasta"), ep.at("hasta") + 0.4)))
    return im

def sc_selim(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.3, ep.s(12)))
        T.arrow(im, [P(SZI), P(BEL), P((26, 42)), P(KUT)], u, col=(200, 150, 40), w=22)
        tp = [P(SZI), P(BEL), P((26, 42)), P(KUT)]; i = min(2, int(u * 3)); q = tp[i] + (tp[i + 1] - tp[i]) * (u * 3 - i)
        d = ImageDraw.Draw(im); T.rider(d, q[0], q[1] - 20, 1.0, coat=(30, 80, 60), wings=False, t=t)
        T.tag(im, tuple(P(KUT) + (0, -80)), "ŞEHZADE SELİM", bg=(30, 80, 60), size=30, a=ease(prog(t, ep.at("şehzade"), ep.at("şehzade") + 0.4)))
        T.tag(im, (W / 2, 560), "GİZLİ HABERCİ", bg=(20, 20, 24), size=40, a=ease(prog(t, ep.at("gizlice"), ep.at("gizlice") + 0.4)))
        if t > ep.s(12): K.big_text(im, (W / 2, 720), "II. SELİM TAHTTA", size=74, col=(255, 226, 160), a=ease(prog(t, ep.at("tahta"), ep.at("tahta") + 0.4)))
    return map_scene(t, [(a, 21, 44, 18), (b, 24, 42, 20)], ex)

def sc_days(t, a, b):
    im = K.bg((40, 26, 30), (100, 60, 46)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.3, ep.at("fazla"))); n = int(1 + 39 * u)
    cx, cy = W / 2, 900
    d.rounded_rectangle((cx - 280, cy - 300, cx + 280, cy + 260), 26, fill=(246, 238, 220)); d.rectangle((cx - 280, cy - 300, cx + 280, cy - 180), fill=RED)
    d.text((cx, cy - 240), "ÖLÜMDEN SONRA", font=T.font("sans_b", 40), fill=(255, 255, 255), anchor="mm")
    d.text((cx, cy - 10), f"{n}{'+' if u >= 1 else ''}", font=T.font("num", 260), fill=(40, 30, 30), anchor="mm")
    d.text((cx, cy + 190), "GÜN", font=T.font("sans_b", 60), fill=RED, anchor="mm")
    T.tag(im, (W / 2, 1360), "ORDU BİLMİYORDU", bg=(20, 20, 24), size=40, a=ease(prog(t, a + 0.4, a + 0.8)))
    return im

def sc_end(t, a, b):
    im = marsh(t, night=1); K.stars(im, 0.8); d = ImageDraw.Draw(im); castle(d, 540, 1200, 0.9, flag=RED, wall=(120, 110, 100))
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(8):
        ph = ((t - a) * 0.5 + k / 8) % 1; x = 120 + k * 120; y = 900 - ph * 500
        for j in range(10): ang = j * 0.628; r = 30 + ph * 90; dl.ellipse((x + math.cos(ang) * r - 6, y + math.sin(ang) * r - 6, x + math.cos(ang) * r + 6, y + math.sin(ang) * r + 6), fill=(255, 210, 120, int(220 * (1 - ph))))
    im.alpha_composite(lay)
    K.big_text(im, (W / 2, 560), "FETİH KUTLANDI", size=84, col=(255, 226, 160), a=ease(prog(t, a + 0.3, a + 0.8)))
    T.tag(im, (W / 2, 700), "PADİŞAH ÇOKTAN ÖLMÜŞTÜ", bg=(20, 20, 24), size=38, a=ease(prog(t, ep.at("çoktan"), ep.at("çoktan") + 0.4)))
    return im

cuts = [(0, sc_hook), (1, sc_march), (3, sc_castle), (5, sc_inside), (6, sc_sokollu), (7, sc_camp), (8, sc_fall), (9, sc_ferman), (10, sc_carriage),
        (11, sc_selim), (13, sc_days), (14, sc_end)]
heads = {0: ("1566", "Zigetvar", "MACARİSTAN"), 1: ("1566", "Son sefer", "OSMANLI"), 3: ("AĞUSTOS 1566", "Kuşatma", "ZİGETVAR"), 5: ("6/7 EYLÜL 1566", "Otağ", "ZİGETVAR"),
         6: ("EYLÜL 1566", "Sokollu", "ZİGETVAR"), 8: ("7 EYLÜL 1566", "Fetih", "ZİGETVAR"), 9: ("EYLÜL 1566", "Sır", "ORDUGÂH"), 10: ("1566", "Dönüş", "BALKANLAR"),
         11: ("1566", "Haber", "KÜTAHYA"), 13: ("1566", "Sır", "OSMANLI"), 14: ("1566", "Zigetvar", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 55), 0.12); m.bed(K.wind(dur, 21, 300), 0.12)
    for k in range(40): m.add(ep.s(1) + k * 0.55, K.hit(k, 95, 0.3), 0.12 if k % 4 else 0.2)  # uzak mehter davulu
    for k in range(6): m.add(ep.s(4) + 0.4 + k * 0.6, K.boom(1.2, k, 50), 0.35)
    m.add(ep.at("öldü", ep.s(5)), K.bell(220, 4), 0.12)
    m.add(ep.s(8), K.crackle(4, 3), 0.2)
    m.add(ep.s(10), K.gallop(ep.e(10) - ep.s(10), 9, 180), 0.12)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
