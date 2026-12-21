"""Chappe Optik Telgrafı (1792-1794) — Fransa, Paris-Lille kule hattı, hareketli kollar, ~25 km aralık."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s107_chappe")
FR, GOLD, DARK, SKY = (32, 68, 162), (222, 180, 68), (34, 34, 40), (48, 128, 178)
PAR, LIL = (2.35, 48.86), (3.06, 50.63)
MAP = T.color_map(-14, 22, 34, 66, 36, seed=107, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def chappe_tower(d, cx, by, s=1.0, ang=0.0):
    d.rectangle((cx - 32 * s, by - 220 * s, cx + 32 * s, by), fill=(196, 182, 156), outline=DARK, width=3)
    d.polygon([(cx - 42 * s, by - 220 * s), (cx, by - 256 * s), (cx + 42 * s, by - 220 * s)], fill=(116, 68, 48))
    my = by - 300 * s
    d.line([(cx, by - 246 * s), (cx, my)], fill=DARK, width=max(4, int(10 * s)))
    dx, dy = math.cos(ang) * 90 * s, math.sin(ang) * 90 * s
    d.line([(cx - dx, my - dy), (cx + dx, my + dy)], fill=DARK, width=max(6, int(14 * s)))
    for sx, sy in ((cx - dx, my - dy), (cx + dx, my + dy)):
        d.line([(sx, sy), (sx + math.cos(ang + 1.1) * 46 * s, sy + math.sin(ang + 1.1) * 46 * s)], fill=FR, width=max(4, int(10 * s)))

def sc_hook(t, a, b):
    im = K.bg((142, 188, 226), (236, 222, 188)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1140), (360, 1020), (740, 1080), (W, 1020), (W, H), (0, H)], fill=(116, 148, 86))
    chappe_tower(d, 300, 1180, 1.0, math.sin(t * 1.8) * 0.6)
    chappe_tower(d, 780, 1180, 1.0, math.sin(t * 1.8 - 0.8) * 0.6)
    T.tag(im, (W / 2, 430), "ELEKTRİK YOKKEN HAREKETLİ KOLLAR", bg=FR, size=32)
    return im

def sc_chappe(t, a, b):
    im, d = Q.room(wall=(224, 210, 178), floor=(118, 86, 54))
    Q.flag(im, 200, 620, "fr", s=0.95, t=t)
    Q.person(im, 540, 1430, 1.0, FR, head=None, arm=0.6)
    T.tag(im, (W / 2, 440), "FRANSIZ MÜHENDİS CLAUDE CHAPPE", bg=FR, size=32)
    return im

def sc_1792(t, a, b):
    im = K.bg((24, 34, 52), (16, 24, 38)); d = ImageDraw.Draw(im)
    chappe_tower(d, W / 2, 1340, 1.35, t * 0.8)
    T.year_card(im, W / 2, 520, "1792", "OPTİK TELGRAF TANITILDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_hills(t, a, b):
    im = K.bg((138, 186, 224), (232, 218, 184)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1180), (260, 960), (540, 1160), (820, 940), (W, 1180), (W, H), (0, H)], fill=(112, 142, 82))
    for cx, by in ((260, 1020), (820, 1000)):
        chappe_tower(d, cx, by, 0.85, math.sin(t * 2) * 0.5)
    T.tag(im, (W / 2, 430), "TEPELERE KURULAN KULELER", bg=FR, size=34)
    return im

def sc_codes(t, a, b):
    im = K.bg((26, 32, 46), (16, 22, 34)); d = ImageDraw.Draw(im)
    for i, ang in enumerate((-0.7, 0.0, 0.7)):
        chappe_tower(d, 220 + i * 320, 1260, 0.9, ang)
        T.tag(im, (220 + i * 320, 1330), f"KOD {i + 1}", bg=FR, size=24)
    T.tag(im, (W / 2, 430), "KOL KONUMLARI = ŞİFRELİ İŞARET", bg=GOLD, size=32)
    return im

def sc_relay(t, a, b):
    im = K.bg((142, 188, 224), (232, 218, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, H), fill=(116, 148, 86))
    for i in range(3):
        chappe_tower(d, 200 + i * 340, 1200, 0.75, math.sin(t * 2 - i * 0.7) * 0.6)
    T.arrow(im, [(220, 860), (860, 860)], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, w=14)
    T.tag(im, (W / 2, 430), "BİR KULEDEN DİĞERİNE AKTARIM", bg=FR, size=34)
    return im

def sc_25km(t, a, b):
    im = K.bg((24, 30, 44), (16, 20, 30)); d = ImageDraw.Draw(im)
    T.year_card(im, W / 2, 560, "~25 KM", "İKİ KULE ARASI ORTALAMA MESAFE", ease(prog(t, a + 0.1, a + 0.5)))
    chappe_tower(d, 260, 1300, 0.85, 0.3)
    chappe_tower(d, 820, 1300, 0.85, -0.3)
    d.line([(340, 1120), (740, 1120)], fill=GOLD, width=8)
    return im

def sc_paris_lille(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(PAR), P(LIL)], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, w=20)
        Q.marker(im, P(PAR), a + 0.1, t, col=FR, r=15)
        Q.marker(im, P(LIL), a + 0.3, t, col=GOLD, r=15)
        T.tag(im, tuple(P(PAR) + (0, 62)), "PARİS", bg=FR, size=24)
        T.tag(im, tuple(P(LIL) + (0, -62)), "LİLLE", bg=GOLD, size=24)
        T.year_card(im, W / 2, 520, "1794", "İLK HAT: PARİS · LİLLE", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 2.7, 49.7, 12), (b, 2.7, 49.7, 9)], ex)

def sc_military(t, a, b):
    im = K.bg((24, 34, 48), (16, 22, 34))
    Q.vs_card(im, "ATLI", "OPTİK", (146, 86, 56), GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="GÜNLER SÜREN HABER", rsub="HIZLI DEVLET EMRİ", size=96)
    T.tag(im, (W / 2, 430), "ASKERİ VE DEVLET HABERLEŞMESİ", bg=FR, size=32)
    return im

def sc_end(t, a, b):
    im = K.bg((20, 32, 48), (34, 52, 74)); d = ImageDraw.Draw(im)
    chappe_tower(d, W / 2, 1380, 1.15, math.sin(t * 1.5) * 0.4)
    K.big_text(im, (W / 2, 500), "CHAPPE 1792", size=98, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "GÖKYÜZÜNE UZANAN HABERLEŞME AĞI", bg=FR, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_chappe), (2, sc_1792), (3, sc_hills), (4, sc_codes),
        (5, sc_relay), (6, sc_25km), (7, sc_paris_lille), (8, sc_military), (9, sc_end)]
heads = {0: ("1792", "Chappe Telgrafı", "FRANSA"), 4: ("SİSTEM", "Şifreli Kollar", "KULELER"),
         6: ("~25 KM", "Kule Aralığı", "OPTİK HAT"), 7: ("1794", "Paris · Lille", "İLK HAT"),
         9: ("1792", "Chappe", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 107, fc=500), 0.14); m.bed(K.drone(dur, 76), 0.08)
    m.add(ep.s(7), K.hit(107, 220, 0.25), 0.15)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
