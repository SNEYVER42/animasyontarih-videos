"""Alman Hiperenflasyonu (1923) — Weimar bayrağı, para basımı, üstel grafik, günde iki kez maaş, Rentenmark."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s124_hiperenflasyon")
RED, GOLD, DARK, GREEN = (206, 38, 40), (222, 180, 68), (34, 34, 42), (38, 134, 74)

def sc_hook(t, a, b):
    im = K.bg((34, 24, 24), (62, 34, 32))
    Q.cball(im, W / 2, 1080, 118, "de_w", look=0.0, scared=True, t=t)
    Q.sweat(im, W / 2 + 76, 984, 1.0, 0.9)
    T.year_card(im, W / 2, 520, "1923", "PARA ANINDA ERİYOR", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_crisis(t, a, b):
    im = K.bg((26, 30, 42), (44, 48, 64))
    Q.flag(im, 460, 640, "de_w", s=1.4, t=t)
    T.tag(im, (W / 2, 430), "WEİMAR ALMANYASI · 1923", bg=RED, size=36)
    T.tag(im, (W / 2, 1180), "TARİHİN EN SERT HİPERENFLASYONU", bg=DARK, size=30)
    return im

def sc_debt(t, a, b):
    im = K.bg((28, 30, 40), (48, 38, 40)); d = ImageDraw.Draw(im)
    for i, (lbl, yy, w_) in enumerate((("SAVAŞ BORCU", 700, 620), ("TAZMİNATLAR", 900, 720), ("BÜTÇE AÇIĞI", 1100, 680))):
        u = ease(prog(t, a + 0.1 + i * 0.2, a + 0.5 + i * 0.2))
        d.rectangle((180, yy, 180 + w_ * u, yy + 96), fill=RED)
        d.text((210, yy + 48), lbl, font=T.font("sans_b", 34), fill=(250, 244, 232), anchor="lm")
    T.tag(im, (W / 2, 430), "EKONOMİYİ KİLİTLEYEN YÜKLER", bg=DARK, size=34)
    return im

def sc_print(t, a, b):
    im = K.bg((38, 34, 28), (64, 52, 40)); d = ImageDraw.Draw(im)
    d.rectangle((220, 720, 860, 1020), fill=(76, 78, 86), outline=(42, 42, 48), width=6)
    for i in range(8):
        y_ = 1040 + ((t * 260 + i * 70) % 420)
        d.rectangle((360 + (i % 3) * 80, y_, 520 + (i % 3) * 80, y_ + 46), fill=(198, 214, 178), outline=(72, 88, 62), width=3)
    T.tag(im, (W / 2, 430), "MATBAALAR DURMAKSIZIN PARA BASTI", bg=RED, size=30)
    return im

def sc_twice(t, a, b):
    im, d = Q.room(wall=(206, 194, 172), floor=(108, 82, 56))
    Q.person(im, 320, 1430, 0.96, (72, 82, 98), arm=0.5)
    Q.person(im, 760, 1430, 0.96, (108, 84, 62), arm=0.2)
    Q.counter(im, (W / 2, 540), "GÜNDE 2X", "ÜCRET ÖDEMESİ", ease(prog(t, a + 0.1, a + 0.45)), size=104)
    return im

def sc_chart(t, a, b):
    im = K.bg((24, 26, 36), (44, 30, 32))
    Q.chart(im, (170, 680, W - 170, 1280), [0.02, 0.04, 0.08, 0.16, 0.35, 0.72, 0.99], ease(prog(t, a + 0.1, b - 0.1)), col=RED, label="FİYAT ARTIŞ EĞRİSİ (1923)", ylab=("SABAH", "AKŞAM"))
    return im

def sc_savings(t, a, b):
    im = K.bg((34, 26, 26), (56, 36, 34))
    Q.vs_card(im, "ÖMÜR", "0", GOLD, RED, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="YILLARIN BİRİKİMİ", rsub="ALIM GÜCÜ", size=110)
    T.tag(im, (W / 2, 430), "ORTA SINIF VE EMEKLİLER ERİDİ", bg=RED, size=32)
    return im

def sc_policy(t, a, b):
    im = K.bg((24, 30, 42), (44, 48, 60))
    Q.vs_card(im, "DIŞ", "İÇ", RED, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="TAZMİNAT BASKISI", rsub="KONTROLSÜZ BASIM", size=120)
    T.tag(im, (W / 2, 430), "YANGINI BÜYÜTEN İKİ SEBEP", bg=DARK, size=34)
    return im

def sc_rentenmark(t, a, b):
    im = K.bg((22, 38, 30), (34, 62, 46))
    T.year_card(im, W / 2, 540, "KAS 1923", "RENTENMARK ÇIKARILDI", ease(prog(t, a + 0.1, a + 0.45)))
    Q.vs_card(im, "1 TRİL.", "1", RED, GREEN, a=ease(prog(t, a + 0.25, a + 0.6)), y=960, lsub="ESKİ KÂĞIT MARK", rsub="RENTENMARK", size=92)
    return im

def sc_end(t, a, b):
    im = K.bg((28, 24, 28), (54, 30, 32))
    Q.cball(im, W / 2, 1080, 118, "de_w", look=0.0, t=t)
    K.big_text(im, (W / 2, 500), "1923 KRİZİ", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "DEMOKRASİNİN ZEMİNİ SARSILDI", bg=RED, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_crisis), (2, sc_debt), (3, sc_print), (4, sc_twice),
        (5, sc_chart), (6, sc_savings), (7, sc_policy), (8, sc_rentenmark), (9, sc_end)]
heads = {0: ("1923", "Hiperenflasyon", "ALMANYA"), 5: ("GRAFİK", "Fiyat Patlaması", "MARK"),
         8: ("KASIM", "Rentenmark", "REFORM"), 9: ("1923", "Hiperenflasyon", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 60), 0.1); m.bed(K.wind(dur, 118, fc=500), 0.06)
    m.add(ep.s(5), K.hit(90, 120, 0.35), 0.2)
    m.add(ep.s(8), K.hit(135, 165, 0.3), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
