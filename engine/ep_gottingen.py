"""Göttingen Manifestosu (1957) — Batı Almanya (de countryball), 18 fizikçi, nükleer silah tartışması."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s116_gottingen")
DE, RED, GOLD, BLUE = (48, 48, 54), (192, 42, 42), (222, 180, 68), (42, 108, 168)
GOT = (9.93, 51.54)
MAP = T.color_map(-14, 34, 24, 74, 30, seed=116, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((24, 30, 42), (38, 44, 58))
    T.year_card(im, W / 2, 540, "18", "BİLİM İNSANI · TEK BİLDİRİ", ease(prog(t, a + 0.1, a + 0.45)))
    Q.cball(im, W / 2, 1080, 122, "de", look=0.0, t=t)
    return im

def sc_1957(t, a, b):
    def ex(im, P, t):
        Q.cball(im, int(P(GOT)[0]), int(P(GOT)[1]), 84, "de", look=0.0, t=t)
        T.year_card(im, W / 2, 520, "1957", "BATI ALMANYA · NÜKLEER TARTIŞMA", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 10, 51.5, 22), (b, 10, 51.5, 16)], ex)

def sc_coldwar(t, a, b):
    im = K.bg((22, 28, 42), (36, 40, 56))
    Q.cball(im, 280, 1040, 114, "us", look=0.5, t=t)
    Q.cball(im, 800, 1040, 114, "su", look=-0.5, t=t + 1)
    T.tag(im, (W / 2, 430), "SOĞUK SAVAŞ GERİLİMİ YÜKSELİYORDU", bg=RED, size=30)
    return im

def sc_manifesto(t, a, b):
    im = K.bg((38, 34, 30), (68, 54, 42)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 620, W - 170, 1240), radius=16, fill=(244, 236, 214), outline=GOLD, width=6)
    d.text((W / 2, 760), "GÖTTİNGEN", font=T.font("serif_b", 52), fill=DE, anchor="mm")
    d.text((W / 2, 860), "MANİFESTOSU", font=T.font("serif_b", 48), fill=RED, anchor="mm")
    for y in range(960, 1160, 52): d.line([(230, y), (850, y)], fill=(120, 108, 92), width=5)
    T.tag(im, (W / 2, 430), "18 FİZİKÇİ ORTAK İMZA ATTI", bg=BLUE, size=34)
    return im

def sc_no_nuke(t, a, b):
    im = K.bg((30, 26, 30), (54, 32, 34)); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 150, 740, W / 2 + 150, 1040), fill=GOLD, outline=RED, width=10)
    d.line([(W / 2 - 110, 780), (W / 2 + 110, 1000)], fill=RED, width=20)
    d.line([(W / 2 + 110, 780), (W / 2 - 110, 1000)], fill=RED, width=20)
    T.tag(im, (W / 2, 430), "NÜKLEER SİLAH DESTEĞİ YOK", bg=RED, size=34)
    return im

def sc_press(t, a, b):
    im = K.bg((224, 212, 184), (178, 154, 122)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 640, W - 170, 1200), radius=14, fill=(246, 240, 224), outline=DE, width=6)
    d.text((W / 2, 780), "BASIN MANŞETLERİ", font=T.font("serif_b", 44), fill=DE, anchor="mm")
    d.text((W / 2, 920), "HÜKÜMET VE BİLİM KARŞI KARŞIYA", font=T.font("sans_b", 30), fill=RED, anchor="mm")
    T.tag(im, (W / 2, 430), "KAMUOYUNDA BÜYÜK TARTIŞMA", bg=DE, size=34)
    return im

def sc_budget(t, a, b):
    im = K.bg((20, 28, 42), (32, 42, 56))
    Q.vs_card(im, "BÜTÇE", "SINIR", RED, BLUE, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ASKERİ PLAN", rsub="KAMUOYU VİCDANI", size=96)
    return im

def sc_refuse(t, a, b):
    im, d = Q.room(wall=(224, 216, 198), floor=(118, 92, 62))
    for i in range(3): Q.person(im, 250 + i * 290, 1410, 0.88, BLUE, head=None, arm=0.5)
    T.tag(im, (W / 2, 430), "EMİRLE ÇALIŞAN PARÇA OLMAYI REDDETTİ", bg=BLUE, size=30)
    return im

def sc_diplomacy(t, a, b):
    im = K.bg((22, 30, 44), (34, 46, 62))
    Q.vs_card(im, "BİLİM", "SİYASET", BLUE, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="GÜÇ SINIRLAMASI", rsub="DİPLOMASİ", size=96)
    return im

def sc_end(t, a, b):
    im = K.bg((20, 28, 42), (34, 46, 64))
    K.big_text(im, (W / 2, 500), "GÖTTİNGEN", size=106, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "1957 · ATOM ÇAĞINDA VİCDAN", bg=BLUE, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1957), (2, sc_coldwar), (3, sc_manifesto), (4, sc_no_nuke),
        (5, sc_press), (6, sc_budget), (7, sc_refuse), (8, sc_diplomacy), (9, sc_end)]
heads = {0: ("1957", "Göttingen Manifestosu", "ALMANYA"), 3: ("BİLDİRİ", "18 Fizikçi", "İMZA"),
         5: ("TARTIŞMA", "Basın ve Hükümet", "KAMUOYU"), 8: ("ETKİ", "Bilim vs Siyaset", "VİCDAN"),
         9: ("1957", "Göttingen", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 66), 0.1); m.bed(K.wind(dur, 116, fc=410), 0.08)
    m.add(ep.s(3), K.hit(116, 180, 0.25), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
