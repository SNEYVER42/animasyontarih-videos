"""Gutenberg ve Kaybedilen Atölye (~1455) — Mainz, metal harfler, vidalı pres, 42 satırlık İncil, Johann Fust."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s100_gutenberg")
INK, GOLD, RED, DARK = (38, 36, 40), (222, 180, 68), (168, 46, 42), (34, 42, 56)
MAINZ = (8.27, 50.0)
MAP = T.color_map(-14, 34, 22, 74, 28, seed=100, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im, d = Q.room(wall=(218, 200, 168), floor=(118, 84, 52))
    d.rectangle((260, 740, 820, 1260), fill=(116, 76, 44), outline=(62, 42, 26), width=8)
    d.rectangle((360, 880, 720, 1080), fill=(244, 236, 212))
    T.tag(im, (W / 2, 430), "ATÖLYESİNİ MAHKEMEDE KAYBETTİ", bg=RED, size=34)
    return im

def sc_mainz(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(MAINZ), a + 0.1, t, col=RED, r=18)
        T.tag(im, tuple(P(MAINZ) + (0, -70)), "MAİNZ · 15. YY", bg=RED, size=26)
        T.year_card(im, W / 2, 520, "~1455", "JOHANNES GUTENBERG", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 8.3, 50.0, 22), (b, 8.3, 50.0, 16)], ex)

def sc_metal(t, a, b):
    im = K.bg((30, 34, 42), (56, 52, 46)); d = ImageDraw.Draw(im)
    letters = "ABCDEFGH"
    for i, ch in enumerate(letters):
        rx = 160 + (i % 4) * 200; ry = 700 + (i // 4) * 240
        d.rounded_rectangle((rx, ry, rx + 150, ry + 180), radius=12, fill=(116, 122, 130), outline=GOLD, width=5)
        d.text((rx + 75, ry + 90), ch, font=T.font("serif_b", 88), fill=(246, 240, 224), anchor="mm")
    T.tag(im, (W / 2, 430), "HAREKETLİ METAL HARFLER", bg=DARK, size=34)
    return im

def sc_ink(t, a, b):
    im = K.bg((44, 38, 34), (72, 60, 48)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 680, 490, 1140), radius=18, fill=(122, 128, 138), outline=GOLD, width=5)
    d.text((330, 910), "KALIP", font=T.font("sans_b", 40), fill=(248, 242, 226), anchor="mm")
    d.rounded_rectangle((590, 680, 910, 1140), radius=18, fill=INK, outline=GOLD, width=5)
    d.text((750, 910), "MÜREKKEP", font=T.font("sans_b", 36), fill=GOLD, anchor="mm")
    T.tag(im, (W / 2, 430), "EL KALIBI VE YAĞ BAZLI MÜREKKEP", bg=RED, size=32)
    return im

def sc_press(t, a, b):
    im, d = Q.room(wall=(214, 196, 164), floor=(118, 84, 52))
    u = (math.sin(t * 2.2) + 1) / 2
    d.rectangle((260, 620, 320, 1340), fill=(102, 68, 40))
    d.rectangle((760, 620, 820, 1340), fill=(102, 68, 40))
    d.rectangle((220, 600, 860, 660), fill=(86, 56, 34))
    d.rectangle((515, 660, 565, 860 + u * 120), fill=(128, 126, 122))
    d.rectangle((340, 860 + u * 120, 740, 930 + u * 120), fill=(124, 84, 48))
    d.rectangle((360, 1080, 720, 1160), fill=(242, 234, 212))
    T.tag(im, (W / 2, 430), "VİDALI BASKI PRESİ", bg=DARK, size=36)
    return im

def sc_bible(t, a, b):
    im = K.bg((42, 34, 28), (68, 54, 42)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 580, W - 170, 1320), radius=14, fill=(244, 234, 206), outline=(146, 112, 68), width=8)
    for colx in (230, 560):
        for y in range(650, 1260, 22): d.line([(colx, y), (colx + 280, y)], fill=(54, 44, 34), width=5)
    T.tag(im, (W / 2, 430), "42 SATIRLIK GUTENBERG İNCİLİ", bg=RED, size=32)
    return im

def sc_copies(t, a, b):
    im = K.bg((24, 30, 44), (16, 20, 30))
    Q.vs_card(im, "~180", "~49", GOLD, RED, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="BASILAN NÜSHA", rsub="BUGÜN HAYATTA", size=120)
    T.tag(im, (W / 2, 440), "TARİHİ BASKI ADEDİ", bg=DARK, size=34)
    return im

def sc_fust(t, a, b):
    im, d = Q.room(wall=(218, 202, 172), floor=(118, 86, 54))
    Q.person(im, 310, 1420, 0.92, DARK, head=None, beard=(68, 56, 46), look=1, arm=0.5)
    Q.person(im, 770, 1420, 0.92, RED, head=None, beard=(42, 34, 28), look=-1, arm=0.6)
    T.tag(im, (W / 2, 430), "FİNANSÖR JOHANN FUST DAVA AÇTI", bg=RED, size=32)
    return im

def sc_seize(t, a, b):
    im = K.bg((38, 28, 28), (58, 40, 38))
    T.year_card(im, W / 2, 620, "1455", "EKİPMANLARA EL KONULDU", ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (W / 2, 960), "GUTENBERG ZENGİN OLAMADI", bg=RED, size=34)
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.1, b - 0.1))
        for dst in ((2.35, 48.86), (12.48, 41.90), (-0.12, 51.51), (19.04, 47.5)):
            T.arrow(im, [P(MAINZ), P(dst)], u, col=GOLD, w=14)
        K.big_text(im, (W / 2, 500), "GUTENBERG", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.tag(im, (W / 2, 640), "BASKI DEVRİMİ AVRUPA'YA YAYILDI", bg=RED, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return mp(t, [(a, 8, 48, 36), (b, 9, 48, 34)], ex)

cuts = [(0, sc_hook), (1, sc_mainz), (2, sc_metal), (3, sc_ink), (4, sc_press),
        (5, sc_bible), (6, sc_copies), (7, sc_fust), (8, sc_seize), (9, sc_end)]
heads = {0: ("~1455", "Gutenberg", "MAİNZ"), 2: ("SİSTEM", "Metal Harfler", "BASKI"),
         5: ("İNCİL", "42 Satır", "NÜSHALAR"), 7: ("1455", "Mahkeme", "JOHANN FUST"),
         9: ("~1455", "Gutenberg", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 74), 0.1); m.bed(K.wind(dur, 100, fc=400), 0.08)
    m.add(ep.s(4), K.hit(100, 140, 0.25), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
