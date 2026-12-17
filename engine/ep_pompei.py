"""Pompei MS 79 — panorama, patlama, kül sütunu, kızgın bulut, kesit, alçı kalıplar."""
import math
import numpy as np
from PIL import ImageDraw, ImageFilter
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s50_pompei")
ROOF, WALLC, ASH = (190, 80, 54), (236, 214, 176), (150, 140, 132)

def volcano(d, cx, base, w, h, col=(110, 130, 80), top=(120, 100, 80), crater=0.0):
    d.polygon([(cx - w, base), (cx - w * 0.18, base - h), (cx + w * 0.18, base - h), (cx + w, base)], fill=col)
    d.polygon([(cx - w * 0.35, base - h * 0.62), (cx - w * 0.18, base - h), (cx + w * 0.18, base - h), (cx + w * 0.35, base - h * 0.62)], fill=top)
    if crater: d.ellipse((cx - w * 0.17, base - h - 14, cx + w * 0.17, base - h + 14), fill=(255, 140, 50))

def town(d, y, ash=0.0, seed=1, x0=0, n=11):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + i * 100 + r.integers(-10, 10); h = r.integers(90, 170); wc = tuple(int(c * (1 - ash) + ASH[j] * ash) for j, c in enumerate(WALLC))
        rc = tuple(int(c * (1 - ash) + ASH[j] * ash) for j, c in enumerate(ROOF))
        d.rectangle((x, y - h, x + 92, y), fill=wc); d.polygon([(x - 8, y - h), (x + 46, y - h - 40), (x + 100, y - h)], fill=rc)
        d.rectangle((x + 34, y - 50, x + 58, y), fill=(90, 70, 50))
    # tapınak
    tx = x0 + 520; wc = tuple(int(c * (1 - ash) + ASH[j] * ash) for j, c in enumerate((246, 238, 220)))
    d.polygon([(tx - 150, y - 250), (tx, y - 320), (tx + 150, y - 250)], fill=wc); d.rectangle((tx - 150, y - 250, tx + 150, y - 230), fill=wc)
    for k in range(6): d.rectangle((tx - 130 + k * 50, y - 230, tx - 110 + k * 50, y), fill=wc)

def panorama(t, erupt=0.0, ash=0.0, column=0.0, dark=0.0):
    sky1 = tuple(int(a * (1 - dark) + b * dark) for a, b in zip((120, 180, 226), (60, 50, 50)))
    sky2 = tuple(int(a * (1 - dark) + b * dark) for a, b in zip((246, 226, 186), (120, 90, 70)))
    im = K.bg(sky1, sky2); d = ImageDraw.Draw(im)
    if column:  # Plinius tipi kül sütunu (çam ağacı)
        lay = K.layer(); dl = ImageDraw.Draw(lay); cx = 700; top = 1040 - 1000 * column
        for k in range(26):
            y = 1040 - (1040 - top) * k / 25; w = 40 + 60 * k / 25 + 10 * math.sin(t * 2 + k)
            dl.ellipse((cx - w - 30, y - 60, cx + w + 30, y + 60), fill=(110, 100, 96, 230))
        for k in range(12):
            ang = k / 12 * math.pi; r = 260 * column; x = cx + math.cos(ang) * r * 1.6; yy = top + math.sin(ang) * -60
            dl.ellipse((x - 140 * column - 40, yy - 90, x + 140 * column + 40, yy + 90), fill=(130, 118, 110, 235))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
    volcano(d, 700, 1150, 520, 460, crater=erupt)
    d.rectangle((0, 1150, W, H), fill=(120, 150, 80)); d.polygon([(0, 1200), (300, 1150), (0, 1150)], fill=(50, 130, 170))
    d.rectangle((0, 1300, W, H), fill=(150, 160, 100))
    town(d, 1500, ash=ash)
    if erupt:
        lay = K.layer(); dl = ImageDraw.Draw(lay)
        for k in range(30):
            ph = ((t * 0.6 + k * 0.137) % 1); ang = -math.pi / 2 + (k % 7 - 3) * 0.25
            x = 700 + math.cos(ang) * 600 * ph + (k % 5 - 2) * 120 * ph; y = 690 + math.sin(ang) * 500 * ph + 600 * ph * ph
            dl.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 120 + (k % 3) * 40, 40, int(255 * (1 - ph) * erupt)))
        im.alpha_composite(lay)
    return im

