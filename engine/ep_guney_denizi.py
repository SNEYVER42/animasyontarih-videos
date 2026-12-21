"""Güney Denizi Balonu (1720) — Londra, 120→1000→200 £ balon grafiği, Isaac Newton ve yolsuzluk."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s106_guney_denizi")
UK, RED, GOLD, GREEN = (24, 52, 126), (192, 42, 42), (222, 180, 68), (48, 154, 96)
LON = (-0.12, 51.51)
MAP = T.color_map(-14, 18, 38, 66, 36, seed=106, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im, d = Q.room(wall=(224, 210, 178), floor=(124, 88, 56))
    Q.person(im, 540, 1430, 1.0, UK, head=None, beard=(96, 92, 86), arm=0.5)
    T.tag(im, (W / 2, 430), "NEWTON BİLE BÜYÜK PARA KAYBETTİ", bg=RED, size=32)
    return im

def sc_1720(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(LON)[0]) - 20, int(P(LON)[1]) - 150, "uk", s=0.95, t=t)
        Q.marker(im, P(LON), a + 0.1, t, col=GOLD, r=18)
        T.tag(im, tuple(P(LON) + (0, 68)), "LONDRA · 1720", bg=UK, size=26)
        T.year_card(im, W / 2, 520, "1720", "GÜNEY DENİZİ ŞİRKETİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -0.1, 51.5, 16), (b, -0.1, 51.5, 12)], ex)

def sc_debt(t, a, b):
    im = K.bg((24, 32, 44), (38, 46, 58))
    Q.vs_card(im, "BORÇ", "HİSSE", RED, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="DEVLET BORCU", rsub="ŞİRKET PAYI", size=104)
    T.tag(im, (W / 2, 440), "BORÇ KARŞILIĞINDA HİSSE DAĞITILDI", bg=UK, size=32)
    return im

def sc_promise(t, a, b):
    im = K.bg((20, 30, 44), (14, 22, 34))
    Q.vs_card(im, "VAAT", "GERÇEK", GOLD, RED, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="DEV KÂR HAYALİ", rsub="SINIRLI TİCARET", size=96)
    T.tag(im, (W / 2, 440), "GÜNEY AMERİKA TİCARETİ ÇOK KISITLIYDI", bg=RED, size=30)
    return im

def sc_spike(t, a, b):
    im = K.bg((20, 28, 40), (32, 42, 56))
    Q.chart(im, (170, 620, 910, 1220), [0.12, 0.25, 0.52, 0.80, 0.98], ease(prog(t, a + 0.1, b - 0.1)), col=GREEN, label="£120 -> £1.000 (YAZ 1720)", ylab=("OCAK", "YAZ"))
    return im

def sc_copycats(t, a, b):
    im = K.bg((24, 32, 48), (16, 22, 36))
    for i in range(6):
        rx = 160 + (i % 3) * 260; ry = 680 + (i // 3) * 260
        Q.cball(im, rx + 100, ry + 110, 74, "uk", look=0.2, t=t + i)
    T.tag(im, (W / 2, 430), "NE İŞ YAPTIĞI BELİRSİZ ŞİRKETLER", bg=GOLD, size=32)
    return im

def sc_newton(t, a, b):
    im = K.bg((20, 26, 38), (32, 38, 52))
    Q.chart(im, (170, 620, 910, 1220), [0.14, 0.34, 0.58, 0.88, 0.96, 0.42, 0.18], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, label="NEWTON: ERKEN SAT · TEPEDEN AL", ylab=("KÂR", "ZARAR"))
    return im

def sc_crash(t, a, b):
    im = K.bg((34, 22, 24), (58, 28, 30))
    Q.chart(im, (170, 620, 910, 1220), [0.96, 0.82, 0.52, 0.28, 0.16], ease(prog(t, a + 0.1, b - 0.1)), col=RED, label="BALON PATLADI: ~£200 ALTINA İNDİ", ylab=("YAZ", "SONU"))
    return im

def sc_scandal(t, a, b):
    im, d = Q.room(wall=(218, 200, 168), floor=(116, 82, 52))
    d.rounded_rectangle((220, 660, 860, 1080), radius=16, fill=(44, 38, 36), outline=GOLD, width=5)
    d.text((W / 2, 820), "SORUŞTURMA", font=T.font("serif_b", 52), fill=GOLD, anchor="mm")
    d.text((W / 2, 950), "YETKİLİLERDE RÜŞVET BULUNDU", font=T.font("sans_b", 28), fill=RED, anchor="mm")
    T.tag(im, (W / 2, 430), "BİNLERCE YATIRIMCI BATTI", bg=RED, size=34)
    return im

def sc_end(t, a, b):
    im = K.bg((20, 26, 38), (38, 30, 32))
    K.big_text(im, (W / 2, 510), "BALON 1720", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "KALABALIĞIN ÇILGINLIĞI ÖNGÖRÜLEMEDİ", bg=RED, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1720), (2, sc_debt), (3, sc_promise), (4, sc_spike),
        (5, sc_copycats), (6, sc_newton), (7, sc_crash), (8, sc_scandal), (9, sc_end)]
heads = {0: ("1720", "Güney Denizi", "LONDRA"), 4: ("BALON", "£120 -> £1.000", "YAZ 1720"),
         6: ("NEWTON", "Erken Sat · Geri Al", "ZARAR"), 7: ("ÇÖKÜŞ", "~£200 Altı", "SONBAHAR"),
         9: ("1720", "Güney Denizi", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 72), 0.1); m.bed(K.wind(dur, 106, fc=420), 0.08)
    m.add(ep.s(7), K.boom(0.8, 106, 52), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
