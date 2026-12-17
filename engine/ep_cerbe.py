"""Cerbe 1560 — dürbün görüntüsü, ada ve kale, hızlı Osmanlı donanması, baskın, kuşatma, İstanbul'a dönüş."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s56_cerbe")
OTT, ALL, GOLD = (176, 34, 38), (60, 80, 150), (220, 176, 80)
IST, DJE, MES, MAL, TRP = (28.98, 41.01), (10.9, 33.8), (15.5, 38.2), (14.4, 35.9), (13.2, 32.9)
MAP = T.color_map(6, 32, 29, 43, 80, seed=121, kx=0.8)

def spyglass(im, a=1.0):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); d.ellipse((W / 2 - 470, 1000 - 470, W / 2 + 470, 1000 + 470), fill=255)
    black = Image.new("RGBA", (W, H), (10, 10, 14, int(255 * a))); inv = Image.eval(m, lambda v: 255 - v)
    im.paste(black, (0, 0), inv); d2 = ImageDraw.Draw(im); d2.ellipse((W / 2 - 470, 530, W / 2 + 470, 1470), outline=(60, 50, 40), width=18)
    d2.line([(W / 2 - 40, 1000), (W / 2 + 40, 1000)], fill=(40, 30, 30), width=2); d2.line([(W / 2, 960), (W / 2, 1040)], fill=(40, 30, 30), width=2)

def horizon_sails(t, a, n_show=1.0):
    im = K.sea_side(t, hz=1000, sky=((120, 190, 230), (246, 236, 200)), water=((40, 150, 170), (20, 80, 110)))
    lay = K.layer(); d = ImageDraw.Draw(lay)
    for k in range(int(9 * n_show)):
        x = 240 + k * 75 + math.sin(k * 3) * 20; y = 1000 - 4 + (k % 3) * 3; s = 0.7 + 0.25 * (k % 2)
        d.polygon([(x, y - 70 * s), (x + 40 * s, y - 10 * s), (x, y - 10 * s)], fill=(250, 246, 236)); d.rectangle((x - 30 * s, y - 10 * s, x + 46 * s, y), fill=(110, 60, 40))
        d.polygon([(x, y - 80 * s), (x + 16 * s, y - 74 * s), (x, y - 68 * s)], fill=OTT)
    im.alpha_composite(lay); return K.zoom(im, 1.6, 540, 1000)

def sc_hook(t, a, b):
    im = horizon_sails(t, a, ease(prog(t, a + 0.3, a + 2.0))); spyglass(im)
    T.tag(im, (W / 2, 380), "BEKLENMEDİK KADAR ERKEN", bg=OTT, size=40, a=ease(prog(t, ep.at("erken"), ep.at("erken") + 0.4)))
    return im

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_allies(t, a, b):
    def ex(im, P, t):
        K.fleet(im, P(MES), 10, 54, ALL, t, oars=True, seed=3, spread=(200, 140))
        T.tag(im, tuple(P(MES) + (0, -90)), "İSPANYA VE MÜTTEFİKLERİ", bg=ALL, size=26)
        T.tag(im, tuple(P(TRP) + (0, 60)), "KUZEY AFRİKA", bg=(150, 110, 60), size=26)
        T.arrow(im, [P(MES), P(MAL), P((12, 34.5)), P(DJE)], ease(prog(t, ep.s(2), ep.s(2) + 2)), col=ALL, w=24)
        T.tag(im, tuple(P(DJE) + (-20, 70)), "CERBE ADASI", bg=(150, 110, 60), size=30, a=ease(prog(t, ep.at("cerbe"), ep.at("cerbe") + 0.4)))
        K.big_text(im, (W / 2, 520), "1560", size=110, a=fade(t, a + 0.2, ep.s(2)))
    return mp(t, [(a, 14, 36.5, 14), (b, 12, 35, 11)], ex)

def island(t, fort=1.0, besieged=0.0, fallen=0.0):
    im = K.sea_side(t, hz=900, sky=((140, 200, 236), (250, 236, 200)), water=((40, 160, 180), (20, 90, 120)))
    d = ImageDraw.Draw(im)
    d.ellipse((-200, 980, 1300, 1400), fill=(230, 206, 150)); d.ellipse((-100, 1000, 1200, 1300), fill=(220, 196, 140))
    for x, h in ((100, 320), (950, 280)):
        d.line([(x, 1120), (x + 30, 1120 - h)], fill=(120, 90, 60), width=16)
        for k in range(6): ang = math.radians(200 + k * 28); d.line([(x + 30, 1120 - h), (x + 30 + math.cos(ang) * 120, 1120 - h + abs(math.sin(ang)) * 50)], fill=(60, 140, 70), width=14)
    fx = 540; fy = 1120; hh = 220 * fort
    col = (200, 180, 140) if not fallen else (170, 150, 120)
    d.rectangle((fx - 240, fy - hh, fx + 240, fy), fill=col)
    for j in range(16): d.rectangle((fx - 240 + j * 30, fy - hh - 18, fx - 240 + j * 30 + 16, fy - hh), fill=col)
    if fort < 1:
        for k in range(6): d.line([(fx - 260 + k * 100, fy), (fx - 260 + k * 100, fy - 300)], fill=(140, 100, 60), width=6)
        d.line([(fx - 260, fy - 150), (fx + 260, fy - 150)], fill=(140, 100, 60), width=6)
    d.line([(fx, fy - hh), (fx, fy - hh - 120)], fill=(70, 60, 50), width=6)
    d.polygon([(fx, fy - hh - 120), (fx + 80, fy - hh - 98), (fx, fy - hh - 76)], fill=OTT if fallen else ALL)
    if besieged:
        lay = K.layer(); dl = ImageDraw.Draw(lay)
        for k in range(8): T.soldier(dl, 160 + k * 110, 1230, 2.2, OTT, "turban", int(255 * besieged))
        im.alpha_composite(lay)
    return im

def sc_island(t, a, b):
    im = island(t, fort=0.3 + 0.7 * ease(prog(t, ep.at("kale"), b)))
    for k in range(3): T.galleon(im, 200 + k * 340, 1500, 300, hull=(90, 60, 40), sail=(200, 212, 240), cross=None, flag=ALL, t=t * 0.4 + k, oars=True)
    T.tag(im, (W / 2, 520), "ADA ALINDI", bg=ALL, size=44, a=ease(prog(t, ep.at("aldılar"), ep.at("aldılar") + 0.4)))
    T.tag(im, (W / 2, 640), "KALE KURULUYOR", bg=(150, 110, 60), size=38, a=ease(prog(t, ep.at("kale"), ep.at("kale") + 0.4)))
    return im

def sc_rush(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, ep.at("hızla"), b - 0.1))
        T.arrow(im, [P(IST), P((26, 39)), P((23, 36.5)), P((18, 35)), P(DJE)], u, col=OTT, w=30)
        pts = [P(IST), P((26, 39)), P((23, 36.5)), P((18, 35)), P(DJE)]; i = min(3, int(u * 4)); q = pts[i] + (pts[i + 1] - pts[i]) * (u * 4 - i)
        K.fleet(im, q, 6, 60, OTT, t, oars=True, seed=7, spread=(140, 80))
        T.tag(im, tuple(P(IST) + (0, -60)), "İSTANBUL", bg=(60, 50, 40), size=26)
        T.tag(im, (W / 2, 520), "KAPTAN-I DERYA PİYALE PAŞA", bg=OTT, size=36, a=ease(prog(t, ep.at("piyale"), ep.at("piyale") + 0.4)))
        T.tag(im, (W / 2, 630), "HIZLA YOLA ÇIKTI", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("hızla"), ep.at("hızla") + 0.4)))
    return mp(t, [(a, 22, 37.5, 26), (b, 18, 36, 24)], ex)

def sc_horizon(t, a, b):
    im = horizon_sails(t, a, ease(prog(t, ep.at("osmanlı"), ep.at("göründü") + 0.4))); spyglass(im)
    T.tag(im, (W / 2, 330), "MAYIS 1560", bg=(40, 36, 34), size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 430), "≈ 2 AYDIR ADADAYDILAR", bg=ALL, size=34, a=ease(prog(t, ep.at("iki"), ep.at("iki") + 0.4)))
    return im

def sc_panic(t, a, b):
    im = K.sea_side(t, hz=880, sky=((140, 200, 236), (250, 236, 200)), water=((40, 160, 180), (20, 90, 120)))
    tp = ep.s(6); run = ease(prog(t, tp, b))
    for k in range(3):
        x = 200 + k * 340 + (k - 1) * 160 * run; T.galleon(im, x, 1200 + (k % 2) * 200, 380, hull=(90, 60, 40), sail=(200, 212, 240), cross=None, flag=ALL, t=t * (1 + 2 * run) + k, oars=True, tilt=0.05 * run * (k - 1))
    d = ImageDraw.Draw(im)
    for k in range(3):  # demir zincirleri
        x = 200 + k * 340; d.line([(x - 120, 1240 + (k % 2) * 200), (x - 160, 1600)], fill=(60, 60, 64), width=5)
        if run > 0.3: d.line([(x - 150, 1500), (x - 130, 1480)], fill=(240, 240, 240), width=8)
    T.tag(im, (W / 2, 520), "HAZIRLIKSIZ · DEMİRLİ", bg=ALL, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "PANİK", bg=OTT, size=48, a=ease(prog(t, ep.at("panik"), ep.at("panik") + 0.4)))
    return im

def sc_strike(t, a, b):
    im = K.sea_side(t, hz=880, sky=((150, 196, 226), (240, 226, 196)), water=((40, 150, 170), (16, 76, 104)))
    for k in range(3): T.galleon(im, 260 + k * 300, 1060, 300, hull=(90, 60, 40), sail=(190, 200, 226), cross=None, flag=ALL, t=t + k, oars=True, tilt=0.15 * ease(prog(t, ep.s(8), ep.s(8) + 3)) * (1 if k % 2 else -1))
    u = ease(prog(t, a, a + 2.2))
    for k in range(5):
        x = -500 + (700 + k * 260) * u; y = 1380 + (k % 2) * 200
        T.galleon(im, x, y, 420, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=OTT, t=t * 1.8 + k, oars=True)
    tf = [ep.s(8) + k * 0.45 for k in range(8)]; pts = [(200 + (k % 4) * 240, 1040 + (k // 4) * 60) for k in range(8)]
    K.flash(im, pts, t, tf, 50); K.smoke(im, pts[:4], t, tf[0], seed=8, rise=240)
    T.tag(im, (W / 2, 520), "KADIRGALAR ÇULLANDI", bg=OTT, size=42, a=ease(prog(t, ep.at("çullandı"), ep.at("çullandı") + 0.4)))
    T.tag(im, (W / 2, 640), "BİRKAÇ SAATTE ≈ YARISI", bg=(40, 36, 34), size=38, a=ease(prog(t, ep.at("yarısı"), ep.at("yarısı") + 0.4)))
    return im

def sc_trapped(t, a, b):
    im = island(t, besieged=ease(prog(t, a + 0.3, a + 1.2)), fallen=float(t > ep.at("düştü")))
    tf = [ep.at("turgut") + k * 0.7 for k in range(6)]; pts = [(240 + k * 120, 1200) for k in range(6)]
    K.flash(im, pts, t, tf, 40); K.smoke(im, [(540, 900)], t, tf[0], col=(90, 80, 76), seed=2, rise=200)
    T.tag(im, (W / 2, 520), "KALEDE BİNLERCE ASKER MAHSUR", bg=ALL, size=36, a=ease(prog(t, ep.at("binlerce"), ep.at("binlerce") + 0.4)))
    T.tag(im, (W / 2, 640), "TURGUT REİS KUŞATMADA", bg=OTT, size=36, a=ease(prog(t, ep.at("turgut"), ep.at("turgut") + 0.4)))
    T.tag(im, (W / 2, 760), "AYLAR SONRA KALE DÜŞTÜ", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("düştü"), ep.at("düştü") + 0.4)))
    return im

def sc_istanbul(t, a, b):
    im = K.bg((240, 170, 120), (255, 226, 170)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1050, W, H), fill=(50, 120, 150))
    for cx, r, mh in ((300, 130, 330), (720, 160, 380)):  # cami silüetleri
        d.rectangle((cx - r - 40, 1050 - 120, cx + r + 40, 1050), fill=(120, 90, 90)); d.pieslice((cx - r, 1050 - 120 - r, cx + r, 1050 - 120 + r), 180, 360, fill=(120, 90, 90))
        for s_ in (-1, 1): d.rectangle((cx + s_ * (r + 60) - 8, 1050 - mh - 120, cx + s_ * (r + 60) + 8, 1050), fill=(120, 90, 90)); d.polygon([(cx + s_ * (r + 60) - 10, 1050 - mh - 120), (cx + s_ * (r + 60), 1050 - mh - 170), (cx + s_ * (r + 60) + 10, 1050 - mh - 120)], fill=(120, 90, 90))
    u = ease(prog(t, a, b))
    for k in range(4): T.galleon(im, -200 + 900 * u + k * 260 - 300, 1300 + (k % 2) * 180, 340, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=OTT if k % 2 == 0 else ALL, t=t + k, oars=True)
    T.tag(im, (W / 2, 520), "İSTANBUL'A DÖNÜŞ", bg=OTT, size=42, a=ease(prog(t, ep.at("istanbul'a"), ep.at("istanbul'a") + 0.4)))
    T.tag(im, (W / 2, 640), "ESİR AMİRALLER + GANİMET GEMİLER", bg=ALL, size=32, a=ease(prog(t, ep.at("esir"), ep.at("esir") + 0.4)))
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=900, sky=((120, 190, 230), (246, 236, 200)), speed=3.0)
    d = ImageDraw.Draw(im)
    for k in range(14):
        y = 320 + k * 90; x = (t * 1600 + k * 330) % (W + 500) - 250; d.line([(x, y), (x + 260, y)], fill=(255, 255, 255), width=4)
    T.galleon(im, 540, 1320, 900, hull=(120, 60, 40), sail=(244, 236, 220), cross=None, flag=OTT, t=t * 2.2, oars=True)
    K.big_text(im, (W / 2, 560), "HIZ", size=170, a=ease(prog(t, ep.at("hızıydı"), ep.at("hızıydı") + 0.4)))
    T.tag(im, (W / 2, 560), "TOP DEĞİL", bg=(40, 36, 34), size=44, a=fade(t, ep.at("top"), ep.at("hızıydı")))
    return im

cuts = [(0, sc_hook), (1, sc_allies), (2, sc_island), (3, sc_rush), (4, sc_horizon), (5, sc_panic), (7, sc_strike), (9, sc_trapped), (11, sc_istanbul), (12, sc_end)]
heads = {0: ("1560", "Cerbe", "TUNUS"), 1: ("1560", "İttifak donanması", "AKDENİZ"), 2: ("1560", "Cerbe Adası", "TUNUS"), 3: ("1560", "Piyale Paşa", "İSTANBUL"),
         4: ("MAYIS 1560", "Ufukta", "CERBE"), 5: ("MAYIS 1560", "Baskın", "CERBE"), 9: ("1560", "Kuşatma", "CERBE"), 11: ("1560", "Dönüş", "İSTANBUL"), 12: ("1560", "Cerbe", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 31), 0.3)
    for k in range(40): m.add(k * 1.4, K.tone(1800 + 300 * (k % 3), 0.12, 0.01, 0.08), 0.015 if k % 3 else 0)  # martı benzeri kısa cıvıltı
    for k in range(20): m.add(ep.s(3) + 1 + k * 0.6, K.hit(k, 220, 0.18), 0.12)
    for k in range(8): m.add(ep.s(8) + k * 0.45, K.boom(1.3, k, 48), 0.45)
    for k in range(6): m.add(ep.at("turgut") + k * 0.7, K.boom(1.0, k + 10, 55), 0.3)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
