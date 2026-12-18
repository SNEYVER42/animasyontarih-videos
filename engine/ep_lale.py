"""Hollanda Lale Çılgınlığı (1637) — Grafik + İstanbul→Hollanda rota + iç mekân + bitki virüsü."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s66_lale")
k = lambda f, i: Q.k(ep, f, i)
CRIM, GOLD, NL = (196, 38, 48), (220, 176, 60), (36, 76, 156)
IST, VIE, AMS = (29.0, 41.0), (16.4, 48.2), (4.9, 52.37)
MAP = T.Map(-14, 48, 28, 66, 38, seed=66, grid=10, kx=0.72, relief=True, land=(226, 212, 178), sea=(170, 194, 200))

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def canals(t):
    im = K.bg((130, 186, 224), (242, 224, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(46, 114, 140))
    for j, c in enumerate(((150, 74, 58), (64, 96, 112), (176, 134, 72), (132, 68, 56))):
        x0 = 90 + j * 230
        d.rectangle((x0, 920, x0 + 200, 1280), fill=c)
        d.polygon([(x0, 920), (x0 + 100, 780), (x0 + 200, 920)], fill=c)
        for wy in (980, 1100): d.rectangle((x0 + 40, wy, x0 + 90, wy + 70), fill=(246, 232, 186)); d.rectangle((x0 + 110, wy, x0 + 160, wy + 70), fill=(246, 232, 186))
    return im

def sc_hook(t, a, b):
    im = K.bg((38, 42, 52), (76, 68, 62))
    Q.tulip(im, 420, 1460, 1.85, sway=math.sin(t * 1.8) * 0.25)
    Q.coin_rain(im, t, a + 0.1, n=36, a=0.95, x0=540, x1=960, y_end=1500)
    T.chip(im, (W / 2, 430), "BİR USTADAN PAHALI SOĞAN", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_route(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        pts = [P(IST), P(VIE), P(AMS)]
        T.arrow(im, pts, u, col=CRIM, w=20)
        Q.marker(im, P(IST), a, t, col=GOLD, r=14); Q.marker(im, P(AMS), a + 0.3, t, col=CRIM, r=16)
        T.label(im, tuple(P(IST) + (0, 50)), "İSTANBUL", size=28, col=CRIM)
        T.label(im, tuple(P(AMS) + (0, -50)), "HOLLANDA", size=28, col=NL)
        T.chip(im, (W / 2, 440), "OSMANLI'DAN AVRUPA'YA", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, 18, 46, 36), (b, 14, 48, 32)], ex)

def sc_boom(t, a, b):
    im = canals(t)
    for j in range(3): Q.tulip(im, 240 + j * 300, 1520, 0.95, sway=math.sin(t * 2 + j) * 0.2)
    T.year_card(im, W / 2, 540, "1630'LAR", "HOLLANDA", ease(prog(t, a + 0.1, a + 0.5)), sub="Nadir alacalı soğanlar")
    return im

def sc_contracts(t, a, b):
    im, d = Q.room(wall=(214, 198, 168), floor=(124, 86, 54))
    d.rectangle((220, 1220, 860, 1450), fill=(112, 74, 44))
    Q.person(im, 270, 1490, 0.95, (44, 52, 68), head=None, look=1, arm=0.5)
    Q.person(im, 810, 1490, 0.95, (86, 62, 48), head=None, look=-1, arm=0.5)
    d.rectangle((430, 1150, 650, 1220), fill=(246, 236, 210), outline=(130, 110, 84), width=3)
    T.tag(im, (W / 2, 520), "VADELİ KÂĞIT SÖZLEŞMELER", bg=NL, size=34, a=ease(prog(t, a + 0.15, a + 0.5)))
    return im

def sc_peak(t, a, b):
    im, d = Q.room(wall=(34, 40, 50), floor=(24, 28, 34), y=1560)
    Q.chart(im, (180, 560, 900, 1080), [0.12, 0.18, 0.34, 0.62, 0.96], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, label="LALE FİYAT ENDEKSİ (1634-1637)", ylab=("1634", "OCAK 1637"))
    T.tag(im, (W / 2, 1260), "ZİRVE FİYATLAR", bg=GOLD, fg=(24, 22, 20), size=36, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

def sc_crash(t, a, b):
    im, d = Q.room(wall=(34, 38, 46), floor=(24, 26, 32), y=1560)
    Q.chart(im, (180, 560, 900, 1080), [0.96, 0.92, 0.35, 0.10, 0.06], ease(prog(t, a + 0.1, b - 0.1)), col=CRIM, label="ŞUBAT 1637 · ANİ ÇÖKÜŞ", ylab=("OCAK", "ŞUBAT"))
    T.tag(im, (W / 2, 1260), "ALICILAR ÇEKİLDİ · FİYATLAR ÇÖKTÜ", bg=CRIM, size=32, a=ease(prog(t, a + 0.25, a + 0.65)))
    return im

def sc_nuance(t, a, b):
    im = canals(t)
    T.card(im, (110, 440, W - 110, 860), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 560), "TÜM ÜLKE İFLAS ETMEDİ", font=T.font("serif_b", 54), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 680), "SÖZLEŞMELİ SPEKÜLATİF PİYASA DAĞILDI", font=T.font("sans_b", 32), fill=GOLD, anchor="mm")
    dl.text((W / 2, 780), "MODERN TARİHÇİLERİN BULGUSU", font=T.font("sans", 26), fill=(200, 192, 174), anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_virus(t, a, b):
    im = K.bg((30, 44, 48), (54, 78, 82))
    Q.tulip(im, 320, 1460, 1.5, sway=0.0)
    d = ImageDraw.Draw(im)
    # büyüteç içinde virüs şeması
    cx, cy, r = 680, 920, 210
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(236, 244, 240), outline=(140, 110, 60), width=16)
    d.line([(cx + 150, cy + 150), (cx + 280, cy + 280)], fill=(110, 80, 44), width=26)
    for j in range(5):
        vx, vy = cx - 90 + (j % 3) * 85, cy - 70 + (j // 3) * 110
        d.rounded_rectangle((vx - 46, vy - 12, vx + 46, vy + 12), 10, fill=CRIM, outline=(90, 20, 26), width=3)
    T.tag(im, (W / 2, 430), "ALACALI DESENİN SEBEBİ: BİTKİ VİRÜSÜ", bg=CRIM, size=32, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_wilt(t, a, b):
    im, d = Q.room(wall=(214, 198, 168), floor=(124, 86, 54))
    Q.tulip(im, 340, 1460, 1.15, col=(160, 80, 74), stripe=None, sway=0.7)
    Q.person(im, 740, 1490, 1.0, (44, 52, 68), head=None, look=-1, arm=0.2, mouth=0.6)
    T.tag(im, (W / 2, 480), "HASTALIKLI ÇİÇEĞE SERVET ÖDEDİLER", bg=CRIM, size=32, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im = canals(t)
    for j in range(5): Q.tulip(im, 130 + j * 205, 1540, 0.85, col=CRIM if j % 2 == 0 else (230, 150, 40), sway=math.sin(t * 2 + j) * 0.2)
    K.big_text(im, (W / 2, 520), "İLK BALON", size=128, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "LALE TARLALARI KALDI · FİNANS DERSİ YAZILDI", bg=NL, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_route), (2, sc_boom), (3, sc_contracts), (4, sc_peak), (5, sc_crash), (6, sc_nuance), (7, sc_virus), (8, sc_wilt), (9, sc_end)]
heads = {0: ("1630'LAR", "Lale Çılgınlığı", "HOLLANDA"), 1: ("16. YÜZYIL", "İstanbul'dan Avrupa'ya", "ROTA"), 3: ("1634-1637", "Vadeli Sözleşmeler", "AMSTERDAM"),
         5: ("ŞUBAT 1637", "Balon Patladı", "HOLLANDA"), 7: ("GERÇEK", "Bitki Virüsü", "BİLİM"), 9: ("1637", "Lale Çılgınlığı", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 66, fc=480), 0.16)
    notes = [329.6, 392.0, 440.0, 493.9, 523.3, 493.9, 440.0, 392.0]
    for j in range(int(dur / 0.65)): m.add(j * 0.65, K.tone(notes[j % len(notes)], 0.55, 0.01, 0.35), 0.06)
    m.add(ep.s(5), K.boom(1.4, 66, 46), 0.30)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
