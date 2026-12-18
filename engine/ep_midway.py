"""Midway Deniz Muharebesi (1942) — T2 Pasifik haritası + şifre çözme + büyük uçak gemileri."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s75_midway")
k = lambda f, i: Q.k(ep, f, i)
US, JP, GOLD = (30, 56, 130), (200, 30, 40), (220, 176, 60)
MID, HAW = (-177.37, 28.21), (-157.8, 21.3)
MAP = T.color_map(-180, -140, 12, 46, 36, seed=75, kx=0.92)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.sea_side(t, hz=920, sky=((126, 178, 214), (244, 224, 184)), water=((30, 114, 146), (16, 62, 92)))
    Q.carrier(im, 540, 1380, 820, flag_kind="us", t=t)
    Q.waves_ring(im, 540, 620, (t - a) * 0.6, col=(120, 210, 240), max_r=360)
    T.tag(im, (W / 2, 440), "ÇÖZÜLEN ŞİFRE PASİFİK'İ DEĞİŞTİRDİ", bg=US, size=32)
    return im

def sc_target(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(MID), a + 0.1, t, col=JP, r=18)
        T.tag(im, tuple(P(MID) + (0, -70)), "MIDWAY ADASI", bg=JP, size=30)
        T.year_card(im, W / 2, 540, "HAZİRAN", "1942 · PASİFİK", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -172, 26, 34), (b, -175, 28, 26)], ex)

def sc_hawaii(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(MID), P(HAW)], ease(prog(t, a + 0.15, b - 0.15)), col=JP, w=22)
        Q.marker(im, P(HAW), a, t, col=US, r=16); T.tag(im, tuple(P(HAW) + (0, -60)), "HAWAII", bg=US, size=30)
        T.tag(im, (W / 2, 460), "İKMAL HATLARI TEHDİT ALTINDA", bg=JP, size=34)
    return mp(t, [(a, -168, 24, 32), (b, -166, 24, 28)], ex)

def sc_code(t, a, b):
    im, d = Q.room(wall=(194, 198, 186), floor=(108, 82, 56))
    Q.person(im, 540, 1480, 1.0, US, head="navy", arm=0.6)
    T.card(im, (180, 460, W - 180, 740), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 560), "HEDEF: AF = MIDWAY", font=T.font("serif_b", 50), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 660), "PUSUYU KURACAK ZAMAN KAZANILDI", font=T.font("sans_b", 28), fill=GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_nimitz(t, a, b):
    im = K.sea_side(t, hz=900, sky=((136, 186, 222), (242, 222, 184)), water=((34, 122, 152), (16, 68, 98)))
    for j in range(3): Q.carrier(im, 200 + j * 320, 1220 + j * 150, 520, flag_kind="us", t=t + j)
    T.tag(im, (W / 2, 450), "AMİRAL NİMİTZ · 3 UÇAK GEMİSİ", bg=US, size=34)
    return im

def sc_4sunk(t, a, b):
    im = K.sea_side(t, hz=900, sky=((170, 140, 124), (242, 188, 134)), water=((30, 102, 132), (14, 54, 80)))
    sink = ease(prog(t, a + 0.2, b - 0.1))
    for j in range(4):
        Q.carrier(im, 200 + (j % 2) * 580, 1180 + (j // 2) * 240 + 60 * sink, 460, flag_kind="jpnavy", t=t + j, fire=1.0, tilt=0.22 * sink * (1 if j % 2 else -1), flip=True)
    Q.counter(im, (W / 2, 500), "4 GEMİ", "JAPON UÇAK GEMİLERİ BATTI", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_pilots(t, a, b):
    im = K.bg((38, 46, 58), (68, 78, 94))
    for j in range(4): Q.plane(im, 220 + j * 210, 1180 + (j % 2) * 140, 190, col=(170, 174, 180), ang=-18)
    T.tag(im, (W / 2, 480), "JAPON DENİZ HAVACILIĞI KIRILDI", bg=JP, size=32)
    return im

def sc_cancel(t, a, b):
    im = K.paper(base=(220, 204, 170))
    T.card(im, (180, 520, W - 180, 1140), 1.0, bg=(246, 238, 218), border=(120, 96, 60))
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 740), "İŞGAL PLANI", font=T.font("serif_b", 58), fill=(40, 34, 30), anchor="mm")
    dl.text((W / 2, 860), "İPTAL", font=T.font("sans_b", 96), fill=JP, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_balance(t, a, b):
    im = K.bg((28, 38, 54), (48, 66, 94))
    Q.vs_card(im, "ZAMANLAMA", "SAYI", US, JP, a=ease(prog(t, a + 0.1, a + 0.4)), y=660, lsub="İSTİHBARAT ÜSTÜNLÜĞÜ", rsub="KÂĞIT ÜSTÜ GÜÇ", size=78)
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=920, sky=((126, 178, 214), (242, 222, 184)), water=((34, 122, 152), (16, 68, 98)))
    Q.carrier(im, 540, 1380, 820, flag_kind="us", t=t)
    K.big_text(im, (W / 2, 520), "MİDWAY 1942", size=125, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "PASİFİK SAVAŞININ DÖNÜM NOKTASI", bg=US, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_target), (2, sc_hawaii), (3, sc_code), (4, sc_nimitz), (5, sc_4sunk), (6, sc_pilots), (7, sc_cancel), (8, sc_balance), (9, sc_end)]
heads = {0: ("3-6 HAZİRAN 1942", "Midway Muharebesi", "PASİFİK"), 3: ("İSTİHBARAT", "Şifre Çözüldü", "ABD"), 5: ("4 HAZİRAN 1942", "Dört Uçak Gemisi", "MİDWAY"),
         7: ("DÖNÜM NOKTASI", "Denge Değişti", "PASİFİK"), 9: ("1942", "Midway", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 75), 0.20)
    for j in range(4): m.add(ep.s(5) + j * 0.45, K.boom(1.3, j + 75, 44), 0.36)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
