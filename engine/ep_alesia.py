"""Alesia Kuşatması (MÖ 52) — T2 rölyef harita + iç içe iki savunma duvarı + çift cephe savaş."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s63_alesia")
k = lambda f, i: Q.k(ep, f, i)
ROM, GAL, GOLD = (196, 44, 38), (44, 96, 158), (214, 170, 82)
ALE = (4.5, 47.54)
MAP = T.color_map(-14, 20, 36, 58, 52, seed=63, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def rings_top(t, inner=0.0, outer=0.0, relief=0.0, clash=0.0):
    """Üstten Alesia tepesi + iç duvar + Roma kampı + dış duvar diyagramı."""
    im = K.paper(base=(158, 174, 102)); d = ImageDraw.Draw(im)
    cx, cy = 540, 1030
    d.ellipse((cx - 180, cy - 150, cx + 180, cy + 150), fill=(192, 178, 128), outline=(120, 104, 70), width=6)
    d.ellipse((cx - 95, cy - 78, cx + 95, cy + 78), fill=(176, 160, 126), outline=(90, 78, 56), width=8)
    if inner > 0:
        d.arc((cx - 250, cy - 230, cx + 250, cy + 230), -90, -90 + 360 * inner, fill=ROM, width=18)
    if outer > 0:
        d.arc((cx - 390, cy - 370, cx + 390, cy + 370), -90, -90 + 360 * outer, fill=(140, 30, 26), width=22)
    T.army(im, (cx, cy), GAL, GAL, n=(3, 2), s=1.5, hat="fur", a=1.0, t=t)
    if outer > 0.3:
        for ang in (30, 150, 250):
            rx, ry = cx + 315 * math.cos(math.radians(ang)), cy + 300 * math.sin(math.radians(ang))
            T.army(im, (rx, ry), ROM, ROM, n=(3, 2), s=1.4, hat="shako", t=t)
    if relief > 0:
        for ang, dx, dy in ((200, -140, 80), (340, 140, -60), (80, 20, 150)):
            sx, sy = cx + (520 - 110 * relief) * math.cos(math.radians(ang)), cy + (500 - 110 * relief) * math.sin(math.radians(ang))
            T.army(im, (sx, sy), GAL, GAL, n=(3, 2), s=1.5, hat="fur", t=t, march=True)
    if clash > 0:
        T.arrow(im, [(cx - 70, cy + 40), (cx - 190, cy + 120)], clash, col=GAL, w=18)
        T.arrow(im, [(cx + 460, cy + 260), (cx + 380, cy + 210)], clash, col=GAL, w=18)
    return im

def sc_hook(t, a, b):
    u = ease(prog(t, a + 0.15, b - 0.15))
    im = rings_top(t, inner=min(1.0, u * 1.4), outer=max(0.0, min(1.0, (u - 0.25) * 1.4)), relief=u)
    T.tag(im, (W / 2, 430), "İKİ DUVAR ARASINDAKİ ORDU", bg=ROM, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_galia(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(ALE), a + 0.1, t, col=GAL, r=16)
        T.tag(im, tuple(P(ALE) + (0, -70)), "ALESİA", bg=GAL, size=32)
        T.year_card(im, W / 2, 540, "MÖ 52", "GALYA", ease(prog(t, a + 0.1, a + 0.5)), sub="Vercingetorix kaleye sığındı")
    return mp(t, [(a, 3.5, 47.0, 18), (b, 4.5, 47.5, 11)], ex)

def sc_hill(t, a, b):
    im = K.bg((130, 186, 224), (242, 224, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, H), fill=(154, 168, 92))
    d.polygon([(180, 1160), (360, 820), (720, 820), (900, 1160)], fill=(182, 164, 120))
    Q.wall_seg(d, 360, 720, 830, 160, col=(204, 186, 150))
    Q.flag(im, 540, 560, GAL, s=1.0, t=t)
    T.army(im, (220, 1340), ROM, ROM, n=(4, 3), s=2.2, hat="shako", label="ROMA LEJYONU", t=t)
    T.army(im, (860, 1340), ROM, ROM, n=(4, 3), s=2.2, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "TEPE KALESİ KUŞATILDI", bg=ROM, size=38, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_relief_map(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        for pt in ((-1.5, 47.2), (1.8, 45.8), (4.8, 44.2), (6.5, 48.6)):
            T.arrow(im, [P(pt), P(ALE)], u, col=GAL, w=20)
        Q.marker(im, P(ALE), a, t, col=ROM, r=16)
        T.tag(im, tuple(P(ALE) + (0, -75)), "ALESİA", bg=ROM, size=28)
        T.tag(im, (W / 2, 520), "GALYA KURTARMA ORDUSU GELİYOR", bg=GAL, size=32, a=ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 3.0, 46.8, 16), (b, 4.2, 47.2, 13)], ex)

def sc_inner(t, a, b):
    im = rings_top(t, inner=ease(prog(t, a + 0.15, b - 0.15)))
    T.tag(im, (W / 2, 430), "1. HAT: İÇ DUVAR (~16 KM)", bg=ROM, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_wall_in(t, a, b):
    im = K.bg((140, 190, 224), (242, 222, 184)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1200, W, H), fill=(154, 168, 92))
    d.polygon([(380, 1200), (440, 1360), (620, 1360), (680, 1200)], fill=(96, 74, 52))  # hendek
    Q.wall_seg(d, 440, 620, 1200, 240, col=(164, 124, 80))
    for kx in range(360, 430, 24): d.line([(kx, 1200), (kx - 30, 1140)], fill=(120, 84, 50), width=6)  # kazıklar
    T.army(im, (210, 1340), GAL, GAL, n=(4, 3), s=2.2, hat="fur", label="İÇERİDEKİLER", t=t)
    T.army(im, (870, 1340), ROM, ROM, n=(4, 3), s=2.2, hat="shako", label="ROMA", t=t)
    T.tag(im, (W / 2, 430), "DIŞARI ÇIKIŞ ENGELLENDİ", bg=ROM, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_outer(t, a, b):
    im = rings_top(t, inner=1.0, outer=ease(prog(t, a + 0.15, b - 0.15)))
    T.tag(im, (W / 2, 430), "2. HAT: DIŞ DUVAR (~21 KM)", bg=(140, 30, 26), size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_sandwich(t, a, b):
    im = rings_top(t, inner=1.0, outer=1.0, relief=ease(prog(t, a + 0.1, b - 0.2)))
    T.tag(im, (W / 2, 430), "DIŞ SALDIRIYI DURDURMAK İÇİN", bg=GAL, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_40km(t, a, b):
    im = rings_top(t, inner=1.0, outer=1.0, relief=1.0, clash=ease(prog(t, a + 0.2, b - 0.1)))
    Q.counter(im, (W / 2, 500), "~40 KM", "ÇİFT CEPHELİ TAHKİMAT", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_end(t, a, b):
    im = K.bg((160, 180, 200), (240, 210, 166)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1440, W, H), fill=(154, 144, 110))
    Q.person(im, 760, 1480, 1.0, ROM, head="greek", look=-1, arm=0.5)
    Q.person(im, 320, 1510, 0.92, GAL, head=None, beard=(120, 76, 40), look=1, arm=0.1)
    K.big_text(im, (W / 2, 540), "ALESİA DÜŞTÜ", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 680), "GALYA'DA ROMA EGEMENLİĞİ", bg=ROM, size=34, a=ease(prog(t, a + 0.35, a + 0.75)))
    return im

cuts = [(0, sc_hook), (1, sc_galia), (2, sc_hill), (3, sc_relief_map), (4, sc_inner), (5, sc_wall_in), (6, sc_outer), (7, sc_sandwich), (8, sc_40km), (9, sc_end)]
heads = {0: ("MÖ 52", "Alesia Kuşatması", "GALYA"), 2: ("MÖ 52", "Tepe Kalesi", "ALESİA"), 3: ("MÖ 52", "Kurtarma Ordusu", "GALYA"),
         4: ("EYLÜL MÖ 52", "İç Savunma", "ALESİA"), 6: ("EYLÜL MÖ 52", "Dış Savunma", "ALESİA"), 8: ("40 KM", "İki Cephede Savaş", "ALESİA"), 9: ("MÖ 52", "Alesia", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 63, fc=540), 0.18)
    for j in range(int(dur / 0.8)): m.add(j * 0.8, K.hit(j, 66 if j % 2 == 0 else 88, 0.25), 0.12 if j % 2 == 0 else 0.06)
    for j in range(4): m.add(ep.s(8) + j * 0.6, K.boom(1.1, j + 5, 48), 0.34)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
