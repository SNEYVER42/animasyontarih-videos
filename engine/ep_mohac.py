"""Mohaç 1526 — kum saati, yukarıdan savaş planı (birlik blokları), şövalye hücumu, top hattı, kuşatma, dere, Buda."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s51_mohac")
OTT, HUN, GOLD = (176, 34, 38), (40, 110, 70), (220, 176, 80)
IST, MOH, BUDA = (28.98, 41.01), (18.68, 45.99), (19.04, 47.5)
MAP = T.color_map(12, 32, 39, 50, 110, seed=51, kx=0.72)

def hourglass(im, t, u, crown=1.0, crack=0.0):
    d = ImageDraw.Draw(im); cx, cy = W / 2, 1000
    d.rectangle((cx - 230, cy - 400, cx + 230, cy - 370), fill=(120, 80, 50)); d.rectangle((cx - 230, cy + 370, cx + 230, cy + 400), fill=(120, 80, 50))
    d.polygon([(cx - 190, cy - 370), (cx + 190, cy - 370), (cx + 20, cy), (cx + 190, cy + 370), (cx - 190, cy + 370), (cx - 20, cy)], fill=(220, 236, 240))
    top = 1 - u; ht = 330 * top
    if ht > 2: d.polygon([(cx - 180 * top, cy - ht), (cx + 180 * top, cy - ht), (cx + 12, cy - 8), (cx - 12, cy - 8)], fill=(230, 190, 110))
    hb = 330 * u; d.polygon([(cx - 180, cy + 368), (cx + 180, cy + 368), (cx + 180 - 160 * u, cy + 368 - hb), (cx - 180 + 160 * u, cy + 368 - hb)], fill=(230, 190, 110))
    if 0 < u < 1: d.line([(cx, cy), (cx, cy + 368 - hb)], fill=(230, 190, 110), width=5)
    if crown:  # taç
        y = cy - 500; A = int(255 * crown)
        d.polygon([(cx - 110, y + 60), (cx - 110, y - 30), (cx - 55, y + 10), (cx, y - 60), (cx + 55, y + 10), (cx + 110, y - 30), (cx + 110, y + 60)], fill=GOLD + (A,))
        for x in (-60, 0, 60): d.ellipse((cx + x - 12, y + 20, cx + x + 12, y + 44), fill=(170, 30, 40))
        if crack: d.line([(cx - 10, y - 50), (cx + 15, y), (cx - 8, y + 30), (cx + 5, y + 60)], fill=(40, 30, 20), width=8)

def sc_hook(t, a, b):
    im = K.bg((40, 50, 70), (120, 100, 80)); hourglass(im, t, ease(prog(t, ep.at("birkaç"), b + 0.5)))
    T.tag(im, (W / 2, 360), "500 YILLIK KRALLIK", bg=HUN, size=42, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 1490), "BİRKAÇ SAAT", bg=OTT, size=46, a=ease(prog(t, ep.at("birkaç"), ep.at("birkaç") + 0.4)))
    return im

def sc_march(t, a, b):
    cam = T.lerp_cam(MAP, [(a, 24, 44, 22), (b, 20, 45.5, 17)], t); im = T.to_pil(cam.render()); P = cam.p
    T.arrow(im, [P(IST), P((24, 42.6)), P((20.5, 44.8)), P(MOH)], ease(prog(t, a + 0.3, b - 0.3)), col=OTT, w=30)
    T.army(im, tuple(P(IST) + (-30, 110)), OTT, OTT, n=(5, 3), s=2.6, hat="turban", t=t, label="KANUNİ")
    T.tag(im, tuple(P(MOH) + (0, -70)), "MOHAÇ", bg=HUN, size=32, a=ease(prog(t, b - 1.2, b - 0.8)))
    T.tag(im, tuple(P(BUDA) + (0, -60)), "BUDA", bg=HUN, size=26)
    return im

def sc_compare(t, a, b):
    im = K.bg((236, 228, 210), (200, 186, 160)); d = ImageDraw.Draw(im)
    T.tag(im, (W / 2, 520), "KRAL II. LAJOS · 20 YAŞINDA", bg=HUN, size=36, a=ease(prog(t, a + 0.2, a + 0.6)))
    u = ease(prog(t, ep.at("ordusu"), ep.at("ordusu") + 1.2))
    for k, (lbl, col, n, hat) in enumerate((("OSMANLI", OTT, 40, "turban"), ("MACAR", HUN, 17, "shako"))):
        y = 760 + k * 430; d.text((100, y), lbl, font=T.font("sans_b", 46), fill=col, anchor="lm")
        lay = K.layer(); dl = ImageDraw.Draw(lay)
        for i in range(int(n * u)): T.soldier(dl, 120 + (i % 20) * 44, y + 120 + (i // 20) * 90, 2.2, col, hat)
        im.alpha_composite(lay)
    T.tag(im, (W / 2, 1560), "YARISINDAN KÜÇÜK", bg=(40, 36, 34), size=40, a=ease(prog(t, ep.at("yarısından"), ep.at("yarısından") + 0.4)))
    return im

# ---------- yukarıdan savaş planı ----------
def field():
    im = K.bg((120, 156, 84), (96, 136, 70)); d = ImageDraw.Draw(im); r = np.random.default_rng(3)
    for _ in range(400):
        x, y = r.random() * W, r.random() * H; d.ellipse((x - 3, y - 2, x + 3, y + 2), fill=(90, 124, 60))
    d.polygon([(860, 0), (1000, 0), (980, 600), (1040, 1100), (1000, H), (880, H), (920, 1100), (860, 600)], fill=(60, 130, 170))  # Tuna
    for k in range(30): x = 760 + (k * 37) % 120; y = 300 + k * 50; d.line([(x, y), (x + 4, y - 22)], fill=(70, 100, 60), width=3)  # bataklık sazları
    d.text((930, 1700), "TUNA", font=T.font("sans_b", 28), fill=(220, 240, 250), anchor="mm")
    return im
FIELD = None
def unit(im, c, wh, col, label=None, a=1.0, n=(6, 3)):
    lay = K.layer(); d = ImageDraw.Draw(lay); x, y = c; w, h = wh; A = int(255 * a)
    d.rounded_rectangle((x - w / 2 + 6, y - h / 2 + 8, x + w / 2 + 6, y + h / 2 + 8), 8, fill=(0, 0, 0, int(70 * a)))
    d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 8, fill=col + (A,), outline=(255, 255, 255, int(200 * a)), width=3)
    for i in range(n[0]):
        for j in range(n[1]):
            px = x - w / 2 + (i + 0.5) * w / n[0]; py = y - h / 2 + (j + 0.5) * h / n[1]; d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(255, 255, 255, int(150 * a)))
    im.alpha_composite(lay)
    if label: T.tag(im, (x, y - h / 2 - 26), label, bg=col, size=22, a=a)

def plan(t, a, b, phase):
    global FIELD
    if FIELD is None: FIELD = field()
    im = FIELD.copy()
    # Macar hattı (yukarıda), Osmanlı (aşağıda)
    adv = ease(prog(t, ep.s(5), ep.s(6))) if phase >= 1 else 0
    brk = ease(prog(t, ep.s(8), ep.s(8) + 2)) if phase >= 2 else 0
    for k, x in enumerate((200, 420, 640)):
        y = 620 + 400 * adv; dx = (k - 1) * 300 * brk
        unit(im, (x + dx, y - 250 * brk + (k % 2) * 80 * brk), (190, 90), HUN, "ŞÖVALYELER" if k == 1 else None, a=1 - 0.45 * brk)
    unit(im, (420, 430), (520, 70), HUN, "MACAR PİYADE", a=1 - 0.5 * brk)
    ret = ease(prog(t, ep.at("geri"), ep.at("geri") + 1.2)) if phase >= 1 else 0
    unit(im, (420, 1130 + 110 * ret), (600, 70), OTT, "OSMANLI ÖN SAF", a=1)
    unit(im, (420, 1400), (640, 90), (120, 20, 26), "TOPLAR + YENİÇERİ", n=(12, 2))
    sp = ease(prog(t, ep.at("yanlardan"), ep.at("yanlardan") + 1.8)) if phase >= 2 else 0
    for s_ in (-1, 1):
        x = 420 + s_ * (420 - 120 * sp); y = 1180 - 600 * sp
        unit(im, (x, y), (130, 160), (200, 120, 40), "SİPAHİ", n=(3, 4))
        if sp: T.arrow(im, [(420 + s_ * 420, 1180), (420 + s_ * 380, 860), (420 + s_ * 300, 600)], sp, col=(200, 120, 40), w=20)
    if phase == 1 and adv: T.arrow(im, [(420, 700), (420, 990)], adv, col=HUN, w=26)
    return im

def sc_plan0(t, a, b):
    im = plan(t, a, b, 0)
    T.tag(im, (W / 2, 330), "29 AĞUSTOS 1526", bg=(40, 36, 34), size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 1520), "MOHAÇ OVASI", bg=(80, 110, 50), size=36, a=ease(prog(t, ep.at("mohaç"), ep.at("mohaç") + 0.4)))
    return im

def sc_charge(t, a, b):
    im = K.bg((150, 190, 214), (232, 214, 170)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1100), (500, 1040), (W, 1090), (W, H), (0, H)], fill=(130, 150, 80))
    for r_ in range(3):
        for k in range(6):
            x = -200 + (t - a) * 380 + k * 190 - r_ * 90; y = 1260 + r_ * 150
            T.rider(d, x, y, 1.7 + r_ * 0.2, coat=(200, 200, 210), horse=(90 + 20 * (k % 2), 70, 50), wings=False, t=t + k * 0.3)
    K.smoke(im, [(200, 1500), (500, 1550), (800, 1500)], t, a, col=(210, 190, 150), seed=2, rise=120, a=0.6)
    T.tag(im, (W / 2, 520), "AĞIR ZIRHLI ŞÖVALYELER", bg=HUN, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_plan1(t, a, b):
    im = plan(t, a, b, 1)
    T.tag(im, (W / 2, 330), "ÖN SAF GERİ ÇEKİLDİ", bg=OTT, size=38, a=ease(prog(t, ep.at("geri"), ep.at("geri") + 0.4)))
    return im

def sc_guns(t, a, b):
    im = K.bg((140, 160, 180), (220, 200, 160)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1150, W, H), fill=(120, 136, 76))
    tk = ep.at("kırıldı"); hit = ease(prog(t, tk - 0.4, tk + 0.6))
    for k in range(6):  # gelen şövalyeler (uzakta)
        x = 120 + k * 170; T.rider(d, x, 1150 - 40 * hit, 0.9, coat=(200, 200, 210), horse=(100, 74, 54), wings=False, t=t * (1 - hit) + k)
    for k in range(5):  # toplar
        x = 120 + k * 210; y = 1520
        d.ellipse((x - 40, y - 10, x + 40, y + 70), fill=(80, 60, 40)); d.rounded_rectangle((x - 20, y - 40, x + 150, y), 14, fill=(60, 60, 64))
    T.army(im, (540, 1760), OTT, OTT, n=(12, 2), s=2.6, hat="turban", t=t)
    tf = [ep.at("topların") + k * 0.3 for k in range(5)] + [ep.at("kırıldı") + k * 0.25 for k in range(5)]
    pts = [(270 + k * 210, 1500) for k in range(5)] * 2
    K.flash(im, pts, t, tf, 50); K.smoke(im, pts[:5], t, tf[0], seed=5, rise=320)
    T.tag(im, (W / 2, 520), "TOPLAR VE YENİÇERİLER", bg=OTT, size=40, a=ease(prog(t, ep.at("topların"), ep.at("topların") + 0.4)))
    T.tag(im, (W / 2, 640), "HÜCUM KIRILDI", bg=(40, 36, 34), size=44, a=ease(prog(t, tk, tk + 0.4)))
    return im

def sc_plan2(t, a, b):
    im = plan(t, a, b, 2)
    T.tag(im, (W / 2, 330), "SİPAHİLER KUŞATTI", bg=(200, 120, 40), size=38, a=ease(prog(t, ep.at("yanlardan"), ep.at("yanlardan") + 0.4)))
    T.tag(im, (W / 2, 1520), "MACAR ORDUSU DAĞILDI", bg=HUN, size=36, a=ease(prog(t, ep.at("dağıldı"), ep.at("dağıldı") + 0.4)))
    return im

def sc_creek(t, a, b):
    im = K.bg((60, 70, 90), (150, 120, 100)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1100, W, H), fill=(80, 100, 70)); d.polygon([(0, 1250), (W, 1200), (W, 1600), (0, 1650)], fill=(70, 90, 110))
    for k in range(12): y = 1260 + k * 30; x = ((t - a) * 120 + k * 90) % W; d.line([(x, y), (x + 140, y - 6)], fill=(120, 140, 160), width=3)
    u = ease(prog(t, ep.at("düştü"), ep.at("düştü") + 1.0))
    T.rider(d, 300 + 300 * min(u, 0.6), 1180 + 200 * u, 1.6, coat=(200, 200, 210), horse=(90, 70, 50), wings=False, t=t, a=int(255 * (1 - u * 0.9)))
    v = ease(prog(t, ep.at("boğuldu"), ep.at("boğuldu") + 0.6))
    if v:  # suda taç
        cx, y = 620 + (t - a) * 10, 1420 + math.sin(t * 2) * 6; A = int(255 * v)
        d.polygon([(cx - 50, y + 20), (cx - 50, y - 15), (cx - 25, y + 5), (cx, y - 30), (cx + 25, y + 5), (cx + 50, y - 15), (cx + 50, y + 20)], fill=GOLD + (A,))
    T.tag(im, (W / 2, 520), "KRAL KAÇARKEN", bg=HUN, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "TAŞKIN DEREDE BOĞULDU", bg=(30, 40, 60), size=38, a=ease(prog(t, ep.at("boğuldu"), ep.at("boğuldu") + 0.4)))
    return im

def sc_dusk(t, a, b):
    im = K.bg((240, 140, 90), (255, 210, 150)); d = ImageDraw.Draw(im)
    lay = K.layer(); ImageDraw.Draw(lay).ellipse((420, 820, 660, 1060), fill=(255, 220, 150, 230)); im.alpha_composite(lay)
    d.polygon([(0, 1100), (W, 1060), (W, H), (0, H)], fill=(90, 80, 60))
    for k in range(6):
        x = 100 + k * 180; d.line([(x, 1100), (x, 820 - (k % 2) * 60)], fill=(50, 40, 30), width=6)
        d.polygon([(x, 820 - (k % 2) * 60), (x + 110, 850 - (k % 2) * 60 + math.sin(t * 3 + k) * 8), (x, 880 - (k % 2) * 60)], fill=OTT)
    T.army(im, (540, 1400), (60, 40, 40), OTT, n=(14, 3), s=2.8, hat="turban", t=t)
    T.tag(im, (W / 2, 520), "AKŞAM OLMADAN BİTTİ", bg=(40, 36, 34), size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_buda(t, a, b):
    im = K.bg((140, 186, 220), (240, 224, 190)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1250, W, H), fill=(60, 130, 170)); d.polygon([(0, 1250), (0, 900), (200, 820), (500, 860), (700, 900), (700, 1250)], fill=(130, 140, 90))
    for k in range(7):
        x = 60 + k * 90; h = 120 + (k * 37) % 100; d.rectangle((x, 900 - h, x + 80, 960), fill=(230, 214, 180)); d.polygon([(x - 6, 900 - h), (x + 40, 860 - h), (x + 86, 900 - h)], fill=(160, 70, 50))
    d.rectangle((300, 560, 380, 900), fill=(220, 206, 170)); d.polygon([(290, 560), (340, 470), (390, 560)], fill=(80, 110, 80))
    T.army(im, (680 - (t - a) * 50, 1160), OTT, OTT, n=(8, 3), s=2.6, hat="turban", t=t, march=True)
    T.tag(im, (W / 2, 520), "BUDA", bg=HUN, size=48, a=ease(prog(t, ep.at("buda"), ep.at("buda") + 0.4)))
    T.tag(im, (W / 2, 640), "BİRKAÇ HAFTA SONRA", bg=OTT, size=36, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_split(t, a, b):
    cam = T.lerp_cam(MAP, [(a, 19.5, 47, 12), (b, 19.5, 47, 11)], t); im = T.to_pil(cam.render()); P = cam.p
    u = ease(prog(t, ep.at("ikiye"), ep.at("ikiye") + 1.0)); lay = K.layer(); d = ImageDraw.Draw(lay)
    c = P((19.5, 47.3)); d.ellipse((c[0] - 380, c[1] - 260, c[0] + 380, c[1] + 260), fill=HUN + (110,))
    if u:
        d.pieslice((c[0] - 380, c[1] - 260, c[0] + 380, c[1] + 260), 90, 270, fill=(60, 80, 150, int(150 * u)))
        d.pieslice((c[0] - 380, c[1] - 260, c[0] + 380, c[1] + 260), 270, 90, fill=(140, 60, 160, int(150 * u)))
        d.line([(c[0], c[1] - 300), (c[0], c[1] + 300)], fill=(255, 255, 255, int(230 * u)), width=8)
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "TAHT BOŞ KALDI", bg=(40, 36, 34), size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "ÜLKE İKİYE BÖLÜNDÜ", bg=(140, 60, 160), size=38, a=u)
    return im

def sc_end(t, a, b):
    im = K.bg((30, 34, 50), (90, 70, 60)); hourglass(im, t, 1.0, crack=ease(prog(t, ep.at("sonu"), ep.at("sonu") + 0.4)))
    K.big_text(im, (W / 2, 1500), "1526", size=110, a=ease(prog(t, a + 0.3, a + 0.8)))
    return im

cuts = [(0, sc_hook), (1, sc_march), (2, sc_compare), (3, sc_plan0), (4, sc_charge), (5, sc_plan1), (6, sc_guns), (8, sc_plan2), (9, sc_creek),
        (10, sc_dusk), (11, sc_buda), (12, sc_split), (13, sc_end)]
heads = {0: ("1526", "Mohaç", "MACARİSTAN"), 1: ("1526", "Sefer", "OSMANLI"), 2: ("1526", "İki ordu", ""), 3: ("29 AĞUSTOS 1526", "Savaş planı", "MOHAÇ"),
         4: ("29 AĞUSTOS 1526", "Hücum", "MOHAÇ"), 6: ("29 AĞUSTOS 1526", "Top hattı", "MOHAÇ"), 8: ("29 AĞUSTOS 1526", "Kuşatma", "MOHAÇ"),
         9: ("29 AĞUSTOS 1526", "Kral Lajos", "MOHAÇ"), 10: ("29 AĞUSTOS 1526", "Akşam", "MOHAÇ"), 11: ("EYLÜL 1526", "Buda", "MACARİSTAN"),
         12: ("1526", "Bölünme", "MACARİSTAN"), 13: ("1526", "Mohaç", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 61, 500), 0.12)
    m.add(ep.s(4), K.gallop(ep.e(5) - ep.s(4) + 0.5, 3, 360), 0.3)
    for k in range(5): m.add(ep.at("topların") + k * 0.3, K.boom(1.4, k, 44), 0.45)
    for k in range(5): m.add(ep.at("kırıldı") + k * 0.25, K.boom(1.2, k + 9, 50), 0.4)
    m.add(ep.s(9), K.sea(4, 7) * 0.6, 0.3)
    m.add(ep.s(13), K.bell(196, 4), 0.15)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
