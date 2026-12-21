"""Penisilinin Tesadüfen Keşfi (1928) — Fleming, petri kabı küf halkası, Oxford ekibi, 1945 Nobel."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s125_penisilin")
MOLD, LAB, GOLD, BACT = (68, 152, 118), (44, 72, 108), (222, 180, 68), (192, 62, 54)

def draw_petri(d, cx, cy, r, clear_u=1.0):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(236, 232, 220), outline=(146, 156, 168), width=14)
    # Bakteri noktaları
    rng = [(math.cos(i * 1.7) * (r * (0.28 + (i % 7) * 0.095)), math.sin(i * 2.1) * (r * (0.28 + (i % 7) * 0.095))) for i in range(42)]
    for dx, dy in rng:
        dist = math.hypot(dx, dy)
        if dist < r * 0.45 * clear_u: continue
        d.ellipse((cx + dx - 11, cy + dy - 11, cx + dx + 11, cy + dy + 11), fill=BACT)
    # Temiz halka
    hr = r * 0.42 * clear_u
    if hr > 10: d.ellipse((cx - hr, cy - hr, cx + hr, cy + hr), outline=(112, 196, 162), width=5)
    # Küf lekesi
    d.ellipse((cx - 56, cy - 56, cx + 56, cy + 56), fill=MOLD, outline=(44, 108, 82), width=4)

def sc_hook(t, a, b):
    im = K.bg((24, 38, 52), (38, 62, 82)); d = ImageDraw.Draw(im)
    draw_petri(d, W / 2, 1040, 260, ease(prog(t, a + 0.1, b - 0.1)))
    T.year_card(im, W / 2, 500, "1928", "UNUTULAN DENEY KABI", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_fleming(t, a, b):
    im, d = Q.room(wall=(212, 222, 226), floor=(108, 114, 120))
    Q.person(im, 540, 1430, 1.08, (242, 244, 248), beard=None, arm=0.35, belt=(90, 96, 104))
    T.tag(im, (W / 2, 430), "ALEXANDER FLEMİNG · LONDRA", bg=LAB, size=34)
    return im

def sc_mold(t, a, b):
    im = K.bg((22, 34, 46), (34, 52, 68)); d = ImageDraw.Draw(im)
    draw_petri(d, W / 2, 1020, 290, 0.25)
    T.tag(im, (W / 2, 430), "BEKLENMEDİK KÜF LEKESİ", bg=MOLD, size=36)
    return im

def sc_halo(t, a, b):
    im = K.bg((18, 36, 38), (30, 58, 58)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.15))
    draw_petri(d, W / 2, 1020, 290, u)
    T.tag(im, (W / 2, 430), "TEMİZ HALKA: BAKTERİLER ÇEKİLDİ", bg=MOLD, size=32)
    return im

def sc_name(t, a, b):
    im = K.bg((24, 34, 52), (38, 56, 82))
    T.year_card(im, W / 2, 540, "1929", "PENİSİLİN MAKALESİ", ease(prog(t, a + 0.1, a + 0.45)))
    Q.counter(im, (W / 2, 960), "PENİSİLİN", "ANTİBAKTERİYEL MADDE", ease(prog(t, a + 0.2, a + 0.55)), size=80)
    return im

def sc_pause(t, a, b):
    im = K.bg((34, 32, 36), (56, 48, 52))
    Q.vs_card(im, "1928", "1939", MOLD, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="İLK GÖZLEM", rsub="SAFLAŞTIRMA BEKLEDİ", size=100)
    T.tag(im, (W / 2, 430), "TEK BAŞINA İLAÇ OLMADI", bg=BACT, size=34)
    return im

def sc_oxford(t, a, b):
    im, d = Q.room(wall=(206, 214, 224), floor=(104, 98, 92))
    Q.person(im, 250, 1430, 0.9, (238, 240, 246), belt=(84, 92, 102))
    Q.person(im, 540, 1430, 0.9, (238, 240, 246), belt=(84, 92, 102))
    Q.person(im, 830, 1430, 0.9, (238, 240, 246), belt=(84, 92, 102))
    T.tag(im, (W / 2, 430), "OXFORD: FLOREY · CHAİN · HEATLEY", bg=LAB, size=30)
    return im

def sc_mass(t, a, b):
    im = K.bg((22, 34, 54), (34, 52, 82))
    Q.cball(im, 290, 1080, 106, "uk", look=0.5, t=t)
    Q.cball(im, 790, 1080, 106, "us", look=-0.5, t=t + 0.8)
    T.tag(im, (W / 2, 430), "SAVAŞ YILLARINDA SERİ ÜRETİM", bg=MOLD, size=32)
    return im

def sc_nobel(t, a, b):
    im = K.bg((26, 32, 44), (52, 46, 34))
    T.year_card(im, W / 2, 520, "1945", "NOBEL TIP ÖDÜLÜ · 3 İSİM", ease(prog(t, a + 0.1, a + 0.45)))
    Q.chart(im, (180, 860, W - 180, 1280), [0.92, 0.86, 0.64, 0.36, 0.18, 0.1], ease(prog(t, a + 0.15, b - 0.15)), col=MOLD, label="ENFEKSİYON ÖLÜM EĞRİSİ", ylab=("1930", "1950"))
    return im

def sc_end(t, a, b):
    im = K.bg((18, 36, 38), (32, 62, 60))
    K.big_text(im, (W / 2, 520), "PENİSİLİN", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "TESADÜFÜ OKUYAN DİKKATLİ GÖZ", bg=MOLD, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_fleming), (2, sc_mold), (3, sc_halo), (4, sc_name),
        (5, sc_pause), (6, sc_oxford), (7, sc_mass), (8, sc_nobel), (9, sc_end)]
heads = {0: ("1928", "Penisilin", "LONDRA"), 6: ("OXFORD", "Ekip Çalışması", "1940'LAR"),
         8: ("1945", "Nobel Ödülü", "TIP"), 9: ("1928", "Penisilin", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 76), 0.08); m.bed(K.wind(dur, 100, fc=380), 0.04)
    m.add(ep.s(3), K.hit(150, 180, 0.25), 0.14)
    m.add(ep.s(8), K.hit(140, 175, 0.35), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
