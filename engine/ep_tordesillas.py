"""Tordesillas Antlaşması (1494) — T1 sade harita + kutuptan kutba sınır çizgisi + Brezilya."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s65_tordesillas")
k = lambda f, i: Q.k(ep, f, i)
ESP, POR, GOLD = (196, 52, 40), (36, 108, 120), (214, 170, 82)
TOR, CV, BRA, MEX = (-5.0, 41.5), (-23.5, 15.0), (-44.0, -14.0), (-95.0, 20.0)
LINE_LON = -46.5
MAP = T.Map(-115, 25, -58, 66, 20, seed=65, grid=15, kx=0.85, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def draw_line(im, P, u=1.0, w=12):
    x = P((LINE_LON, 0))[0]
    y0, y1 = 220, 1740; ye = y0 + (y1 - y0) * ease(u)
    lay = Q.layer(); d = ImageDraw.Draw(lay)
    d.line([(x, y0), (x, ye)], fill=(250, 240, 200, 190), width=w + 8)
    d.line([(x, y0), (x, ye)], fill=ESP + (245,), width=w)
    im.alpha_composite(lay); return x

def sc_hook(t, a, b):
    def ex(im, P, t):
        draw_line(im, P, prog(t, a + 0.15, b - 0.15))
        T.chip(im, (W / 2, 420), "HARİTAYI BÖLEN TEK ÇİZGİ", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -44, 8, 92), (b, -46, 5, 86)], ex)

def sc_powers(t, a, b):
    def ex(im, P, t):
        Q.flag(im, *(P((-5.0, 41.0)) + (-70, -80)), "es", s=1.0, t=t)
        Q.flag(im, *(P((-9.0, 39.0)) + (-110, 20)), "pt", s=1.0, t=t)
        T.year_card(im, W / 2, 540, "1494", "İSPANYA VE PORTEKİZ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -6, 40, 34), (b, -7, 40, 24)], ex)

def sc_columbus(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.1, b - 0.1))
        pts = [P((-6.5, 37.2)), P((-24, 28)), P((-50, 23)), P((-74, 21))]
        T.arrow(im, pts, u, col=ESP, w=18)
        q = pts[min(2, int(u * 3))]
        K.ship_icon(im, q, 110, col=ESP, t=t, flip=True)
        T.chip(im, (W / 2, 440), "KOLOMB SONRASI ANLAŞMAZLIK", a=ease(prog(t, a + 0.15, a + 0.5)), size=28)
    return mp(t, [(a, -36, 28, 86), (b, -42, 26, 82)], ex)

def sc_table(t, a, b):
    im, d = Q.room(wall=(228, 210, 174), floor=(136, 94, 62))
    d.rectangle((220, 1220, 860, 1460), fill=(116, 78, 46))
    d.rectangle((340, 1160, 740, 1220), fill=(244, 232, 198))
    Q.person(im, 270, 1490, 0.95, ESP, head="crown", beard=(60, 44, 34), look=1, arm=0.5)
    Q.person(im, 810, 1490, 0.95, POR, head="crown", beard=(50, 40, 30), look=-1, arm=0.5)
    T.chip(im, (W / 2, 440), "TORDESİLLAS · 7 HAZİRAN 1494", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return im

def sc_leagues(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(CV), a + 0.1, t, col=POR, r=14)
        T.label(im, tuple(P(CV) + (60, -40)), "YEŞİL BURUN", size=26, col=POR)
        u = ease(prog(t, a + 0.2, b - 0.3))
        T.arrow(im, [P(CV), P((LINE_LON, 15.0))], u, col=GOLD, w=16)
        if u > 0.7: draw_line(im, P, (u - 0.7) / 0.3)
        T.chip(im, (W / 2, 440), "370 FERSAH BATIDA HAYALİ SINIR", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return mp(t, [(a, -34, 14, 52), (b, -38, 12, 56)], ex)

def sc_split(t, a, b):
    def ex(im, P, t):
        x = draw_line(im, P, 1.0)
        T.tag(im, (max(210, x - 210), 940), "BATI: İSPANYA", bg=ESP, size=34)
        T.tag(im, (min(W - 210, x + 210), 940), "DOĞU: PORTEKİZ", bg=POR, size=34)
    return mp(t, [(a, -46, 6, 84), (b, -46, 2, 86)], ex)

def sc_reject(t, a, b):
    def ex(im, P, t):
        draw_line(im, P, 1.0)
        for pt, nm in (((-2, 53), "İNGİLTERE"), ((2, 47), "FRANSA"), ((5, 52.5), "HOLLANDA")):
            T.tag(im, tuple(P(pt) + (0, -20)), nm + " TANIMADI", bg=(70, 64, 58), size=20)
        T.chip(im, (W / 2, 440), "KUTUPTAN KUTBA · DİĞERLERİ TANIMADI", a=ease(prog(t, a + 0.15, a + 0.5)), size=26)
    return mp(t, [(a, -22, 24, 96), (b, -18, 28, 92)], ex)

def sc_brazil(t, a, b):
    def ex(im, P, t):
        draw_line(im, P, 1.0)
        Q.marker(im, P(BRA), a + 0.15, t, col=POR, r=20)
        T.tag(im, tuple(P(BRA) + (20, -80)), "BREZİLYA (PORTEKİZ TARAFI)", bg=POR, size=28)
        T.chip(im, (W / 2, 440), "DOĞUDA KALAN BREZİLYA", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -54, -14, 62), (b, -48, -14, 54)], ex)

def sc_langs(t, a, b):
    def ex(im, P, t):
        draw_line(im, P, 1.0, w=8)
        T.tag(im, tuple(P((-66, -18))), "İSPANYOLCA", bg=ESP, size=32)
        T.tag(im, tuple(P((-42, -12)) + (50, 40)), "PORTEKİZCE", bg=POR, size=32)
        T.chip(im, (W / 2, 440), "BUGÜN HÂLÂ İKİ AYRI DİL", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -58, -14, 58), (b, -56, -14, 54)], ex)

def sc_end(t, a, b):
    def ex(im, P, t):
        draw_line(im, P, 1.0)
        K.big_text(im, (W / 2, 540), "TEK ÇİZGİ", size=128, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.chip(im, (W / 2, 680), "BİR KITANIN DİLİNİ DEĞİŞTİRDİ", a=ease(prog(t, a + 0.3, a + 0.7)), size=28)
    return mp(t, [(a, -48, -6, 86), (b, -46, -8, 80)], ex)

cuts = [(0, sc_hook), (1, sc_powers), (2, sc_columbus), (3, sc_table), (4, sc_leagues), (5, sc_split), (6, sc_reject), (7, sc_brazil), (8, sc_langs), (9, sc_end)]
heads = {0: ("1494", "Tordesillas Antlaşması", "ATLANTİK"), 1: ("1494", "İspanya ve Portekiz", "AVRUPA"), 3: ("7 HAZİRAN 1494", "Tordesillas", "İSPANYA"),
         4: ("1494", "370 Fersah", "OKYANUS"), 6: ("1494", "Kutuptan Kutba", "DÜNYA"), 7: ("1494", "Brezilya", "GÜNEY AMERİKA"), 9: ("1494", "Tordesillas", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 65), 0.20)
    notes = [261.6, 329.6, 392.0, 493.9, 392.0, 329.6]
    for j in range(int(dur / 0.9)): m.add(j * 0.9, K.tone(notes[j % len(notes)], 1.0, 0.02, 0.6), 0.07)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
