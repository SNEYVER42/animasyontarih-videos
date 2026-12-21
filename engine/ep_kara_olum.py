"""Kara Ölüm ve Karantinanın Doğuşu (1347-1377) — Karadeniz→Messina→Avrupa, Ragusa 30→40 gün, ücretler."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s98_kara_olum")
PLG, DARK, TEAL, GOLD = (152, 36, 42), (28, 28, 34), (36, 118, 126), (222, 182, 74)
KAFA, MESS, RAG, PAR = (35.39, 45.03), (15.55, 38.19), (18.09, 42.65), (2.35, 48.86)
MAP = T.color_map(-20, 56, 10, 82, 26, seed=98, kx=0.76)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((24, 24, 30), (48, 34, 34)); d = ImageDraw.Draw(im)
    T.year_card(im, W / 2, 620, "40 GÜN", "KARANTİNA KELİMESİNİN DOĞUŞU", ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 960), "QUARANTA GIORNI · İTALYANCA", bg=PLG, size=32)
    return im

def sc_ships(t, a, b):
    im = T.to_pil(T.sea_bg(98, top=(34, 72, 92), bot=(16, 36, 52), hz=860))
    u = ease(prog(t, a, b))
    Q.trireme(im, 280 + u * 260, 1140, 240, t=t, col=(116, 56, 44))
    Q.trireme(im, 560 + u * 220, 1260, 210, t=t + 1, col=(98, 48, 38))
    T.year_card(im, W / 2, 500, "1347", "CENEVİZ GEMİLERİ · SİCİLYA", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_bacteria(t, a, b):
    im = K.bg((22, 34, 28), (12, 20, 18)); d = ImageDraw.Draw(im)
    for i, (x, y, r) in enumerate(((420, 880, 96), (660, 980, 74), (490, 1120, 62), (690, 760, 52))):
        dx = math.sin(t * 2 + i) * 14; dy = math.cos(t * 1.8 + i) * 10
        d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill=(92, 152, 98), outline=(176, 224, 156), width=5)
    T.tag(im, (W / 2, 430), "VEBA BAKTERİSİ: YERSİNİA PESTİS", bg=(52, 108, 66), size=32)
    return im

def sc_spread(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.1, b - 0.1))
        T.arrow(im, [P(KAFA), P(MESS), P(PAR)], u, col=PLG, w=20)
        for pt, nm in ((KAFA, "KARADENİZ"), (MESS, "SİCİLYA"), (PAR, "AVRUPA")):
            Q.marker(im, P(pt), a + 0.1, t, col=PLG, r=14)
            T.tag(im, tuple(P(pt) + (0, -56)), nm, bg=PLG, size=22)
        T.tag(im, (W / 2, 430), "TİCARET YOLLARIYLA YAYILIM", bg=PLG, size=34)
    return mp(t, [(a, 18, 44, 46), (b, 16, 45, 44)], ex)

def sc_loss(t, a, b):
    im = K.bg((24, 24, 30), (46, 28, 30))
    T.year_card(im, W / 2, 600, "1/3 - 1/2", "TAHMİNİ AVRUPA NÜFUS KAYBI", ease(prog(t, a + 0.1, a + 0.45)))
    Q.chart(im, (180, 860, 900, 1280), [0.95, 0.84, 0.62, 0.48, 0.44], ease(prog(t, a + 0.15, b - 0.1)), col=PLG, label="NÜFUS DÜŞÜŞÜ (TAHMİNİ)", ylab=("1347", "1352"))
    return im

def sc_cities(t, a, b):
    im = K.bg((38, 34, 36), (62, 52, 48)); d = ImageDraw.Draw(im)
    for i in range(6):
        rx = 160 + (i % 3) * 260; ry = 760 + (i // 3) * 260
        d.rounded_rectangle((rx, ry, rx + 200, ry + 180), radius=12, fill=(76, 68, 66), outline=(146, 132, 126), width=4)
        d.line([(rx + 100, ry + 36), (rx + 100, ry + 144)], fill=(208, 198, 188), width=12)
        d.line([(rx + 60, ry + 78), (rx + 140, ry + 78)], fill=(208, 198, 188), width=12)
    T.tag(im, (W / 2, 430), "AĞIR KAYIPLAR · TOPLU MEZARLAR", bg=DARK, size=34)
    return im

def sc_ragusa(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(RAG), a + 0.1, t, col=TEAL, r=18)
        T.tag(im, tuple(P(RAG) + (0, -68)), "RAGUSA (DUBROVNİK)", bg=TEAL, size=26)
        T.year_card(im, W / 2, 520, "1377", "30 GÜN BEKLETME KURALI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 18.0, 42.8, 18), (b, 18.1, 42.7, 14)], ex)

def sc_quaranta(t, a, b):
    im = K.bg((20, 32, 44), (14, 22, 32))
    Q.vs_card(im, "30 GÜN", "40 GÜN", TEAL, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="1377 · RAGUSA", rsub="QUARANTA GIORNI", size=100)
    T.tag(im, (W / 2, 440), "İLK SÜRE 30, SONRA 40 GÜN", bg=TEAL, size=34)
    return im

def sc_wages(t, a, b):
    im = K.bg((24, 30, 42), (38, 46, 58))
    Q.chart(im, (170, 620, 910, 1220), [0.28, 0.42, 0.62, 0.78, 0.90], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, label="İŞÇİ AZALDI · ÜCRETLER YÜKSELDİ", ylab=("ÖNCE", "SONRA"))
    return im

def sc_end(t, a, b):
    im = K.bg((18, 28, 38), (28, 42, 54))
    K.big_text(im, (W / 2, 520), "KARANTİNA", size=112, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "1347-1377 · SALGINDAN HUKUKA", bg=TEAL, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_ships), (2, sc_bacteria), (3, sc_spread), (4, sc_loss),
        (5, sc_cities), (6, sc_ragusa), (7, sc_quaranta), (8, sc_wages), (9, sc_end)]
heads = {0: ("1347", "Kara Ölüm", "AVRUPA"), 3: ("YAYILIM", "Ticaret Yolları", "SALGIN"),
         6: ("1377", "Ragusa Kuralı", "DUBROVNİK"), 8: ("EKONOMİ", "Yükselen Ücret", "SONRASI"),
         9: ("1347-77", "Karantina", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 58), 0.12); m.bed(K.wind(dur, 98, fc=420), 0.12)
    m.add(ep.s(4), K.hit(98, 95, 0.35), 0.2)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
