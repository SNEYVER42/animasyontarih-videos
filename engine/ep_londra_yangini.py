"""Londra Büyük Yangını ve Sigorta (1666) — Pudding Lane, 100.000+ evsiz, taş/tuğla, ilk yangın sigortası."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s104_londra_yangini")
FIRE, GOLD, UK, DARK = (212, 68, 34), (246, 194, 58), (24, 52, 126), (34, 30, 30)
LON = (-0.12, 51.51)
MAP = T.color_map(-14, 18, 38, 66, 36, seed=104, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def burning_street(t):
    im = K.bg((42, 22, 18), (98, 42, 24)); d = ImageDraw.Draw(im)
    for i in range(5):
        hx = 70 + i * 200; h = 320 + (i % 2) * 80
        d.rectangle((hx, 1260 - h, hx + 165, 1260), fill=(76, 52, 38), outline=(42, 28, 20), width=4)
        fl = 60 + math.sin(t * 7 + i) * 26
        d.polygon([(hx + 25, 1260 - h), (hx + 82, 1260 - h - fl - 60), (hx + 140, 1260 - h)], fill=FIRE)
        d.polygon([(hx + 48, 1260 - h), (hx + 82, 1260 - h - fl), (hx + 116, 1260 - h)], fill=GOLD)
    return im, d

def sc_hook(t, a, b):
    im, d = burning_street(t)
    T.tag(im, (W / 2, 430), "FIRIN KIVILCIMI SİGORTAYI DOĞURDU", bg=FIRE, size=32)
    return im

def sc_1666(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(LON)[0]) - 20, int(P(LON)[1]) - 150, "uk", s=0.95, t=t)
        Q.marker(im, P(LON), a + 0.1, t, col=FIRE, r=18)
        T.tag(im, tuple(P(LON) + (0, 68)), "LONDRA · PUDDİNG LANE", bg=FIRE, size=24)
        T.year_card(im, W / 2, 520, "1666", "BÜYÜK LONDRA YANGINI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -0.1, 51.5, 16), (b, -0.1, 51.5, 11)], ex)

def sc_spread(t, a, b):
    im, d = burning_street(t)
    T.tag(im, (W / 2, 430), "LONCA BİNALARI VE KATEDRAL YANDI", bg=FIRE, size=32)
    return im

def sc_homeless(t, a, b):
    im = K.bg((28, 24, 24), (58, 36, 30))
    T.year_card(im, W / 2, 620, "100.000+", "EVSİZ KALAN LONDRA SAKİNİ", ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 960), "ON BİNLERCE YAPI YIKILDI", bg=FIRE, size=34)
    return im

def sc_deaths(t, a, b):
    im = K.bg((26, 26, 32), (44, 38, 38)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 620, W - 170, 1220), radius=16, fill=(238, 228, 204), outline=GOLD, width=5)
    d.text((W / 2, 820), "RESMİ KAYIT: DÜŞÜK", font=T.font("serif_b", 44), fill=DARK, anchor="mm")
    d.text((W / 2, 980), "KAYIT DIŞI KAYIPLAR MUHTEMEL", font=T.font("sans_b", 30), fill=FIRE, anchor="mm")
    T.tag(im, (W / 2, 430), "EKSİK SAYIM İHTİMALİ YÜKSEK", bg=DARK, size=34)
    return im

def sc_brick(t, a, b):
    im = K.bg((24, 30, 42), (38, 46, 58))
    Q.vs_card(im, "AHŞAP", "TUĞLA", FIRE, (92, 138, 178), a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ESKİ DÜZEN", rsub="YENİ İMAR KURALI", size=96)
    T.tag(im, (W / 2, 440), "TAŞ VE TUĞLA ZORUNLU KILINDI", bg=UK, size=34)
    return im

def sc_policy(t, a, b):
    im = K.bg((24, 34, 48), (16, 22, 34)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((180, 620, W - 180, 1240), radius=18, fill=(246, 238, 214), outline=GOLD, width=6)
    d.text((W / 2, 760), "YANGIN SİGORTASI", font=T.font("serif_b", 44), fill=UK, anchor="mm")
    d.text((W / 2, 880), "İLK POLİÇELER SATILDI", font=T.font("sans_b", 30), fill=FIRE, anchor="mm")
    for y in range(980, 1180, 56): d.line([(240, y), (840, y)], fill=(120, 108, 92), width=4)
    T.tag(im, (W / 2, 430), "YENİDEN KURULAN MAHALLELER", bg=UK, size=34)
    return im

def sc_plaque(t, a, b):
    im, d = Q.room(wall=(168, 98, 74), floor=(88, 66, 48))
    d.ellipse((W / 2 - 170, 740, W / 2 + 170, 1080), fill=GOLD, outline=(112, 82, 34), width=12)
    d.text((W / 2, 910), "SİGORTALI", font=T.font("sans_b", 40), fill=DARK, anchor="mm")
    T.tag(im, (W / 2, 430), "METAL PLAKA: MÜDAHALE ÖNCELİĞİ", bg=FIRE, size=32)
    return im

def sc_math(t, a, b):
    im = K.bg((20, 28, 42), (32, 42, 58))
    Q.chart(im, (170, 620, 910, 1220), [0.2, 0.38, 0.55, 0.74, 0.9], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, label="RİSKİN PAYLAŞILMASI · SİGORTA SEKTÖRÜ", ylab=("1666", "MODERN"))
    return im

def sc_end(t, a, b):
    im = K.bg((24, 24, 34), (48, 30, 26))
    K.big_text(im, (W / 2, 510), "LONDRA 1666", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "FELAKETTEN DOĞAN FİNANS KURUMU", bg=FIRE, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1666), (2, sc_spread), (3, sc_homeless), (4, sc_deaths),
        (5, sc_brick), (6, sc_policy), (7, sc_plaque), (8, sc_math), (9, sc_end)]
heads = {0: ("1666", "Londra Yangını", "İNGİLTERE"), 3: ("YIKIM", "100.000+ Evsiz", "LONDRA"),
         5: ("İMAR", "Taş ve Tuğla", "REFORM"), 6: ("SİGORTA", "İlk Poliçe", "FİNANS"),
         9: ("1666", "Londra", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.crackle(dur, 104), 0.12); m.bed(K.wind(dur, 104, fc=540), 0.12)
    m.add(ep.s(0) + 0.2, K.boom(0.8, 104, 60), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
