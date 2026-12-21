"""Behistun Yazıtı (MÖ 520) — Batı İran uçurumu, üç dilli metin, I. Darius ve çivi yazısı çözümü."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s89_behistun")
GOLD, PER, DARK = (218, 174, 68), (156, 56, 48), (42, 46, 58)
BEH = (47.43, 34.39)
MAP = T.color_map(28, 66, 18, 52, 40, seed=89, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def cliff_bg(t):
    im = K.bg((138, 188, 224), (242, 222, 182)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1460), (260, 560), (760, 520), (W, 1480), (W, H), (0, H)], fill=(154, 126, 96))
    d.polygon([(260, 560), (620, 620), (680, 1460), (140, 1460)], fill=(178, 148, 114))
    return im, d

def sc_hook(t, a, b):
    im, d = cliff_bg(t)
    for x in (340, 480, 620):
        d.rectangle((x - 52, 740, x + 52, 1020), fill=(214, 192, 154), outline=(104, 80, 56), width=4)
        for y in range(770, 1000, 26): d.line([(x - 36, y), (x + 36, y)], fill=(86, 66, 46), width=4)
    T.tag(im, (W / 2, 430), "ÜÇ DİLLİ YAZI · KAYIP ÇAĞIN ANAHTARI", bg=PER, size=32)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(BEH), a + 0.1, t, col=PER, r=18)
        T.tag(im, tuple(P(BEH) + (0, -76)), "BEHİSTUN KAYALIĞI", bg=PER, size=28)
        T.year_card(im, W / 2, 520, "MÖ 520", "BATI İRAN · I. DARIUS", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 46.8, 34.4, 18), (b, 47.4, 34.4, 12)], ex)

def sc_height(t, a, b):
    im, d = cliff_bg(t)
    d.rectangle((380, 660, 680, 840), fill=(218, 196, 156), outline=(92, 68, 48), width=5)
    d.line([(240, 720), (240, 1410)], fill=GOLD, width=8)
    d.line([(215, 720), (265, 720)], fill=GOLD, width=8)
    d.line([(215, 1410), (265, 1410)], fill=GOLD, width=8)
    T.tag(im, (240, 1060), "~100 M", bg=DARK, size=36)
    Q.person(im, 820, 1410, 0.45, (72, 60, 48), head=None)
    T.tag(im, (W / 2, 430), "YERDEN ~100 METRE YÜKSEKTE", bg=PER, size=34)
    return im

def sc_three_langs(t, a, b):
    im = K.bg((38, 34, 32), (66, 54, 42)); d = ImageDraw.Draw(im)
    cols = [("ESKİ FARSÇA", (184, 62, 52)), ("ELAMCA", (52, 118, 156)), ("AKADCA", (196, 152, 58))]
    for i, (nm, col) in enumerate(cols):
        x0 = 96 + i * 310; u = ease(prog(t, a + 0.1 + i * 0.15, a + 0.5 + i * 0.15))
        d.rounded_rectangle((x0, 640, x0 + 272, 1220), radius=18, fill=(224, 208, 174), outline=col, width=7)
        d.text((x0 + 136, 700), nm, font=T.font("sans_b", 26), fill=col, anchor="mm")
        for y in range(770, int(770 + 380 * u), 36):
            d.line([(x0 + 38, y), (x0 + 234, y)], fill=(64, 52, 38), width=5)
    T.tag(im, (W / 2, 440), "AYNI METİN ÜÇ AYRI DİLDE", bg=PER, size=34)
    return im

def sc_darius(t, a, b):
    im, d = Q.room(wall=(218, 194, 158), floor=(124, 88, 56))
    Q.person(im, 540, 1430, 1.1, PER, head="crown", beard=(38, 30, 24), arm=0.6)
    T.tag(im, (W / 2, 450), "PERS KRALI I. DARIUS · MEŞRUİYET", bg=PER, size=32)
    return im

def sc_mystery(t, a, b):
    im, d = cliff_bg(t)
    for x in range(360, 720, 90):
        d.polygon([(x, 820), (x + 48, 845), (x + 22, 872)], fill=(70, 52, 36))
    d.text((W / 2, 1140), "?", font=T.font("num", 260), fill=GOLD, anchor="mm")
    T.tag(im, (W / 2, 430), "YÜZYILLARCA SÜSLEME SANILDI", bg=DARK, size=34)
    return im

def sc_climb(t, a, b):
    im, d = cliff_bg(t)
    u = ease(prog(t, a + 0.1, b - 0.1))
    cy = 1320 - u * 440
    d.line([(460, 520), (460, cy)], fill=(238, 226, 196), width=6)
    Q.person(im, 460, cy + 120, 0.52, (42, 72, 118), head=None, arm=0.5)
    Q.flag(im, 800, 1140, "uk", s=0.85, t=t)
    T.year_card(im, W / 2, 500, "19. YY", "KALIP VE KOPYA ÇIKARILDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_match(t, a, b):
    im = K.bg((26, 36, 54), (16, 22, 36)); d = ImageDraw.Draw(im)
    pairs = [("DARIUS", "DA-RA-YA-VA-U-S"), ("XERXES", "X-SA-YA-R-SA"), ("BABİL", "BA-BI-RU")]
    for i, (l, r) in enumerate(pairs):
        y = 660 + i * 210; u = ease(prog(t, a + 0.1 + i * 0.18, a + 0.5 + i * 0.18))
        d.rounded_rectangle((120, y, W - 120, y + 130), radius=16, fill=(44, 58, 82), outline=GOLD, width=4)
        d.text((310, y + 65), l, font=T.font("sans_b", 38), fill=GOLD, anchor="mm")
        d.text((W / 2 - 40, y + 65), "→", font=T.font("sans_b", 44), fill=(240, 230, 200), anchor="mm")
        d.text((740, y + 65), r, font=T.font("sans_b", 30), fill=(246, 238, 214), anchor="mm")
    T.tag(im, (W / 2, 430), "ÖZEL İSİMLERLE ÇİVİ YAZISI ÇÖZÜLDÜ", bg=PER, size=32)
    return im

def sc_archive(t, a, b):
    im = K.bg((54, 42, 32), (88, 68, 48)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    for i in range(6):
        rx = 160 + (i % 3) * 260; ry = 680 + (i // 3) * 290
        d.rounded_rectangle((rx, ry, rx + 210, ry + 220), radius=20, fill=(214, 186, 142), outline=(112, 84, 54), width=5)
        for yy in range(ry + 44, int(ry + 44 + 140 * u), 30):
            d.line([(rx + 28, yy), (rx + 182, yy)], fill=(76, 56, 36), width=5)
    T.tag(im, (W / 2, 430), "MEZOPOTAMYA ARŞİVLERİ OKUNDU", bg=GOLD, size=32)
    return im

def sc_end(t, a, b):
    im, d = cliff_bg(t)
    K.big_text(im, (W / 2, 520), "BEHİSTUN", size=118, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "ÇİVİ YAZISININ ANAHTARI · MÖ 520", bg=PER, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_height), (3, sc_three_langs), (4, sc_darius),
        (5, sc_mystery), (6, sc_climb), (7, sc_match), (8, sc_archive), (9, sc_end)]
heads = {0: ("MÖ 520", "Behistun Yazıtı", "İRAN"), 3: ("3 DİL", "Eski Farsça · Akadca", "KAYALIK"),
         6: ("19. YY", "Çözüm Süreci", "BİLİM"), 8: ("SONUÇ", "Okunan Arşivler", "MEZOPOTAMYA"),
         9: ("MÖ 520", "Behistun", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 89, fc=540), 0.18); m.bed(K.drone(dur, 66), 0.08)
    m.add(ep.s(7), K.hit(89, 220, 0.25), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
