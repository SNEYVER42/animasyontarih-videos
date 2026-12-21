"""Potosí Gümüş Madenleri (1545-1600) — And Dağları, 4000+ m Cerro Rico, Atlantik ve Pasifik rotaları, enflasyon."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s101_potosi")
SLV, GOLD, RED, BLUE = (196, 206, 222), (222, 180, 68), (186, 48, 42), (44, 118, 168)
POT = (-65.75, -19.58)
MAP = T.color_map(-86, -42, -46, 8, 30, seed=101, kx=0.92)
G = T.Globe(tex_ppd=10, seed=101)
ATL_R = [(-66, -20), (-45, -10), (-20, 18), (-6, 37)]
PAC_R = [(-77, -12), (-100, 16), (-145, 22), (121, 14)]

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=101, ymax=H)
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = Q.globe_img(G, -36 - 8 * u, 6, 500, W / 2, 1020, bg)
    Q.globe_route(im, ATL_R, u, -36 - 8 * u, 6, 500, W / 2, 1020, col=SLV, w=12)
    T.tag(im, (W / 2, 420), "İLK KÜRESEL FİYAT DALGASI", bg=RED, size=34)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(POT), a + 0.1, t, col=SLV, r=18)
        T.tag(im, tuple(P(POT) + (0, -70)), "POTOSİ · BOLİVYA", bg=BLUE, size=26)
        T.year_card(im, W / 2, 520, "1545", "CERRO RİCO GÜMÜŞ DAMARI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -66, -19, 26), (b, -66, -19.5, 20)], ex)

def sc_altitude(t, a, b):
    im = K.bg((128, 178, 222), (236, 224, 196)); d = ImageDraw.Draw(im)
    d.polygon([(80, 1340), (540, 620), (1000, 1340)], fill=(154, 118, 92), outline=(92, 66, 48), width=6)
    T.year_card(im, W / 2, 520, "4.000+ M", "AND DAĞLARI'NDA DEV MADEN KENTİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_mercury(t, a, b):
    im = K.bg((34, 38, 48), (52, 56, 68)); d = ImageDraw.Draw(im)
    cols = [("CEVHER", (134, 108, 86)), ("CIVA", (152, 168, 186)), ("GÜMÜŞ", SLV)]
    for i, (nm, c) in enumerate(cols):
        cx = 220 + i * 320
        d.ellipse((cx - 102, 780, cx + 102, 984), fill=c, outline=GOLD, width=5)
        T.tag(im, (cx, 1090), nm, bg=(38, 42, 50), size=28)
    T.tag(im, (W / 2, 430), "CIVA İLE SAFLAŞTIRMA TEKNİĞİ", bg=BLUE, size=32)
    return im

def sc_atlantic(t, a, b):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=101, ymax=H)
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = Q.globe_img(G, -34, 14, 500, W / 2, 1020, bg)
    Q.globe_route(im, ATL_R, u, -34, 14, 500, W / 2, 1020, col=GOLD, w=14)
    T.tag(im, (W / 2, 420), "ATLANTİK · SEVİLLA · AVRUPA", bg=RED, size=32)
    return im

def sc_prices(t, a, b):
    im = K.bg((24, 28, 38), (44, 34, 34))
    Q.chart(im, (170, 620, 910, 1220), [0.18, 0.34, 0.56, 0.78, 0.94], ease(prog(t, a + 0.1, b - 0.1)), col=RED, label="AVRUPA FİYAT DALGASI (TAHIL · KİRA)", ylab=("1545", "1600"))
    return im

def sc_pacific(t, a, b):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=101, ymax=H)
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = Q.globe_img(G, -150, 14, 500, W / 2, 1020, bg)
    Q.globe_route(im, PAC_R, u, -150, 14, 500, W / 2, 1020, col=SLV, w=14)
    T.tag(im, (W / 2, 420), "PASİFİK · MANİLA · ÇİN VERGİSİ", bg=BLUE, size=32)
    return im

def sc_labor(t, a, b):
    im = K.bg((38, 30, 28), (62, 46, 38)); d = ImageDraw.Draw(im)
    for i in range(5): Q.person(im, 190 + i * 175, 1340, 0.65, (112, 82, 58), head=None, arm=0.2)
    T.tag(im, (W / 2, 460), "ZORUNLU ÇALIŞMA: AĞIR YIKIM", bg=RED, size=34)
    return im

def sc_inflation(t, a, b):
    im = K.bg((24, 30, 44), (16, 20, 30))
    Q.coin_rain(im, t, a, n=24, seed=101)
    T.year_card(im, W / 2, 620, "1545-1600", "KRONİK ENFLASYON VE SAVAŞLAR", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im = K.bg((16, 24, 38), (32, 42, 58))
    K.big_text(im, (W / 2, 510), "POTOSİ 1545", size=106, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "İLK ORTAK PİYASA SANCISI", bg=BLUE, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_altitude), (3, sc_mercury), (4, sc_atlantic),
        (5, sc_prices), (6, sc_pacific), (7, sc_labor), (8, sc_inflation), (9, sc_end)]
heads = {0: ("1545", "Potosí Gümüşü", "AND DAĞLARI"), 3: ("TEKNİK", "Cıva Saflaştırma", "MADEN"),
         4: ("ROTA", "Atlantik · Avrupa", "SEVİLLA"), 6: ("PASİFİK", "Manila · Çin", "KÜRESEL"),
         8: ("SONUÇ", "Enflasyon", "16. YY"), 9: ("1545", "Potosí", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 68), 0.1); m.bed(K.wind(dur, 101, fc=450), 0.08)
    m.add(ep.s(5), K.hit(101, 160, 0.28), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
