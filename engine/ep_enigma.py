"""Enigma ve Bletchley Park (1940-1945) — Dönen rotorlar, Polonyalı öncüler (pl), Bombe, Atlantik konvoyları."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s126_enigma")
UK, DE, PL, GOLD, GREEN = (24, 52, 126), (52, 54, 62), (210, 26, 46), (222, 180, 68), (44, 134, 88)
ATL_A, ATL_B, BLET = (-32.0, 48.0), (-12.0, 50.5), (-0.74, 52.0)
MAP = T.color_map(-58, 22, 26, 70, 40, seed=126, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def draw_rotor(d, cx, cy, r, ang, col=GOLD):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(48, 52, 62), outline=col, width=8)
    for i in range(12):
        aa = math.radians(i * 30 + ang)
        x0, y0 = cx + (r - 18) * math.cos(aa), cy + (r - 18) * math.sin(aa)
        x1, y1 = cx + (r + 14) * math.cos(aa), cy + (r + 14) * math.sin(aa)
        d.line([(x0, y0), (x1, y1)], fill=col, width=8)
    d.ellipse((cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35), fill=(26, 28, 34), outline=col, width=4)

def sc_hook(t, a, b):
    im = K.bg((20, 26, 38), (36, 42, 58)); d = ImageDraw.Draw(im)
    for i, rx in enumerate((300, 540, 780)):
        draw_rotor(d, rx, 1040, 105, t * (40 + i * 22))
    T.year_card(im, W / 2, 500, "1940-45", "KIRILAMAZ SANILAN ŞİFRE", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_enigma(t, a, b):
    im = K.bg((24, 28, 36), (42, 46, 56)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 680, 910, 1260), 18, fill=(58, 62, 70), outline=GOLD, width=6)
    for i, rx in enumerate((340, 540, 740)):
        draw_rotor(d, rx, 860, 74, t * (55 + i * 18))
    for r in range(2):
        for c in range(7):
            kx, ky = 260 + c * 92, 1060 + r * 92
            d.ellipse((kx - 28, ky - 28, kx + 28, ky + 28), fill=(26, 28, 34), outline=(196, 198, 206), width=3)
    T.tag(im, (W / 2, 430), "DÖNEN ÇARKLAR · ENİGMA", bg=DE, size=36)
    return im

def sc_polish(t, a, b):
    im = K.bg((28, 26, 38), (52, 34, 42))
    Q.cball(im, W / 2, 1060, 118, "pl", look=0.0, t=t)
    T.tag(im, (W / 2, 430), "POLONYALI MATEMATİKÇİLER", bg=PL, size=34)
    T.tag(im, (W / 2, 1240), "REJEWSKİ · RÓŻYCKİ · ZYGALSKİ", bg=DE, size=28)
    return im

def sc_handoff(t, a, b):
    im = K.bg((22, 30, 48), (34, 46, 72))
    u = ease(prog(t, a + 0.1, b - 0.15))
    Q.cball(im, 260, 1060, 94, "pl", look=0.5, t=t)
    Q.cball(im, 640, 960, 88, "uk", look=-0.4, t=t + 0.5)
    Q.cball(im, 820, 1140, 88, "fr", look=-0.4, t=t + 1.0)
    T.arrow(im, [(360, 1030), (540, 975)], u, col=GOLD, w=14)
    T.year_card(im, W / 2, 500, "1939", "MÜTTEFİKLERE PAYLAŞILAN BİLGİ", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_bletchley(t, a, b):
    im, d = Q.room(wall=(202, 206, 212), floor=(102, 92, 82))
    Q.person(im, 260, 1430, 0.9, (64, 86, 124), head="hood")
    Q.person(im, 540, 1430, 0.9, (52, 62, 84))
    Q.person(im, 820, 1430, 0.9, (124, 72, 68), head="hood")
    T.tag(im, (W / 2, 430), "BLETCHLEY PARK · BİNLERCE UZMAN", bg=UK, size=30)
    return im

def sc_bombe(t, a, b):
    im = K.bg((22, 30, 42), (38, 48, 62)); d = ImageDraw.Draw(im)
    d.rectangle((160, 660, 920, 1300), fill=(68, 74, 84), outline=(146, 152, 162), width=6)
    for r in range(3):
        for c in range(4):
            draw_rotor(d, 280 + c * 172, 800 + r * 180, 56, t * (65 + r * 20 + c * 12), col=GOLD)
    T.tag(im, (W / 2, 430), "TURİNG · WELCHMAN · BOMBE", bg=UK, size=32)
    return im

def sc_atlantic(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(ATL_A), P(ATL_B)], u, col=GREEN, w=20)
        Q.marker(im, P(BLET), a + 0.1, t, col=GOLD, r=16)
        T.tag(im, tuple(P(BLET) + (0, -64)), "BLETCHLEY", bg=UK, size=24)
        T.tag(im, (W / 2, 430), "ATLANTİK İKMAL KONVOYLARI", bg=GREEN, size=34)
    return mp(t, [(a, -22.0, 48.0, 22), (b, -18.0, 49.0, 20)], ex)

def sc_secret(t, a, b):
    im = K.bg((24, 24, 30), (42, 40, 48)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((220, 660, 860, 1220), 16, fill=(238, 226, 198), outline=(112, 84, 52), width=6)
    d.text((W / 2, 820), "ULTRA", font=T.font("serif_b", 84), fill=PL, anchor="mm")
    d.text((W / 2, 960), "ONLARCA YIL", font=T.font("sans_b", 40), fill=(48, 42, 36), anchor="mm")
    d.text((W / 2, 1040), "DEVLET SIRRI", font=T.font("sans_b", 40), fill=(48, 42, 36), anchor="mm")
    T.tag(im, (W / 2, 430), "GİZLİ TUTULAN İSTİHBARAT", bg=DE, size=34)
    return im

def sc_team(t, a, b):
    im = K.bg((22, 32, 52), (34, 48, 76))
    Q.vs_card(im, "POLONYA", "İNGİLTERE", PL, UK, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ÖNCÜ MATEMATİK", rsub="ORTAK ZAFER", size=78)
    T.tag(im, (W / 2, 430), "TEK DEHA DEĞİL · EKİP BAŞARISI", bg=GOLD, size=32)
    return im

def sc_end(t, a, b):
    im = K.bg((18, 24, 38), (30, 42, 66)); d = ImageDraw.Draw(im)
    draw_rotor(d, W / 2, 1080, 130, t * 30)
    K.big_text(im, (W / 2, 500), "ENİGMA", size=118, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "KÂĞIT VE DÖNEN DİŞLİLERİN ZAFERİ", bg=UK, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_enigma), (2, sc_polish), (3, sc_handoff), (4, sc_bletchley),
        (5, sc_bombe), (6, sc_atlantic), (7, sc_secret), (8, sc_team), (9, sc_end)]
heads = {0: ("1940-45", "Enigma", "ŞİFRE"), 2: ("1930'LAR", "Polonyalılar", "ÖNCÜ"),
         5: ("BOMBE", "Bletchley Park", "ULTRA"), 9: ("1940-45", "Enigma", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 66), 0.09); m.bed(K.wind(dur, 140, fc=540), 0.05)
    m.add(ep.s(5), K.hit(135, 165, 0.3), 0.16)
    m.add(ep.s(8), K.hit(120, 148, 0.35), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
