"""Tarık bin Ziyad ve Cebelitarık (711) — Boğaz haritası, Berberî geçişi, Cebel-i Tarık, gemi yakma rivayeti."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s119_cebelitarik")
GREEN, GOLD, RED, NAVY = (34, 124, 72), (222, 180, 68), (186, 46, 40), (30, 64, 114)
TAN, GIB, COR = (-5.80, 35.76), (-5.35, 36.14), (-4.78, 37.88)
MAP = T.color_map(-18, 12, 24, 48, 40, seed=119, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = T.to_pil(T.sea_bg(119, top=(28, 72, 122), bot=(16, 44, 82), hz=860))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 860), fill=(112, 146, 178))
    Q.trireme(im, 320, 1080, 260, t=t, col=(128, 76, 44), fire=0.85)
    Q.trireme(im, 760, 1130, 230, t=t + 0.6, flip=True, col=(116, 68, 40), fire=0.65)
    T.tag(im, (W / 2, 430), "GEMİLERİ YAKTI MI?", bg=RED, size=40)
    return im

def sc_711(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(GIB), a + 0.1, t, col=GOLD, r=18)
        T.tag(im, tuple(P(GIB) + (0, -68)), "CEBELİTARIK", bg=GREEN, size=26)
        T.year_card(im, W / 2, 520, "711", "AVRUPA'NIN KADER BOĞAZI", ease(prog(t, a + 0.1, a + 0.45)))
    return mp(t, [(a, -5.4, 36.2, 12), (b, -5.4, 36.2, 9)], ex)

def sc_musa(t, a, b):
    im, d = Q.room(wall=(222, 200, 162), floor=(132, 92, 58))
    Q.person(im, 320, 1430, 1.0, (44, 96, 68), head="turban", beard=(110, 100, 88), arm=0.4)
    Q.person(im, 760, 1430, 1.0, (148, 96, 52), head="turban", beard=(42, 34, 28), arm=0.2)
    T.tag(im, (W / 2, 430), "MUSA BİN NUSAYR VE TARIK BİN ZİYAD", bg=GREEN, size=30)
    return im

def sc_cross(t, a, b):
    im = T.to_pil(T.sea_bg(120, top=(34, 88, 138), bot=(20, 56, 98), hz=820))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 820), fill=(138, 182, 218))
    u = ease(prog(t, a + 0.08, b - 0.1))
    for i, yy in enumerate((980, 1140, 1300)):
        Q.trireme(im, 180 + u * 520 + i * 50, yy, 220, t=t + i * 0.4, col=(126, 78, 46))
    Q.counter(im, (W / 2, 520), "~7.000", "BERBERÎ SAVAŞÇI", ease(prog(t, a + 0.1, a + 0.45)), size=120)
    return im

def sc_rock(t, a, b):
    im = K.bg((126, 176, 218), (232, 210, 168)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, H), fill=(36, 90, 140))
    d.polygon([(140, 1180), (420, 680), (620, 640), (760, 920), (880, 1180)], fill=(124, 116, 102))
    d.polygon([(420, 680), (620, 640), (580, 1180), (280, 1180)], fill=(148, 138, 122))
    T.tag(im, (W / 2, 430), "CEBEL-İ TARIK · TARIK'IN DAĞI", bg=GREEN, size=34)
    return im

def sc_rodrigo(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(GIB), P((-5.7, 36.65))], ease(prog(t, a + 0.15, b - 0.15)), col=GREEN, w=20)
        Q.marker(im, P((-5.7, 36.65)), a + 0.2, t, col=RED, r=16)
        T.tag(im, tuple(P((-5.7, 36.65)) + (0, -68)), "VİZİGOT ORDUSU", bg=RED, size=24)
        T.tag(im, (W / 2, 430), "KRAL RODRİGO YENİLGİSİ", bg=RED, size=34)
    return mp(t, [(a, -5.5, 36.4, 9), (b, -5.5, 36.6, 8)], ex)

def sc_myth(t, a, b):
    im = K.bg((34, 24, 22), (76, 40, 26))
    Q.trireme(im, W / 2, 1160, 280, t=t, col=(128, 72, 40), fire=1.0)
    T.year_card(im, W / 2, 520, "RİVAYET", "ÜNLÜ GEMİ YAKMA SAHNESİ", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_source(t, a, b):
    im = K.bg((24, 30, 42), (42, 46, 56))
    Q.vs_card(im, "711", "GEÇ", GREEN, RED, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="İLK TANIKLIKLARDA YOK", rsub="YÜZYILLAR SONRA YAZILDI", size=110)
    T.tag(im, (W / 2, 430), "KAYNAK ELEŞTİRİSİ", bg=NAVY, size=36)
    return im

def sc_andalus(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(TAN), P(GIB), P(COR)], ease(prog(t, a + 0.15, b - 0.15)), col=GREEN, w=20)
        Q.marker(im, P(COR), a + 0.2, t, col=GOLD, r=16)
        T.tag(im, tuple(P(COR) + (0, -64)), "ENDÜLÜS", bg=GREEN, size=28)
        T.year_card(im, W / 2, 520, "712", "MUSA BİN NUSAYR GEÇİŞİ", ease(prog(t, a + 0.1, a + 0.45)))
    return mp(t, [(a, -5.0, 36.8, 12), (b, -4.6, 37.2, 11)], ex)

def sc_end(t, a, b):
    im = K.bg((18, 36, 30), (30, 62, 48))
    K.big_text(im, (W / 2, 520), "CEBELİTARIK", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "711 · İKİ KITANIN DAR GEÇİDİ", bg=GREEN, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_711), (2, sc_musa), (3, sc_cross), (4, sc_rock),
        (5, sc_rodrigo), (6, sc_myth), (7, sc_source), (8, sc_andalus), (9, sc_end)]
heads = {0: ("711", "Cebelitarık", "ENDÜLÜS"), 3: ("GEÇİŞ", "Tarık bin Ziyad", "BOĞAZ"),
         6: ("RİVAYET", "Kaynak Kontrolü", ""), 9: ("711", "Cebelitarık", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 62), 0.1); m.bed(K.wind(dur, 110, fc=520), 0.08)
    m.add(ep.s(3), K.hit(100, 120, 0.35), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
