"""Malazgirt 1071 — bozkır, atlı okçular, savaş planı, çadırda diyalog, Anadolu haritası, açılan kapı."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s52_malazgirt")
BYZ, SEL, GOLD = (110, 40, 110), (30, 120, 130), (222, 180, 84)
KONST, MAL = (28.98, 41.01), (42.53, 39.14)
MAP = T.color_map(22, 48, 33, 45, 100, seed=71, kx=0.78)

def person(d, x, y, s, robe, head="crown", sit=False, kneel=False, a=255):
    hh = 0.62 if kneel else 1.0
    d.polygon([(x - 50 * s, y), (x - 36 * s, y - 190 * s * hh), (x + 36 * s, y - 190 * s * hh), (x + 50 * s, y)], fill=robe + (a,))
    d.rectangle((x - 8 * s, y - 190 * s * hh, x + 8 * s, y), fill=GOLD + (a,))
    hy = y - 190 * s * hh; d.ellipse((x - 30 * s, hy - 62 * s, x + 30 * s, hy), fill=(226, 190, 156, a))
    d.polygon([(x - 26 * s, hy - 14 * s), (x, hy + 34 * s), (x + 26 * s, hy - 14 * s)], fill=(70, 56, 46, a))
    if head == "crown":
        d.polygon([(x - 32 * s, hy - 50 * s), (x - 32 * s, hy - 86 * s), (x - 16 * s, hy - 70 * s), (x, hy - 94 * s), (x + 16 * s, hy - 70 * s), (x + 32 * s, hy - 86 * s), (x + 32 * s, hy - 50 * s)], fill=GOLD + (a,))
    elif head == "bork":
        d.polygon([(x - 34 * s, hy - 46 * s), (x - 24 * s, hy - 120 * s), (x + 24 * s, hy - 120 * s), (x + 34 * s, hy - 46 * s)], fill=(240, 236, 226, a))
        d.rectangle((x - 36 * s, hy - 56 * s, x + 36 * s, hy - 40 * s), fill=SEL + (a,))

def throne(d, x, y, s, col=(140, 90, 50)):
    d.rectangle((x - 90 * s, y - 320 * s, x + 90 * s, y), fill=col); d.rectangle((x - 110 * s, y - 120 * s, x + 110 * s, y - 90 * s), fill=GOLD)

def steppe(t, sky=((150, 190, 220), (246, 220, 170)), ground=(196, 170, 100)):
    im = K.bg(*sky); d = ImageDraw.Draw(im)
    K.mountains(d, 1050, 220, (150, 140, 130), seed=4, peaks=5, snow=(240, 240, 240))
    d.rectangle((0, 1050, W, H), fill=ground); return im, d

def sc_hook(t, a, b):
    im = K.bg((70, 40, 40), (150, 100, 60)); d = ImageDraw.Draw(im)
    for k in range(9): d.line([(k * 135, 400), (540, 220)], fill=(120, 60, 40), width=6)
    d.rectangle((0, 1450, W, H), fill=(120, 60, 50))
    throne(d, 740, 1460, 1.0); person(d, 740, 1460, 1.5, SEL, "bork")
    u = ease(prog(t, ep.at("önüne"), ep.at("önüne") + 0.8))
    person(d, 120 + 200 * u, 1480, 1.4, BYZ, "crown", kneel=True)
    T.tag(im, (W / 2, 560), "BİZANS İMPARATORU ESİR", bg=BYZ, size=40, a=ease(prog(t, ep.at("esir"), ep.at("esir") + 0.4)))
    return im

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_march(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.3, b - 0.2))
        T.arrow(im, [P(KONST), P((32, 40.2)), P((38, 39.8)), P(MAL)], u, col=BYZ, w=30)
        T.army(im, tuple(P(KONST) + (40, 120)), BYZ, GOLD, n=(5, 3), s=2.6, hat="shako", t=t, label="ROMANOS")
        T.tag(im, tuple(P(KONST) + (0, -60)), "KONSTANTİNOPOLİS", bg=(60, 50, 40), size=24)
        T.tag(im, tuple(P(MAL) + (0, -60)), "MALAZGİRT", bg=SEL, size=28, a=ease(prog(t, b - 1.5, b - 1)))
    return mp(t, [(a, 33, 39.5, 20), (b, 37, 39.5, 20)], ex)

def sc_sultan(t, a, b):
    im, d = steppe(t, ((240, 170, 110), (255, 226, 170)))
    T.rider(d, 540, 1300, 3.2, coat=SEL, horse=(150, 110, 70), wings=False, t=t * 0.5)
    d.line([(420, 1180), (420, 800)], fill=(80, 60, 40), width=8); d.polygon([(420, 800), (560, 830 + math.sin(t * 3) * 10), (420, 880)], fill=SEL)
    T.tag(im, (W / 2, 520), "SULTAN ALPARSLAN", bg=SEL, size=48, a=ease(prog(t, ep.at("alparslan"), ep.at("alparslan") + 0.4)))
    return im

def sc_meet(t, a, b):
    def ex(im, P, t):
        m = P(MAL); u = ease(prog(t, a + 0.3, a + 1.6))
        T.army(im, tuple(m + (-260 + 60 * u, 120)), BYZ, GOLD, n=(6, 3), s=2.6, t=t, label="BİZANS")
        T.army(im, tuple(m + (260 - 60 * u, 120)), SEL, SEL, n=(5, 3), s=2.6, hat="turban", t=t, label="SELÇUKLU")
        T.tag(im, tuple(m + (0, -60)), "MALAZGİRT", bg=(60, 50, 40), size=28)
        T.tag(im, (W / 2, 560), "26 AĞUSTOS 1071", bg=(40, 36, 34), size=44, a=ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 41, 39.3, 9), (b, 42.5, 39.1, 5)], ex)

def sc_archers(t, a, b):
    im, d = steppe(t)
    back = ease(prog(t, ep.at("geri"), ep.at("geri") + 1.0)) - ease(prog(t, ep.at("yine"), ep.at("yine") + 0.8))
    for r_ in range(2):
        for k in range(5):
            x = 100 + k * 200 + (t - a) * 120 * (1 - 2 * back) - r_ * 80; y = 1250 + r_ * 220
            T.rider(d, x, y, 1.8, coat=SEL, horse=(160, 120, 80), wings=False, t=t + k * 0.4)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(24):  # ok yağmuru
        ph = ((t - a) * 0.9 + k * 0.137) % 1; x = 200 + (k * 97) % 700 + ph * 500; y = 1000 - math.sin(ph * math.pi) * 400
        dx, dy = 40, -math.cos(ph * math.pi) * 40; dl.line([(x, y), (x + dx, y + dy)], fill=(40, 30, 20, 220), width=4)
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "ATLI OKÇULAR", bg=SEL, size=46, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "VUR · KAÇ · YİNE VUR", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("geri"), ep.at("geri") + 0.4)))
    return im

PLAN = None
def plan(t, chase=0.0, dukas=0.0, wrap=0.0):
    global PLAN
    if PLAN is None:
        PLAN = K.bg((206, 180, 110), (186, 160, 96)); dd = ImageDraw.Draw(PLAN); r = np.random.default_rng(5)
        for _ in range(300): x, y = r.random() * W, r.random() * H; dd.ellipse((x - 4, y - 2, x + 4, y + 2), fill=(170, 146, 86))
        for k in range(6): dd.ellipse((k * 200 - 60, 300 + (k % 2) * 60, k * 200 + 160, 420 + (k % 2) * 60), fill=(170, 150, 120))
    im = PLAN.copy()
    def blk(c, wh, col, lbl=None, a=1.0):
        lay = K.layer(); d = ImageDraw.Draw(lay); x, y = c; w, h = wh
        d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 8, fill=col + (int(255 * a),), outline=(255, 255, 255, int(200 * a)), width=3); im.alpha_composite(lay)
        if lbl: T.tag(im, (x, y - h / 2 - 24), lbl, bg=col, size=22, a=a)
    for k, x in enumerate((240, 540, 840)):
        blk((x + (k - 1) * 120 * chase, 1000 - 280 * chase + (k % 2) * 140 * chase), (220, 80), BYZ, "BİZANS" if k == 1 else None)
    blk((540, 1300 + 400 * dukas), (500, 70), (80, 50, 90), "ARKA BİRLİKLER (DUKAS)", a=1 - 0.6 * dukas)
    for k in range(4):
        ang = k * math.pi / 2 + 0.6 + t * 0.5 * (chase > 0); r = 420 - 180 * wrap
        cx, cy = 540 + math.cos(ang) * r, 760 + math.sin(ang) * r * 0.7 - 200 * (1 - chase)
        blk((cx, cy), (120, 70), SEL)
    if wrap:
        for k in range(4):
            ang = k * math.pi / 2 + 0.6; T.arrow(im, [(540 + math.cos(ang) * 520, 760 + math.sin(ang) * 360), (540 + math.cos(ang) * 200, 760 + math.sin(ang) * 140)], wrap, col=SEL, w=20)
    return im

def sc_chase(t, a, b):
    im = plan(t, chase=ease(prog(t, a, b)))
    T.tag(im, (W / 2, 330), "KOVALADIKÇA DAĞILDILAR", bg=BYZ, size=38, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

def sc_dusk(t, a, b):
    im, d = steppe(t, ((200, 100, 80), (250, 180, 120)), (140, 110, 70))
    turn = ease(prog(t, ep.at("geri"), ep.at("geri") + 0.8))
    x = 540; d.line([(x, 1400), (x, 900)], fill=(60, 40, 30), width=10)
    d.polygon([(x, 900), (x + (1 - 2 * turn) * 180, 940), (x, 990)], fill=BYZ)
    T.army(im, (540, 1500), BYZ, GOLD, n=(10, 2), s=2.8, t=t)
    tq = ep.s(7)
    if t > tq:
        for k, xx in enumerate((200, 420, 660, 880)): K.big_text(im, (xx, 1220 - (k % 2) * 60), "?", size=90, col=(255, 240, 200), a=ease(prog(t, tq + k * 0.2, tq + k * 0.2 + 0.3)))
    T.tag(im, (W / 2, 520), "AKŞAM: GERİ ÇEKİLME EMRİ", bg=BYZ, size=38, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "BOZGUN SANDILAR", bg=(40, 36, 34), size=40, a=ease(prog(t, ep.at("bozgun"), ep.at("bozgun") + 0.4)))
    return im

def sc_dukas(t, a, b):
    im = plan(t, chase=1, dukas=ease(prog(t, ep.at("birliklerini"), b)))
    T.arrow(im, [(540, 1350), (540, 1700)], ease(prog(t, ep.at("birliklerini"), b)), col=(80, 50, 90), w=24)
    T.tag(im, (W / 2, 330), "ANDRONİKOS DUKAS", bg=(80, 50, 90), size=40, a=ease(prog(t, ep.at("andronikos"), ep.at("andronikos") + 0.4)))
    return im

def sc_wrap(t, a, b):
    im = plan(t, chase=1, dukas=1, wrap=ease(prog(t, a, a + 1.6)))
    T.tag(im, (W / 2, 330), "ORDU ÇÖZÜLDÜ", bg=BYZ, size=40, a=ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (W / 2, 1480), "İMPARATOR ESİR", bg=SEL, size=44, a=ease(prog(t, ep.at("esir"), ep.at("esir") + 0.4)))
    return im

def bubble(im, xy, s, a, w=820):
    if a <= 0: return
    lay = K.layer(); d = ImageDraw.Draw(lay); x, y = xy; f = T.font("serif_b", 46)
    d.rounded_rectangle((x - w / 2, y - 70, x + w / 2, y + 70), 30, fill=(255, 252, 240, int(245 * a)), outline=(40, 30, 20, int(255 * a)), width=4)
    d.text((x, y), s, font=f, fill=(30, 24, 20, int(255 * a)), anchor="mm"); im.alpha_composite(lay)

def sc_talk(t, a, b):
    im = K.bg((70, 40, 40), (150, 100, 60)); d = ImageDraw.Draw(im)
    for k in range(9): d.line([(k * 135, 400), (540, 220)], fill=(120, 60, 40), width=6)
    d.rectangle((0, 1450, W, H), fill=(120, 60, 50))
    throne(d, 760, 1460, 0.9); person(d, 760, 1460, 1.35, SEL, "bork"); person(d, 300, 1470, 1.3, BYZ, "crown", kneel=True)
    tq = ep.at("ben")
    bubble(im, (W / 2, 560), "Yerimde olsan ne yapardın?", ease(prog(t, tq, tq + 0.3)) * (1 - ease(prog(t, ep.s(11), ep.s(11) + 0.3))))
    bubble(im, (W / 2, 560), "Seni öldürürdüm.", ease(prog(t, ep.at("seni"), ep.at("seni") + 0.3)), w=600)
    T.tag(im, (W / 2, 430), "RİVAYETE GÖRE", bg=(40, 36, 34), size=30, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_free(t, a, b):
    im, d = steppe(t, ((150, 196, 230), (246, 230, 190)))
    T.rider(d, 300 + (t - a) * 160, 1320, 2.4, coat=BYZ, horse=(240, 236, 226), wings=False, t=t)
    T.tag(im, (W / 2, 520), "SERBEST BIRAKILDI", bg=SEL, size=44, a=ease(prog(t, ep.at("serbest"), ep.at("serbest") + 0.4)))
    T.tag(im, (W / 2, 640), "FİDYE + ANTLAŞMA", bg=(150, 110, 40), size=36, a=ease(prog(t, ep.at("fidye"), ep.at("fidye") + 0.4)))
    return im

def sc_throne(t, a, b):
    im = K.bg((60, 30, 70), (140, 90, 120)); d = ImageDraw.Draw(im)
    for k in range(5): d.rectangle((100 + k * 220, 400, 150 + k * 220, 1450), fill=(170, 140, 110))
    d.rectangle((0, 1450, W, H), fill=(90, 50, 70)); throne(d, 540, 1460, 1.2, col=(120, 30, 90))
    u = ease(prog(t, ep.at("tahtını"), ep.at("tahtını") + 0.6))
    person(d, 540, 1460, 1.4, (70, 70, 120), "crown", a=int(255 * u))
    T.tag(im, (W / 2, 520), "TAHTINI KAYBETTİ", bg=BYZ, size=46, a=ease(prog(t, ep.at("kaybetmişti"), ep.at("kaybetmişti") + 0.4)))
    return im

def sc_spread(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, ep.at("türk"), b))
        T.tag(im, (W / 2, 560), "BİZANS'TA İÇ SAVAŞ", bg=BYZ, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
        for k, dst in enumerate(((36, 39.2), (33, 38), (30, 39.5), (35, 41), (38, 37.5))):
            T.arrow(im, [P(MAL), P(((MAL[0] + dst[0]) / 2, (MAL[1] + dst[1]) / 2 + 0.4)), P(dst)], ease(prog(t, ep.at("türk") + k * 0.3, b)), col=SEL, w=20)
        T.tag(im, tuple(P((34, 39)) + (0, 80)), "ANADOLU", bg=SEL, size=40, a=u)
    return mp(t, [(a, 36, 39.3, 22), (b, 35, 39.3, 21)], ex)

def sc_end(t, a, b):
    im = K.bg((120, 170, 210), (250, 230, 180)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1300, W, H), fill=(196, 170, 100))
    u = ease(prog(t, ep.at("kapılarını"), ep.at("kapılarını") + 1.5))
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(10): dl.ellipse((540 - 60 - k * 50, 900 - 60 - k * 50, 540 + 60 + k * 50, 900 + 60 + k * 50), fill=(255, 236, 170, int(22 * u)))
    im.alpha_composite(lay)
    d.rectangle((150, 500, 930, 1300), fill=(150, 120, 90)); d.rectangle((260, 620, 820, 1300), fill=(255, 236, 180))
    w = 280 * (1 - u)
    d.rectangle((260, 620, 260 + w, 1300), fill=(110, 70, 40)); d.rectangle((820 - w, 620, 820, 1300), fill=(110, 70, 40))
    K.big_text(im, (W / 2, 440), "1071", size=120, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 1450), "ANADOLU'NUN KAPILARI", bg=SEL, size=40, a=u)
    return im

cuts = [(0, sc_hook), (1, sc_march), (2, sc_sultan), (3, sc_meet), (4, sc_archers), (5, sc_chase), (6, sc_dusk), (8, sc_dukas), (9, sc_wrap),
        (10, sc_talk), (12, sc_free), (13, sc_throne), (14, sc_spread), (15, sc_end)]
heads = {0: ("1071", "Malazgirt", "ANADOLU"), 1: ("1071", "Sefer", "BİZANS"), 2: ("1071", "Alparslan", "SELÇUKLU"), 3: ("26 AĞUSTOS 1071", "Karşılaşma", "MALAZGİRT"),
         4: ("26 AĞUSTOS 1071", "Atlı okçular", "MALAZGİRT"), 6: ("26 AĞUSTOS 1071", "Akşam", "MALAZGİRT"), 8: ("26 AĞUSTOS 1071", "Çözülme", "MALAZGİRT"),
         10: ("1071", "Otağda", "MALAZGİRT"), 12: ("1071", "Serbest", ""), 13: ("1071", "Konstantinopolis", "BİZANS"), 14: ("1071 SONRASI", "Anadolu", ""), 15: ("1071", "Malazgirt", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 81, 600), 0.2)
    m.add(ep.s(4), K.gallop(ep.e(5) - ep.s(4), 4, 340), 0.3)
    for k in range(14): m.add(ep.s(4) + 0.3 + k * 0.32, K.hit(k, 900, 0.08), 0.12)  # ok vızıltısı
    m.add(ep.s(10), K.drone(8, 65), 0.15)
    m.add(ep.s(15), K.bell(294, 4), 0.15)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
