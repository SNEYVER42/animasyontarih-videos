"""Roma Betonunun Sırrı (MS 1. yy) — Pantheon kubbesi, volkanik kül + kireç, kendini onaran çatlaklar."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s94_roma_betonu")
ROM, STONE, LIME, GOLD = (176, 46, 42), (206, 194, 172), (244, 240, 228), (218, 178, 72)
ROME = (12.48, 41.90)
MAP = T.color_map(-2, 28, 28, 56, 36, seed=94, kx=0.76)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((24, 28, 38), (44, 48, 60))
    Q.vs_card(im, "2.000 YIL", "50 YIL", GOLD, ROM, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ROMA BETONU", rsub="BAZI MODERN YAPILAR", size=92)
    T.tag(im, (W / 2, 460), "İKİ BİN YILDIR HÂLÂ AYAKTA", bg=ROM, size=34)
    return im

def sc_secret(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(ROME), a + 0.1, t, col=ROM, r=18)
        T.tag(im, tuple(P(ROME) + (0, -72)), "ROMA · POZZUOLİ", bg=ROM, size=28)
        T.year_card(im, W / 2, 520, "MS 1. YY", "DAYANIKLILIĞIN SIRRI: KARIŞIM", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 12.6, 42.0, 14), (b, 12.5, 41.8, 10)], ex)

def sc_mix(t, a, b):
    im = K.bg((38, 34, 32), (68, 58, 48)); d = ImageDraw.Draw(im)
    cols = [("VOLKANİK KÜL", (112, 92, 82)), ("KİREÇ", (236, 232, 220)), ("TAŞ PARÇASI", (156, 148, 134))]
    for i, (nm, c) in enumerate(cols):
        cx = 220 + i * 320
        d.ellipse((cx - 108, 760, cx + 108, 976), fill=c, outline=GOLD, width=5)
        T.tag(im, (cx, 1090), nm, bg=(44, 38, 32), size=26)
    T.tag(im, (W / 2, 440), "ÜÇ TEMEL BİLEŞEN", bg=ROM, size=36)
    return im

def sc_structures(t, a, b):
    im = K.bg((142, 190, 226), (236, 220, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, H), fill=(36, 104, 142))
    Q.aqueduct(d, 760, 400)
    T.tag(im, (W / 2, 440), "KUBBELER · LİMANLAR · SU KEMERLERİ", bg=ROM, size=32)
    return im

def sc_pantheon(t, a, b):
    im = K.bg((28, 32, 44), (54, 48, 42)); d = ImageDraw.Draw(im)
    d.pieslice((140, 660, W - 140, 1460), 180, 360, fill=STONE, outline=(120, 108, 92), width=6)
    d.rectangle((140, 1060, W - 140, 1400), fill=(182, 168, 144), outline=(110, 98, 84), width=5)
    d.ellipse((W / 2 - 58, 646, W / 2 + 58, 692), fill=(252, 232, 152))
    d.polygon([(W / 2 - 52, 676), (W / 2 + 52, 676), (W / 2 + 160, 1400), (W / 2 - 160, 1400)], fill=(248, 228, 146))
    T.tag(im, (W / 2, 440), "PANTHEON KUBBESİ HÂLÂ AYAKTA", bg=ROM, size=34)
    return im

def sc_lime(t, a, b):
    im = K.bg((44, 44, 48), (62, 60, 56)); d = ImageDraw.Draw(im)
    d.ellipse((180, 620, W - 180, 1340), fill=(138, 132, 122), outline=GOLD, width=8)
    for (x, y, r) in ((380, 860, 34), (560, 940, 42), (470, 1120, 30), (660, 800, 26), (690, 1090, 36), (340, 1040, 24)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=LIME, outline=(204, 198, 184), width=3)
    T.tag(im, (W / 2, 430), "MİKROSKOPTA BEYAZ KİREÇ PARÇALARI", bg=(52, 86, 128), size=32)
    return im

def sc_heal(t, a, b):
    im = K.bg((44, 44, 48), (64, 62, 58)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.15, b - 0.15))
    d.rectangle((160, 660, W - 160, 1300), fill=(142, 136, 126), outline=(88, 84, 76), width=6)
    d.line([(500, 660), (570, 940), (510, 1300)], fill=(30, 30, 34), width=26)
    y_fill = 660 + u * 640
    d.line([(500, 660), (500 + (570 - 500) * min(1, u * 2), min(940, y_fill))], fill=LIME, width=22)
    if u > 0.5:
        d.line([(570, 940), (570 + (510 - 570) * (u - 0.5) * 2, y_fill)], fill=LIME, width=22)
    T.tag(im, (W / 2, 430), "KİREÇ ÇATLAKLARA SIZIP BOŞLUĞU DOLDURDU", bg=(42, 138, 92), size=30)
    return im

def sc_self(t, a, b):
    im = K.bg((26, 36, 48), (18, 26, 36)); d = ImageDraw.Draw(im)
    T.year_card(im, W / 2, 620, "KENDİNİ ONARMA", "SUYLA TETİKLENEN KİREÇ TEPKİMESİ", ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (W / 2, 980), "BAZI ROMA BETONLARINDA DOĞRULANDI", bg=(42, 138, 92), size=32)
    return im

def sc_modern(t, a, b):
    im = K.bg((20, 26, 38), (32, 42, 56))
    Q.chart(im, (170, 620, 910, 1180), [0.32, 0.48, 0.65, 0.80, 0.92], ease(prog(t, a + 0.1, b - 0.1)), col=(56, 186, 118), label="DAYANIKLI BETON ARAŞTIRMALARI", ylab=("ESKİ", "YENİ"))
    return im

def sc_end(t, a, b):
    im = K.bg((28, 30, 42), (56, 48, 40)); d = ImageDraw.Draw(im)
    d.pieslice((220, 860, W - 220, 1460), 180, 360, fill=STONE, outline=(120, 108, 92), width=5)
    K.big_text(im, (W / 2, 500), "ROMA BETONU", size=96, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "İKİ BİN YILLIK MÜHENDİSLİK DERSİ", bg=ROM, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_secret), (2, sc_mix), (3, sc_structures), (4, sc_pantheon),
        (5, sc_lime), (6, sc_heal), (7, sc_self), (8, sc_modern), (9, sc_end)]
heads = {0: ("MS 1. YY", "Roma Betonu", "İTALYA"), 2: ("TARİF", "Kül · Kireç · Taş", "MÜHENDİSLİK"),
         5: ("2023 KEŞFİ", "Kireç Parçaları", "BİLİM"), 8: ("BUGÜN", "Modern Beton", "İLHAM"),
         9: ("MS 1. YY", "Roma Betonu", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 70), 0.1); m.bed(K.wind(dur, 94, fc=430), 0.08)
    m.add(ep.s(6), K.hit(94, 180, 0.25), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
