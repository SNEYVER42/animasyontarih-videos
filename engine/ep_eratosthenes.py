"""Eratosthenes Dünya'yı Ölçüyor (MÖ ~240) — İskenderiye, Siyene kuyusu, gölge açısı ~7.2°, 1/50 ve küre."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s91_eratosthenes")
GOLD, EGY, SKY = (224, 184, 72), (186, 62, 42), (48, 128, 178)
ALEX, SYE = (29.92, 31.20), (32.90, 24.09)
G = T.Globe(tex_ppd=10, seed=91)
MAP = T.color_map(16, 48, 10, 48, 42, seed=91, kx=0.88)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    bg = K.bg((14, 24, 46), (26, 48, 82)); K.stars(bg, a=0.7, seed=91, ymax=H)
    im = Q.globe_img(G, 28 + (t - a) * 10, 22, 480, W / 2, 1020, bg)
    d = ImageDraw.Draw(im)
    d.line([(W / 2, 540), (W / 2, 420)], fill=GOLD, width=12)
    T.tag(im, (W / 2, 340), "TEK BİR ÇUBUĞUN GÖLGESİYLE DÜNYA", bg=EGY, size=32)
    return im

def sc_alex(t, a, b):
    im, d = Q.room(wall=(228, 210, 172), floor=(132, 96, 62))
    for i in range(4):
        d.rectangle((140 + i * 210, 620, 260 + i * 210, 1140), fill=(116, 76, 46), outline=GOLD, width=4)
    Q.person(im, 540, 1430, 0.95, SKY, head=None, beard=(96, 86, 76), arm=0.5)
    T.tag(im, (W / 2, 440), "ERATOSTHENES · İSKENDERİYE", bg=SKY, size=34)
    return im

def sc_well(t, a, b):
    im = K.bg((146, 198, 232), (248, 226, 172)); d = ImageDraw.Draw(im)
    d.rectangle((0, 980, W, H), fill=(214, 178, 122))
    d.rectangle((380, 980, 700, 1440), fill=(62, 48, 36), outline=(146, 120, 88), width=8)
    d.rectangle((420, 1340, 660, 1440), fill=(48, 118, 168))
    d.polygon([(460, 240), (620, 240), (620, 1340), (460, 1340)], fill=(252, 228, 112))
    T.tag(im, (W / 2, 430), "SİYENE: GÜNEŞ TAM TEPEDE (0°)", bg=EGY, size=34)
    return im

def sc_zero_shadow(t, a, b):
    im = K.bg((156, 204, 236), (246, 226, 180)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, H), fill=(212, 176, 120))
    d.ellipse((460, 320, 620, 480), fill=(252, 212, 68))
    d.line([(540, 760), (540, 1140)], fill=(78, 52, 32), width=18)
    T.tag(im, (W / 2, 560), "GÖLGE YOK · ÖĞLE VAKTİ", bg=EGY, size=34)
    return im

def sc_stick(t, a, b):
    im = K.bg((142, 192, 228), (236, 218, 182)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1140, W, H), fill=(196, 172, 128))
    d.line([(460, 720), (460, 1140)], fill=(78, 52, 32), width=18)
    d.line([(460, 1140), (640, 1140)], fill=(40, 36, 32), width=18)
    d.line([(460, 720), (640, 1140)], fill=GOLD, width=6)
    T.tag(im, (W / 2, 440), "İSKENDERİYE: NET BİR GÖLGE", bg=SKY, size=34)
    return im

def sc_angle(t, a, b):
    im = K.bg((24, 34, 52), (16, 24, 38)); d = ImageDraw.Draw(im)
    cx, cy, r = W / 2, 980, 340
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(146, 184, 216), width=8)
    d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -82.8, fill=GOLD)
    T.tag(im, (W / 2, 430), "AÇI ~7.2° = ÇEMBERİN 1/50'Sİ", bg=EGY, size=34)
    T.tag(im, (W / 2, 1360), "360° / 7.2° = 50", bg=SKY, size=34)
    return im

def sc_dist(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(SYE), P(ALEX)], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, w=20)
        Q.marker(im, P(ALEX), a + 0.1, t, col=SKY, r=15)
        Q.marker(im, P(SYE), a + 0.25, t, col=EGY, r=15)
        T.tag(im, tuple(P(ALEX) + (0, -64)), "İSKENDERİYE", bg=SKY, size=24)
        T.tag(im, tuple(P(SYE) + (0, 64)), "SİYENE", bg=EGY, size=24)
        T.tag(im, (W / 2, 440), "MESAFE: ~5.000 STADİON", bg=EGY, size=34)
    return mp(t, [(a, 31.2, 27.6, 16), (b, 31.4, 27.6, 14)], ex)

def sc_calc(t, a, b):
    im = K.bg((24, 30, 44), (16, 20, 30))
    T.year_card(im, W / 2, 620, "5.000 x 50", "ERATOSTHENES HESABI", ease(prog(t, a + 0.1, a + 0.45)))
    T.year_card(im, W / 2, 1020, "~250.000", "STADİON ÇEVRE UZUNLUĞU", ease(prog(t, a + 0.35, a + 0.7)))
    return im

def sc_close(t, a, b):
    bg = K.bg((14, 24, 46), (26, 48, 82)); K.stars(bg, a=0.7, seed=91, ymax=H)
    im = Q.globe_img(G, 30 + (t - a) * 18, 12, 500, W / 2, 1020, bg)
    T.tag(im, (W / 2, 420), "SONUÇ GERÇEK ÇEVREYE ÇOK YAKIN", bg=(48, 148, 92), size=32)
    return im

def sc_end(t, a, b):
    bg = K.bg((14, 24, 46), (26, 48, 82)); K.stars(bg, a=0.75, seed=91, ymax=H)
    im = Q.globe_img(G, 30 + (t - a) * 14, 18, 460, W / 2, 1120, bg)
    K.big_text(im, (W / 2, 480), "ERATOSTHENES", size=96, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 610), "MÖ ~240 · DÜNYA'YI ÖLÇEN GÖLGE", bg=EGY, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_alex), (2, sc_well), (3, sc_zero_shadow), (4, sc_stick),
        (5, sc_angle), (6, sc_dist), (7, sc_calc), (8, sc_close), (9, sc_end)]
heads = {0: ("MÖ ~240", "Eratosthenes", "MISIR"), 2: ("SİYENE", "Dik Güneş", "KÜTÜPHANE"),
         5: ("GEOMETRİ", "1/50 Çember", "HESAP"), 7: ("SONUÇ", "~250.000 Stadion", "DÜNYA"),
         9: ("MÖ ~240", "Eratosthenes", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 82), 0.1); m.bed(K.wind(dur, 91, fc=400), 0.08)
    m.add(ep.s(7), K.hit(91, 260, 0.25), 0.16)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
