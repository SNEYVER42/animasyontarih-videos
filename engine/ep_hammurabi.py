"""Hammurabi Kanunları (MÖ ~1754) — Babil steli, Şamaş, ~282 madde, sınıf şeması, Sus ve Louvre."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s88_hammurabi")
GOLD, BAB, SUS, DARK = (218, 174, 68), (168, 56, 44), (48, 92, 138), (34, 34, 38)
BABYL, SUSA = (44.42, 32.54), (48.25, 32.19)
MAP = T.color_map(26, 62, 18, 52, 42, seed=88, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def draw_stele(d, cx, by, h=520, w=170):
    d.rounded_rectangle((cx - w / 2, by - h, cx + w / 2, by), radius=w * 0.42, fill=(36, 36, 40), outline=(92, 86, 78), width=5)
    d.rectangle((cx - w / 2, by - h * 0.25, cx + w / 2, by), fill=(36, 36, 40), outline=(92, 86, 78), width=4)
    d.ellipse((cx - 28, by - h + 70, cx + 28, by - h + 130), fill=GOLD)
    for y in range(int(by - h * 0.64), int(by - 26), 22):
        d.line([(cx - w * 0.34, y), (cx + w * 0.34, y)], fill=(120, 112, 96), width=3)

def sc_hook(t, a, b):
    im, d = Q.room(wall=(226, 206, 172), floor=(132, 96, 62))
    u = ease(prog(t, a + 0.2, b - 0.1))
    sh = u * 90
    d.rectangle((320, 760 + sh, 760, 1180 + sh * 0.3), fill=(184, 142, 98), outline=(96, 68, 42), width=6)
    d.line([(480, 760 + sh), (540, 960), (500, 1180)], fill=(44, 32, 22), width=9)
    T.tag(im, (W / 2, 430), "EVİ ÇÖKEN USTAYA İDAM CEZASI", bg=BAB, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_rule(t, a, b):
    im, d = Q.room(wall=(218, 198, 162), floor=(124, 88, 56))
    Q.person(im, 320, 1430, 0.95, BAB, head="turban", beard=(40, 32, 26), look=1, arm=0.5)
    draw_stele(d, 740, 1420, 460, 160)
    T.year_card(im, W / 2, 520, "MÖ ~1754", "BABİL · HAMMURABİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_stele(t, a, b):
    im = K.bg((28, 30, 38), (58, 52, 44)); d = ImageDraw.Draw(im)
    draw_stele(d, W / 2, 1390, 620, 210)
    d.line([(330, 770), (330, 1390)], fill=GOLD, width=6)
    T.tag(im, (240, 1080), "> 2 M", bg=DARK, size=34)
    T.tag(im, (W / 2, 440), "BAZALT STEL · ÇİVİ YAZISI", bg=BAB, size=34)
    return im

def sc_samas(t, a, b):
    im, d = Q.room(wall=(232, 210, 168), floor=(126, 92, 58))
    d.ellipse((620, 640, 880, 900), fill=(248, 214, 112))
    Q.person(im, 330, 1400, 0.95, BAB, head="turban", beard=(38, 32, 26), look=1, arm=0.4)
    Q.person(im, 750, 1360, 1.0, GOLD, head="crown", beard=(52, 40, 26), look=-1, arm=0.6)
    T.tag(im, (W / 2, 440), "KRAL VE ADALET TANRISI ŞAMAŞ", bg=BAB, size=32)
    return im

def sc_282(t, a, b):
    im = K.bg((26, 30, 42), (48, 44, 38)); d = ImageDraw.Draw(im)
    T.year_card(im, W / 2, 580, "~282", "NUMARALANAN MADDE", ease(prog(t, a + 0.1, a + 0.5)))
    u = ease(prog(t, a + 0.15, b - 0.1))
    cols, rows = 14, 6
    n = int(cols * rows * u)
    for idx in range(n):
        rx = 180 + (idx % cols) * 52; ry = 880 + (idx // cols) * 52
        d.rectangle((rx, ry, rx + 36, ry + 32), fill=GOLD)
    T.tag(im, (W / 2, 1280), "MADDE 229: ÇÖKEN EV KURALI", bg=BAB, size=32)
    return im

def sc_classes(t, a, b):
    im = K.bg((38, 34, 32), (64, 52, 44)); d = ImageDraw.Draw(im)
    tiers = [("ÖZGÜR VATANDAŞ", (196, 154, 62), 620), ("HALKTAN KİŞİ", (126, 142, 162), 860), ("KÖLE", (132, 74, 62), 1100)]
    for nm, col, y in tiers:
        d.rounded_rectangle((160, y, W - 160, y + 140), radius=18, fill=col, outline=(240, 226, 194), width=4)
        d.text((W / 2, y + 70), nm, font=T.font("sans_b", 40), fill=(250, 244, 228), anchor="mm")
    T.tag(im, (W / 2, 430), "CEZA TOPLUMSAL SINIFA GÖRE DEĞİŞTİ", bg=BAB, size=32)
    return im

def sc_domains(t, a, b):
    im = K.bg((226, 210, 178), (186, 162, 126)); d = ImageDraw.Draw(im)
    items = [("DOKTOR ÜCRETİ", 580), ("KİRA", 780), ("MİRAS", 980), ("TİCARET", 1180)]
    for i, (nm, y) in enumerate(items):
        u = ease(prog(t, a + 0.08 + i * 0.14, a + 0.4 + i * 0.14))
        d.rounded_rectangle((180, y, W - 180, y + 115), radius=16, fill=(44, 38, 32), outline=GOLD, width=4)
        d.text((W / 2, y + 58), nm, font=T.font("sans_b", 42), fill=(246, 232, 198), anchor="mm")
    T.tag(im, (W / 2, 430), "GÜNLÜK HAYAT YAZILI KURALLA DÜZENLENDİ", bg=BAB, size=30)
    return im

def sc_susa_map(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(BABYL), P(SUSA)], ease(prog(t, a + 0.15, b - 0.15)), col=SUS, w=20)
        Q.marker(im, P(BABYL), a + 0.1, t, col=BAB, r=15)
        Q.marker(im, P(SUSA), a + 0.35, t, col=SUS, r=15)
        T.tag(im, tuple(P(BABYL) + (-40, -68)), "BABİL", bg=BAB, size=26)
        T.tag(im, tuple(P(SUSA) + (30, -68)), "SUS", bg=SUS, size=26)
        T.tag(im, (W / 2, 460), "GANİMET OLARAK SUS'A TAŞINDI", bg=SUS, size=32)
    return mp(t, [(a, 45.8, 32.5, 16), (b, 46.8, 32.3, 12)], ex)

def sc_1901(t, a, b):
    im, d = Q.room(wall=(212, 194, 162), floor=(132, 98, 64))
    T.year_card(im, W / 2, 520, "1901", "FRANSIZ KAZISI · SUS", ease(prog(t, a + 0.1, a + 0.5)))
    Q.flag(im, 180, 740, "fr", s=0.95, t=t)
    draw_stele(d, W / 2, 1360, 420, 148)
    Q.person(im, 820, 1400, 0.85, (48, 72, 118), head=None, look=-1, arm=0.4)
    return im

def sc_end(t, a, b):
    im, d = Q.room(wall=(226, 218, 200), floor=(92, 82, 70))
    draw_stele(d, W / 2, 1390, 440, 152)
    K.big_text(im, (W / 2, 490), "HAMMURABİ", size=112, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 630), "BUGÜN LOUVRE MÜZESİ'NDE", bg=BAB, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_rule), (2, sc_stele), (3, sc_samas), (4, sc_282),
        (5, sc_classes), (6, sc_domains), (7, sc_susa_map), (8, sc_1901), (9, sc_end)]
heads = {0: ("MÖ ~1754", "Hammurabi", "BABİL"), 2: ("BELGE", "Bazalt Stel", "ÇİVİ YAZISI"),
         5: ("HUKUK", "Sınıf Farkı", "BABİL"), 7: ("MÖ 12. YY", "Sus'a Taşındı", "ELAM"),
         8: ("1901", "Keşif", "SUS"), 9: ("LOUVRE", "Hammurabi", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 72), 0.1); m.bed(K.wind(dur, 88, fc=440), 0.1)
    m.add(ep.s(0) + 0.3, K.hit(88, 95, 0.38), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