def sc_hook(t, a, b):
    im = panorama(t, ash=1.0, dark=0.5); d = ImageDraw.Draw(im)
    d.rectangle((0, 1500, W, H), fill=(170, 160, 150))
    lay = K.layer(); K.snowfall(lay, t, 160, 0.6, seed=4, speed=0.3); im.alpha_composite(lay)
    T.tag(im, (W / 2, 560), "BİR GÜNDE", bg=(40, 36, 34), size=52, a=ease(prog(t, a + 0.3, a + 0.8)))
    T.tag(im, (W / 2, 680), "DONDU KALDI", bg=(150, 60, 30), size=42, a=ease(prog(t, ep.at("dondu"), ep.at("dondu") + 0.4)))
    return im

def sc_town(t, a, b):
    im = panorama(t); z = 1.25 - 0.2 * ease(prog(t, a, b)); im = K.zoom(im, z, 540, 1300)
    K.big_text(im, (W / 2, 520), "MS 79", size=130, a=fade(t, a + 0.2, ep.s(2) + 0.6))
    T.tag(im, (W / 2, 520), "POMPEİ", bg=ROOF, size=48, a=ease(prog(t, ep.at("pompei"), ep.at("pompei") + 0.4)) if t > ep.s(2) + 0.6 else 0)
    T.tag(im, (W / 2, 640), "VEZÜV DAĞI", bg=(80, 100, 60), size=38, a=ease(prog(t, ep.at("vezüv"), ep.at("vezüv") + 0.4)))
    T.tag(im, (W / 2, 760), "YANARDAĞ OLDUĞU BİLİNMİYORDU", bg=(40, 36, 34), size=32, a=ease(prog(t, ep.at("bilmiyordu"), ep.at("bilmiyordu") + 0.4)))
    return im

def sc_boom(t, a, b):
    tp = ep.at("patladı"); e = ease(prog(t, tp - 0.2, tp + 0.4))
    im = panorama(t, erupt=e, column=0.35 * ease(prog(t, tp, b + 2)))
    if 0 < t - tp < 0.6:
        lay = K.layer(); ImageDraw.Draw(lay).rectangle((0, 0, W, H), fill=(255, 230, 180, int(200 * (1 - (t - tp) / 0.6)))); im.alpha_composite(lay)
    shake = 6 * math.sin(t * 50) * max(0, 1 - abs(t - tp - 0.3) * 2); im = K.zoom(im, 1.02, 540 + shake, 960)
    T.tag(im, (W / 2, 520), "ÖĞLE SAATLERİ", bg=(150, 60, 30), size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_column(t, a, b):
    c = 0.35 + 0.65 * ease(prog(t, a, b)); im = panorama(t, erupt=1, column=c, dark=0.25 * c)
    T.tag(im, (W / 2, 1180), "KİLOMETRELERCE YÜKSEĞE", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("kilometrelerce"), ep.at("kilometrelerce") + 0.4)))
    return im

def sc_rain(t, a, b):
    dark = 0.6; im = K.bg((70, 60, 56), (130, 110, 90)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1450, W, H), fill=(120, 110, 100)); town(d, 1450, ash=0.4 + 0.4 * prog(t, a, b), seed=3)
    tc = ep.at("çöktü")
    if t > tc:  # çöken çatı
        u = ease(prog(t, tc, tc + 0.5)); d.polygon([(400, 1300 + 100 * u), (446, 1260 + 120 * u), (500, 1300 + 100 * u)], fill=(120, 100, 90))
    lay = K.layer(); dl = ImageDraw.Draw(lay); r = np.random.default_rng(2)
    for _ in range(260):
        x0, y0, v, s = r.random() * W, r.random() * H, 0.6 + r.random(), 3 + r.random() * 7
        x = (x0 + t * 60 * v) % W; y = (y0 + t * 500 * v) % H
        dl.ellipse((x - s, y - s, x + s, y + s), fill=(200, 190, 180, 200) if s < 7 else (90, 80, 76, 230))
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "TAŞ VE KÜL YAĞMURU", bg=(40, 36, 34), size=42, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "DAMLAR ÇÖKTÜ", bg=(150, 60, 30), size=36, a=ease(prog(t, tc, tc + 0.4)))
    return im

