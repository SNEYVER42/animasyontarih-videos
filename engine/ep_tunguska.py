"""Tunguska Patlaması (1908) — Sibirya haritası, ateş topu, devrilen ağaçlar, krater yok, 1927 keşif."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s113_tunguska")
FIRE, GOLD, RU, DARK = (224, 92, 34), (252, 206, 72), (186, 44, 42), (24, 30, 38)
TUNG = (101.89, 60.88)
MAP = T.color_map(60, 142, 30, 86, 20, seed=113, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((42, 24, 18), (112, 54, 28)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.ellipse((W / 2 - 140 - u * 60, 620 - u * 40, W / 2 + 140 + u * 60, 900 + u * 40), fill=GOLD, outline=FIRE, width=16)
    T.tag(im, (W / 2, 430), "MİLYONLARCA AĞACI YERE SEREN PATLAMA", bg=FIRE, size=30)
    return im

def sc_1908(t, a, b):
    def ex(im, P, t):
        Q.cball(im, int(P(TUNG)[0]) - 130, int(P(TUNG)[1]), 72, "ru", look=0.4, t=t)
        Q.marker(im, P(TUNG), a + 0.1, t, col=FIRE, r=18)
        T.tag(im, tuple(P(TUNG) + (0, 68)), "TUNGUSKA · SİBİRYA", bg=FIRE, size=24)
        T.year_card(im, W / 2, 520, "1908", "30 HAZİRAN · SİBİRYA", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 101, 61, 40), (b, 102, 61, 32)], ex)

def sc_fireball(t, a, b):
    im = K.bg((24, 34, 54), (168, 92, 44)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.05, b - 0.05))
    fx = 220 + u * 560; fy = 560 + u * 360
    d.line([(fx - 260, fy - 160), (fx, fy)], fill=FIRE, width=28)
    d.ellipse((fx - 64, fy - 64, fx + 64, fy + 64), fill=GOLD, outline=FIRE, width=10)
    d.rectangle((0, 1180, W, H), fill=(42, 64, 38))
    T.tag(im, (W / 2, 430), "GÖKYÜZÜNDE DEVASA ATEŞ TOPU", bg=FIRE, size=34)
    return im

def sc_blast(t, a, b):
    im = K.bg((28, 24, 24), (72, 42, 28)); d = ImageDraw.Draw(im)
    Q.waves_ring(im, W / 2, 920, ((t - a) % 1.2) / 1.2, col=GOLD)
    d.ellipse((W / 2 - 120, 800, W / 2 + 120, 1040), fill=FIRE)
    T.tag(im, (W / 2, 430), "ÇEVREDEKİ ORMANLAR YIKILDI", bg=FIRE, size=34)
    return im

def sc_trees(t, a, b):
    im = K.bg((24, 32, 24), (36, 48, 32)); d = ImageDraw.Draw(im)
    cx, cy = W / 2, 940
    for i in range(16):
        ang = i * math.pi * 2 / 16
        d.line([(cx + math.cos(ang) * 90, cy + math.sin(ang) * 90), (cx + math.cos(ang) * 340, cy + math.sin(ang) * 340)], fill=(122, 92, 58), width=14)
    d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), fill=FIRE)
    T.tag(im, (W / 2, 430), "AĞAÇLAR MERKEZDEN DIŞARI DEVRİLDİ", bg=GOLD, size=30)
    return im

def sc_far(t, a, b):
    im = K.bg((20, 28, 40), (32, 42, 56))
    Q.waves_ring(im, W / 2, 940, ((t - a) % 1.4) / 1.4, col=(142, 198, 232))
    T.tag(im, (W / 2, 430), "YÜZLERCE KİLOMETRE UZAKTAN HİSSEDİLDİ", bg=RU, size=30)
    return im

def sc_no_crater(t, a, b):
    im = K.bg((26, 30, 38), (44, 48, 56)); d = ImageDraw.Draw(im)
    d.rectangle((140, 980, W - 140, 1280), fill=(96, 84, 66), outline=(146, 132, 112), width=6)
    T.year_card(im, W / 2, 580, "YOK", "BÜYÜK BİR ÇARPMA KRATERİ BULUNAMADI", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_airburst(t, a, b):
    im = K.bg((24, 34, 52), (48, 56, 72)); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 90, 740, W / 2 + 90, 920), fill=GOLD, outline=FIRE, width=10)
    d.line([(W / 2, 920), (W / 2, 1200)], fill=FIRE, width=6)
    d.rectangle((0, 1200, W, H), fill=(48, 72, 42))
    T.tag(im, (W / 2, 430), "ATMOSFERDE HAVADAN PARÇALANDI", bg=FIRE, size=32)
    return im

def sc_1927(t, a, b):
    im = K.bg((34, 44, 34), (58, 68, 52))
    Q.cball(im, 320, 1240, 96, "su", look=0.4, t=t)
    Q.person(im, 680, 1360, 0.88, (76, 84, 62), head=None, arm=0.5)
    T.year_card(im, W / 2, 520, "1927", "İLK BİLİMSEL ARAŞTIRMA EKİBİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im = K.bg((32, 18, 18), (68, 32, 24))
    K.big_text(im, (W / 2, 510), "TUNGUSKA 1908", size=92, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "KÜÇÜK GÖK CİSMİ · DEV YIKIM", bg=FIRE, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1908), (2, sc_fireball), (3, sc_blast), (4, sc_trees),
        (5, sc_far), (6, sc_no_crater), (7, sc_airburst), (8, sc_1927), (9, sc_end)]
heads = {0: ("1908", "Tunguska", "SİBİRYA"), 3: ("PATLAMA", "Devrilen Orman", "ETKİ"),
         6: ("GİZEM", "Krater Yok", "ATMOSFER"), 8: ("1927", "İlk Keşif", "BİLİM"),
         9: ("1908", "Tunguska", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 113, fc=540), 0.16); m.bed(K.drone(dur, 58), 0.1)
    m.add(ep.s(3), K.boom(1.3, 113, 42), 0.28)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
