"""Lizbon Büyük Depremi (1755) — 1 Kasım sarsıntı, yangın, tsunami, Aydınlanma, Pombal ızgara planı."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s122_lizbon_depremi")
PT, RED, GOLD, SEA = (34, 118, 68), (206, 46, 38), (222, 180, 68), (34, 102, 152)
LIS = (-9.14, 38.72)
MAP = T.color_map(-28, 6, 24, 54, 40, seed=122, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = T.to_pil(T.sea_bg(122, top=(30, 74, 116), bot=(14, 38, 68), hz=880))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 880), fill=(116, 140, 166))
    u = ease(prog(t, a + 0.08, b - 0.1))
    d.pieslice((-80, 760 - u * 160, W + 80, 1180), 180, 360, fill=(44, 122, 174))
    T.tag(im, (W / 2, 430), "ASIL FELAKET DENİZDEN GELDİ", bg=RED, size=34)
    return im

def sc_quake(t, a, b):
    def ex(im, P, t):
        Q.waves_ring(im, P(LIS)[0], P(LIS)[1], (t * 0.65) % 1.0, col=RED, max_r=380)
        Q.marker(im, P(LIS), a + 0.1, t, col=RED, r=18)
        T.tag(im, tuple(P(LIS) + (0, -68)), "LİZBON", bg=RED, size=28)
        T.year_card(im, W / 2, 520, "1755", "1 KASIM SABAHI · SARSINTI", ease(prog(t, a + 0.1, a + 0.45)))
    return mp(t, [(a, -9.2, 38.8, 13), (b, -9.1, 38.7, 11)], ex)

def sc_collapse(t, a, b):
    im = K.bg((68, 56, 48), (118, 92, 68)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1260, W, H), fill=(76, 66, 56))
    sh = int(math.sin(t * 28) * 10)
    for bx, bh, tilt in ((180, 320, 18), (440, 440, -24), (720, 360, 22)):
        d.polygon([(bx + sh, 1260), (bx + 160 + sh, 1260), (bx + 160 + tilt + sh, 1260 - bh), (bx + tilt + sh, 1260 - bh)], fill=(196, 174, 144), outline=(86, 68, 52), width=4)
    T.tag(im, (W / 2, 430), "KİLİSELER VE BİNLERCE YAPI ÇÖKTÜ", bg=RED, size=32)
    return im

def sc_fire(t, a, b):
    im = K.bg((42, 20, 18), (96, 36, 20)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1260, W, H), fill=(32, 20, 18))
    for i in range(10):
        fx = 120 + i * 94; hh = 190 + 90 * math.sin(t * 7 + i * 0.9)
        d.polygon([(fx - 52, 1260), (fx, 1260 - hh), (fx + 52, 1260)], fill=(230, 82, 34))
        d.polygon([(fx - 28, 1260), (fx, 1260 - hh * 0.65), (fx + 28, 1260)], fill=(252, 212, 88))
    T.tag(im, (W / 2, 430), "RÜZGÂRLA BÜYÜYEN ŞEHİR YANGINI", bg=RED, size=32)
    return im

def sc_shore(t, a, b):
    im = K.bg((118, 152, 178), (212, 198, 172)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, 1340), fill=SEA)
    d.rectangle((0, 1340, W, H), fill=(168, 148, 120))
    for i in range(12):
        px = 140 + i * 74
        d.ellipse((px - 16, 1280, px + 16, 1312), fill=(52, 44, 38))
        d.rectangle((px - 12, 1312, px + 12, 1380), fill=(76, 62, 52))
    T.tag(im, (W / 2, 430), "BİNLERCE İNSAN TEJO KIYISINDA", bg=SEA, size=32)
    return im

def sc_tsunami(t, a, b):
    im = T.to_pil(T.sea_bg(123, top=(24, 68, 112), bot=(10, 32, 62), hz=900))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 900), fill=(104, 126, 148))
    u = ease(prog(t, a + 0.05, b - 0.1))
    wx = 120 + u * 520
    d.pieslice((wx - 360, 620, wx + 360, 1240), 180, 360, fill=(38, 128, 184), outline=(232, 246, 255), width=12)
    T.tag(im, (W / 2, 430), "DEV TSUNAMİ DALGALARI", bg=SEA, size=38)
    return im

def sc_loss(t, a, b):
    im = K.bg((24, 28, 38), (44, 36, 36))
    Q.chart(im, (180, 860, W - 180, 1280), [0.1, 0.35, 0.72, 0.92, 0.98], ease(prog(t, a + 0.15, b - 0.15)), col=RED, label="ÜÇLÜ FELAKET ETKİSİ", ylab=("SARSINTI", "YANGIN + DALGA"))
    Q.counter(im, (W / 2, 520), "ON BİNLER", "TAHMİNİ CAN KAYBI", ease(prog(t, a + 0.1, a + 0.45)), size=96)
    return im

def sc_enlight(t, a, b):
    im, d = Q.room(wall=(216, 202, 174), floor=(118, 86, 54))
    Q.person(im, 320, 1430, 0.98, (54, 68, 98), beard=(92, 82, 74), arm=0.3)
    Q.person(im, 760, 1430, 0.98, (112, 58, 48), beard=(62, 50, 42), arm=0.6)
    Q.bubble(im, (W / 2, 560), "KADER Mİ · DOĞA MI?", ease(prog(t, a + 0.1, a + 0.45)), w=640, size=44)
    return im

def sc_pombal(t, a, b):
    im = K.bg((24, 48, 72), (34, 68, 98)); d = ImageDraw.Draw(im)
    for x in range(200, 920, 120): d.line([(x, 680), (x, 1260)], fill=(232, 240, 248), width=8)
    for y in range(680, 1300, 116): d.line([(200, y), (880, y)], fill=(232, 240, 248), width=8)
    for x in range(260, 860, 120):
        for y in range(738, 1220, 116):
            d.rectangle((x - 32, y - 32, x + 32, y + 32), fill=GOLD, outline=(250, 242, 214), width=2)
    T.tag(im, (W / 2, 430), "MARKİ DE POMBAL · DEPREM PLANI", bg=PT, size=30)
    return im

def sc_end(t, a, b):
    im = K.bg((24, 30, 44), (38, 52, 74))
    K.big_text(im, (W / 2, 520), "LİZBON 1755", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "DOĞA VE DÜŞÜNCE DÜNYASINI SARSTI", bg=RED, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_quake), (2, sc_collapse), (3, sc_fire), (4, sc_shore),
        (5, sc_tsunami), (6, sc_loss), (7, sc_enlight), (8, sc_pombal), (9, sc_end)]
heads = {0: ("1755", "Lizbon Depremi", "PORTEKİZ"), 5: ("TSUNAMİ", "Üçlü Felaket", "ATLANTİK"),
         8: ("YENİ PLAN", "Pombal Izgarası", "MİMARİ"), 9: ("1755", "Lizbon Depremi", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 48), 0.11); m.bed(K.wind(dur, 130, fc=580), 0.09)
    m.add(ep.s(1), K.hit(65, 92, 0.55), 0.28)
    m.add(ep.s(5), K.hit(78, 104, 0.5), 0.24)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