def runner(d, x, y, s, t, col=(220, 200, 170)):
    ph = math.sin(t * 10 + x * 0.1) * 14 * s
    d.ellipse((x - 12 * s, y - 92 * s, x + 12 * s, y - 68 * s), fill=(200, 160, 130)); d.polygon([(x - 18 * s, y - 68 * s), (x + 18 * s, y - 68 * s), (x + 22 * s, y - 10 * s), (x - 22 * s, y - 10 * s)], fill=col)
    d.line([(x - 6 * s, y - 10 * s), (x - 6 * s + ph, y + 30 * s)], fill=(120, 90, 70), width=int(7 * s)); d.line([(x + 6 * s, y - 10 * s), (x + 6 * s - ph, y + 30 * s)], fill=(120, 90, 70), width=int(7 * s))

def sc_flee(t, a, b):
    im = K.bg((90, 80, 76), (160, 140, 120)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1400, W, H), fill=(130, 120, 110)); town(d, 1400, ash=0.6, seed=5)
    for k in range(7): runner(d, (k * 170 + (t - a) * 260) % (W + 200) - 100, 1580 + (k % 3) * 40, 1.6, t, col=[(200, 70, 60), (230, 210, 170), (90, 110, 150)][k % 3])
    tb = ep.at("bazıları")
    for x in (240, 640):
        d.rectangle((x - 30, 1300, x + 30, 1400), fill=(255, 200, 120) if t > tb else (90, 70, 50))
    T.tag(im, (W / 2, 520), "BİRÇOĞU KAÇTI", bg=(150, 60, 30), size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "BAZILARI EVDE BEKLEDİ", bg=(40, 36, 34), size=36, a=ease(prog(t, tb, tb + 0.4)))
    return im

def sc_flow(t, a, b):
    u = ease(prog(t, ep.at("kızgın"), ep.s(9) + 1.5)); im = panorama(t, erupt=1, column=1, ash=0.6, dark=0.55)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    front = 700 + 1000 * u
    for k in range(90):  # yamaçtan inip şehri örten kızgın bulut
        f = (k * 0.618) % 1; y = 700 + (front - 700) * f; spread = 120 + 700 * f
        x = 700 + ((k * 0.37) % 1 - 0.5) * 2 * spread; r = 70 + 90 * f + 20 * math.sin(t * 3 + k)
        if u <= 0: break
        dl.ellipse((x - r, y - r, x + r, y + r), fill=(120 + 50 * (k % 2), 100 + 10 * (k % 3), 92, 245))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    T.tag(im, (W / 2, 520), "ERTESİ SABAH", bg=(40, 36, 34), size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "KIZGIN GAZ VE KÜL BULUTU", bg=(170, 60, 30), size=36, a=ease(prog(t, ep.at("kızgın"), ep.at("kızgın") + 0.4)))
    return im

def sc_plinius(t, a, b):
    im = K.bg((40, 50, 80), (180, 120, 90)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1100, W, H), fill=(40, 80, 110)); volcano(d, 760, 1100, 300, 260, col=(70, 70, 60), crater=1)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(10): dl.ellipse((700 - 60 - k * 20, 820 - k * 50 - 50, 820 + k * 20, 820 - k * 50 + 50), fill=(100, 90, 90, 200))
    im.alpha_composite(lay)
    pp = K.paper(560, 700, base=(240, 226, 196)); im.alpha_composite(pp, (60, 1180)); d = ImageDraw.Draw(im)
    for k in range(int(11 * prog(t, a + 0.3, b - 0.3))): d.line([(110, 1300 + k * 50), (560 - (k % 3) * 40, 1300 + k * 50)], fill=(60, 50, 40), width=5)
    d.text((340, 1240), "PLINIUS", font=T.font("serif_b", 50), fill=(90, 50, 30), anchor="mm")
    T.tag(im, (W / 2, 520), "KARŞI KIYIDAN İZLEDİ", bg=(40, 50, 80), size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "MEKTUPLARINDA ANLATTI", bg=(150, 60, 30), size=34, a=ease(prog(t, ep.at("mektuplarında"), ep.at("mektuplarında") + 0.4)))
    return im

