"""Merv Kuşatması (1221) — Orta Asya rölyef haritası, Moğol kuşatması, 6 gün, kuruyan sulama kanalları."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s96_merv")
MONG, MERV, WATER, SAND = (166, 44, 38), (44, 128, 108), (46, 134, 186), (214, 180, 120)
MERV_PT = (62.19, 37.66)
MAP = T.color_map(40, 82, 16, 62, 34, seed=96, kx=0.8)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def oasis(t, dry=0.0):
    im = K.bg((142, 188, 220), (242, 218, 172)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1080), (W, 1040), (W, H), (0, H)], fill=SAND)
    col = (int(WATER[0] * (1 - dry) + SAND[0] * dry), int(WATER[1] * (1 - dry) + SAND[1] * dry), int(WATER[2] * (1 - dry) + SAND[2] * dry))
    d.polygon([(140, 1460), (480, 1060), (580, 1060), (880, 1460)], fill=col)
    return im, d

def sc_hook(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(MERV_PT), a + 0.1, t, col=MONG, r=18)
        T.tag(im, tuple(P(MERV_PT) + (0, -72)), "MERV · 1221", bg=MONG, size=28)
        T.tag(im, (W / 2, 430), "ORTA ASYA'NIN HAFIZASI SİLİNDİ", bg=MONG, size=32)
    return mp(t, [(a, 62.0, 38.0, 22), (b, 62.2, 37.7, 15)], ex)

def sc_arrive(t, a, b):
    im, d = oasis(t)
    Q.wall_seg(d, 160, 920, 1080, 220)
    for j in range(4):
        T.rider(d, 130 + j * 115, 1320 + (j % 2) * 60, 1.25, coat=MONG, wings=False, t=t + j)
    T.year_card(im, W / 2, 520, "1221", "MOĞOL ORDUSU SUR ÖNÜNDE", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_rich(t, a, b):
    im, d = oasis(t, dry=0.0)
    Q.wall_seg(d, 160, 920, 1060, 220)
    for x in (200, 540, 880):
        d.line([(x, 1120), (W / 2, 1360)], fill=WATER, width=20)
    T.tag(im, (W / 2, 440), "SULAMA KANALLARI VE KÜTÜPHANELER", bg=MERV, size=32)
    return im

def sc_six_days(t, a, b):
    im, d = oasis(t)
    Q.wall_seg(d, 480, 980, 1120, 240)
    Q.siege_tower(d, 280, 1220, 0.9)
    T.year_card(im, W / 2, 520, "6 GÜN", "7. GÜN YARMA GİRİŞİMİ PÜSKÜRTÜLDÜ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_ruin(t, a, b):
    im = K.bg((68, 52, 44), (118, 86, 62)); d = ImageDraw.Draw(im)
    Q.wall_seg(d, 160, 920, 1160, 220)
    for i in range(4):
        sx = 300 + i * 160; u = (t - a + i * 0.35) % 1.4
        sy = 980 - u * 220; sr = 38 + u * 55
        d.ellipse((sx - sr, sy - sr, sx + sr, sy + sr), fill=(92, 82, 76))
    T.tag(im, (W / 2, 440), "KAYITLARA GÖRE AĞIR YIKIM", bg=MONG, size=34)
    return im

def sc_dry(t, a, b):
    u = ease(prog(t, a + 0.15, b - 0.1))
    im, d = oasis(t, dry=u)
    Q.wall_seg(d, 160, 920, 1080, 200)
    T.tag(im, (W / 2, 440), "SULAMA AĞI ÇÖKTÜ · ÇÖL İLERLEDİ", bg=(158, 106, 48), size=32)
    return im

def sc_caravans(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P((72, 39)), P((62, 42)), P((50, 41))], u, col=(220, 178, 68), w=20)
        Q.marker(im, P(MERV_PT), a + 0.1, t, col=MONG, r=14)
        T.tag(im, tuple(P(MERV_PT) + (0, 62)), "KURUYAN MERV", bg=MONG, size=24)
        T.tag(im, (W / 2, 430), "KERVANLAR KUZEY VE BATIYA KAYDI", bg=(158, 106, 48), size=32)
    return mp(t, [(a, 61, 39, 26), (b, 59, 40, 24)], ex)

def sc_rebuild(t, a, b):
    im, d = oasis(t, dry=0.85)
    Q.wall_seg(d, 140, 440, 1140, 150)
    Q.wall_seg(d, 640, 940, 1160, 120)
    Q.camel(d, 520, 1340, 1.1, t=t)
    T.tag(im, (W / 2, 440), "ESKİ MERV BİR DAHA DOĞMADI", bg=(72, 62, 52), size=34)
    return im

def sc_infra(t, a, b):
    im = K.bg((28, 30, 38), (54, 46, 38))
    Q.vs_card(im, "KILIÇ", "SU AĞI", MONG, WATER, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="GEÇİCİ ZAFER", rsub="KALICI YIKIM", size=106)
    T.tag(im, (W / 2, 450), "ALTYAPI ÇÖKÜNCE ŞEHİR SÖNER", bg=MONG, size=34)
    return im

def sc_end(t, a, b):
    im, d = oasis(t, dry=0.95)
    Q.wall_seg(d, 160, 920, 1180, 180)
    K.big_text(im, (W / 2, 510), "MERV 1221", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "ORTA ASYA'DA KALICI SESSİZLİK", bg=MONG, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_arrive), (2, sc_rich), (3, sc_six_days), (4, sc_ruin),
        (5, sc_dry), (6, sc_caravans), (7, sc_rebuild), (8, sc_infra), (9, sc_end)]
heads = {0: ("1221", "Merv Kuşatması", "ORTA ASYA"), 3: ("KUŞATMA", "6 Gün", "MOĞOL"),
         5: ("ÇÖKÜŞ", "Kuruyan Kanallar", "MERV"), 6: ("TİCARET", "Kayan Kervanlar", "İPEK YOLU"),
         8: ("SONUÇ", "Altyapı Yıkımı", "MERV"), 9: ("1221", "Merv", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 96, fc=540), 0.18); m.bed(K.gallop(dur, 96, bpm=260), 0.06)
    m.add(ep.s(4), K.hit(96, 100, 0.4), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
