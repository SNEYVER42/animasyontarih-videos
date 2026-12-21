"""Carrington Olayı (1859) — Güneş patlaması, manyetik kalkan, pilsiz telgraf, Küba-Hawaii auroraları."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s111_carrington")
SUN, AUR, MAG, RED = (252, 182, 56), (92, 224, 152), (74, 182, 242), (212, 54, 48)
G = T.Globe(tex_ppd=10, seed=111)

def sc_hook(t, a, b):
    im = K.bg((24, 12, 18), (68, 22, 28)); d = ImageDraw.Draw(im)
    d.ellipse((140, 620, 420, 900), fill=SUN, outline=RED, width=10)
    for i in range(6):
        ang = -0.5 + i * 0.2
        d.line([(400, 760), (400 + math.cos(ang) * 520, 760 + math.sin(ang) * 320)], fill=AUR if i % 2 else RED, width=10)
    T.tag(im, (W / 2, 430), "PİL OLMADAN ÇALIŞAN TELGRAFLAR", bg=RED, size=32)
    return im

def sc_1859(t, a, b):
    im = K.bg((16, 12, 22), (48, 20, 18)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.ellipse((W / 2 - 220, 740, W / 2 + 220, 1180), fill=SUN, outline=(255, 226, 128), width=8)
    d.ellipse((W / 2 - 50, 910, W / 2 + 50, 1010), fill=(92, 34, 18))
    T.year_card(im, W / 2, 500, "1859", "DEV GÜNEŞ PATLAMASI · PLAZMA", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_shield(t, a, b):
    bg = K.bg((10, 16, 30), (16, 26, 48)); K.stars(bg, a=0.75, seed=111, ymax=H)
    im = Q.globe_img(G, -40 + (t - a) * 14, 14, 320, W / 2, 1000, bg); d = ImageDraw.Draw(im)
    for r in (380, 440):
        d.ellipse((W / 2 - r, 1000 - r, W / 2 + r, 1000 + r), outline=MAG, width=6)
    T.tag(im, (W / 2, 430), "MANYETİK KALKAN ŞİDDETLE SARSILDI", bg=MAG, size=32)
    return im

def sc_sparks(t, a, b):
    im = K.bg((24, 24, 34), (42, 30, 32)); d = ImageDraw.Draw(im)
    d.line([(120, 920), (W - 120, 920)], fill=(196, 198, 206), width=12)
    for i in range(6):
        sx = 220 + i * 130; r = 24 + abs(math.sin(t * 9 + i)) * 28
        d.ellipse((sx - r, 920 - r, sx + r, 920 + r), fill=SUN, outline=RED, width=4)
    T.tag(im, (W / 2, 430), "HATLARDA KIVILCIM VE ÇARPILMA RİSKİ", bg=RED, size=30)
    return im

def sc_battery(t, a, b):
    im = K.bg((20, 28, 42), (32, 42, 58))
    Q.vs_card(im, "PİL YOK", "MESAJ VAR", (146, 146, 156), AUR, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="BATARYA SÖKÜLDÜ", rsub="AKIM ÇALIŞTIRDI", size=82)
    return im

def sc_aurora(t, a, b):
    bg = K.bg((16, 12, 30), (42, 22, 48)); K.stars(bg, a=0.7, seed=111, ymax=H)
    im = Q.globe_img(G, -95, 22, 460, W / 2, 1020, bg); d = ImageDraw.Draw(im)
    d.arc((W / 2 - 420, 560, W / 2 + 420, 1080), 200, 340, fill=AUR, width=22)
    d.arc((W / 2 - 380, 620, W / 2 + 380, 1120), 210, 330, fill=RED, width=14)
    T.tag(im, (W / 2, 420), "KÜBA VE HAWAİİ'DE KUZEY IŞIKLARI", bg=AUR, size=30)
    return im

def sc_night(t, a, b):
    im = K.bg((62, 20, 44), (168, 44, 62)); d = ImageDraw.Draw(im)
    K.stars(im, a=0.6, seed=111, ymax=980)
    d.polygon([(0, 1180), (W, 1180), (W, H), (0, H)], fill=(22, 24, 34))
    T.tag(im, (W / 2, 430), "GECE YARISI SABAH GİBİ PARLADI", bg=RED, size=32)
    return im

def sc_first(t, a, b):
    im = K.bg((20, 28, 42), (34, 44, 62))
    T.year_card(im, W / 2, 620, "1859", "UZAY HAVASININ İLK BÜYÜK KANITI", ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (W / 2, 960), "SANAYİ ALTYAPISINA ETKİ", bg=SUN, size=32)
    return im

def sc_modern(t, a, b):
    im = K.bg((20, 26, 40), (38, 28, 34))
    Q.vs_card(im, "TRAFO", "UYDU", SUN, MAG, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ELEKTRİK ŞEBEKESİ", rsub="STRES TESTİ", size=100)
    T.tag(im, (W / 2, 430), "BUGÜN BENZERİ CİDDİ RİSK SAYILIR", bg=RED, size=32)
    return im

def sc_end(t, a, b):
    im = K.bg((28, 12, 22), (76, 24, 32)); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 170, 860, W / 2 + 170, 1200), fill=SUN, outline=RED, width=8)
    K.big_text(im, (W / 2, 490), "CARRINGTON", size=98, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 630), "1859 · GÜNEŞ'İN TEKNOLOJİ UYARISI", bg=RED, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1859), (2, sc_shield), (3, sc_sparks), (4, sc_battery),
        (5, sc_aurora), (6, sc_night), (7, sc_first), (8, sc_modern), (9, sc_end)]
heads = {0: ("1859", "Carrington Olayı", "GÜNEŞ"), 2: ("UZAY", "Manyetik Kalkan", "FIRTINA"),
         5: ("AURORA", "Küba · Hawaii", "GÖKYÜZÜ"), 8: ("BUGÜN", "Trafo ve Uydu", "RİSK"),
         9: ("1859", "Carrington", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 60), 0.12); m.bed(K.crackle(dur, 111), 0.1)
    m.add(ep.s(1), K.boom(0.9, 111, 48), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
