"""Rumeli Hisarı: Boğazkesen (1452) — Boğaz haritası, 3 kule, ~4 ay inşaat, Venedik gemisi batışı."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s99_rumeli_hisari")
OTT, VEN, GOLD, WATER = (186, 34, 40), (42, 96, 152), (222, 180, 68), (36, 108, 148)
RUM = (29.056, 41.084)
MAP = T.color_map(20, 38, 34, 48, 48, seed=99, kx=0.76)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def bosphorus_scene(t):
    im = T.to_pil(T.sea_bg(99, top=(40, 114, 152), bot=(18, 58, 86), hz=880))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 880), (300, 840), (360, 1180), (0, 1260)], fill=(116, 146, 86))
    d.polygon([(W, 880), (780, 840), (720, 1180), (W, 1260)], fill=(122, 150, 90))
    return im, d

def sc_hook(t, a, b):
    im, d = bosphorus_scene(t)
    Q.wall_seg(d, 40, 340, 980, 190)
    Q.wall_seg(d, 740, 1040, 980, 150)
    T.year_card(im, W / 2, 520, "~4 AY", "BOĞAZ'I KİLİTLEYEN KALE", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_1452(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(RUM)[0]) - 20, int(P(RUM)[1]) - 150, "ott", s=0.95, t=t)
        Q.marker(im, P(RUM), a + 0.1, t, col=OTT, r=18)
        T.tag(im, tuple(P(RUM) + (0, 68)), "RUMELİ HİSARI · 1452", bg=OTT, size=26)
        T.year_card(im, W / 2, 520, "1452", "II. MEHMED · AVRUPA YAKASI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 29.05, 41.08, 6.0), (b, 29.06, 41.08, 4.5)], ex)

def sc_narrow(t, a, b):
    im, d = bosphorus_scene(t)
    d.line([(360, 1040), (720, 1040)], fill=GOLD, width=10)
    T.tag(im, (W / 2, 430), "BOĞAZ'IN EN DAR NOKTASI", bg=OTT, size=34)
    return im

def sc_anadolu(t, a, b):
    im, d = bosphorus_scene(t)
    Q.wall_seg(d, 720, 1020, 1020, 170, col=(198, 176, 138))
    T.tag(im, (820, 770), "ANADOLU HİSARI", bg=(134, 92, 52), size=24)
    T.tag(im, (240, 770), "RUMELİ HİSARI", bg=OTT, size=24)
    T.tag(im, (W / 2, 430), "TAM KARŞIDA YILDIRIM BAYEZİD'İN KALESİ", bg=OTT, size=30)
    return im

def sc_towers(t, a, b):
    im = K.bg((142, 188, 224), (236, 218, 182)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, H), fill=(116, 144, 86))
    u = ease(prog(t, a + 0.1, b - 0.1))
    names = ["SARUCA", "HALİL", "ZAĞANOS"]
    for i, nm in enumerate(names):
        cx = 230 + i * 310; h = 420 * u
        d.rectangle((cx - 86, 1180 - h, cx + 86, 1180), fill=(208, 192, 160), outline=(112, 98, 76), width=5)
        T.tag(im, (cx, 1250), nm, bg=OTT, size=26)
    T.tag(im, (W / 2, 430), "ÜÇ BÜYÜK KULE YARIŞIRCASINA YÜKSELDİ", bg=OTT, size=30)
    return im

def sc_finish(t, a, b):
    im = K.bg((142, 188, 224), (232, 214, 178)); d = ImageDraw.Draw(im)
    Q.wall_seg(d, 100, W - 100, 1180, 320)
    T.year_card(im, W / 2, 540, "AĞUSTOS", "1452 · İNŞAAT TAMAMLANDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_cannons(t, a, b):
    im, d = bosphorus_scene(t)
    Q.wall_seg(d, 40, 360, 1020, 210)
    for y in (920, 1000):
        d.rectangle((290, y, 390, y + 26), fill=(44, 42, 40))
        Q.gunflash(im, 405, y + 13, t, a + 0.25)
    T.tag(im, (W / 2, 430), "TOPLARLA GEÇİŞ DENETİMİ", bg=OTT, size=34)
    return im

def sc_name(t, a, b):
    im, d = bosphorus_scene(t)
    Q.wall_seg(d, 40, 350, 980, 200)
    Q.wall_seg(d, 730, 1040, 980, 160)
    K.big_text(im, (W / 2, 560), "BOĞAZKESEN", size=104, a=ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_venice(t, a, b):
    im, d = bosphorus_scene(t)
    Q.wall_seg(d, 40, 350, 1020, 200)
    u = ease(prog(t, a + 0.1, b - 0.1))
    Q.trireme(im, 540, 1060 + u * 80, 210, t=t, col=VEN, fire=min(1, u * 1.4))
    T.year_card(im, W / 2, 500, "KASIM 1452", "VENEDİK GEMİSİ BATIRILDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im, d = bosphorus_scene(t)
    Q.wall_seg(d, 40, 360, 1020, 200)
    Q.wall_seg(d, 720, 1040, 1020, 160)
    K.big_text(im, (W / 2, 500), "RUMELİ HİSARI", size=92, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "KARADENİZ YARDIM YOLU KAPANDI", bg=OTT, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1452), (2, sc_narrow), (3, sc_anadolu), (4, sc_towers),
        (5, sc_finish), (6, sc_cannons), (7, sc_name), (8, sc_venice), (9, sc_end)]
heads = {0: ("1452", "Rumeli Hisarı", "BOĞAZ"), 4: ("İNŞAAT", "Üç Büyük Kule", "~4 AY"),
         6: ("STRATEJİ", "Boğazkesen", "TOPLAR"), 8: ("KASIM 1452", "Venedik Gemisi", "DENETİM"),
         9: ("1452", "Rumeli Hisarı", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 99), 0.12); m.bed(K.wind(dur, 99, fc=480), 0.08)
    m.add(ep.s(6) + 0.3, K.boom(0.9, 99, 55), 0.24)
    m.add(ep.s(8) + 0.3, K.boom(1.0, 99, 50), 0.26)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
