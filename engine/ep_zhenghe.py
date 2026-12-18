"""Zheng He'nin Yolculukları (1405–1433) — T1/T2 Çin → Hindistan → Arap Yarımadası → Doğu Afrika."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s77_zhenghe")
k = lambda f, i: Q.k(ep, f, i)
MING, GOLD = (196, 44, 38), (226, 178, 52)
NAN, MAL, IND, HORM, AFR = (118.8, 32.0), (102.2, 2.2), (75.8, 11.2), (56.4, 27.1), (40.1, -3.2)
MAP = T.Map(20, 140, -24, 52, 22, seed=77, grid=15, kx=0.88, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.sea_side(t, hz=900, sky=((132, 186, 220), (246, 228, 188)), water=((36, 122, 152), (16, 68, 98)))
    for j in range(3): T.galleon(im, 180 + j * 320, 1340 + (j % 2) * 140, 480, hull=(140, 74, 44), sail=(214, 166, 92), cross=None, flag=MING, t=t + j)
    T.chip(im, (W / 2, 430), "KOLOMB'DAN ONLARCA YIL ÖNCE", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_admiral(t, a, b):
    im, d = Q.room(wall=(218, 198, 162), floor=(132, 90, 56))
    Q.person(im, 540, 1480, 1.05, MING, head="cap", arm=0.6, belt=GOLD)
    Q.flag(im, 210, 620, "cn", s=1.0, t=t)
    T.tag(im, (W / 2, 450), "AMİRAL ZHENG HE", bg=MING, size=40)
    return im

def sc_1405(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(NAN), a + 0.1, t, col=MING, r=16)
        T.label(im, tuple(P(NAN) + (-40, -50)), "NANJİNG", size=30, col=MING)
        T.year_card(im, W / 2, 540, "1405", "İLK BÜYÜK SEFER", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 114, 28, 36), (b, 116, 30, 26)], ex)

def sc_yongle(t, a, b):
    im, d = Q.room(wall=(226, 200, 148), floor=(140, 72, 48))
    d.rectangle((420, 1120, 660, 1420), fill=GOLD)
    Q.person(im, 540, 1460, 1.02, (210, 162, 44), head="crown", beard=(40, 36, 30), arm=0.6)
    T.tag(im, (W / 2, 440), "İMPARATOR YONGLE'IN GÖREVİ", bg=MING, size=34)
    return im

def sc_asia(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        pts = [P(NAN), P((112, 14)), P(MAL), P(IND)]
        T.arrow(im, pts, u, col=MING, w=20)
        q = pts[min(2, int(u * 3))]; K.ship_icon(im, q, 120, col=MING, t=t, flip=True)
        T.chip(im, (W / 2, 440), "GÜNEYDOĞU ASYA → HİNDİSTAN", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return mp(t, [(a, 100, 16, 62), (b, 92, 14, 56)], ex)

def sc_africa(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        pts = [P(IND), P(HORM), P((50, 10)), P(AFR)]
        T.arrow(im, pts, u, col=MING, w=20)
        Q.marker(im, P(AFR), a + 0.3, t, col=GOLD, r=16)
        T.tag(im, tuple(P(AFR) + (0, 60)), "DOĞU AFRİKA", bg=MING, size=28)
        T.chip(im, (W / 2, 440), "ARAP YARIMADASI VE AFRİKA", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, 62, 12, 62), (b, 52, 8, 56)], ex)

def sc_200ships(t, a, b):
    im = K.sea_side(t, hz=900, sky=((136, 188, 222), (244, 224, 186)), water=((36, 124, 154), (16, 68, 98)))
    for j in range(5): T.galleon(im, 140 + j * 200, 1260 + (j % 2) * 180, 320, hull=(140, 74, 44), sail=(214, 166, 92), cross=None, flag=MING, t=t + j)
    Q.counter(im, (W / 2, 500), "~200 GEMİ", "TEK SEFERDE HAZİNE FİLOSU", a=ease(prog(t, a + 0.1, a + 0.4)), size=125)
    return im

def sc_crew(t, a, b):
    im = K.bg((44, 40, 36), (76, 68, 60)); d = ImageDraw.Draw(im)
    T.card(im, (130, 500, W - 130, 1200), 1.0)
    Q.counter(im, (W / 2, 640), "~28 BİN", "DENİZCİ · ASKER · DİPLOMAT", a=1.0, size=130)
    K.people(d, 220, 920, 30, cols=10, s=1.7, col=GOLD)
    return im

def sc_7voyages(t, a, b):
    im = K.bg((28, 38, 52), (48, 66, 92))
    Q.counter(im, (W / 2, 640), "7 SEFER", "28 YIL BOYUNCA OKYANUSLARDA", a=ease(prog(t, a + 0.1, a + 0.4)), size=135)
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(NAN), P(MAL), P(IND), P(HORM), P(AFR)], 1.0, col=MING, w=18)
        K.big_text(im, (W / 2, 520), "ZHENG HE", size=125, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.year_card(im, W / 2, 740, "1433", "SEFERLER SONA ERDİ", ease(prog(t, a + 0.3, a + 0.7)))
    return mp(t, [(a, 78, 14, 98), (b, 80, 16, 94)], ex)

cuts = [(0, sc_hook), (1, sc_admiral), (2, sc_1405), (3, sc_yongle), (4, sc_asia), (5, sc_africa), (6, sc_200ships), (7, sc_crew), (8, sc_7voyages), (9, sc_end)]
heads = {0: ("1405-1433", "Zheng He'nin Seferleri", "MİNG ÇİNİ"), 2: ("1405", "İlk Sefer", "NANJİNG"), 5: ("ROTA", "Doğu Afrika", "HİNT OKYANUSU"),
         6: ("HAZİNE FİLOSU", "~200 Gemi", "OKYANUS"), 8: ("7 SEFER", "1405-1433", "ASYA VE AFRİKA"), 9: ("1433", "Zheng He", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 77), 0.20)
    notes = [293.7, 329.6, 392.0, 440.0, 587.3, 440.0]
    for j in range(int(dur / 1.1)): m.add(j * 1.1, K.tone(notes[j % len(notes)], 1.0, 0.02, 0.6), 0.07)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
