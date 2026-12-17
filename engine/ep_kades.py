"""Kadeş MÖ 1274 — müze vitrini, savaş arabaları, casuslar, yukarıdan plan, tapınak kabartması, antlaşma, kil tablet."""
import math
import numpy as np
from PIL import ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade

ep = K.Ep("s55_kades")
EGY, HIT, GOLD, SAND = (40, 90, 170), (160, 70, 40), (222, 180, 84), (226, 196, 140)
MEMPHIS, HATT, KAD = (31.25, 29.85), (34.61, 40.02), (36.51, 34.56)
MAP = T.color_map(24, 46, 24, 44, 90, seed=111, kx=0.82)

def tablet(d, cx, cy, s, col=(176, 120, 80), lines=1.0, a=255, broken=False):
    w, h = 220 * s, 300 * s
    pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2 + 10 * s), (cx + w / 2 - 6 * s, cy + h / 2), (cx - w / 2 + 4 * s, cy + h / 2 - 8 * s)]
    if broken: pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2 + 10 * s), (cx + w / 2 - 30 * s, cy + h / 3), (cx + 20 * s, cy + h / 2), (cx - w / 2 + 4 * s, cy + h / 2 - 8 * s)]
    d.polygon(pts, fill=col + (a,)); r = np.random.default_rng(1)
    for k in range(int(14 * lines)):
        y = cy - h / 2 + 24 * s + k * 19 * s
        for j in range(9):
            x = cx - w / 2 + 18 * s + j * 21 * s + r.integers(-3, 3)
            d.polygon([(x, y), (x + 10 * s, y + 3 * s), (x + 2 * s, y + 9 * s)], fill=tuple(int(c * 0.6) for c in col) + (a,))

def museum(t, a, glow=1.0):
    im = K.bg((30, 26, 24), (70, 60, 50)); d = ImageDraw.Draw(im)
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    for k in range(9): dl.polygon([(540 - 60 - k * 30, 300), (540 + 60 + k * 30, 300), (540 + 260 + k * 30, 1300), (540 - 260 - k * 30, 1300)], fill=(255, 236, 190, int(8 * glow)))
    im.alpha_composite(lay)
    d.rectangle((260, 1300, 820, 1500), fill=(60, 50, 44)); d.rectangle((300, 820, 780, 1300), outline=(200, 220, 230), width=4)
    tablet(d, 540, 1060, 1.3, broken=True)
    return im

def sc_hook(t, a, b):
    im = museum(t, a)
    T.tag(im, (W / 2, 520), "EN ESKİ BARIŞ ANTLAŞMALARINDAN BİRİ", bg=GOLD, fg=(30, 24, 20), size=32, a=ease(prog(t, ep.at("barış"), ep.at("barış") + 0.4)))
    T.tag(im, (W / 2, 640), "İSTANBUL", bg=(150, 40, 40), size=42, a=ease(prog(t, ep.at("istanbul'da"), ep.at("istanbul'da") + 0.4)))
    return im

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_map(t, a, b):
    def ex(im, P, t):
        K.big_text(im, (W / 2, 520), "MÖ 1274", size=110, a=fade(t, a + 0.2, ep.s(2)))
        u = ease(prog(t, ep.at("mısır"), ep.at("karşılaştı")))
        T.arrow(im, [P(MEMPHIS), P((33.5, 31.5)), P((35.5, 33.3)), P(KAD)], u, col=EGY, w=26)
        T.arrow(im, [P(HATT), P((36, 38)), P((36.8, 36)), P(KAD)], ease(prog(t, ep.at("hitit"), ep.at("karşılaştı"))), col=HIT, w=26)
        T.tag(im, tuple(P(MEMPHIS) + (0, 60)), "MISIR · II. RAMSES", bg=EGY, size=26, a=ease(prog(t, ep.at("mısır"), ep.at("mısır") + 0.4)))
        T.tag(im, tuple(P(HATT) + (0, -60)), "HİTİT · MUVATALLİ", bg=HIT, size=26, a=ease(prog(t, ep.at("hitit"), ep.at("hitit") + 0.4)))
        T.tag(im, tuple(P(KAD) + (80, 0)), "KADEŞ", bg=(60, 50, 40), size=30, a=ease(prog(t, ep.at("kadeş"), ep.at("kadeş") + 0.4)))
    return mp(t, [(a, 33.5, 34.5, 18), (b, 35, 34.5, 15)], ex)

