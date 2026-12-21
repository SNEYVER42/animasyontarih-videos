"""Horn Burnu'nun Keşfi (1616) — Güney Amerika ucu, Macellan Boğazı vs Horn Burnu, sert rüzgârlar."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s103_horn_burnu")
NL, RED, ICE, GOLD = (206, 98, 34), (186, 46, 42), (74, 152, 198), (222, 180, 68)
HORN, MAG = (-67.27, -55.98), (-70.9, -53.2)
MAP = T.color_map(-96, -34, -84, -18, 22, seed=103, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((-56, -46)), P((-60, -56)), P((-67.3, -57.5)), P((-78, -50))], ease(prog(t, a + 0.15, b - 0.15)), col=RED, w=20)
        Q.marker(im, P(HORN), a + 0.1, t, col=RED, r=16)
        T.tag(im, (W / 2, 430), "KAÇAK ROTASI OLARAK BULUNDU", bg=RED, size=34)
    return mp(t, [(a, -66, -52, 34), (b, -67, -54, 28)], ex)

def sc_magellan(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(MAG), a + 0.1, t, col=GOLD, r=16)
        T.tag(im, tuple(P(MAG) + (0, -68)), "MACELLAN BOĞAZI · VERGİ", bg=GOLD, size=24)
        Q.flag(im, int(P((-58, -46))[0]), int(P((-58, -46))[1]) - 110, "nl", s=0.9, t=t)
        T.tag(im, (W / 2, 430), "HOLLANDALI GEMİLER YENİ YOL ARADI", bg=NL, size=32)
    return mp(t, [(a, -66, -50, 32), (b, -68, -52, 26)], ex)

def sc_1616(t, a, b):
    im = T.to_pil(T.sea_bg(103, top=(34, 86, 124), bot=(14, 42, 68), hz=880))
    d = ImageDraw.Draw(im)
    d.polygon([(380, 880), (540, 740), (720, 880)], fill=(116, 124, 134))
    Q.warship(im, 420, 1140, 230, flag_kind="nl", t=t)
    T.year_card(im, W / 2, 500, "OCAK 1616", "BUZ GİBİ SULARIN GÜNEYİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_hoorn(t, a, b):
    im = K.bg((22, 38, 56), (12, 22, 36))
    Q.flag(im, W / 2 - 40, 620, "nl", s=1.2, t=t)
    T.tag(im, (W / 2, 940), "ADINI HOLLANDA'DAKİ HOORN'DAN ALDI", bg=NL, size=32)
    T.tag(im, (W / 2, 1060), "PASİFİK'E AÇILAN KAPI GENİŞLEDİ", bg=ICE, size=32)
    return im

def sc_route(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P((-56, -45)), P((-58, -55)), P((-67.3, -58.5)), P((-80, -48))], u, col=RED, w=22)
        T.tag(im, (W / 2, 430), "DAR BOĞAZI ATLAYAN AÇIK OKYANUS", bg=RED, size=32)
    return mp(t, [(a, -66, -52, 36), (b, -67, -53, 32)], ex)

def sc_winds(t, a, b):
    im = T.to_pil(T.sea_bg(103, top=(24, 54, 78), bot=(12, 30, 48), hz=880))
    d = ImageDraw.Draw(im)
    for j in range(6):
        ph = (t * 2.0 + j * 0.19) % 1.0
        wy = 540 + j * 86; wx = 120 + ph * 680
        d.line([(wx, wy), (wx + 240, wy)], fill=(214, 232, 246), width=8)
    Q.warship(im, 540, 1140, 240, flag_kind="nl", t=t)
    T.tag(im, (W / 2, 430), "SERT BATI RÜZGÂRLARI · FIRTINALAR", bg=ICE, size=32)
    return im

def sc_drift(t, a, b):
    im = T.to_pil(T.sea_bg(103, top=(22, 48, 72), bot=(12, 28, 44), hz=880))
    dx = math.sin(t * 2.2) * 90
    Q.warship(im, 540 + dx, 1140, 240, flag_kind="nl", t=t)
    T.year_card(im, W / 2, 520, "HAFTALARCA", "AYNI MERİDYENDE GERİ SÜRÜKLENİŞ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_panama(t, a, b):
    im = K.bg((20, 32, 44), (14, 22, 32))
    Q.vs_card(im, "1616", "1914", RED, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="HORN BURNU", rsub="PANAMA KANALI", size=104)
    T.tag(im, (W / 2, 440), "YÜZYILLARCA EN SERT DENİZ SINAVI", bg=ICE, size=32)
    return im

def sc_lesson(t, a, b):
    im = K.bg((22, 30, 42), (38, 46, 58))
    Q.vs_card(im, "KISA YOL", "GÜVENLİ", GOLD, ICE, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="AÇIK OKYANUS", rsub="HER ZAMAN AYNI DEĞİL", size=82)
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(HORN), a + 0.1, t, col=RED, r=18)
        K.big_text(im, (W / 2, 500), "HORN BURNU", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.tag(im, (W / 2, 640), "1616 · DÜNYA TİCARETİNİN SERT VİRAJI", bg=RED, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return mp(t, [(a, -67, -55, 28), (b, -67, -55, 24)], ex)

cuts = [(0, sc_hook), (1, sc_magellan), (2, sc_1616), (3, sc_hoorn), (4, sc_route),
        (5, sc_winds), (6, sc_drift), (7, sc_panama), (8, sc_lesson), (9, sc_end)]
heads = {0: ("1616", "Horn Burnu", "PASİFİK"), 2: ("KEŞİF", "Ocak 1616", "HOLLANDA"),
         5: ("FIRTINA", "Batı Rüzgârı", "OKYANUS"), 7: ("SINAV", "Panama'ya Kadar", "TİCARET"),
         9: ("1616", "Horn Burnu", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 103), 0.16); m.bed(K.wind(dur, 103, fc=620), 0.16)
    m.add(ep.s(5), K.boom(0.8, 103, 52), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
