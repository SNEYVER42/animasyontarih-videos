"""Nantes Fermanı'nın İptali ve Huguenot Göçü (1685) — XIV. Louis, göç okları, zanaat ve sermaye kaybı."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s105_nantes")
FR, UK, DE, NL, GOLD = (32, 68, 162), (24, 52, 126), (56, 56, 62), (206, 98, 34), (222, 180, 68)
PAR, LON, BER, AMS = (2.35, 48.86), (-0.12, 51.51), (13.4, 52.52), (4.9, 52.37)
MAP = T.color_map(-20, 32, 24, 72, 32, seed=105, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im, d = Q.room(wall=(224, 208, 174), floor=(118, 86, 54))
    Q.flag(im, 200, 620, "fr", s=0.95, t=t)
    d.rounded_rectangle((330, 760, 750, 1200), radius=14, fill=(244, 236, 214), outline=GOLD, width=5)
    d.ellipse((610, 1060, 690, 1140), fill=(186, 36, 40))
    T.tag(im, (W / 2, 430), "TEK İMZA · RAKİPLERE HEDİYE ATÖLYELER", bg=FR, size=30)
    return im

def sc_1685(t, a, b):
    im, d = Q.room(wall=(218, 198, 166), floor=(118, 84, 52))
    Q.person(im, 540, 1430, 1.05, FR, head="crown", arm=0.6)
    T.year_card(im, W / 2, 520, "1685", "XIV. LOUIS · NANTES FERMANI İPTALİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_rights(t, a, b):
    im = K.bg((34, 30, 36), (54, 42, 48)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 640, W - 170, 1220), radius=16, fill=(238, 228, 206), outline=(186, 44, 42), width=6)
    d.text((W / 2, 860), "İBADET VE YURTTAŞLIK", font=T.font("serif_b", 40), fill=(42, 36, 34), anchor="mm")
    d.line([(240, 740), (840, 1120)], fill=(186, 44, 42), width=14)
    d.line([(840, 740), (240, 1120)], fill=(186, 44, 42), width=14)
    T.tag(im, (W / 2, 430), "PROTESTAN TEBAA HAKLARINI KAYBETTİ", bg=(186, 44, 42), size=30)
    return im

def sc_night(t, a, b):
    im = K.bg((14, 22, 40), (28, 38, 62)); K.stars(im, a=0.75, seed=105, ymax=1000); K.moon(im, 820, 360, 56)
    u = ease(prog(t, a + 0.1, b - 0.1))
    for i in range(4): Q.person(im, 160 + i * 160 + u * 220, 1380, 0.72, (72, 76, 92), head=None, look=1)
    T.tag(im, (W / 2, 440), "YÜZ BİNLERCE İNSAN GECE SINIRI AŞTI", bg=FR, size=32)
    return im

def sc_arrows(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.1, b - 0.1))
        for dst, col in ((LON, UK), (BER, DE), (AMS, NL), ((-14, 44), GOLD)):
            T.arrow(im, [P(PAR), P(dst)], u, col=col, w=16)
        T.tag(im, tuple(P(PAR) + (0, 62)), "FRANSA", bg=FR, size=24)
        T.tag(im, tuple(P(LON) + (0, -56)), "İNGİLTERE", bg=UK, size=22)
        T.tag(im, tuple(P(BER) + (0, -56)), "PRUSYA", bg=DE, size=22)
        T.tag(im, (W / 2, 430), "İNGİLTERE · PRUSYA · HOLLANDA · AMERİKA", bg=FR, size=28)
    return mp(t, [(a, 4, 49, 34), (b, 4, 49, 32)], ex)

def sc_skills(t, a, b):
    im = K.bg((38, 34, 30), (68, 56, 44)); d = ImageDraw.Draw(im)
    for i, nm in enumerate(("DOKUMA", "SAATÇİLİK", "ZANAAT")):
        cx = 220 + i * 320
        d.rounded_rectangle((cx - 125, 760, cx + 125, 1120), radius=16, fill=(52, 62, 78), outline=GOLD, width=5)
        d.text((cx, 940), nm, font=T.font("sans_b", 32), fill=GOLD, anchor="mm")
    T.tag(im, (W / 2, 430), "BAVULLARDA USTALIK VE BİLGİ VARDI", bg=GOLD, size=32)
    return im

def sc_shift(t, a, b):
    im = K.bg((24, 30, 42), (38, 46, 58))
    Q.vs_card(im, "FRANSA", "KOMŞULAR", (186, 48, 42), (48, 152, 96), a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ZAYIFLAYAN DAMAR", rsub="CANLANAN LİMANLAR", size=82)
    return im

def sc_coalition(t, a, b):
    im = K.bg((22, 30, 44), (36, 42, 56))
    for i, fl in enumerate(("uk", "nl", "de")):
        Q.cball(im, 260 + i * 280, 960, 108, fl, look=0.0, t=t + i)
    T.tag(im, (W / 2, 440), "DIŞ POLİTİKADA YENİ KOALİSYONLAR", bg=FR, size=32)
    return im

def sc_cost(t, a, b):
    im = K.bg((28, 28, 36), (48, 38, 42))
    Q.chart(im, (170, 620, 910, 1220), [0.88, 0.72, 0.56, 0.42, 0.34], ease(prog(t, a + 0.1, b - 0.1)), col=(186, 48, 42), label="FRANSA ÜRETİM KAYBI", ylab=("1685", "SONRASI"))
    return im

def sc_end(t, a, b):
    im = K.bg((20, 28, 44), (32, 44, 62))
    K.big_text(im, (W / 2, 510), "1685 GÖÇÜ", size=108, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "SERMAYE İLE İNANCIN YOL AYRIMI", bg=FR, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1685), (2, sc_rights), (3, sc_night), (4, sc_arrows),
        (5, sc_skills), (6, sc_shift), (7, sc_coalition), (8, sc_cost), (9, sc_end)]
heads = {0: ("1685", "Nantes Fermanı", "FRANSA"), 4: ("GÖÇ", "Avrupa ve Amerika", "HUGUENOT"),
         5: ("EKONOMİ", "Zanaat Kaybı", "USTALIK"), 7: ("DİPLOMASİ", "Yeni Koalisyon", "AVRUPA"),
         9: ("1685", "Huguenot Göçü", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 70), 0.1); m.bed(K.wind(dur, 105, fc=440), 0.1)
    m.add(ep.s(2), K.hit(105, 130, 0.3), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