def chariot(d, x, y, s, t, col, horse=(160, 120, 80), dirn=1, a=255):
    g = math.sin(t * 12 + x * 0.05) * 3 * s
    for k, lx in enumerate((50, 70)):
        sw = math.sin(t * 14 + k * 1.7) * 14
        d.line([(x + dirn * (lx + 40) * s, y - 10 * s), (x + dirn * (lx + 40 + sw) * s, y + 30 * s)], fill=horse + (a,), width=max(2, int(5 * s)))
    d.ellipse((x + dirn * 60 * s - 45 * s, y - 50 * s + g, x + dirn * 60 * s + 45 * s, y - 10 * s + g), fill=horse + (a,))
    d.polygon([(x + dirn * 95 * s, y - 40 * s + g), (x + dirn * 125 * s, y - 75 * s + g), (x + dirn * 135 * s, y - 64 * s + g), (x + dirn * 110 * s, y - 25 * s + g)], fill=horse + (a,))
    d.line([(x, y - 30 * s), (x + dirn * 60 * s, y - 30 * s)], fill=(90, 60, 30, a), width=max(2, int(4 * s)))
    d.rectangle((x - 30 * s, y - 70 * s, x + 10 * s, y - 20 * s), fill=col + (a,))
    r = 26 * s; d.ellipse((x - 10 * s - r, y - 10 * s - r, x - 10 * s + r, y - 10 * s + r), outline=(90, 60, 30, a), width=max(2, int(5 * s)))
    d.rectangle((x - 22 * s, y - 120 * s, x - 2 * s, y - 70 * s), fill=(220, 190, 150, a)); d.ellipse((x - 24 * s, y - 145 * s, x + 2 * s, y - 118 * s), fill=(190, 140, 100, a))
    d.line([(x - 2 * s, y - 110 * s), (x + dirn * 50 * s, y - 150 * s)], fill=(80, 60, 40, a), width=max(2, int(3 * s)))

def desert(sky=((140, 190, 226), (250, 226, 176))):
    im = K.bg(*sky); d = ImageDraw.Draw(im)
    d.polygon([(0, 1100), (300, 1050), (700, 1090), (W, 1040), (W, H), (0, H)], fill=SAND); d.rectangle((0, 1300, W, H), fill=(214, 180, 120)); return im, d

def sc_ramses(t, a, b):
    im, d = desert()
    for k in range(4): chariot(d, -100 + (t - a) * 220 + k * 260, 1380 + (k % 2) * 140, 1.5, t + k, EGY)
    K.smoke(im, [(100, 1480), (400, 1560)], t, a, col=(230, 210, 170), seed=3, rise=100, a=0.5)
    T.tag(im, (W / 2, 520), "RAMSES ÖNDE", bg=EGY, size=44, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "HIZLA İLERLEDİ", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("hızla"), ep.at("hızla") + 0.4)))
    return im

def bubble(im, xy, s, a, w=820):
    if a <= 0: return
    lay = K.layer(); d = ImageDraw.Draw(lay); x, y = xy
    d.rounded_rectangle((x - w / 2, y - 70, x + w / 2, y + 70), 30, fill=(255, 252, 240, int(245 * a)), outline=(40, 30, 20, int(255 * a)), width=4)
    d.polygon([(x - 40, y + 68), (x, y + 130), (x + 20, y + 68)], fill=(255, 252, 240, int(245 * a)))
    d.text((x, y), s, font=T.font("serif_b", 50), fill=(30, 24, 20, int(255 * a)), anchor="mm"); im.alpha_composite(lay)

