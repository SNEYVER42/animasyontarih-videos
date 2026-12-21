"""Göbeklitepe (MÖ ~9600) — Şanlıurfa rölyef haritası + T-biçimli dikilitaşlar + kabartmalar + katmanlı dolgu."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s87_gobeklitepe")
GOLD, STONE, EARTH, ACC = (220, 178, 92), (218, 204, 176), (138, 102, 66), (168, 72, 44)
URFA = (38.92, 37.22)
MAP = T.color_map(22, 56, 20, 54, 44, seed=87, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def steppe(t, night=False):
    im = K.bg((28, 42, 68), (82, 74, 62)) if night else K.bg((148, 192, 224), (244, 220, 176))
    d = ImageDraw.Draw(im)
    if night: K.stars(im, a=0.75, seed=87, ymax=980); K.moon(im, 820, 340, 62)
    d.polygon([(0, 1080), (260, 1000), (540, 1060), (820, 990), (W, 1050), (W, H), (0, H)], fill=(198, 166, 118) if not night else (88, 70, 50))
    d.polygon([(0, 1220), (W, 1200), (W, H), (0, H)], fill=(166, 128, 82) if not night else (68, 52, 36))
    return im, d

def t_pillar(d, cx, by, h=300, w=110, col=STONE):
    sh = (max(0, col[0] - 42), max(0, col[1] - 40), max(0, col[2] - 36))
    d.rectangle((cx - w * 0.34, by - h * 0.72, cx + w * 0.34, by), fill=col, outline=sh, width=4)
    d.rectangle((cx - w * 0.68, by - h, cx + w * 0.68, by - h * 0.68), fill=col, outline=sh, width=4)
    d.rectangle((cx + w * 0.16, by - h * 0.72, cx + w * 0.34, by), fill=sh)
    d.rectangle((cx + w * 0.42, by - h, cx + w * 0.68, by - h * 0.68), fill=sh)

def sc_hook(t, a, b):
    im, d = steppe(t)
    u = ease(prog(t, a, b))
    for i in range(5):
        ang = math.radians(-70 + i * 35)
        px = W / 2 + math.sin(ang) * 340; py = 1280 + math.cos(ang) * 60
        t_pillar(d, px, py, 240 + (i % 2) * 30, 92)
    t_pillar(d, W / 2, 1340, 320 * (0.85 + 0.15 * u), 124)
    T.tag(im, (W / 2, 430), "TARIMDAN BİNLERCE YIL ÖNCE", bg=ACC, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(URFA), a + 0.1, t, col=ACC, r=18)
        T.tag(im, tuple(P(URFA) + (0, -76)), "GÖBEKLİTEPE · ŞANLIURFA", bg=ACC, size=28)
        T.year_card(im, W / 2, 520, "MÖ ~9600", "ANADOLU · TAŞ ÇAĞI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 38.0, 37.5, 16), (b, 38.9, 37.2, 11)], ex)

def sc_pillar_size(t, a, b):
    im, d = steppe(t)
    t_pillar(d, 440, 1410, 480, 175)
    Q.person(im, 710, 1410, 0.72, (92, 74, 54), head=None, arm=0.3)
    d.line([(290, 930), (290, 1410)], fill=GOLD, width=7)
    d.line([(265, 930), (315, 930)], fill=GOLD, width=7)
    d.line([(265, 1410), (315, 1410)], fill=GOLD, width=7)
    T.tag(im, (215, 1160), "~5 M", bg=(48, 42, 34), size=34)
    T.tag(im, (W / 2, 440), "T-BİÇİMLİ KİREÇTAŞI SÜTUN", bg=EARTH, size=34)
    return im

def sc_quarry(t, a, b):
    im, d = steppe(t)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.polygon([(80, 1340), (360, 1340), (420, 1210), (140, 1210)], fill=STONE, outline=(120, 108, 92), width=4)
    dx = u * 260
    d.rectangle((220 + dx, 1180, 560 + dx, 1255), fill=STONE, outline=(120, 108, 92), width=4)
    for rx in range(250, 560, 58): d.ellipse((rx + dx - 14, 1248, rx + dx + 14, 1276), fill=(116, 86, 54))
    for i in range(4):
        Q.person(im, 600 + dx + i * 78, 1360, 0.52, (118, 86, 56), head=None, arm=0.6)
    T.tag(im, (W / 2, 450), "ONLARCA İNSANIN ORTAK PLANI", bg=ACC, size=34)
    return im

def sc_carvings(t, a, b):
    im = K.bg((52, 44, 34), (88, 72, 54)); d = ImageDraw.Draw(im)
    labels = [("TİLKİ", (196, 104, 52)), ("YABAN DOMUZU", (128, 92, 68)), ("AKREP", (184, 146, 56))]
    for i, (nm, col) in enumerate(labels):
        cx = 220 + i * 320; u = ease(prog(t, a + 0.1 + i * 0.18, a + 0.55 + i * 0.18))
        d.rounded_rectangle((cx - 135, 680, cx + 135, 1120), radius=18, fill=(214, 198, 168), outline=(112, 92, 68), width=6)
        r = 56 * u
        if r > 4:
            if i == 0:
                d.polygon([(cx - r, 910), (cx + r * 0.7, 870), (cx + r * 1.1, 830), (cx + r * 0.8, 940), (cx - r * 0.8, 950)], fill=col)
            elif i == 1:
                d.ellipse((cx - r * 1.1, 840, cx + r * 1.1, 955), fill=col)
            else:
                d.ellipse((cx - r * 0.5, 840, cx + r * 0.5, 960), fill=col)
                d.arc((cx - r, 810, cx + r, 990), 200, 340, fill=col, width=10)
        T.tag(im, (cx, 1210), nm, bg=(42, 34, 26), size=26, a=u)
    T.tag(im, (W / 2, 440), "TAŞ KABARTMALARI", bg=EARTH, size=36)
    return im

def sc_date(t, a, b):
    im, d = steppe(t, night=True)
    T.year_card(im, W / 2, 620, "12.000", "YIL ÖNCEKİ EN ESKİ ANITLAR", ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (W / 2, 920), "ÇANAK ÇÖMLEK ÖNCESİ NEOLİTİK", bg=ACC, size=32)
    for i in range(3): t_pillar(d, 260 + i * 280, 1400, 210, 86, col=(188, 174, 148))
    return im

def sc_plan(t, a, b):
    im = K.bg((38, 42, 46), (26, 30, 34)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    cx, cy = W / 2, 940
    for rr, w in ((360, 12), (290, 8)):
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=STONE, width=w)
    n = 12
    for i in range(int(n * u) + 1):
        ang = math.radians(i * 360 / n)
        px, py = cx + math.cos(ang) * 315, cy + math.sin(ang) * 315
        d.rectangle((px - 18, py - 18, px + 18, py + 18), fill=GOLD)
    d.rectangle((cx - 86, cy - 28, cx - 34, cy + 28), fill=STONE)
    d.rectangle((cx + 34, cy - 28, cx + 86, cy + 28), fill=STONE)
    T.tag(im, (W / 2, 430), "DAİRESEL TÖREN VE TOPLANMA ALANI", bg=EARTH, size=32)
    return im

def sc_settlement(t, a, b):
    im, d = steppe(t)
    t_pillar(d, 280, 1340, 240, 96)
    T.arrow(im, [(380, 1180), (660, 1180)], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, w=20)
    for hx in (720, 860):
        d.rectangle((hx, 1220, hx + 110, 1340), fill=(192, 152, 108), outline=(112, 82, 52), width=4)
        d.polygon([(hx - 12, 1220), (hx + 55, 1150), (hx + 122, 1220)], fill=(154, 96, 56))
    T.tag(im, (W / 2, 440), "YERLEŞİK HAYATA GEÇİŞ TARTIŞMASI", bg=ACC, size=32)
    return im

def sc_layers(t, a, b):
    im = K.bg((148, 192, 224), (222, 198, 156)); d = ImageDraw.Draw(im)
    cols = [(192, 162, 118), (154, 120, 78), (122, 88, 56), (92, 64, 42)]
    u = ease(prog(t, a + 0.1, b - 0.1))
    for i, c in enumerate(cols):
        y0 = 1380 - (i + 1) * 140 * u
        y1 = 1380 - i * 140 * u
        if y1 > y0: d.rectangle((100, y0, W - 100, y1), fill=c, outline=(70, 50, 32), width=3)
    t_pillar(d, W / 2, 1380, 380, 140)
    T.tag(im, (W / 2, 440), "KATMANLI DOLGU VE KORUNAN GEÇMİŞ", bg=EARTH, size=32)
    return im

def sc_end(t, a, b):
    im, d = steppe(t, night=True)
    for i in range(4): t_pillar(d, 200 + i * 225, 1400, 220 + (i in (1, 2)) * 90, 92)
    K.big_text(im, (W / 2, 520), "GÖBEKLİTEPE", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "MÖ ~9600 · ŞANLIURFA", bg=ACC, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_pillar_size), (3, sc_quarry), (4, sc_carvings),
        (5, sc_date), (6, sc_plan), (7, sc_settlement), (8, sc_layers), (9, sc_end)]
heads = {0: ("MÖ ~9600", "Göbeklitepe", "ŞANLIURFA"), 2: ("ANIT", "Dev Sütunlar", "TAŞ ÇAĞI"),
         4: ("SEMBOLLER", "Kabartmalar", "GÖBEKLİTEPE"), 6: ("MİMARİ", "Dairevi Odalar", "ANADOLU"),
         8: ("KAZI", "Katmanlı Dolgu", "TARİH"), 9: ("MÖ ~9600", "Göbeklitepe", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 87, fc=480), 0.16); m.bed(K.drone(dur, 62), 0.08)
    m.add(ep.s(2), K.hit(87, 110, 0.32), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
