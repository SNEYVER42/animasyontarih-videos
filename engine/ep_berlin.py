"""Berlin Hava Köprüsü (1948–1949) — T3 countryball + uçak rotası + uçuş/ton sayacı."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s64_berlin")
k = lambda f, i: Q.k(ep, f, i)
US, SU, UK = (30, 56, 130), (196, 26, 34), (24, 48, 118)
BER, FRA, HAM = (13.4, 52.52), (8.68, 50.11), (10.0, 53.55)
MAP = T.color_map(-2, 28, 42, 62, 56, seed=64, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def skyline(t, night=0.5, planes=True, chute=True):
    s0, s1 = ((22, 34, 62), (56, 80, 120)) if night > 0.3 else ((110, 174, 218), (240, 224, 186))
    im = K.bg(s0, s1); d = ImageDraw.Draw(im)
    if night > 0.3: K.stars(im, a=0.6, seed=64, ymax=1000)
    # şehir silueti + Brandenburg Kapısı benzeri sütunlar
    for j in range(11):
        bh = 180 + (j * 73) % 190; d.rectangle((j * 100, 1520 - bh, j * 100 + 88, H), fill=(36, 40, 48))
    d.rectangle((380, 1320, 700, 1350), fill=(48, 52, 60))
    for cx in range(410, 700, 54): d.rectangle((cx, 1350, cx + 22, 1520), fill=(48, 52, 60))
    if planes:
        for j in range(3):
            px = (200 + j * 340 + t * (160 + j * 30)) % (W + 300) - 150; py = 780 + j * 140
            Q.plane(im, px, py, 210 - j * 30, ang=0)
            if chute:
                ph = (t * 0.4 + j * 0.3) % 1.0; cx_, cy_ = px - 40, py + 50 + ph * 380
                d.pieslice((cx_ - 34, cy_ - 34, cx_ + 34, cy_ + 20), 180, 360, fill=(240, 236, 224))
                d.line([(cx_ - 26, cy_ - 6), (cx_, cy_ + 46)], fill=(200, 200, 200), width=2)
                d.line([(cx_ + 26, cy_ - 6), (cx_, cy_ + 46)], fill=(200, 200, 200), width=2)
                d.rectangle((cx_ - 18, cy_ + 46, cx_ + 18, cy_ + 78), fill=(176, 130, 76))
    return im

def sc_hook(t, a, b):
    im = skyline(t, night=0.7)
    T.tag(im, (W / 2, 430), "GÖKYÜZÜNDEN BESLENEN ŞEHİR", bg=US, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_split(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(BER), a + 0.1, t, col=US, r=16)
        Q.cball(im, *(P((9.5, 50.8))), 82, "us", look=0.6, t=t)
        Q.cball(im, *(P((17.0, 52.6))), 82, "su", look=-0.6, angry=True, t=t)
        T.tag(im, tuple(P(BER) + (0, -70)), "BERLİN", bg=(40, 36, 34), size=28)
        T.year_card(im, W / 2, 540, "1948", "SOĞUK SAVAŞ KRİZİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 12, 51.8, 18), (b, 13, 52.2, 14)], ex)

def sc_blockade(t, a, b):
    def ex(im, P, t):
        d = ImageDraw.Draw(im)
        for pt in ((11.0, 52.2), (12.0, 53.6), (11.8, 50.9)):
            p0, p1 = P(pt), P(BER)
            T.arrow(im, [p0, p1], 1.0, col=SU, w=18)
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            d.line([(mx - 28, my - 28), (mx + 28, my + 28)], fill=(250, 244, 230), width=12)
            d.line([(mx + 28, my - 28), (mx - 28, my + 28)], fill=(250, 244, 230), width=12)
        Q.cball(im, *(P((16.5, 52.5))), 96, "su", look=-0.5, angry=True, t=t)
        T.tag(im, (W / 2, 500), "KARA VE DEMİR YOLLARI KAPATILDI", bg=SU, size=32, a=ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 13, 52.3, 13), (b, 13.4, 52.5, 11)], ex)

def sc_crisis(t, a, b):
    im = K.bg((46, 50, 58), (82, 86, 94)); d = ImageDraw.Draw(im)
    T.card(im, (140, 740, W - 140, 1280), 1.0)
    K.people(d, 220, 860, 40, cols=10, s=1.8, col=(230, 214, 176))
    Q.counter(im, (W / 2, 520), "~2 MİLYON", "YİYECEK VE YAKIT KRİZİ", a=ease(prog(t, a + 0.1, a + 0.4)), size=125)
    return im

def sc_launch(t, a, b):
    im = K.bg((106, 174, 220), (242, 226, 190))
    u = ease(prog(t, a + 0.1, b - 0.1))
    Q.cball(im, 260, 1260, 115, "us", look=0.5, t=t); Q.cball(im, 820, 1260, 115, "uk", look=-0.5, t=t)
    for j in range(3): Q.plane(im, 200 + j * 300 + 220 * u, 960 - j * 120 - 180 * u, 210, ang=-18)
    T.tag(im, (W / 2, 480), "NAKLİYE UÇAKLARI HAVALANDI", bg=US, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_corridor(t, a, b):
    def ex(im, P, t):
        for i, pt in enumerate((HAM, (9.8, 52.3), FRA)):
            T.arrow(im, [P(pt), P(BER)], 1.0, col=US, w=16)
            u = ((t - a) * 0.55 + i * 0.33) % 1.0
            q = P(pt) + (P(BER) - P(pt)) * u
            Q.plane(im, q[0], q[1], 140, ang=-12)
        Q.marker(im, P(BER), a, t, col=US, r=15)
        Q.counter(im, (W / 2, 500), "3 DK", "HER 3 DAKİKADA BİR UÇAK", a=ease(prog(t, k("üç", 5), k("üç", 5) + 0.4)), size=140)
    return mp(t, [(a, 11.2, 51.8, 12), (b, 11.8, 52.0, 10)], ex)

def sc_record(t, a, b):
    im = skyline(t, night=0.0, planes=True, chute=False)
    for j in range(4): Q.plane(im, ((j * 270 + t * 240) % (W + 300)) - 150, 920 + (j % 2) * 110, 170, ang=0)
    Q.counter(im, (W / 2, 520), "1.398", "NİSAN 1949 · TEK GÜNDE UÇUŞ", a=ease(prog(t, a + 0.1, a + 0.4)), size=145)
    return im

def sc_totals(t, a, b):
    im = K.bg((28, 38, 56), (48, 66, 94))
    Q.vs_card(im, "278 BİN", "2,3 M", US, (214, 170, 82), a=ease(prog(t, a + 0.1, a + 0.4)), y=660, lsub="TOPLAM UÇUŞ", rsub="TON MALZEME", size=115)
    T.tag(im, (W / 2, 1040), "TARİHİN EN BÜYÜK HAVA İKMALİ", bg=US, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

def sc_lift(t, a, b):
    def ex(im, P, t):
        for pt in ((11.0, 52.2), (12.0, 53.6)): T.arrow(im, [P(pt), P(BER)], ease(prog(t, a + 0.2, b - 0.1)), col=(70, 150, 80), w=18)
        u = ((t - a) * 0.6) % 1.0; q = P(FRA) + (P(BER) - P(FRA)) * u
        Q.plane(im, q[0], q[1], 150, ang=-20)
        T.year_card(im, W / 2, 540, "MAYIS 1949", "ABLUKA KALKTI", ease(prog(t, a + 0.1, a + 0.5)), sub="Uçuşlar bir süre daha sürdü")
    return mp(t, [(a, 12, 52, 12), (b, 12.6, 52.2, 10)], ex)

def sc_end(t, a, b):
    im = skyline(t, night=0.0, planes=True, chute=True)
    K.big_text(im, (W / 2, 520), "BERLİN AYAKTA", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "TESLİM OLMADAN KURTULDU", bg=US, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_split), (2, sc_blockade), (3, sc_crisis), (4, sc_launch), (5, sc_corridor), (6, sc_record), (7, sc_totals), (8, sc_lift), (9, sc_end)]
heads = {0: ("1948", "Berlin Hava Köprüsü", "ALMANYA"), 2: ("HAZİRAN 1948", "Abluka", "BATI BERLİN"), 4: ("1948", "Hava İkmali", "MÜTTEFİKLER"),
         6: ("16 NİSAN 1949", "Rekor Gün", "BERLİN"), 7: ("1948-1949", "Toplam Taşıma", "HAVA KÖPRÜSÜ"), 8: ("MAYIS 1949", "Abluka Kaldırıldı", "BERLİN"), 9: ("1949", "Berlin", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 64, fc=360), 0.16); m.bed(K.drone(dur, 64), 0.12)
    for j in range(int(dur / 2.4)): m.add(j * 2.4 + 0.5, K.tone(660 + (j % 2) * 120, 0.14, 0.02, 0.06), 0.03)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