def section(t, layers=1.0, grass=0.0, dig=0.0):
    im = K.bg((150, 196, 226), (236, 226, 200)); d = ImageDraw.Draw(im)
    gy = 760; d.rectangle((0, gy, W, H), fill=(120, 100, 80))
    cols = [(196, 186, 170), (170, 160, 146), (150, 140, 128), (186, 176, 160), (140, 130, 120)]
    for k in range(5):
        y0 = gy + k * 130 * layers; d.rectangle((0, y0, W, y0 + 130 * layers + 1), fill=cols[k])
    town(d, 1700, ash=0.3, seed=8)
    if grass: d.rectangle((0, gy - 30 * grass, W, gy), fill=(90, 150, 70))
    if dig:
        w = 380 * dig; d.polygon([(540 - w, gy), (540 + w, gy), (540 + w * 0.6, gy + 900 * dig), (540 - w * 0.6, gy + 900 * dig)], fill=(236, 226, 200))
    return im

def sc_buried(t, a, b):
    u = ease(prog(t, a, a + 2.0)); im = section(t, layers=u, grass=ease(prog(t, ep.at("yüzyıllarca"), ep.at("yüzyıllarca") + 1)))
    T.tag(im, (W / 2, 520), "METRELERCE KÜL", bg=(40, 36, 34), size=44, a=ease(prog(t, ep.at("metrelerce"), ep.at("metrelerce") + 0.4)))
    T.tag(im, (W / 2, 640), "YÜZYILLARCA UNUTULDU", bg=(80, 120, 60), size=36, a=ease(prog(t, ep.at("yüzyıllarca"), ep.at("yüzyıllarca") + 0.4)))
    return im

def sc_dig(t, a, b):
    im = section(t, grass=1, dig=ease(prog(t, a, b))); d = ImageDraw.Draw(im)
    for k in range(4):
        x = 380 + k * 110; y = 760 + 500 * ease(prog(t, a, b)) * (0.6 + 0.1 * k); sw = math.sin(t * 6 + k) * 20
        runner(d, x, y, 1.2, 0, col=(140, 100, 70)); d.line([(x + 20, y - 60), (x + 60 + sw, y + 10)], fill=(90, 70, 50), width=6)
    K.big_text(im, (W / 2, 520), "1748", size=140, a=ease(prog(t, a + 0.1, a + 0.5)))
    T.tag(im, (W / 2, 660), "KAZILAR BAŞLADI", bg=ROOF, size=40, a=ease(prog(t, ep.at("kazılar"), ep.at("kazılar") + 0.4)))
    return im

def body_shape(d, cx, cy, s, fill):
    d.ellipse((cx - 150 * s, cy - 40 * s, cx + 70 * s, cy + 40 * s), fill=fill); d.ellipse((cx + 60 * s, cy - 36 * s, cx + 130 * s, cy + 30 * s), fill=fill)
    d.polygon([(cx - 140 * s, cy), (cx - 230 * s, cy + 30 * s), (cx - 220 * s, cy + 50 * s), (cx - 120 * s, cy + 30 * s)], fill=fill)

