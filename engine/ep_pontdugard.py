"""Pont du Gard (MS 1. yüzyıl) — T2 Güney Fransa haritası + 50 km su kemeri + 49 m 3 katlı köprü."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s82_pontdugard")
k = lambda f, i: Q.k(ep, f, i)
ROM, GOLD = (196, 44, 38), (214, 170, 82)
NIM, PDG, UZE = (4.36, 43.84), (4.53, 43.95), (4.42, 44.01)
MAP = T.color_map(-6, 16, 36, 54, 60, seed=82, kx=0.76)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def bridge_view(t, flow=True):
    im = K.bg((136, 186, 220), (242, 224, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(44, 134, 164))
    Q.aqueduct(d, 1300, 560, col=(212, 192, 152), tiers=3)
    if flow:
        u = (t * 200) % 120
        for x in range(-120, W, 120): d.rectangle((x + u, 742, x + u + 70, 756), fill=(64, 180, 220))
    return im, d

def sc_hook(t, a, b):
    im, d = bridge_view(t)
    Q.counter(im, (W / 2, 500), "50 KM", "ŞEHRE SU TAŞIYAN SİSTEM", a=ease(prog(t, a + 0.1, a + 0.4)), size=140)
    return im

def sc_france(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(NIM), a + 0.1, t, col=ROM, r=16); T.tag(im, tuple(P(NIM) + (0, 60)), "NÎMES", bg=ROM, size=30)
        T.year_card(im, W / 2, 540, "MS 1. YY", "ROMA GALYASI", ease(prog(t, a + 0.1, a + 0.5)), size=None if False else None) if False else T.year_card(im, W / 2, 540, "MS 1. YY", "GÜNEY FRANSA", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 4.0, 44.0, 14), (b, 4.4, 43.9, 9)], ex)

def sc_nimes(t, a, b):
    im = K.bg((146, 192, 224), (244, 224, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1220, W, H), fill=(164, 174, 102))
    Q.wall_seg(d, 160, 920, 1220, 320, col=(216, 198, 162))
    T.tag(im, (W / 2, 460), "NÎMES ŞEHRİNİN SU İHTİYACI", bg=ROM, size=34)
    return im

def sc_line(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(UZE), P(PDG), P(NIM)], u, col=(44, 150, 196), w=22)
        Q.marker(im, P(PDG), a + 0.2, t, col=GOLD, r=14)
        T.tag(im, (W / 2, 480), "50 KM SU KEMERİ HATTI", bg=(30, 110, 140), size=34)
    return mp(t, [(a, 4.45, 43.93, 2.2), (b, 4.45, 43.93, 1.8)], ex)

def sc_bridge(t, a, b):
    im, d = bridge_view(t)
    T.tag(im, (W / 2, 460), "PONT DU GARD KÖPRÜSÜ", bg=ROM, size=38)
    return im

def sc_49m(t, a, b):
    im, d = bridge_view(t)
    Q.counter(im, (W / 2, 500), "~49 M", "ÜÇ KATLI KEMER YÜKSEKLİĞİ", a=ease(prog(t, a + 0.1, a + 0.4)), size=135)
    return im

def sc_stones(t, a, b):
    im = K.bg((46, 44, 40), (76, 70, 62)); d = ImageDraw.Draw(im)
    for row in range(4):
        for col_i in range(4):
            x0, y0 = 140 + col_i * 200 + (row % 2) * 30, 740 + row * 120
            d.rectangle((x0, y0, x0 + 186, y0 + 108), fill=(210, 190, 150), outline=(120, 104, 78), width=5)
    T.tag(im, (W / 2, 460), "HARÇ KULLANILMADAN İNŞA EDİLDİ", bg=GOLD, fg=(24, 22, 20), size=32)
    return im

def sc_slope(t, a, b):
    im = K.bg((136, 186, 220), (240, 222, 186)); d = ImageDraw.Draw(im)
    d.polygon([(0, 960), (W, 1060), (W, 1140), (0, 1040)], fill=(208, 188, 152))
    d.line([(0, 956), (W, 1056)], fill=(44, 160, 200), width=22)
    T.tag(im, (W / 2, 460), "ÇOK KÜÇÜK EĞİMLE KİLOMETRELERCE SU", bg=(30, 110, 140), size=30)
    return im

def sc_eng(t, a, b):
    im, d = bridge_view(t)
    T.tag(im, (W / 2, 460), "ROMA MÜHENDİSLİĞİNİN ZİRVESİ", bg=ROM, size=34)
    return im

def sc_end(t, a, b):
    im, d = bridge_view(t)
    K.big_text(im, (W / 2, 500), "PONT DU GARD", size=115, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "İKİ BİN YILDIR AYAKTA", bg=ROM, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_france), (2, sc_nimes), (3, sc_line), (4, sc_bridge), (5, sc_49m), (6, sc_stones), (7, sc_slope), (8, sc_eng), (9, sc_end)]
heads = {0: ("MS 1. YY", "Pont du Gard", "ROMA"), 3: ("~50 KM", "Su Kemeri Hattı", "NÎMES"), 5: ("~49 METRE", "Üç Katlı Kemer", "FRANSA"),
         6: ("MÜHENDİSLİK", "Harçsız Taşlar", "ROMA"), 9: ("MS 1. YY", "Pont du Gard", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 82), 0.16)
    notes = [220, 261.6, 329.6, 392.0]
    for j in range(int(dur / 1.4)): m.add(j * 1.4, K.tone(notes[j % len(notes)], 1.2, 0.04, 0.7), 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
