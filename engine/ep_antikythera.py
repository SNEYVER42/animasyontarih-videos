"""Antikythera Mekanizması (MÖ ~100) — Ege batığı, röntgen dişliler, Güneş-Ay takvimi, tutulma çarkları."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s93_antikythera")
BRONZE, XRAY, GOLD, BG = (166, 134, 78), (74, 214, 242), (232, 190, 82), (20, 32, 48)
ANTI = (23.31, 35.86)
MAP = T.color_map(12, 36, 22, 50, 44, seed=93, kx=0.78)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def draw_gear(d, cx, cy, r, teeth=12, ang=0.0, col=BRONZE, rim=GOLD):
    pts = []
    for i in range(teeth * 2):
        a = ang + i * math.pi / teeth
        rr = r * 1.15 if i % 2 == 0 else r * 0.92
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d.polygon(pts, fill=col, outline=rim)
    d.ellipse((cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35), fill=BG, outline=rim, width=3)

def sc_hook(t, a, b):
    im = K.bg((12, 24, 38), (22, 46, 70)); d = ImageDraw.Draw(im)
    draw_gear(d, 380, 920, 180, 16, t * 0.7)
    draw_gear(d, 690, 1080, 130, 12, -t * 0.95)
    draw_gear(d, 560, 720, 86, 8, t * 1.2)
    T.tag(im, (W / 2, 430), "ANTİK ÇAĞIN HESAP MAKİNESİ", bg=(48, 124, 152), size=34)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(ANTI), a + 0.1, t, col=XRAY, r=18)
        T.tag(im, tuple(P(ANTI) + (0, -72)), "ANTİKYTHERA BATIĞI", bg=(34, 96, 124), size=28)
        T.year_card(im, W / 2, 520, "1900", "YUNANİSTAN AÇIKLARI · BRONZ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 23.4, 36.4, 10), (b, 23.3, 35.9, 7)], ex)

def sc_xray(t, a, b):
    im = K.bg((8, 18, 30), (14, 34, 54)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 560, W - 170, 1320), radius=24, fill=(14, 42, 62), outline=XRAY, width=6)
    draw_gear(d, 440, 860, 145, 16, t * 0.6, col=(24, 92, 118), rim=XRAY)
    draw_gear(d, 670, 1010, 110, 12, -t * 0.85, col=(24, 92, 118), rim=XRAY)
    draw_gear(d, 460, 1130, 82, 10, t * 1.1, col=(24, 92, 118), rim=XRAY)
    T.tag(im, (W / 2, 430), "RÖNTGEN: ONLARCA HASSAS DİŞLİ", bg=(24, 108, 138), size=32)
    return im

def sc_sun_moon(t, a, b):
    im = K.bg((14, 20, 38), (24, 36, 62)); d = ImageDraw.Draw(im); K.stars(im, a=0.7, seed=93, ymax=1350)
    cx, cy = W / 2, 960
    d.ellipse((cx - 320, cy - 320, cx + 320, cy + 320), outline=GOLD, width=6)
    d.ellipse((cx - 190, cy - 190, cx + 190, cy + 190), outline=XRAY, width=4)
    sx, sy = cx + math.cos(t * 0.8) * 320, cy + math.sin(t * 0.8) * 320
    mx, my = cx + math.cos(t * 2.1) * 190, cy + math.sin(t * 2.1) * 190
    d.ellipse((sx - 38, sy - 38, sx + 38, sy + 38), fill=(252, 204, 72))
    d.ellipse((mx - 24, my - 24, mx + 24, my + 24), fill=(224, 232, 244))
    T.tag(im, (W / 2, 430), "GÜNEŞ VE AY TAKVİM DÖNGÜLERİ", bg=(48, 92, 132), size=32)
    return im

def sc_eclipse(t, a, b):
    im = K.bg((12, 16, 28), (26, 24, 42)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.ellipse((W / 2 - 170, 790, W / 2 + 170, 1130), fill=(248, 198, 68))
    mx = W / 2 - 160 + u * 160
    d.ellipse((mx - 156, 804, mx + 156, 1116), fill=(18, 22, 34))
    T.tag(im, (W / 2, 430), "TUTULMA DÖNGÜLERİNİ TAHMİN ETTİ", bg=(156, 62, 44), size=32)
    return im

def sc_pin(t, a, b):
    im = K.bg((18, 26, 40), (30, 42, 62)); d = ImageDraw.Draw(im)
    draw_gear(d, W / 2, 960, 220, 20, t * 0.7)
    px = W / 2 + math.cos(t * 0.7) * 90; py = 960 + math.sin(t * 0.7) * 90
    d.ellipse((px - 28, py - 28, px + 28, py + 28), fill=XRAY, outline=(250, 250, 255), width=4)
    T.tag(im, (W / 2, 430), "ASİMETRİK PİM: AY'IN HIZ DEĞİŞİMİ", bg=(34, 96, 128), size=32)
    return im

def sc_unique(t, a, b):
    im = K.bg((20, 24, 34), (42, 36, 30))
    T.year_card(im, W / 2, 620, "30+", "BRONZ DİŞLİ · BENZERSİZ İŞÇİLİK", ease(prog(t, a + 0.1, a + 0.5)))
    T.year_card(im, W / 2, 1020, "1000+ YIL", "BENZERİ YENİDEN GÖRÜLMEDİ", ease(prog(t, a + 0.3, a + 0.7)))
    return im

def sc_inscription(t, a, b):
    im = K.bg((38, 34, 28), (64, 54, 42)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((130, 620, W - 130, 1240), radius=18, fill=(138, 114, 72), outline=GOLD, width=6)
    lines = ["GÜNEŞ · AY · TAKVİM", "TUTULMA ÖNGÖRÜSÜ", "OYUN DÖNGÜSÜ", "GÖSTERGE YAZITI"]
    for i, ln in enumerate(lines):
        d.text((W / 2, 740 + i * 116), ln, font=T.font("serif_b", 38), fill=(44, 34, 20), anchor="mm")
    T.tag(im, (W / 2, 430), "KAZIMA YAZITLAR İŞLEVİ DOĞRULADI", bg=(48, 86, 118), size=32)
    return im

def sc_marble_vs(t, a, b):
    im = K.bg((26, 32, 44), (44, 50, 64)); d = ImageDraw.Draw(im)
    d.rectangle((220, 740, 320, 1260), fill=(224, 218, 204), outline=(140, 134, 122), width=4)
    d.rectangle((190, 710, 350, 760), fill=(224, 218, 204))
    draw_gear(d, 740, 1000, 165, 16, t * 0.9)
    T.tag(im, (W / 2, 430), "YALNIZCA KILIÇ VE MERMER DEĞİLDİ", bg=GOLD, size=32)
    return im

def sc_end(t, a, b):
    im = K.bg((12, 22, 36), (22, 42, 66)); d = ImageDraw.Draw(im)
    draw_gear(d, 380, 1120, 150, 16, t * 0.7)
    draw_gear(d, 690, 1180, 115, 12, -t * 1.0)
    K.big_text(im, (W / 2, 500), "ANTİKYTHERA", size=96, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "MÖ ~100 · BRONZ BİLGİSAYAR", bg=(34, 108, 138), size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_xray), (3, sc_sun_moon), (4, sc_eclipse),
        (5, sc_pin), (6, sc_unique), (7, sc_inscription), (8, sc_marble_vs), (9, sc_end)]
heads = {0: ("MÖ ~100", "Antikythera", "EGE"), 2: ("RÖNTGEN", "Dişli Sistemi", "BRONZ"),
         4: ("ASTRONOMİ", "Tutulmalar", "TAKVİM"), 6: ("TARİH", "30+ Dişli", "MÜHENDİSLİK"),
         9: ("MÖ ~100", "Antikythera", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 76), 0.1); m.bed(K.wind(dur, 93, fc=380), 0.08)
    m.add(ep.s(2), K.hit(93, 280, 0.22), 0.15)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
