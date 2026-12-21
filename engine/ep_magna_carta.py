"""Magna Carta (1215) — Kral John, Runnymede, 63 madde, 25 baron, Papa iptali, 4 nüsha."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s120_magna_carta")
RED, BLUE, GOLD, INK = (176, 36, 40), (36, 62, 118), (222, 180, 68), (48, 36, 26)
RUN = (-0.56, 51.44)
MAP = T.color_map(-12, 16, 42, 64, 40, seed=120, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im, d = Q.room(wall=(196, 184, 162), floor=(108, 78, 52))
    Q.person(im, 540, 1430, 1.12, RED, head="crown", beard=(64, 48, 36), arm=0.2)
    T.year_card(im, W / 2, 520, "1215", "KRALI SINIRLAYAN MÜHÜR", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_john(t, a, b):
    im = K.bg((38, 28, 28), (68, 42, 36))
    Q.cball(im, W / 2, 1080, 118, "uk", look=-0.2, angry=True, t=t)
    Q.coin_rain(im, t, a + 0.1, n=36, a=0.7)
    T.tag(im, (W / 2, 430), "AĞIR VERGİLER · SAVAŞ YENİLGİLERİ", bg=RED, size=32)
    return im

def sc_runnymede(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(RUN), a + 0.1, t, col=GOLD, r=18)
        T.tag(im, tuple(P(RUN) + (0, -68)), "RUNNYMEDE · THAMES", bg=BLUE, size=26)
        T.tag(im, (W / 2, 430), "BARONLAR MASAYA OTURTTU", bg=BLUE, size=34)
    return mp(t, [(a, -0.4, 51.8, 10), (b, -0.5, 51.6, 8.5)], ex)

def sc_seal(t, a, b):
    im = K.bg((42, 34, 24), (72, 54, 34)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 560, 910, 1280), 18, fill=(242, 228, 194), outline=(120, 88, 52), width=6)
    d.text((W / 2, 660), "MAGNA CARTA", font=T.font("serif_b", 58), fill=INK, anchor="mm")
    d.text((W / 2, 740), "63 MADDE · 15 HAZİRAN 1215", font=T.font("sans_b", 30), fill=RED, anchor="mm")
    for i in range(6): d.line([(240, 830 + i * 52), (840, 830 + i * 52)], fill=(96, 76, 52), width=4)
    d.ellipse((490, 1130, 590, 1230), fill=RED, outline=GOLD, width=6)
    return im

def sc_rights(t, a, b):
    im = K.bg((24, 34, 54), (36, 52, 78)); d = ImageDraw.Draw(im)
    items = [("KEYFİ VERGİ SINIRI", 640), ("KİLİSE HAKLARI", 840), ("ADİL YARGILANMA", 1040)]
    for i, (txt, yy) in enumerate(items):
        u = ease(prog(t, a + 0.1 + i * 0.2, a + 0.45 + i * 0.2))
        if u > 0:
            T.card(im, (140, yy - 68, 940, yy + 68), u)
            d.text((W / 2, yy), txt, font=T.font("sans_b", 38), fill=GOLD + (int(255 * u),), anchor="mm")
    return im

def sc_council(t, a, b):
    im = K.bg((34, 42, 52), (56, 66, 78)); d = ImageDraw.Draw(im)
    for r in range(5):
        for c in range(5):
            cx, cy = 300 + c * 120, 740 + r * 110
            d.ellipse((cx - 32, cy - 32, cx + 32, cy + 32), fill=BLUE, outline=GOLD, width=3)
    Q.counter(im, (W / 2, 480), "25", "DENETÇİ BARON KURULU", ease(prog(t, a + 0.1, a + 0.45)), size=128)
    return im

def sc_not_demo(t, a, b):
    im = K.bg((34, 24, 24), (62, 34, 32))
    Q.vs_card(im, "1215", "BUGÜN", RED, BLUE, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="KRAL · BARON DENGESİ", rsub="GENEL OY HAKKI", size=100)
    T.tag(im, (W / 2, 430), "MODERN DEMOKRASİ DEĞİLDİ", bg=RED, size=34)
    return im

def sc_annul(t, a, b):
    im = K.bg((46, 22, 22), (76, 32, 28)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((220, 620, 860, 1220), 16, fill=(240, 226, 192), outline=(110, 80, 48), width=5)
    d.line([(260, 660), (820, 1180)], fill=RED, width=24)
    d.line([(820, 660), (260, 1180)], fill=RED, width=24)
    T.tag(im, (W / 2, 430), "PAPA İPTAL ETTİ · İÇ SAVAŞ", bg=RED, size=34)
    return im

def sc_four(t, a, b):
    im = K.bg((24, 30, 42), (46, 52, 66)); d = ImageDraw.Draw(im)
    for i in range(4):
        x0 = 150 + i * 205
        d.rounded_rectangle((x0, 820, x0 + 165, 1140), 12, fill=(242, 228, 194), outline=GOLD, width=5)
        for j in range(5): d.line([(x0 + 24, 880 + j * 42), (x0 + 140, 880 + j * 42)], fill=INK, width=4)
    Q.counter(im, (W / 2, 520), "4", "ÖZGÜN 1215 NÜSHASI", ease(prog(t, a + 0.1, a + 0.45)), size=136)
    return im

def sc_end(t, a, b):
    im = K.bg((22, 28, 42), (38, 46, 68))
    K.big_text(im, (W / 2, 520), "MAGNA CARTA", size=96, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "ANAYASAL HUKUKUN TEMEL TAŞI", bg=BLUE, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_john), (2, sc_runnymede), (3, sc_seal), (4, sc_rights),
        (5, sc_council), (6, sc_not_demo), (7, sc_annul), (8, sc_four), (9, sc_end)]
heads = {0: ("1215", "Magna Carta", "İNGİLTERE"), 3: ("BELGE", "63 Madde", "MÜHÜR"),
         6: ("GERÇEK", "Sınırlar", ""), 9: ("1215", "Magna Carta", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 58), 0.1); m.bed(K.wind(dur, 100, fc=400), 0.05)
    m.add(ep.s(3), K.hit(120, 140, 0.3), 0.18)
    m.add(ep.s(7), K.hit(85, 110, 0.4), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