def sc_spies(t, a, b):
    im, d = desert(((230, 170, 110), (255, 220, 170)))
    for x in (380, 640):
        d.ellipse((x - 24, 1250, x + 24, 1298), fill=(160, 110, 80)); d.polygon([(x - 60, 1420), (x - 30, 1300), (x + 30, 1300), (x + 60, 1420)], fill=(120, 100, 80))
    T.tag(im, (W / 2, 520), "YAKALANAN İKİ CASUS", bg=HIT, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    bubble(im, (W / 2, 980), "Hitit ordusu çok uzakta!", ease(prog(t, ep.at("hitit", a), ep.at("hitit", a) + 0.3)))
    return im

PLANBG = None
def plan(t, hidden=1.0, strike=0.0, siege=0.0, relief=0.0):
    global PLANBG
    if PLANBG is None:
        PLANBG = K.bg((226, 200, 146), (210, 182, 126)); dd = ImageDraw.Draw(PLANBG)
        dd.line([(760, 0), (720, 500), (800, 1000), (760, 1500), (820, H)], fill=(70, 130, 170), width=46)  # Asi nehri
        dd.ellipse((560, 520, 860, 820), fill=(180, 150, 110), outline=(120, 90, 60), width=8)
        dd.text((710, 670), "KADEŞ", font=T.font("sans_b", 34), fill=(70, 50, 30), anchor="mm")
        dd.text((830, 1800), "ASİ NEHRİ", font=T.font("sans_b", 24), fill=(40, 80, 120), anchor="mm")
    im = PLANBG.copy()
    def blk(c, wh, col, lbl=None, a=1.0):
        lay = K.layer(); d = ImageDraw.Draw(lay); x, y = c; w, h = wh
        d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 8, fill=col + (int(240 * a),), outline=(255, 255, 255, int(200 * a)), width=3); im.alpha_composite(lay)
        if lbl: T.tag(im, (x, y - h / 2 - 22), lbl, bg=col, size=22, a=a)
    blk((330, 960), (200, 160), EGY, "RAMSES'İN KAMPI")
    blk((330, 1400 - 200 * relief), (160, 70), EGY, "AMON TÜMENİ" if not relief else "TAKVİYE", a=0.6 + 0.4 * relief)
    hx = 900 - 480 * strike + 300 * relief
    blk((hx, 520 + 300 * strike - 200 * relief), (170, 90), HIT, "HİTİT ARABALARI", a=1 - 0.75 * hidden)
    if siege:
        for k in range(5):
            ang = k / 5 * 2 * math.pi; blk((330 + math.cos(ang) * 200 * (1.4 - 0.4 * siege), 960 + math.sin(ang) * 160 * (1.4 - 0.4 * siege)), (70, 50), HIT, a=siege * (1 - relief))
    return im

def sc_hidden(t, a, b):
    im = plan(t, hidden=1 - ease(prog(t, ep.at("arkasındaydı"), ep.at("arkasındaydı") + 0.6)))
    T.tag(im, (W / 2, 330), "HİTİTLER ŞEHRİN ARKASINDAYDI", bg=HIT, size=34, a=ease(prog(t, ep.at("hititler"), ep.at("hititler") + 0.4)))
    return im

def sc_charge(t, a, b):
    im, d = desert(((200, 170, 140), (240, 210, 170)))
    for k in range(3): chariot(d, 200 + k * 260, 1200, 0.9, t * 0.2, EGY, a=200)
    for k in range(5): chariot(d, 1300 - (t - a) * 320 + k * 200, 1420 + (k % 2) * 140, 1.6, t + k, HIT, horse=(120, 80, 50), dirn=-1)
    K.smoke(im, [(600, 1520), (900, 1560)], t, a, col=(230, 210, 170), seed=4, rise=120, a=0.6)
    T.tag(im, (W / 2, 520), "HİTİT SAVAŞ ARABALARI", bg=HIT, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_siege(t, a, b):
    im = plan(t, hidden=0, strike=ease(prog(t, a - 4, a)), siege=ease(prog(t, a, a + 1)), relief=ease(prog(t, ep.at("takviye"), ep.at("püskürtüldü") + 0.6)))
    T.tag(im, (W / 2, 330), "RAMSES KUŞATILDI", bg=HIT, size=40, a=fade(t, a + 0.1, ep.at("takviye")))
    T.tag(im, (W / 2, 330), "TAKVİYE YETİŞTİ", bg=EGY, size=40, a=ease(prog(t, ep.at("takviye"), ep.at("takviye") + 0.4)))
    return im

def scales(im, t, tilt=0.0):
    d = ImageDraw.Draw(im); cx, cy = W / 2, 1000
    d.rectangle((cx - 12, cy, cx + 12, cy + 420), fill=GOLD); d.rectangle((cx - 120, cy + 400, cx + 120, cy + 430), fill=GOLD)
    dx, dy = 300 * math.cos(tilt), 300 * math.sin(tilt)
    d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=GOLD, width=14)
    for s_, col, lbl in ((-1, EGY, "MISIR"), (1, HIT, "HİTİT")):
        px, py = cx + s_ * dx, cy + s_ * dy
        d.line([(px, py), (px - 80, py + 200)], fill=GOLD, width=4); d.line([(px, py), (px + 80, py + 200)], fill=GOLD, width=4)
        d.chord((px - 120, py + 150, px + 120, py + 260), 0, 180, fill=col); d.text((px, py + 300), lbl, font=T.font("sans_b", 36), fill=col, anchor="mm")

