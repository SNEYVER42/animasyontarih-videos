"""Qhapaq Ñan (15. yüzyıl) — T1 Güney Amerika / And Dağları haritası + 30.000+ km yol ağı."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s81_inka")
k = lambda f, i: Q.k(ep, f, i)
INK, GOLD = (186, 62, 38), (220, 176, 60)
QUI, CUS, SAN = (-78.5, -0.2), (-71.97, -13.53), (-70.6, -33.4)
MAP = T.Map(-94, -46, -54, 20, 24, seed=81, grid=10, kx=0.9, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def andes(t):
    im = K.bg((132, 186, 224), (246, 224, 184)); d = ImageDraw.Draw(im)
    K.mountains(d, 1240, 360, (124, 114, 98), seed=81, peaks=6, snow=(240, 240, 240))
    d.rectangle((0, 1240, W, H), fill=(154, 166, 94))
    d.line([(0, 1340), (W, 1340)], fill=(180, 154, 110), width=26)
    return im, d

def sc_hook(t, a, b):
    im, d = andes(t)
    Q.counter(im, (W / 2, 520), "30.000+ KM", "OTOMOBİLSİZ İMPARATORLUK AĞI", a=ease(prog(t, a + 0.1, a + 0.4)), size=115)
    return im

def sc_name(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(QUI), P((-75, -8)), P(CUS), P(SAN)], ease(prog(t, a + 0.15, b - 0.15)), col=INK, w=18)
        T.chip(im, (W / 2, 440), "QHAPAQ ÑAN · İNKA YOL AĞI", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -72, -16, 44), (b, -72, -16, 40)], ex)

def sc_andes(t, a, b):
    im, d = andes(t)
    T.chip(im, (W / 2, 440), "AND DAĞLARI BOYUNCA", a=ease(prog(t, a + 0.1, a + 0.5)), size=34)
    return im

def sc_countries(t, a, b):
    def ex(im, P, t):
        for pt, nm in (((-74, 4), "KOLOMBİYA"), ((-78.5, -1), "EKVADOR"), ((-75, -10), "PERU"), ((-66, -17), "BOLİVYA"), ((-70, -28), "ŞİLİ"), ((-65, -26), "ARJANTİN")):
            Q.marker(im, P(pt), a, t, col=GOLD, r=12); T.label(im, tuple(P(pt) + (40, -14)), nm, size=20, col=INK)
        T.chip(im, (W / 2, 440), "BUGÜNKÜ 6 ÜLKE TOPRAKLARI", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -71, -14, 44), (b, -71, -14, 42)], ex)

def sc_terrain(t, a, b):
    im, d = andes(t)
    d.line([(200, 1240), (880, 1240)], fill=(120, 84, 46), width=16)  # asma köprü
    for x in range(240, 860, 40): d.line([(x, 1240), (x, 1280)], fill=(90, 62, 34), width=6)
    T.chip(im, (W / 2, 440), "GEÇİT · ÇÖL · YAĞMUR ORMANI", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return im

def sc_chasqui(t, a, b):
    im, d = andes(t)
    u = (t - a) * 200
    Q.person(im, (200 + u) % W, 1460, 0.9, INK, head="cap", arm=0.8)
    T.chip(im, (W / 2, 440), "İNKA HABERCİLERİ (CHASQUİ)", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return im

def sc_trade(t, a, b):
    im, d = andes(t)
    T.army(im, (340, 1340), INK, GOLD, n=(4, 2), s=2.0, hat="shako", label="ASKER VE KERVAN", t=t, march=True)
    return im

def sc_depots(t, a, b):
    im, d = andes(t)
    for x in (280, 760):
        d.rectangle((x - 90, 1180, x + 90, 1320), fill=(184, 156, 114), outline=(110, 88, 58), width=5)
        d.polygon([(x - 104, 1180), (x, 1100), (x + 104, 1180)], fill=(150, 92, 52))
    T.chip(im, (W / 2, 440), "DEPOLAR VE KONAKLAMA NOKTALARI", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return im

def sc_cusco(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(CUS), a, t, col=INK, r=18)
        T.tag(im, tuple(P(CUS) + (0, -70)), "BAŞKENT CUSCO", bg=INK, size=30)
        for pt in (QUI, SAN): T.arrow(im, [P(CUS), P(pt)], ease(prog(t, a + 0.2, b - 0.1)), col=GOLD, w=16)
    return mp(t, [(a, -72, -14, 34), (b, -72, -14, 30)], ex)

def sc_end(t, a, b):
    im, d = andes(t)
    K.big_text(im, (W / 2, 520), "QHAPAQ ÑAN", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.chip(im, (W / 2, 660), "DAĞLARI AŞAN İNKA AĞI", a=ease(prog(t, a + 0.3, a + 0.7)), size=30)
    return im

cuts = [(0, sc_hook), (1, sc_name), (2, sc_andes), (3, sc_countries), (4, sc_terrain), (5, sc_chasqui), (6, sc_trade), (7, sc_depots), (8, sc_cusco), (9, sc_end)]
heads = {0: ("15. YÜZYIL", "Qhapaq Ñan", "İNKA"), 3: ("6 ÜLKE", "And Dağları", "GÜNEY AMERİKA"), 5: ("HABERCİLER", "Dağ Yolları", "İNKA"),
         8: ("CUSCO", "Merkezi Kontrol", "PERU"), 9: ("15. YÜZYIL", "Qhapaq Ñan", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 81, fc=540), 0.18)
    notes = [293.7, 349.2, 392.0, 440.0, 523.3]
    for j in range(int(dur / 1.1)): m.add(j * 1.1, K.tone(notes[j % len(notes)], 1.0, 0.04, 0.6), 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
