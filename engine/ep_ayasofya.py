"""Ayasofya'nın Beş Yılda İnşası (537) — Nika yangını, pandantif+kubbe kesiti, 40 pencere, 558 kısmi çöküş, Genç İsidoros."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s118_ayasofya")
GOLD, STONE, MARB, FIRE, BLUE = (224, 184, 72), (206, 184, 146), (176, 138, 124), (222, 86, 42), (48, 86, 134)

def draw_dome_section(d, cx, cy, r, steep=1.0, col=STONE, crack=0.0, a=255):
    # Alt kemer / kare ayak
    d.rectangle((cx - r - 90, cy, cx - r + 10, cy + 320), fill=tuple(int(c * 0.78) for c in col) + (a,))
    d.rectangle((cx + r - 10, cy, cx + r + 90, cy + 320), fill=tuple(int(c * 0.78) for c in col) + (a,))
    # Yarım kubbeler
    d.pieslice((cx - r - 160, cy - r * 0.45, cx - r + 20, cy + r * 0.45), 180, 360, fill=tuple(int(c * 0.9) for c in col) + (a,), outline=(90, 72, 48, a), width=4)
    d.pieslice((cx + r - 20, cy - r * 0.45, cx + r + 160, cy + r * 0.45), 180, 360, fill=tuple(int(c * 0.9) for c in col) + (a,), outline=(90, 72, 48, a), width=4)
    # Ana kubbe
    dh = r * steep
    d.pieslice((cx - r, cy - dh, cx + r, cy + dh * 0.9), 180, 360, fill=col + (a,), outline=(86, 66, 44, a), width=6)
    d.rectangle((cx - r - 12, cy - 12, cx + r + 12, cy + 16), fill=GOLD + (a,))
    # İç koyuluk
    d.pieslice((cx - r + 28, cy - dh + 28, cx + r - 28, cy + dh * 0.78), 180, 360, fill=(54, 42, 30, a))
    if crack > 0:
        pts = [(cx - 40, cy - dh + 18), (cx - 12, cy - dh * 0.6), (cx + 18, cy - dh * 0.35), (cx - 6, cy - 8)]
        d.line(pts, fill=(24, 16, 12, a), width=int(6 + 10 * crack))
        d.line([(cx + 60, cy - dh + 48), (cx + 28, cy - dh * 0.55), (cx + 52, cy - 16)], fill=(24, 16, 12, a), width=int(4 + 8 * crack))

def sc_hook(t, a, b):
    im = K.bg((34, 26, 22), (62, 44, 30)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    draw_dome_section(d, W / 2, 1180, 260, steep=0.72, crack=u)
    T.year_card(im, W / 2, 520, "537", "BEŞ YILDA BİTEN DEV KUBBE", ease(prog(t, a + 0.08, a + 0.45)))
    return im

def sc_nika(t, a, b):
    im = K.bg((42, 20, 18), (94, 38, 22)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1340, W, H), fill=(36, 24, 20))
    d.rectangle((220, 1020, 860, 1340), fill=(92, 68, 52))
    d.pieslice((300, 860, 780, 1180), 180, 360, fill=(76, 56, 44))
    for i in range(9):
        fx = 250 + i * 72; hh = 120 + 70 * math.sin(t * 7 + i)
        d.polygon([(fx - 40, 1030), (fx, 1030 - hh), (fx + 40, 1030)], fill=FIRE + (230,))
        d.polygon([(fx - 22, 1030), (fx, 1030 - hh * 0.65), (fx + 22, 1030)], fill=(252, 212, 88, 235))
    T.tag(im, (W / 2, 430), "532: NİKA AYAKLANMASI VE YANGIN", bg=FIRE, size=32)
    return im

def sc_justinian(t, a, b):
    im, d = Q.room(wall=(198, 178, 144), floor=(108, 78, 52))
    d.rectangle((180, 560, 900, 980), fill=(72, 44, 72), outline=GOLD, width=10)
    Q.person(im, 540, 1430, 1.12, (118, 36, 98), head="crown", beard=(52, 40, 32), arm=0.55)
    Q.bubble(im, (W / 2, 540), "BEŞ YILDA TAMAMLA", ease(prog(t, a + 0.15, a + 0.55)), w=640, size=44)
    return im

def sc_architects(t, a, b):
    im = K.bg((24, 46, 86), (34, 62, 110)); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(70, 112, 168, 70), width=2)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(70, 112, 168, 70), width=2)
    d.rectangle((220, 680, 860, 1280), outline=(228, 238, 250), width=5)
    d.ellipse((220, 680, 860, 1280), outline=(250, 224, 130), width=6)
    Q.person(im, 250, 1520, 0.85, (148, 92, 54), beard=(60, 48, 38), arm=0.3)
    Q.person(im, 830, 1520, 0.85, (64, 92, 124), beard=(160, 152, 144), arm=0.3)
    T.tag(im, (W / 2, 430), "ANTHEMİOS VE İSİDOROS", bg=BLUE, size=34)
    return im

def sc_pendentives(t, a, b):
    im = K.bg((28, 38, 56), (48, 54, 68)); d = ImageDraw.Draw(im)
    draw_dome_section(d, W / 2, 1080, 250, steep=0.82, col=STONE)
    u = ease(prog(t, a + 0.15, b - 0.2))
    for sx in (-1, 1):
        T.arrow(im, [(W / 2 + sx * 120, 960), (W / 2 + sx * 290, 1240)], u, col=GOLD, w=14)
    Q.counter(im, (W / 2, 520), "~31 M", "MERKEZİ KUBBE ÇAPI", ease(prog(t, a + 0.1, a + 0.45)), size=120)
    return im

def sc_windows(t, a, b):
    im = K.bg((42, 32, 18), (94, 70, 32)); d = ImageDraw.Draw(im)
    d.pieslice((120, 480, 960, 1420), 180, 360, fill=(138, 102, 40), outline=GOLD, width=10)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    for i in range(11):
        ang = math.radians(196 + i * 14.8)
        wx = W / 2 + 370 * math.cos(ang); wy = 950 + 370 * math.sin(ang)
        d.ellipse((wx - 18, wy - 28, wx + 18, wy + 28), fill=(255, 244, 188))
        dl.polygon([(wx - 12, wy + 18), (wx + 12, wy + 18), (W / 2 + (wx - W / 2) * 0.45, 1650), (W / 2 + (wx - W / 2) * 0.15, 1650)], fill=(255, 232, 138, 52))
    im.alpha_composite(lay)
    T.tag(im, (W / 2, 420), "40 PENCERE · ALTIN IŞIK HALKASI", bg=(156, 114, 34), size=32)
    return im

def sc_open(t, a, b):
    im = K.bg((38, 30, 22), (82, 58, 34)); d = ImageDraw.Draw(im)
    draw_dome_section(d, W / 2, 1220, 245, steep=0.82, col=GOLD)
    T.year_card(im, W / 2, 520, "532-537", "ARALIK 537 · AÇILIŞ", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_collapse(t, a, b):
    im = K.bg((44, 24, 22), (76, 36, 28)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.15))
    draw_dome_section(d, W / 2, 1220, 250, steep=0.68, col=STONE, crack=u)
    Q.waves_ring(im, W / 2, 1120, (t * 0.7) % 1.0, col=(230, 110, 62), max_r=420)
    T.year_card(im, W / 2, 520, "558", "DEPREMLER · KISMİ ÇÖKÜŞ", ease(prog(t, a + 0.08, a + 0.42)))
    return im

def sc_rebuild(t, a, b):
    im = K.bg((24, 38, 56), (44, 62, 82)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.15, b - 0.15))
    steep = 0.68 + 0.34 * u
    draw_dome_section(d, W / 2, 1250, 245, steep=steep, col=GOLD)
    Q.vs_card(im, "ESKİ", "YENİ", (150, 134, 114), GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=540, lsub="BASIK KUBBE", rsub="YÜKSEK PROFİL", size=92)
    return im

def sc_end(t, a, b):
    im = K.bg((26, 24, 28), (64, 48, 30)); d = ImageDraw.Draw(im)
    draw_dome_section(d, W / 2, 1340, 235, steep=1.0, col=GOLD)
    K.big_text(im, (W / 2, 480), "AYASOFYA", size=112, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 620), "1500 YILLIK MÜHENDİSLİK SINAVI", bg=(156, 114, 34), size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_nika), (2, sc_justinian), (3, sc_architects), (4, sc_pendentives),
        (5, sc_windows), (6, sc_open), (7, sc_collapse), (8, sc_rebuild), (9, sc_end)]
heads = {0: ("537", "Ayasofya", "BİZANS"), 3: ("TASARIM", "Mühendislik", "PANDANTİF"),
         7: ("558", "Deprem Sınavı", "ONARIM"), 9: ("537", "Ayasofya", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 72), 0.09); m.bed(K.wind(dur, 125, fc=420), 0.06)
    m.add(ep.s(7), K.hit(95, 118, 0.5), 0.25)
    m.add(ep.s(9), K.hit(130, 160, 0.4), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