def sc_draw(t, a, b):
    im = K.bg((240, 230, 210), (210, 196, 166)); scales(im, t, 0.12 * math.sin(t * 2) * (1 - prog(t, a, b)))
    T.tag(im, (W / 2, 520), "KESİN GALİP YOK", bg=(40, 36, 34), size=46, a=ease(prog(t, ep.at("kesin"), ep.at("kesin") + 0.4)))
    return im

def sc_wall(t, a, b):
    im = K.bg((210, 170, 110), (180, 140, 90)); d = ImageDraw.Draw(im)
    for k in range(14): d.line([(0, 380 + k * 110), (W, 380 + k * 110)], fill=(170, 130, 80), width=3)
    lay = K.layer(); dl = ImageDraw.Draw(lay); chariot(dl, 420, 1180, 3.0, 0, (40, 90, 170)); im.alpha_composite(lay)
    for k in range(6):  # hiyeroglif sütunu
        y = 560 + k * 110; d.ellipse((900, y, 960, y + 50), outline=(120, 70, 40), width=6); d.line([(880, y + 80), (980, y + 80)], fill=(120, 70, 40), width=6)
    v = ease(prog(t, ep.at("zafer"), ep.at("zafer") + 0.3))
    if v: K.big_text(im, (W / 2, 560), "\"BÜYÜK ZAFER\"", size=90, col=(255, 236, 170), a=v)
    T.tag(im, (W / 2, 1520), "AMA KADEŞ HİTİTLERDE KALDI", bg=HIT, size=36, a=ease(prog(t, ep.at("kadeş", a), ep.at("kadeş", a) + 0.4)))
    return im

def king(d, x, y, s, col, crown):
    d.polygon([(x - 60 * s, y), (x - 40 * s, y - 260 * s), (x + 40 * s, y - 260 * s), (x + 60 * s, y)], fill=col)
    d.ellipse((x - 34 * s, y - 330 * s, x + 34 * s, y - 260 * s), fill=(190, 140, 100))
    if crown == "egy": d.polygon([(x - 40 * s, y - 300 * s), (x - 30 * s, y - 400 * s), (x + 30 * s, y - 400 * s), (x + 40 * s, y - 300 * s)], fill=(240, 236, 220)); d.rectangle((x - 40 * s, y - 310 * s, x + 40 * s, y - 296 * s), fill=GOLD)
    else: d.polygon([(x - 36 * s, y - 310 * s), (x, y - 420 * s), (x + 36 * s, y - 310 * s)], fill=HIT)

def sc_treaty(t, a, b):
    im = K.bg((236, 224, 196), (200, 180, 140)); d = ImageDraw.Draw(im)
    king(d, 220, 1500, 1.4, EGY, "egy"); king(d, 860, 1500, 1.4, HIT, "hit")
    lay = K.layer(); tablet(ImageDraw.Draw(lay), 540, 1240, 1.1, col=(200, 200, 210)); im.alpha_composite(lay)
    T.tag(im, (W / 2, 420), "YILLAR SONRA · MÖ ≈1259", bg=(40, 36, 34), size=34, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 520), "RAMSES  +  III. HATTUŞİLİ", bg=GOLD, fg=(30, 24, 20), size=38, a=ease(prog(t, ep.at("hattuşili"), ep.at("hattuşili") + 0.4)))
    T.tag(im, (W / 2, 640), "BİRBİRİNE SALDIRMAMA", bg=EGY, size=32, a=ease(prog(t, ep.at("birbirlerine"), ep.at("birbirlerine") + 0.4)))
    T.tag(im, (W / 2, 740), "DIŞ SALDIRIYA KARŞI YARDIM", bg=HIT, size=32, a=ease(prog(t, ep.at("dış"), ep.at("dış") + 0.4)))
    return im

