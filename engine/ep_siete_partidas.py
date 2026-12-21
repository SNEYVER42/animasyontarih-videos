"""Siete Partidas ve Kastilya Hukuk Reformu (1256-1265) — X. Alfonso, 7 hukuk sütunu, mahkeme ve koloni rotası."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s97_siete_partidas")
ES, GOLD, DARK, BLUE = (186, 44, 42), (222, 180, 68), (34, 34, 40), (38, 86, 148)
TOL = (-4.02, 39.86)
MAP = T.color_map(-18, 22, 22, 60, 36, seed=97, kx=0.76)
G = T.Globe(tex_ppd=10, seed=97)
COL_R = [(-6, 37), (-35, 25), (-66, 18), (-80, 10)]

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im, d = Q.room(wall=(224, 206, 174), floor=(124, 88, 56))
    for i in range(7):
        bx = 140 + i * 116
        d.rectangle((bx, 680 + (i % 2) * 30, bx + 92, 1260), fill=ES if i % 2 == 0 else BLUE, outline=GOLD, width=4)
    T.tag(im, (W / 2, 430), "YEDİ CİLTLİK HUKUK METNİ", bg=ES, size=34)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(TOL)[0]) - 20, int(P(TOL)[1]) - 150, "es", s=0.95, t=t)
        Q.marker(im, P(TOL), a + 0.1, t, col=ES, r=18)
        T.tag(im, tuple(P(TOL) + (0, 66)), "KASTİLYA · TOLEDO", bg=ES, size=26)
        T.year_card(im, W / 2, 520, "1256-65", "KRAL X. ALFONSO", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -4.0, 40.0, 18), (b, -4.0, 40.0, 14)], ex)

def sc_seven(t, a, b):
    im = K.bg((28, 30, 42), (52, 44, 36)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    for i in range(7):
        cx = 135 + i * 135; h = 420 * min(1, u * 1.4 - i * 0.08)
        if h > 10:
            d.rectangle((cx - 38, 1260 - h, cx + 38, 1260), fill=(224, 212, 184), outline=GOLD, width=4)
            d.text((cx, 1298), str(i + 1), font=T.font("sans_b", 30), fill=GOLD, anchor="mm")
    T.tag(im, (W / 2, 430), "YEDİ TEMEL HUKUK SÜTUNU", bg=ES, size=34)
    return im

def sc_court(t, a, b):
    im, d = Q.room(wall=(218, 200, 168), floor=(118, 82, 54))
    d.rectangle((220, 1180, 860, 1400), fill=(112, 74, 46))
    Q.person(im, 540, 1240, 0.85, DARK, head="crown", beard=(52, 42, 32), arm=0.5)
    Q.person(im, 250, 1430, 0.78, BLUE, head=None, look=1, arm=0.4)
    Q.person(im, 830, 1430, 0.78, ES, head=None, look=-1, arm=0.4)
    T.tag(im, (W / 2, 430), "YARGIÇ · TANIK · TEMYİZ KURALLARI", bg=BLUE, size=32)
    return im

def sc_reason(t, a, b):
    im = K.bg((38, 34, 30), (68, 54, 40)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 620, W - 170, 1240), radius=18, fill=(242, 232, 204), outline=GOLD, width=6)
    d.text((W / 2, 740), "YAZILI GEREKÇE", font=T.font("serif_b", 48), fill=ES, anchor="mm")
    for y in range(840, 1160, 72): d.line([(230, y), (850, y)], fill=(78, 62, 46), width=6)
    T.tag(im, (W / 2, 430), "KEYFİ CEZA YERİNE YAZILI HUKUK", bg=ES, size=32)
    return im

def sc_trade(t, a, b):
    im = K.bg((24, 32, 46), (42, 48, 60))
    Q.vs_card(im, "SÖZLEŞME", "MÜLKİYET", GOLD, BLUE, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="TİCARET HUKUKU", rsub="GÜVENCE ALTINDA", size=80)
    T.tag(im, (W / 2, 440), "ÖNGÖRÜLEBİLİR EKONOMİK DÜZEN", bg=BLUE, size=32)
    return im

def sc_faith(t, a, b):
    im, d = Q.room(wall=(228, 212, 180), floor=(124, 92, 58))
    cols = [ES, BLUE, (44, 134, 92)]
    for i, c in enumerate(cols):
        Q.person(im, 250 + i * 290, 1410, 0.85, c, head="turban" if i == 2 else None, arm=0.3)
    T.tag(im, (W / 2, 430), "FARKLI TOPLULUKLARIN STATÜSÜ", bg=DARK, size=32)
    return im

def sc_feudal(t, a, b):
    im = K.bg((46, 38, 34), (78, 62, 50)); d = ImageDraw.Draw(im)
    Q.wall_seg(d, 140, 940, 1140, 220)
    T.year_card(im, W / 2, 560, "DİRENÇ", "YEREL FEODAL ENGELLER", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_overseas(t, a, b):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=97, ymax=H)
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = Q.globe_img(G, -38 - 10 * u, 20, 500, W / 2, 1020, bg)
    Q.globe_route(im, COL_R, u, -38 - 10 * u, 20, 500, W / 2, 1020, col=GOLD, w=12)
    T.tag(im, (W / 2, 420), "DENİZ AŞIRI KENTLERE TAŞINDI", bg=ES, size=32)
    return im

def sc_end(t, a, b):
    im, d = Q.room(wall=(224, 208, 174), floor=(118, 86, 54))
    K.big_text(im, (W / 2, 500), "SIETE PARTIDAS", size=88, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "KITALAR ÖTESİ HUKUK İSKELETİ", bg=ES, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_seven), (3, sc_court), (4, sc_reason),
        (5, sc_trade), (6, sc_faith), (7, sc_feudal), (8, sc_overseas), (9, sc_end)]
heads = {0: ("1256-65", "Siete Partidas", "KASTİLYA"), 3: ("HUKUK", "Yargı Usulü", "X. ALFONSO"),
         6: ("TOPLUM", "Ortak Statü", "İSPANYA"), 8: ("ETKİ", "Yeni Dünya", "KÜRESEL"),
         9: ("1256", "Siete Partidas", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 72), 0.1); m.bed(K.wind(dur, 97, fc=410), 0.08)
    m.add(ep.s(2), K.hit(97, 180, 0.28), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
