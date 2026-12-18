"""Büyük Şili Depremi ve Tsunamisi (1960) — T2 T.Globe Pasifik dalgası + sismograf + Hawaii/Japonya."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s72_sili")
k = lambda f, i: Q.k(ep, f, i)
CL, SEA = (206, 32, 42), (38, 134, 174)
VAL, HAW, JAP = (-73.2, -39.8), (-155.5, 19.7), (141.0, 38.5)
G = T.Globe(tex_ppd=10, seed=72)

def globe_pac(t, lon0, lat0, ring_u=0.0):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=72, ymax=H)
    im = Q.globe_img(G, lon0, lat0, 560, W / 2, 1020, bg)
    pv, vis = Q.gproj(VAL[0], VAL[1], lon0, lat0, 560, W / 2, 1020)
    if vis and ring_u > 0: Q.waves_ring(im, pv[0], pv[1], ring_u, col=(60, 200, 240), max_r=640)
    if vis: Q.marker(im, pv, 0.0, t, col=CL, r=14)
    return im

def sc_hook(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = globe_pac(t, -100 - 40 * u, -20 + 20 * u, ring_u=u)
    T.tag(im, (W / 2, 430), "PASİFİK'İ AŞAN DEV DALGA", bg=CL, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_fault(t, a, b):
    im, d = Q.room(wall=(30, 36, 46), floor=(22, 26, 32), y=1560)
    Q.chart(im, (160, 560, 920, 1060), [0.5, 0.52, 0.1, 0.95, 0.15, 0.9, 0.2, 0.85, 0.4, 0.5], ease(prog(t, a + 0.1, b - 0.1)), col=CL, label="22 MAYIS 1960 · SİSMOGRAF", ylab=("BAŞLANGIÇ", "DAKİKALARCA"))
    return im

def sc_valdivia(t, a, b):
    im = K.bg((156, 146, 136), (226, 206, 176)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(116, 104, 88))
    for j in range(5):
        bx = 120 + j * 195; bh = 220 + (j % 2) * 80; tilt = (j % 3 - 1) * 14
        d.polygon([(bx, 1280), (bx + 140, 1280), (bx + 140 + tilt, 1280 - bh), (bx + tilt, 1280 - bh)], fill=(140, 120, 100))
    K.smoke(im, [(320, 1140), (740, 1140)], t, a + 0.1, col=(160, 150, 140), rise=240)
    T.tag(im, (W / 2, 460), "VALDİVİA · AĞIR YIKIM", bg=CL, size=38)
    return im

def sc_landslide(t, a, b):
    im = K.bg((140, 180, 210), (236, 214, 176)); d = ImageDraw.Draw(im)
    d.polygon([(0, 740), (420, 960), (420, 1520), (0, 1520)], fill=(134, 114, 78))
    d.rectangle((420, 1180, W, H), fill=(36, 126, 156))
    T.tag(im, (W / 2, 460), "KIYI HEYELANLARI NEHİRLERİ DEĞİŞTİRDİ", bg=(80, 100, 60), size=30)
    return im

def sc_wave(t, a, b):
    im = K.sea_side(t, hz=900, sky=((120, 160, 196), (220, 224, 228)), water=((28, 108, 142), (14, 58, 88)), swell=2.4)
    d = ImageDraw.Draw(im); u = ease(prog(t, a + 0.1, b - 0.1))
    d.polygon([(0, 1340), (300 + 380 * u, 820), (540 + 380 * u, 920), (540 + 380 * u, 1340)], fill=(36, 144, 182))
    d.arc((220 + 380 * u, 800, 440 + 380 * u, 980), 180, 320, fill=(244, 250, 252), width=14)
    T.tag(im, (W / 2, 460), "DEV TSUNAMİ CEPHESİ", bg=SEA, size=40)
    return im

def sc_nowarn(t, a, b):
    im = globe_pac(t, -135, 0, ring_u=ease(prog(t, a, b)))
    T.tag(im, (W / 2, 440), "UYARI AĞLARI YETERSİZDİ", bg=(40, 36, 34), size=36)
    return im

def sc_pacific(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = globe_pac(t, -140 - 45 * u, 12 + 16 * u, ring_u=0.6 + 0.4 * u)
    for pt, nm in ((HAW, "HAWAII"), (JAP, "JAPONYA")):
        p, vis = Q.gproj(pt[0], pt[1], -140 - 45 * u, 12 + 16 * u, 560, W / 2, 1020)
        if vis: T.tag(im, tuple(p + (0, -50)), nm, bg=CL, size=26)
    T.tag(im, (W / 2, 440), "10.000+ KM ÖTEDE TAHLİYELER", bg=CL, size=32)
    return im

def sc_energy(t, a, b):
    im = K.bg((26, 34, 48), (48, 62, 86))
    Q.counter(im, (W / 2, 620), "1960", "KAYDEDİLEN EN GÜÇLÜ DEPREMLERDEN", a=ease(prog(t, a + 0.1, a + 0.4)), size=150)
    T.tag(im, (W / 2, 1020), "SİSMOLOJİYİ DERİNDEN ETKİLEDİ", bg=CL, size=32)
    return im

def sc_system(t, a, b):
    im = globe_pac(t, -155, 10, ring_u=0.0)
    d = ImageDraw.Draw(im)
    for pt in (VAL, HAW, JAP):
        p, vis = Q.gproj(pt[0], pt[1], -155, 10, 560, W / 2, 1020)
        if vis: d.ellipse((p[0] - 18, p[1] - 18, p[0] + 18, p[1] + 18), fill=(60, 220, 140))
    T.tag(im, (W / 2, 440), "ULUSLARARASI TSUNAMİ İZLEME AĞI", bg=(30, 130, 90), size=32)
    return im

def sc_end(t, a, b):
    im = globe_pac(t, -135, -6, ring_u=0.8)
    K.big_text(im, (W / 2, 520), "VALDİVİA 1960", size=115, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "OKYANUS ÖTESİ AFET BİLİMİ", bg=SEA, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_fault), (2, sc_valdivia), (3, sc_landslide), (4, sc_wave), (5, sc_nowarn), (6, sc_pacific), (7, sc_energy), (8, sc_system), (9, sc_end)]
heads = {0: ("22 MAYIS 1960", "Büyük Şili Depremi", "PASİFİK"), 2: ("1960", "Valdivia", "ŞİLİ"), 4: ("TSUNAMİ", "Dalga Cephesi", "OKYANUS"),
         6: ("SAATLER SONRA", "Hawaii ve Japonya", "PASİFİK"), 8: ("DERS", "İzleme Sistemleri", "DÜNYA"), 9: ("1960", "Valdivia", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 72), 0.25); m.bed(K.drone(dur, 42), 0.14)
    m.add(ep.s(1), K.boom(2.0, 72, 36), 0.42); m.add(ep.s(4), K.boom(1.8, 73, 44), 0.35)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
