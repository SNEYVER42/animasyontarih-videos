"""Bağdat Beytü'l-Hikme ve Kâğıt Devrimi (8.-9. yy) — Semerkant→Bağdat→Endülüs haritası, çeviri ve astronomi."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s95_beytulhikme")
TEAL, GOLD, ACC, DARK = (32, 118, 126), (222, 182, 74), (168, 56, 44), (24, 34, 48)
BAG, SEM, END, ITA = (44.36, 33.31), (66.96, 39.65), (-4.78, 37.88), (12.48, 41.90)
MAP = T.color_map(-20, 86, -12, 84, 24, seed=95, kx=0.78)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(SEM), P(BAG)], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, w=22)
        Q.marker(im, P(SEM), a + 0.1, t, col=GOLD, r=15)
        Q.marker(im, P(BAG), a + 0.3, t, col=TEAL, r=18)
        T.tag(im, tuple(P(SEM) + (0, -64)), "SEMERKANT", bg=GOLD, size=24)
        T.tag(im, tuple(P(BAG) + (0, 64)), "BAĞDAT", bg=TEAL, size=24)
        T.tag(im, (W / 2, 430), "KÂĞIT VE ÇEVİRİ SEFERBERLİĞİ", bg=TEAL, size=34)
    return mp(t, [(a, 56, 36, 34), (b, 54, 36, 30)], ex)

def sc_baghdad(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(BAG), a + 0.1, t, col=TEAL, r=18)
        T.tag(im, tuple(P(BAG) + (0, -70)), "BAĞDAT · 8. YÜZYIL", bg=TEAL, size=28)
        T.year_card(im, W / 2, 520, "8.-9. YY", "TİCARET YOLLARININ KESİŞİMİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 44.5, 33.4, 24), (b, 44.4, 33.3, 18)], ex)

def sc_paper(t, a, b):
    im = K.bg((28, 34, 46), (48, 44, 38))
    Q.vs_card(im, "DERİ", "KÂĞIT", (166, 98, 62), GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="PAHALI PARŞÖMEN", rsub="YAYGIN VE UCUZ", size=104)
    T.tag(im, (W / 2, 450), "KÂĞIT ATÖLYELERİ BİLGİYİ YAYDI", bg=TEAL, size=34)
    return im

def sc_house(t, a, b):
    im, d = Q.room(wall=(224, 206, 170), floor=(124, 92, 58))
    for x in (200, 540, 880):
        d.arc((x - 110, 580, x + 110, 860), 180, 360, fill=TEAL, width=16)
    Q.person(im, 320, 1410, 0.88, TEAL, head="turban", beard=(52, 42, 32), look=1, arm=0.4)
    Q.person(im, 760, 1410, 0.88, GOLD, head="turban", beard=(42, 34, 26), look=-1, arm=0.4)
    T.tag(im, (W / 2, 440), "BEYTÜ'L-HİKME · ÇEVİRİ MERKEZİ", bg=TEAL, size=34)
    return im

def sc_algebra(t, a, b):
    im = K.bg((24, 36, 52), (16, 24, 36)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((140, 620, W - 140, 1220), radius=18, fill=(38, 52, 72), outline=GOLD, width=6)
    d.text((W / 2, 820), "a x + b = c", font=T.font("serif_i", 104), fill=GOLD, anchor="mm")
    d.text((W / 2, 1020), "CEBİR VE HESAPLAMA", font=T.font("sans_b", 40), fill=(246, 238, 214), anchor="mm")
    T.tag(im, (W / 2, 430), "MATEMATİKTE YENİ BİR DÜZEY", bg=TEAL, size=34)
    return im

def sc_astro(t, a, b):
    im = K.bg((12, 20, 38), (22, 36, 62)); d = ImageDraw.Draw(im)
    K.stars(im, a=0.85, seed=95, ymax=1280); K.moon(im, 820, 420, 58)
    cx, cy, r = W / 2, 980, 220
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GOLD, width=10)
    d.line([(cx - r, cy), (cx + r, cy)], fill=GOLD, width=4)
    d.line([(cx, cy - r), (cx, cy + r)], fill=GOLD, width=4)
    d.line([(cx, cy), (cx + 150, cy - 120)], fill=(252, 220, 102), width=8)
    T.tag(im, (W / 2, 430), "YILDIZ KATALOGLARI VE GÖZLEMEVİ", bg=GOLD, size=32)
    return im

def sc_medicine(t, a, b):
    im, d = Q.room(wall=(228, 216, 192), floor=(132, 98, 66))
    d.rounded_rectangle((280, 660, 800, 1220), radius=18, fill=(244, 236, 214), outline=TEAL, width=6)
    d.text((W / 2, 820), "TIP ŞERHLERİ", font=T.font("serif_b", 46), fill=TEAL, anchor="mm")
    d.rectangle((490, 920, 590, 1100), fill=ACC)
    d.rectangle((440, 960, 640, 1060), fill=ACC)
    T.tag(im, (W / 2, 430), "HASTANELERLE PRATİK BAĞ", bg=ACC, size=34)
    return im

def sc_notes(t, a, b):
    im = K.bg((42, 34, 26), (68, 54, 40)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((160, 620, W - 160, 1260), radius=16, fill=(238, 226, 194), outline=(120, 96, 66), width=5)
    for y in range(720, 1180, 68):
        d.line([(210, y), (740, y)], fill=(68, 54, 38), width=6)
        d.line([(770, y), (880, y)], fill=ACC, width=5)
    T.tag(im, (W / 2, 430), "ELEŞTİREL NOTLARLA SINANAN BİLGİ", bg=TEAL, size=32)
    return im

def sc_west(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(BAG), P(END)], u, col=GOLD, w=18)
        T.arrow(im, [P(BAG), P(ITA)], u, col=TEAL, w=18)
        T.tag(im, tuple(P(BAG) + (0, 64)), "BAĞDAT", bg=TEAL, size=24)
        T.tag(im, tuple(P(END) + (0, -64)), "ENDÜLÜS", bg=GOLD, size=24)
        T.tag(im, tuple(P(ITA) + (0, -64)), "İTALYA", bg=TEAL, size=24)
        T.tag(im, (W / 2, 440), "AVRUPA'YA UZANAN BİLİM ROTASI", bg=TEAL, size=32)
    return mp(t, [(a, 24, 36, 64), (b, 18, 37, 60)], ex)

def sc_end(t, a, b):
    im = K.bg((16, 26, 42), (32, 54, 72)); K.stars(im, a=0.7, seed=95, ymax=1350)
    K.big_text(im, (W / 2, 510), "BEYTÜ'L-HİKME", size=92, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "BAĞDAT · 8.-9. YÜZYIL MİRASI", bg=TEAL, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_baghdad), (2, sc_paper), (3, sc_house), (4, sc_algebra),
        (5, sc_astro), (6, sc_medicine), (7, sc_notes), (8, sc_west), (9, sc_end)]
heads = {0: ("8.-9. YY", "Beytü'l-Hikme", "BAĞDAT"), 2: ("KÂĞIT", "Devrim", "SEMERKANT"),
         4: ("BİLİM", "Cebir ve Yıldızlar", "BAĞDAT"), 7: ("YÖNTEM", "Eleştirel Not", "ÇEVİRİ"),
         8: ("MİRAS", "Avrupa'ya Rota", "ENDÜLÜS"), 9: ("8.-9. YY", "Beytü'l-Hikme", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 78), 0.1); m.bed(K.wind(dur, 95, fc=410), 0.08)
    m.add(ep.s(4), K.hit(95, 240, 0.25), 0.14)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
