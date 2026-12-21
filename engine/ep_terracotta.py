"""Terracotta Ordusu (MÖ 210 / 1974) — Şian kuyu kazısı, Çin Şi Huang, ~8.000 asker, boya solması ve açılmamış mezar."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s92_terracotta")
CLAY, GOLD, RED, DARK = (182, 134, 96), (222, 180, 72), (176, 42, 38), (44, 38, 34)
XIAN = (108.95, 34.27)
MAP = T.color_map(86, 134, 14, 58, 34, seed=92, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def clay_warrior(d, x, y, s=1.0, col=CLAY, head_col=None, hair=0):
    hc = head_col or col
    sh = (max(0, col[0] - 42), max(0, col[1] - 34), max(0, col[2] - 28))
    d.rounded_rectangle((x - 22 * s, y - 92 * s, x + 22 * s, y), radius=6 * s, fill=col, outline=sh, width=2)
    d.ellipse((x - 16 * s, y - 126 * s, x + 16 * s, y - 92 * s), fill=hc, outline=sh, width=2)
    if hair == 1:
        d.ellipse((x - 8 * s, y - 138 * s, x + 8 * s, y - 122 * s), fill=sh)
    elif hair == 2:
        d.rectangle((x - 14 * s, y - 138 * s, x + 14 * s, y - 122 * s), fill=sh)

def sc_hook(t, a, b):
    im = K.bg((142, 186, 214), (224, 198, 158)); d = ImageDraw.Draw(im)
    d.rectangle((0, 960, W, H), fill=(122, 86, 54))
    d.rectangle((340, 960, 740, 1420), fill=(72, 50, 34), outline=(156, 118, 78), width=6)
    for i in range(4): clay_warrior(d, 410 + i * 86, 1400, 1.4, hair=i % 3)
    T.tag(im, (W / 2, 430), "KUYU KAZARKEN BİN YILLIK ORDU ÇIKTI", bg=RED, size=32)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(XIAN), a + 0.1, t, col=RED, r=18)
        T.tag(im, tuple(P(XIAN) + (0, -72)), "ŞİAN · ÇİN", bg=RED, size=28)
        T.year_card(im, W / 2, 520, "1974", "TOPRAĞIN ALTINDAN ÇIKAN PARÇALAR", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 108, 34, 24), (b, 109, 34.2, 16)], ex)

def sc_pit(t, a, b):
    im = K.bg((54, 44, 34), (82, 66, 50)); d = ImageDraw.Draw(im)
    for r in range(3):
        for c in range(7):
            clay_warrior(d, 175 + c * 122, 920 + r * 220, 1.15 + r * 0.25, hair=(r + c) % 3)
    T.tag(im, (W / 2, 430), "YER ALTINDA DEVASA KİL ORDU", bg=RED, size=34)
    return im

def sc_emperor(t, a, b):
    im, d = Q.room(wall=(218, 194, 152), floor=(118, 76, 48))
    Q.flag(im, 200, 660, "cn", s=1.0, t=t)
    Q.person(im, 540, 1430, 1.1, RED, head="crown", beard=(34, 28, 24), arm=0.6)
    T.tag(im, (W / 2, 440), "İMPARATOR ÇİN Şİ HUANG", bg=RED, size=36)
    return im

def sc_count(t, a, b):
    im = K.bg((28, 28, 34), (56, 44, 36)); d = ImageDraw.Draw(im)
    T.year_card(im, W / 2, 560, "~8.000", "ASKER · YÜZLERCE AT VE ARABA", ease(prog(t, a + 0.1, a + 0.45)))
    u = ease(prog(t, a + 0.1, b - 0.1))
    n = int(48 * u)
    for i in range(n):
        rx = 165 + (i % 12) * 66; ry = 880 + (i // 12) * 115
        clay_warrior(d, rx, ry + 80, 0.56, col=GOLD if i % 5 == 0 else CLAY)
    return im

def sc_faces(t, a, b):
    im = K.bg((224, 206, 174), (178, 148, 112)); d = ImageDraw.Draw(im)
    tints = [(194, 146, 108), (178, 128, 92), (168, 122, 88), (202, 154, 114)]
    for i in range(4):
        cx = 165 + i * 250
        d.rounded_rectangle((cx - 102, 680, cx + 102, 1220), radius=18, fill=(58, 46, 36), outline=GOLD, width=4)
        clay_warrior(d, cx, 1140, 2.3, col=tints[i], hair=i % 3)
    T.tag(im, (W / 2, 430), "HER BİRİNİN YÜZÜ VE SAÇI FARKLI", bg=RED, size=32)
    return im

def sc_paint(t, a, b):
    im = K.bg((38, 34, 32), (66, 54, 44)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.2, b - 0.1))
    c_body = (int(196 * (1 - u) + CLAY[0] * u), int(58 * (1 - u) + CLAY[1] * u), int(54 * (1 - u) + CLAY[2] * u))
    clay_warrior(d, W / 2, 1340, 4.2, col=c_body, hair=1)
    T.tag(im, (W / 2, 430), "PARLAK BOYALAR HAVAYLA SOLDU", bg=GOLD, size=32)
    return im

def sc_workshop(t, a, b):
    im, d = Q.room(wall=(212, 192, 158), floor=(124, 90, 56))
    for i, nm in enumerate(("GÖVDE", "KAFA", "EL İŞİ")):
        cx = 220 + i * 320
        d.rounded_rectangle((cx - 125, 760, cx + 125, 1120), radius=16, fill=(76, 62, 48), outline=GOLD, width=4)
        d.text((cx, 820), nm, font=T.font("sans_b", 30), fill=GOLD, anchor="mm")
        clay_warrior(d, cx, 1080, 1.35, hair=i % 3)
    T.arrow(im, [(350, 940), (415, 940)], 1.0, col=GOLD, w=12)
    T.arrow(im, [(670, 940), (735, 940)], 1.0, col=GOLD, w=12)
    T.tag(im, (W / 2, 430), "SERİ ÜRETİM + EL DOKUNUŞU", bg=RED, size=34)
    return im

def sc_tomb(t, a, b):
    im = K.bg((138, 178, 212), (224, 206, 172)); d = ImageDraw.Draw(im)
    d.polygon([(120, 1260), (420, 820), (660, 820), (960, 1260)], fill=(116, 134, 78), outline=(72, 86, 48), width=5)
    d.rectangle((470, 1080, 610, 1260), fill=(52, 44, 36), outline=GOLD, width=6)
    T.tag(im, (W / 2, 430), "ANA MEZAR ODASI HÂLÂ AÇILMADI", bg=DARK, size=32)
    return im

def sc_end(t, a, b):
    im = K.bg((42, 34, 30), (68, 52, 40)); d = ImageDraw.Draw(im)
    for i in range(5): clay_warrior(d, 190 + i * 175, 1380, 2.0, hair=i % 3)
    K.big_text(im, (W / 2, 500), "TERRACOTTA", size=98, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "ŞİAN · ANTİK ÇİN'İN SESSİZ ORDUSU", bg=RED, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_pit), (3, sc_emperor), (4, sc_count),
        (5, sc_faces), (6, sc_paint), (7, sc_workshop), (8, sc_tomb), (9, sc_end)]
heads = {0: ("1974", "Terracotta Ordusu", "ÇİN"), 3: ("MÖ 210", "Çin Şi Huang", "ŞİAN"),
         5: ("SANAT", "Farklı Yüzler", "KİL ORDU"), 7: ("ÜRETİM", "Atölye Sistemi", "ÇİN"),
         8: ("GİZEM", "Açılmayan Mezar", "ŞİAN"), 9: ("ŞİAN", "Terracotta", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 68), 0.1); m.bed(K.wind(dur, 92, fc=450), 0.1)
    m.add(ep.s(4), K.hit(92, 120, 0.35), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
