"""Kristal Saray (1851) — Cam-demir dev yapı, 5 ay inşaat, 92.000 m², 6 milyon ziyaretçi, 1936 yangını."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s109_kristal_saray")
UK, GLASS, GOLD, FIRE = (24, 52, 126), (168, 214, 236), (222, 180, 68), (212, 68, 34)
LON = (-0.12, 51.51)
MAP = T.color_map(-14, 18, 38, 66, 36, seed=109, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def palace(d, cx, by, s=1.0, fire=0.0):
    w, h = 760 * s, 260 * s
    col = GLASS if fire < 0.2 else (int(GLASS[0] * (1 - fire) + FIRE[0] * fire), int(GLASS[1] * (1 - fire) + FIRE[1] * fire), int(GLASS[2] * (1 - fire) + FIRE[2] * fire))
    d.rectangle((cx - w / 2, by - h, cx + w / 2, by), fill=col, outline=(62, 74, 88), width=5)
    d.pieslice((cx - 180 * s, by - h - 140 * s, cx + 180 * s, by - h + 140 * s), 180, 360, fill=col, outline=(62, 74, 88), width=5)
    for x in range(int(cx - w / 2 + 60 * s), int(cx + w / 2), int(75 * s)):
        d.line([(x, by - h), (x, by)], fill=(78, 92, 108), width=3)

def sc_hook(t, a, b):
    im = K.bg((142, 188, 226), (232, 222, 198)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1240, W, H), fill=(104, 138, 78))
    palace(d, W / 2, 1240, 1.0)
    T.year_card(im, W / 2, 500, "5 AY", "5.000 İŞÇİ · CAM VE DEMİR SARAY", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.cball(im, int(P(LON)[0]), int(P(LON)[1]), 82, "uk", look=0.0, t=t)
        T.year_card(im, W / 2, 520, "1851", "LONDRA BÜYÜK SERGİSİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -0.1, 51.5, 16), (b, -0.1, 51.5, 12)], ex)

def sc_paxton(t, a, b):
    im, d = Q.room(wall=(224, 210, 178), floor=(118, 86, 54))
    Q.flag(im, 200, 620, "uk", s=0.95, t=t)
    Q.person(im, 540, 1430, 1.0, UK, head=None, arm=0.6)
    T.tag(im, (W / 2, 430), "TASARIM: JOSEPH PAXTON", bg=UK, size=34)
    return im

def sc_modular(t, a, b):
    im = K.bg((26, 36, 48), (18, 24, 36)); d = ImageDraw.Draw(im)
    for i in range(6):
        rx = 160 + (i % 3) * 260; ry = 700 + (i // 3) * 260
        d.rectangle((rx, ry, rx + 210, ry + 190), fill=GLASS, outline=GOLD, width=6)
        d.line([(rx + 105, ry), (rx + 105, ry + 190)], fill=(58, 72, 88), width=4)
    T.tag(im, (W / 2, 430), "MODÜLER DEMİR VE CAM PANELLER", bg=UK, size=32)
    return im

def sc_area(t, a, b):
    im = K.bg((24, 34, 48), (16, 22, 34)); d = ImageDraw.Draw(im)
    T.year_card(im, W / 2, 560, "92.000", "METREKARE SERGİ ALANI", ease(prog(t, a + 0.1, a + 0.45)))
    palace(d, W / 2, 1280, 0.85)
    return im

def sc_world(t, a, b):
    im = K.bg((24, 32, 46), (38, 46, 62))
    for i, fl in enumerate(("uk", "fr", "de", "us")):
        Q.cball(im, 180 + i * 240, 980, 86, fl, look=0.0, t=t + i)
    T.tag(im, (W / 2, 430), "BİNLERCE ÜRÜN VE YENİLİK", bg=GOLD, size=34)
    return im

def sc_visitors(t, a, b):
    im = K.bg((20, 28, 42), (32, 42, 56))
    T.year_card(im, W / 2, 600, "~6 MN", "SERGİYİ ZİYARET EDEN KİŞİ", ease(prog(t, a + 0.1, a + 0.45)))
    Q.chart(im, (170, 860, 910, 1260), [0.2, 0.45, 0.72, 0.96], ease(prog(t, a + 0.15, b - 0.1)), col=GOLD, label="ZİYARETÇİ AKINI (1851)", ylab=("AÇILIŞ", "KAPANIŞ"))
    return im

def sc_move(t, a, b):
    im = K.bg((142, 188, 226), (232, 222, 198)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.rectangle((0, 1240, W, H), fill=(104, 138, 78))
    palace(d, 380 + u * 320, 1240, 0.65)
    T.tag(im, (W / 2, 430), "SÖKÜLDÜ VE SYDENHAM'A TAŞINDI", bg=UK, size=32)
    return im

def sc_1854(t, a, b):
    im = K.bg((138, 184, 222), (228, 218, 194)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1240, W, H), fill=(104, 138, 78))
    palace(d, W / 2, 1240, 0.95)
    T.year_card(im, W / 2, 520, "1854", "YENİ YERİNDE TEKRAR AÇILDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im = K.bg((42, 22, 18), (92, 38, 24)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    palace(d, W / 2, 1280, 0.9, fire=min(1.0, 0.4 + 0.6 * u))
    K.big_text(im, (W / 2, 490), "1936 YANGINI", size=96, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 630), "KRİSTAL SARAY TAMAMEN YOK OLDU", bg=FIRE, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_paxton), (3, sc_modular), (4, sc_area),
        (5, sc_world), (6, sc_visitors), (7, sc_move), (8, sc_1854), (9, sc_end)]
heads = {0: ("1851", "Kristal Saray", "LONDRA"), 3: ("MÜHENDİSLİK", "Modüler Cam", "PAXTON"),
         6: ("REKOR", "~6 Milyon Ziyaretçi", "SERGİ"), 7: ("1854", "Taşınma", "SYDENHAM"),
         9: ("1936", "Kristal Saray", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 74), 0.1); m.bed(K.crackle(dur, 109), 0.06)
    m.add(ep.s(9), K.boom(0.9, 109, 55), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
