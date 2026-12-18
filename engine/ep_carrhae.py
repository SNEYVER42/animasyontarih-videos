"""Carrhae Muharebesi (MÖ 53) — T2 Anadolu/Mezopotamya rölyef haritası + Roma lejyonu vs Part atlı okçuları."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s70_carrhae")
k = lambda f, i: Q.k(ep, f, i)
ROM, PAR, GOLD = (196, 44, 38), (66, 118, 86), (220, 176, 60)
HAR, ANT, ARM = (39.03, 36.86), (36.16, 36.2), (41.0, 39.5)
MAP = T.color_map(28, 52, 28, 46, 54, seed=70, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def desert_field(t):
    im = K.bg((146, 192, 224), (248, 222, 168)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1100), (360, 1020), (740, 1100), (W, 1040), (W, H), (0, H)], fill=(218, 184, 122))
    return im, d

def sc_hook(t, a, b):
    im, d = desert_field(t)
    T.army(im, (760, 1340), ROM, ROM, n=(4, 3), s=2.2, hat="shako", label="ROMA LEJYONU", t=t)
    for j in range(3): T.rider(d, 160 + j * 120, 1280 + (j % 2) * 80, 1.3, coat=PAR, wings=False, t=t)
    T.tag(im, (W / 2, 430), "YENİLMEZ LEJYONLAR ÇÖLDE YENİLDİ", bg=PAR, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_crassus(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(ANT), P(HAR)], ease(prog(t, a + 0.15, b - 0.15)), col=ROM, w=22)
        Q.marker(im, P(HAR), a + 0.1, t, col=ROM, r=16)
        T.tag(im, tuple(P(HAR) + (0, -70)), "CARRHAE (HARRAN)", bg=ROM, size=28)
        T.year_card(im, W / 2, 540, "MÖ 53", "CRASSUS SEFERİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 37.5, 36.8, 14), (b, 38.8, 36.8, 10)], ex)

def sc_surena(t, a, b):
    im, d = desert_field(t)
    Q.person(im, 540, 1480, 1.05, PAR, head="turban", beard=(50, 40, 32), arm=0.7)
    T.tag(im, (W / 2, 460), "PART KOMUTANI: SURENA", bg=PAR, size=38, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_route(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(ANT), P((39.5, 39.2)), P((43.0, 38.5))], 1.0, col=(80, 150, 90), w=16)
        T.arrow(im, [P(ANT), P(HAR)], ease(prog(t, a + 0.2, b - 0.15)), col=ROM, w=22)
        T.tag(im, tuple(P((40.0, 39.6))), "GÜVENLİ DAĞ YOLU", bg=(60, 130, 76), size=24)
        T.tag(im, (W / 2, 480), "CRASSUS ÇÖL YOLUNU SEÇTİ", bg=ROM, size=34)
    return mp(t, [(a, 39, 37.8, 14), (b, 39.2, 37.4, 12)], ex)

def sc_harass(t, a, b):
    im, d = desert_field(t)
    T.army(im, (620, 1380), ROM, ROM, n=(4, 3), s=2.2, hat="shako", t=t)
    for j in range(4):
        ang = t * 1.4 + j * 1.57; rx, ry = 560 + math.cos(ang) * 340, 1260 + math.sin(ang) * 140
        T.rider(d, rx, ry, 1.15, coat=PAR, wings=False, t=t)
    T.tag(im, (W / 2, 450), "ATLI OKÇULAR SÜREKLİ VURDU", bg=PAR, size=34)
    return im

def sc_rain(t, a, b):
    im, d = desert_field(t)
    T.army(im, (700, 1400), ROM, ROM, n=(4, 3), s=2.2, hat="shako", t=t)
    for j in range(18):
        ph = (t * 1.6 + j * 0.17) % 1.0; ax = 120 + ph * 640; ay = 1040 + (j % 5) * 70 + math.sin(ph * math.pi) * (-140)
        d.line([(ax, ay), (ax + 44, ay + 12)], fill=(60, 44, 30), width=5)
    T.tag(im, (W / 2, 450), "OK YAĞMURU ALTINDA KALDILAR", bg=ROM, size=34)
    return im

def sc_parthian(t, a, b):
    im, d = desert_field(t)
    u = (t - a) * 40
    T.rider(d, 380 - u * 0.6, 1320, 2.0, coat=PAR, wings=False, t=t)
    T.rider(d, 200 - u * 0.6, 1420, 1.7, coat=PAR, wings=False, t=t + 1)
    for j in range(4):
        ph = (t * 1.8 + j * 0.25) % 1.0; d.line([(420 + ph * 560, 1220), (470 + ph * 560, 1228)], fill=(50, 36, 26), width=7)
    T.tag(im, (W / 2, 450), "GERİ ÇEKİLİRKEN OK ATTILAR", bg=PAR, size=36)
    return im

def sc_break(t, a, b):
    im, d = desert_field(t)
    T.army(im, (420, 1360), ROM, ROM, n=(3, 2), s=2.0, hat="shako", t=t)
    T.army(im, (760, 1440), ROM, ROM, n=(3, 2), s=2.0, hat="shako", t=t + 1)
    T.tag(im, (W / 2, 460), "DÜZEN BOZULDU · AĞIR KAYIPLAR", bg=ROM, size=34)
    return im

def sc_end_crassus(t, a, b):
    im, d = desert_field(t)
    Q.person(im, 540, 1480, 1.0, ROM, head="greek", arm=0.0, a=0.7)
    Q.flag(im, 320, 620, PAR, s=1.1, t=t)
    T.tag(im, (W / 2, 460), "CRASSUS HAYATINI KAYBETTİ", bg=(40, 36, 34), size=36)
    return im

def sc_end(t, a, b):
    im, d = desert_field(t)
    for j in range(3): T.rider(d, 220 + j * 240, 1340, 1.5, coat=PAR, wings=False, t=t + j)
    K.big_text(im, (W / 2, 520), "CARRHAE MÖ 53", size=115, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "HARRAN ÇÖLÜNDE AĞIR YENİLGİ", bg=PAR, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_crassus), (2, sc_surena), (3, sc_route), (4, sc_harass), (5, sc_rain), (6, sc_parthian), (7, sc_break), (8, sc_end_crassus), (9, sc_end)]
heads = {0: ("MÖ 53", "Carrhae Muharebesi", "HARRAN"), 2: ("MÖ 53", "General Surena", "PART"), 4: ("MÖ 53", "Atlı Okçular", "ÇÖL"),
         6: ("TAKTİK", "Part Atışı", "CARRHAE"), 8: ("SONUÇ", "Roma Yenilgisi", "HARRAN"), 9: ("MÖ 53", "Carrhae", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 70, fc=580), 0.18); m.bed(K.gallop(dur, 70, bpm=280), 0.08)
    for j in range(5): m.add(ep.s(5) + j * 0.4, K.hit(j, 190, 0.18), 0.14)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
