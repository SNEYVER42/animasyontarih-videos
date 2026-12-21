"""John Snow ve Kolera Haritası (1854) — Soho sokakları, Broad Street pompası, miazma vs kirli su."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s110_john_snow")
RED, BLUE, UK, GOLD = (196, 42, 42), (42, 128, 178), (24, 52, 126), (222, 180, 68)
LON = (-0.136, 51.513)
MAP = T.color_map(-14, 18, 38, 66, 36, seed=110, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def soho_grid(d, dots=0):
    d.rectangle((120, 560, W - 120, 1340), fill=(226, 218, 198), outline=(92, 84, 72), width=6)
    for x in range(280, W - 160, 180): d.line([(x, 560), (x, 1340)], fill=(176, 168, 152), width=18)
    for y in range(720, 1320, 180): d.line([(120, y), (W - 120, y)], fill=(176, 168, 152), width=18)
    d.ellipse((W / 2 - 22, 930 - 22, W / 2 + 22, 930 + 22), fill=BLUE, outline=(250, 250, 255), width=4)
    pts = [(-38, -28), (44, -22), (-18, 52), (56, 46), (-82, 14), (92, -62), (16, -86), (-74, -76), (78, 86), (-64, 92), (112, 12), (-118, -12), (34, 118), (-42, -116), (132, -32), (-132, 48)]
    for i in range(min(dots, len(pts))):
        dx, dy = pts[i]
        d.ellipse((W / 2 + dx - 11, 930 + dy - 11, W / 2 + dx + 11, 930 + dy + 11), fill=RED)

def sc_hook(t, a, b):
    im = K.bg((24, 30, 42), (38, 44, 56)); d = ImageDraw.Draw(im)
    soho_grid(d, dots=16)
    T.tag(im, (W / 2, 430), "SALGIN TEK BİR POMPAYA İZLENDİ", bg=RED, size=34)
    return im

def sc_soho(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(LON)[0]) - 20, int(P(LON)[1]) - 150, "uk", s=0.95, t=t)
        Q.marker(im, P(LON), a + 0.1, t, col=RED, r=18)
        T.tag(im, tuple(P(LON) + (0, 68)), "LONDRA · SOHO", bg=RED, size=26)
        T.year_card(im, W / 2, 520, "1854", "SOHO KOLERA SALGINI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -0.1, 51.5, 16), (b, -0.1, 51.5, 11)], ex)

def sc_deaths(t, a, b):
    im = K.bg((28, 24, 26), (52, 30, 32))
    T.year_card(im, W / 2, 620, "~600", "BİRKAÇ HAFTADA KAYBEDİLEN CAN", ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 960), "RESMİ KAYITLARA GÖRE", bg=RED, size=32)
    return im

def sc_miasma(t, a, b):
    im = K.bg((34, 36, 40), (54, 56, 62))
    Q.vs_card(im, "MİAZMA", "KİRLİ SU", (126, 134, 146), BLUE, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="KÖTÜ HAVA İNANCI", rsub="SNOW'UN ŞÜPHESİ", size=88)
    return im

def sc_snow(t, a, b):
    im, d = Q.room(wall=(224, 212, 184), floor=(118, 86, 56))
    Q.person(im, 540, 1430, 1.0, UK, head=None, arm=0.6)
    T.tag(im, (W / 2, 430), "DOKTOR JOHN SNOW", bg=UK, size=36)
    return im

def sc_map_dots(t, a, b):
    im = K.bg((24, 30, 42), (38, 44, 56)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    soho_grid(d, dots=int(16 * u) + 1)
    T.tag(im, (W / 2, 430), "NOKTALAR BROAD STREET POMPASINDA", bg=BLUE, size=30)
    return im

def sc_brewery(t, a, b):
    im = K.bg((224, 206, 174), (174, 146, 108)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 660, W - 170, 1200), radius=18, fill=(52, 44, 36), outline=GOLD, width=6)
    d.text((W / 2, 820), "BİRA FABRİKASI", font=T.font("serif_b", 48), fill=GOLD, anchor="mm")
    d.text((W / 2, 960), "KENDİ KUYUSU · HASTA YOK", font=T.font("sans_b", 34), fill=(92, 204, 128), anchor="mm")
    T.tag(im, (W / 2, 430), "İŞÇİLER POMPADAN SU İÇMEDİ", bg=(44, 146, 86), size=32)
    return im

def sc_handle(t, a, b):
    im = K.bg((34, 38, 46), (52, 58, 70)); d = ImageDraw.Draw(im)
    d.rectangle((490, 720, 590, 1260), fill=BLUE, outline=(220, 232, 246), width=5)
    u = ease(prog(t, a + 0.15, b - 0.15))
    d.line([(590, 880), (760 + u * 80, 960 + u * 180)], fill=(186, 192, 202), width=22)
    T.year_card(im, W / 2, 500, "EYLÜL", "POMPANIN KOLU SÖKÜLDÜ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_decline(t, a, b):
    im = K.bg((20, 28, 40), (32, 42, 56))
    Q.chart(im, (170, 620, 910, 1220), [0.92, 0.78, 0.56, 0.34, 0.18], ease(prog(t, a + 0.1, b - 0.1)), col=BLUE, label="SALGIN DÜŞÜŞTEYDİ · KANIT GÜÇLENDİ", ylab=("EYLÜL", "SONU"))
    return im

def sc_end(t, a, b):
    im = K.bg((18, 28, 42), (30, 44, 62))
    K.big_text(im, (W / 2, 510), "JOHN SNOW", size=106, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "1854 · MODERN SALGIN BİLİMİ", bg=BLUE, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_soho), (2, sc_deaths), (3, sc_miasma), (4, sc_snow),
        (5, sc_map_dots), (6, sc_brewery), (7, sc_handle), (8, sc_decline), (9, sc_end)]
heads = {0: ("1854", "Kolera Haritası", "LONDRA"), 3: ("TEORİ", "Miazma vs Su", "SOHO"),
         5: ("HARİTA", "Broad Street", "POMPA"), 7: ("8 EYLÜL", "Kol Söküldü", "KANIT"),
         9: ("1854", "John Snow", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 68), 0.1); m.bed(K.wind(dur, 110, fc=430), 0.08)
    m.add(ep.s(7), K.hit(110, 180, 0.25), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
