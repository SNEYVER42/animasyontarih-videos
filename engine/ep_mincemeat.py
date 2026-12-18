"""Mincemeat Operasyonu (1943) — T8 istihbarat odası + T2 Akdeniz haritası + gece kıyı sahnesi."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s62_mincemeat")
k = lambda f, i: Q.k(ep, f, i)
UK, DE, GOLD = (30, 56, 130), (60, 64, 72), (220, 176, 80)
LON, HUE, SIC, SAR, GRE = (-0.1, 51.5), (-6.9, 37.2), (14.2, 37.6), (9.0, 40.0), (22.5, 38.0)
MAP = T.color_map(-14, 38, 26, 58, 42, seed=62, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.paper(base=(38, 44, 52)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((130, 460, W - 130, 1360), 24, fill=(198, 174, 128), outline=(120, 96, 60), width=6)
    d.rectangle((130, 420, 460, 470), fill=(180, 156, 112))
    for y in range(600, 1260, 74): d.line([(210, y), (W - 210, y)], fill=(140, 120, 86), width=5)
    u = ease(prog(t, a + 0.2, a + 0.7))
    if u > 0:
        lay = Q.layer(); dl = ImageDraw.Draw(lay)
        dl.rectangle((250, 760, 830, 920), outline=(190, 28, 36, int(235 * u)), width=10)
        dl.text((W / 2, 840), "GİZLİ DOSYA", font=T.font("sans_b", 62), fill=(190, 28, 36, int(235 * u)), anchor="mm")
        im.alpha_composite(lay.rotate(-10, center=(W / 2, 840)))
    T.tag(im, (W / 2, 400), "OPERASYON MINCEMEAT", bg=UK, size=38, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.cball(im, *P(LON), 85, "uk", look=0.5, t=t)
        Q.cball(im, *P((10.5, 51.0)), 85, "de", look=-0.5, angry=True, t=t)
        T.year_card(im, W / 2, 540, "1943", "AVRUPA CEPHESİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 5, 45, 30), (b, 8, 43, 26)], ex)

def sc_target(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(SIC), a + 0.1, t, col=(200, 36, 40), r=18)
        T.tag(im, tuple(P(SIC) + (0, 80)), "GERÇEK HEDEF: SİCİLYA", bg=(190, 32, 40), size=28)
        T.arrow(im, [P((10.5, 37.0)), P((13.0, 37.3)), P(SIC)], ease(prog(t, a + 0.2, b - 0.1)), col=UK, w=20)
        T.tag(im, (W / 2, 520), "ALMANLAR BAŞKA YERE BAKMALI", bg=(40, 36, 34), size=32, a=ease(prog(t, k("başka", 2), k("başka", 2) + 0.4)))
    return mp(t, [(a, 14, 38, 16), (b, 14.5, 38.2, 13)], ex)

def sc_intel(t, a, b):
    im, d = Q.room(wall=(194, 198, 186), floor=(108, 80, 56))
    d.rectangle((200, 1200, 880, 1440), fill=(118, 82, 50))
    d.rectangle((390, 1140, 580, 1200), fill=(244, 234, 210))
    d.rectangle((610, 1150, 740, 1200), fill=(210, 184, 136))
    Q.person(im, 270, 1490, 0.95, (44, 62, 86), head="navy", beard=(70, 54, 40), look=1, arm=0.6)
    Q.person(im, 810, 1490, 0.95, (64, 72, 60), head=None, look=-1, arm=0.5)
    T.tag(im, (W / 2, 480), "İNGİLİZ İSTİHBARATI · MI5", bg=UK, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_id(t, a, b):
    im = K.paper(base=(214, 204, 182)); d = ImageDraw.Draw(im)
    T.card(im, (130, 500, W - 130, 1240), 1.0, bg=(244, 238, 222), border=(80, 70, 56))
    d.text((W / 2, 580), "SAHTE KİMLİK", font=T.font("sans_b", 36), fill=(180, 32, 40), anchor="mm")
    d.rectangle((200, 660, 440, 960), fill=(166, 174, 180), outline=(90, 84, 76), width=4)
    Q.person(im, 320, 950, 0.65, (52, 74, 64), head="navy", arm=0.0)
    d.text((680, 740), "BİNBAŞI", font=T.font("sans_b", 38), fill=(40, 36, 34), anchor="mm")
    d.text((680, 810), "WILLIAM MARTIN", font=T.font("serif_b", 42), fill=(30, 26, 24), anchor="mm")
    for yy in (900, 960, 1020, 1080): d.line([(200 if yy > 960 else 480, yy), (880, yy)], fill=(150, 140, 124), width=5)
    T.tag(im, (W / 2, 1170), "ROYAL MARINES · 1943", bg=UK, size=28)
    return im

def sc_coast(t, a, b):
    im = K.sea_side(t, hz=940, sky=((20, 28, 48), (44, 58, 86)), water=((20, 54, 76), (10, 28, 44)), night=0.72)
    K.moon(im, 840, 460, 54, a=0.9)
    d = ImageDraw.Draw(im)
    d.polygon([(740, 920), (W, 860), (W, 1020), (700, 1020)], fill=(140, 126, 98))
    # denizaltı silueti
    d.rounded_rectangle((120, 1120, 540, 1180), 26, fill=(46, 52, 60)); d.rectangle((270, 1050, 370, 1125), fill=(46, 52, 60))
    # zincirli gizli çanta
    u = ease(prog(t, a + 0.2, b - 0.2))
    bx, by = 520 + 240 * u, 1240 - 110 * math.sin(u * math.pi) * 0.4
    d.rectangle((bx - 42, by - 30, bx + 42, by + 30), fill=(96, 62, 38), outline=(220, 176, 80), width=4)
    T.tag(im, (W / 2, 460), "İSPANYA · HUELVA KIYISI", bg=(40, 36, 34), size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_decoy(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P((4.0, 36.5)), P((6.5, 38.0)), P(SAR)], u, col=(210, 60, 40), w=20)
        T.arrow(im, [P((4.0, 36.5)), P((15.0, 35.5)), P(GRE)], u, col=(210, 60, 40), w=24)
        Q.marker(im, P(SAR), a + 0.2, t, col=(210, 60, 40), r=14); Q.marker(im, P(GRE), a + 0.2, t, col=(210, 60, 40), r=16)
        T.tag(im, tuple(P(SAR) + (0, -60)), "SAHTE HEDEF: SARDİNYA", bg=(180, 44, 40), size=24)
        T.tag(im, tuple(P(GRE) + (-20, -70)), "SAHTE HEDEF: YUNANİSTAN", bg=(180, 44, 40), size=24)
    return mp(t, [(a, 12, 38, 22), (b, 15, 38, 20)], ex)

def sc_german(t, a, b):
    im, d = Q.room(wall=(186, 182, 172), floor=(98, 76, 56))
    d.rectangle((220, 1220, 860, 1440), fill=(96, 70, 46))
    d.rectangle((440, 1150, 640, 1220), fill=(240, 228, 198))
    Q.person(im, 320, 1490, 0.95, DE, head="cap", look=1, arm=0.6)
    Q.person(im, 760, 1490, 0.95, DE, head="cap", look=-1, arm=0.3, mouth=0.5)
    Q.bubble(im, (W / 2, 620), "HEDEF YUNANİSTAN!", ease(prog(t, k("gerçek", 7) - 0.5, k("gerçek", 7))), w=680, size=48)
    T.tag(im, (W / 2, 430), "ALMAN İSTİHBARATI KANDIRILDI", bg=DE, size=34)
    return im

def sc_sicily(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P((14.0, 42.0)), P((18.0, 41.0)), P(GRE)], u, col=DE, w=20)
        T.arrow(im, [P((11.0, 36.8)), P((13.0, 37.0)), P(SIC)], u, col=UK, w=24)
        for j in range(3):
            p = P((11.0, 36.8)) + (P(SIC) - P((11.0, 36.8))) * u + (j * 28 - 28, j * 22)
            Q.warship(im, p[0], p[1], 140, (120, 124, 130), "uk", t + j, kind="cruiser", smoke=False)
        T.tag(im, tuple(P(SIC) + (-40, 80)), "SİCİLYA ÇIKARMASI", bg=UK, size=28)
        T.tag(im, tuple(P(GRE) + (-40, -70)), "ALMAN BİRLİKLERİ", bg=DE, size=24)
    return mp(t, [(a, 16, 38.5, 18), (b, 15.5, 38, 15)], ex)

def sc_end(t, a, b):
    im = K.sea_side(t, hz=920, sky=((120, 176, 214), (242, 224, 186)), water=((36, 124, 154), (16, 68, 98)))
    for j in range(3): Q.warship(im, 200 + j * 320, 1360 + (j % 2) * 140, 440, (110, 116, 124), "uk", t + j, kind="battle")
    K.big_text(im, (W / 2, 540), "MINCEMEAT", size=110, a=ease(prog(t, a + 0.1, a + 0.4)))
    T.tag(im, (W / 2, 680), "TEK SAHTE KİMLİK · BÜYÜK ALDATMACA", bg=UK, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_target), (3, sc_intel), (4, sc_id), (5, sc_coast), (6, sc_decoy), (7, sc_german), (8, sc_sicily), (9, sc_end)]
heads = {0: ("1943", "Mincemeat Operasyonu", "GİZLİ"), 1: ("1943", "Hedef Sicilya", "AKDENİZ"), 3: ("1943", "Sahte Plan", "LONDRA"),
         5: ("NİSAN 1943", "Huelva Kıyısı", "İSPANYA"), 6: ("1943", "Yanıltmaca", "AKDENİZ"), 7: ("1943", "Alman Karargâhı", "BERLİN"),
         8: ("TEMMUZ 1943", "Sicilya Çıkarması", "AKDENİZ"), 9: ("1943", "Mincemeat", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 62), 0.18); m.bed(K.drone(dur, 46), 0.10)
    # mors/telsiz benzeri kısa bip sinyalleri
    for j in range(int(dur / 1.3)):
        if j % 3 != 2: m.add(j * 1.3 + 0.2, K.tone(880, 0.08 if j % 2 == 0 else 0.16, 0.01, 0.02), 0.03)
    m.add(ep.s(8), K.boom(1.5, 62, 44), 0.32)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