def sc_silver(t, a, b):
    im = K.bg((40, 40, 56), (90, 90, 110)); lay = K.layer(); u = 1 - ease(prog(t, ep.at("kayboldu"), ep.at("kayboldu") + 1.0))
    tablet(ImageDraw.Draw(lay), 540, 1050, 1.8, col=(210, 214, 226), a=int(255 * u)); im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "ASIL METİN: GÜMÜŞ LEVHA", bg=(110, 110, 130), size=38, a=ease(prog(t, a + 0.2, a + 0.6)))
    T.tag(im, (W / 2, 640), "KAYIP", bg=(40, 36, 34), size=44, a=ease(prog(t, ep.at("kayboldu"), ep.at("kayboldu") + 0.4)))
    return im

def sc_clay(t, a, b):
    def ex(im, P, t):
        lay = K.layer(); tablet(ImageDraw.Draw(lay), 540, 1100, 1.4, a=int(255 * ease(prog(t, a + 0.3, a + 1.0)))); im.alpha_composite(lay)
        T.tag(im, tuple(P(HATT) + (0, -60)), "HATTUŞA", bg=HIT, size=32)
        T.tag(im, (W / 2, 520), "KİL KOPYALAR BULUNDU", bg=HIT, size=40, a=ease(prog(t, a + 0.2, a + 0.6)))
    return mp(t, [(a, 34.6, 39.5, 10), (b, 34.6, 39.8, 8)], ex)

def sc_today(t, a, b):
    im = museum(t, a); d = ImageDraw.Draw(im)
    v = ease(prog(t, ep.at("birleşmiş"), ep.at("birleşmiş") + 0.5))
    if v:
        lay = K.layer(); dl = ImageDraw.Draw(lay); dl.rectangle((800, 700, 1000, 1300), fill=(120, 170, 200, int(230 * v)))
        for k in range(14): dl.line([(800, 720 + k * 40), (1000, 720 + k * 40)], fill=(200, 230, 240, int(200 * v)), width=3)
        im.alpha_composite(lay)
    T.tag(im, (W / 2, 520), "İSTANBUL ARKEOLOJİ MÜZELERİ", bg=(150, 40, 40), size=36, a=ease(prog(t, ep.at("istanbul"), ep.at("istanbul") + 0.4)))
    T.tag(im, (W / 2, 640), "BİR BENZERİ: BM BİNASI", bg=(60, 120, 170), size=34, a=v)
    return im

def sc_end(t, a, b):
    im = K.bg((246, 236, 210), (226, 200, 150)); d = ImageDraw.Draw(im)
    lay = K.layer(); tablet(ImageDraw.Draw(lay), 540, 1120, 1.6); im.alpha_composite(lay)
    K.big_text(im, (W / 2, 560), "SAVAŞTAN BARIŞA", size=86, a=ease(prog(t, a + 0.3, a + 0.8)))
    T.tag(im, (W / 2, 1450), "MÖ 1274 → MÖ ≈1259", bg=(40, 36, 34), size=36, a=ease(prog(t, ep.at("barışlarından"), ep.at("barışlarından") + 0.4)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (3, sc_ramses), (4, sc_spies), (5, sc_hidden), (6, sc_charge), (7, sc_siege), (9, sc_draw), (10, sc_wall),
        (11, sc_treaty), (12, sc_silver), (13, sc_clay), (14, sc_today), (15, sc_end)]
heads = {0: ("BUGÜN", "Kadeş Antlaşması", "İSTANBUL"), 1: ("MÖ 1274", "Kadeş", "SURİYE"), 3: ("MÖ 1274", "Ramses", "MISIR"), 4: ("MÖ 1274", "Casuslar", "KADEŞ"),
         5: ("MÖ 1274", "Tuzak", "KADEŞ"), 6: ("MÖ 1274", "Baskın", "KADEŞ"), 9: ("MÖ 1274", "Sonuç", ""), 10: ("MÖ 1274", "Propaganda", "MISIR"),
         11: ("MÖ ≈1259", "Antlaşma", ""), 12: ("MÖ ≈1259", "Gümüş levha", ""), 13: ("1906", "Hattuşa", "BOĞAZKÖY"), 14: ("BUGÜN", "İstanbul", "BM"), 15: ("MÖ 1274", "Kadeş", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 111, 450), 0.18)
    m.add(ep.s(3), K.gallop(3, 5, 380), 0.25); m.add(ep.s(6), K.gallop(4.5, 6, 420), 0.35)
    for k in range(4): m.add(ep.s(7) + k * 0.5, K.hit(k, 300, 0.2), 0.15)
    m.add(ep.s(11), K.tone(220, 6) + 0.6 * K.tone(330, 6), 0.06)
    m.add(ep.s(15), K.bell(330, 4), 0.14)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