def sc_cast(t, a, b):
    im = K.bg((200, 190, 176), (160, 150, 136)); d = ImageDraw.Draw(im)
    d.rectangle((90, 700, 990, 1400), fill=(150, 140, 128)); [d.line([(90, 700 + k * 60), (990, 700 + k * 60)], fill=(136, 126, 116), width=3) for k in range(12)]
    tp = ep.at("alçı"); pour = ease(prog(t, tp, tp + 1.6))
    body_shape(d, 560, 1060, 2.0, (40, 34, 30))  # boşluk
    if pour:
        lay = K.layer(); body_shape(ImageDraw.Draw(lay), 560, 1060, 2.0, (246, 244, 236, int(255 * pour))); im.alpha_composite(lay)
        d.line([(700, 500), (700, 1000)], fill=(246, 244, 236), width=int(14 * (1 - pour) + 2))
    T.tag(im, (W / 2, 520), "KÜLDE BOŞLUK", bg=(40, 36, 34), size=44, a=fade(t, a + 0.2, tp))
    T.tag(im, (W / 2, 520), "ALÇI DÖKÜLDÜ", bg=(120, 120, 130), size=44, a=ease(prog(t, tp, tp + 0.4)))
    return im

def sc_reveal(t, a, b):
    im = K.bg((226, 214, 190), (180, 166, 146)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1250, W, H), fill=(170, 156, 136))
    lay = K.layer(); dl = ImageDraw.Draw(lay); u = ease(prog(t, a + 0.2, a + 1.4))
    for k, (x, y, s) in enumerate(((330, 1180, 1.3), (760, 1260, 1.1), (520, 1500, 1.5))): body_shape(dl, x, y, s, (236, 232, 222, int(255 * u)))
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 560), "SON ANLARINDA DONMUŞ", bg=(40, 36, 34), size=40, a=ease(prog(t, ep.at("donmuş"), ep.at("donmuş") + 0.4)))
    return im

def sc_end(t, a, b):
    im = K.bg((240, 170, 120), (255, 226, 180)); d = ImageDraw.Draw(im)
    volcano(d, 700, 1150, 520, 460, col=(120, 120, 90))
    d.rectangle((0, 1150, W, H), fill=(180, 160, 120))
    for k in range(9):  # yıkık sütunlar
        x = 80 + k * 120; h = 200 + (k * 73) % 220; d.rectangle((x, 1500 - h, x + 36, 1500), fill=(236, 226, 204)); d.rectangle((x - 10, 1500 - h - 16, x + 46, 1500 - h), fill=(236, 226, 204))
    d.rectangle((0, 1500, W, 1540), fill=(200, 186, 160))
    K.big_text(im, (W / 2, 580), "POMPEİ", size=120, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 720), "O GÜNÜ HÂLÂ GÖSTERİYOR", bg=ROOF, size=38, a=ease(prog(t, ep.at("gösteriyor"), ep.at("gösteriyor") + 0.4)))
    return im

cuts = [(0, sc_hook), (1, sc_town), (4, sc_boom), (5, sc_column), (6, sc_rain), (7, sc_flee), (8, sc_flow), (10, sc_plinius), (11, sc_buried),
        (12, sc_dig), (13, sc_cast), (15, sc_reveal), (16, sc_end)]
heads = {0: ("MS 79", "Pompei", "İTALYA"), 1: ("MS 79", "Pompei", "NAPOLİ KÖRFEZİ"), 4: ("MS 79", "Patlama", "VEZÜV"), 6: ("MS 79", "Kül yağmuru", "POMPEİ"),
         8: ("MS 79", "Ertesi sabah", "POMPEİ"), 10: ("MS 79", "Tanık", "MİSENUM"), 11: ("SONRA", "Unutuluş", "POMPEİ"), 12: ("1748", "Kazılar", "POMPEİ"),
         13: ("1800'LER", "Alçı kalıplar", "POMPEİ"), 16: ("BUGÜN", "Pompei", "İTALYA")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 31, 350), 0.15)
    tp = ep.at("patladı"); m.add(tp, K.boom(4, 1, 32), 0.8); m.add(tp + 0.5, K.drone(14, 41) * np.linspace(1, 0.3, int(14 * K.SR)), 0.3)
    m.add(ep.s(6), K.crackle(8, 2, 40), 0.25)
    m.add(ep.at("kızgın"), K.drone(6, 36) * np.linspace(0.2, 1, int(6 * K.SR)), 0.4)
    m.add(ep.s(12), K.drone(14, 110) * 0.3, 0.15)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
