"""Maraton Muharebesi (MÖ 490) — Rölyef harita, kıskaç taktiği, 192 vs 6400, Sparta 240 km, Pers filosu."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s90_maraton")
ATH, PER, GOLD = (38, 86, 168), (186, 48, 44), (220, 178, 72)
MAR, ATH_PT, SPA = (23.97, 38.15), (23.72, 37.98), (22.43, 37.07)
MAP = T.color_map(12, 38, 22, 52, 46, seed=90, kx=0.78)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def field(t):
    im = K.bg((138, 188, 228), (242, 222, 184)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1080), (W, 1060), (W, H), (0, H)], fill=(122, 152, 86))
    return im, d

def sc_hook(t, a, b):
    im, d = field(t)
    Q.person(im, 320, 1410, 0.9, ATH, head="greek", arm=0.8)
    T.army(im, (720, 1340), ATH, GOLD, n=(5, 3), s=2.2, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "ÜNLÜ KOŞU BÜYÜK İHTİMALLE YAŞANMADI", bg=PER, size=30)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((27.0, 38.6)), P(MAR)], ease(prog(t, a + 0.15, b - 0.15)), col=PER, w=20)
        Q.marker(im, P(MAR), a + 0.1, t, col=PER, r=16)
        T.tag(im, tuple(P(MAR) + (0, -68)), "MARATON OVASI", bg=PER, size=26)
        T.year_card(im, W / 2, 520, "MÖ 490", "PERS ÇIKARMASI · YUNANİSTAN", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 24.5, 38.1, 10), (b, 24.0, 38.0, 7)], ex)

def sc_forces(t, a, b):
    im, d = field(t)
    T.army(im, (420, 1340), ATH, GOLD, n=(5, 3), s=2.4, hat="shako", label="~10.000 ATİNA", t=t)
    T.army(im, (820, 1360), (66, 128, 92), GOLD, n=(3, 2), s=2.1, hat="shako", label="~1.000 PLATAİA", t=t)
    T.tag(im, (W / 2, 450), "YUNAN BİRLİĞİ · ~11.000 ASKER", bg=ATH, size=34)
    return im

def sc_formation(t, a, b):
    im = K.bg((42, 62, 48), (28, 42, 32)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((140, 740, 360, 1140), radius=12, fill=ATH, outline=GOLD, width=5)
    d.rounded_rectangle((390, 880, 690, 1000), radius=12, fill=ATH, outline=GOLD, width=5)
    d.rounded_rectangle((720, 740, 940, 1140), radius=12, fill=ATH, outline=GOLD, width=5)
    d.text((250, 940), "GÜÇLÜ", font=T.font("sans_b", 28), fill=(250, 246, 232), anchor="mm")
    d.text((W / 2, 940), "ZAYIF MERKEZ", font=T.font("sans_b", 24), fill=(250, 246, 232), anchor="mm")
    d.text((830, 940), "GÜÇLÜ", font=T.font("sans_b", 28), fill=(250, 246, 232), anchor="mm")
    T.tag(im, (W / 2, 440), "MİLTİADES'İN KANAT PLANI", bg=ATH, size=36)
    return im

def sc_pincer(t, a, b):
    im = K.bg((42, 62, 48), (28, 42, 32)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.rounded_rectangle((410, 820 + u * 80, 670, 1040 + u * 80), radius=14, fill=PER, outline=(250, 220, 190), width=4)
    T.arrow(im, [(220, 1160), (260, 880), (410, 930)], u, col=GOLD, w=22)
    T.arrow(im, [(860, 1160), (820, 880), (670, 930)], u, col=GOLD, w=22)
    T.tag(im, (W / 2, 440), "KANATLAR PERSLERİ KISKACA ALDI", bg=GOLD, size=32)
    return im

def sc_losses(t, a, b):
    im = K.bg((24, 30, 44), (16, 20, 30))
    Q.vs_card(im, "192", "6.400", ATH, PER, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ATİNA (HERODOT)", rsub="PERS (HERODOT)", size=120)
    T.tag(im, (W / 2, 460), "HERODOT'UN KAYIP KAYITLARI", bg=(52, 58, 72), size=34)
    return im

def sc_sparta(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(ATH_PT), P(SPA)], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, w=20)
        Q.marker(im, P(ATH_PT), a + 0.1, t, col=ATH, r=14)
        Q.marker(im, P(SPA), a + 0.3, t, col=PER, r=14)
        T.tag(im, tuple(P(ATH_PT) + (40, -64)), "ATİNA", bg=ATH, size=24)
        T.tag(im, tuple(P(SPA) + (0, 64)), "SPARTA", bg=PER, size=24)
        T.tag(im, (W / 2, 450), "FİLİPPİDES: ~240 KM SPARTA KOŞUSU", bg=GOLD, size=32)
    return mp(t, [(a, 23.2, 37.6, 8), (b, 23.1, 37.5, 6.5)], ex)

def sc_ships(t, a, b):
    im = T.to_pil(T.sea_bg(90, top=(42, 114, 152), bot=(18, 62, 92), hz=860))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 860), fill=(156, 198, 224))
    u = ease(prog(t, a, b))
    for i in range(3):
        Q.trireme(im, 200 + i * 240 + u * 160, 1080 + (i % 2) * 140, 220, t=t + i, col=PER)
    T.tag(im, (W / 2, 440), "PERS GEMİLERİ ATİNA'YA YÖNELDİ", bg=PER, size=34)
    return im

def sc_march(t, a, b):
    im, d = field(t)
    u = ease(prog(t, a + 0.1, b - 0.1))
    T.army(im, (240 + u * 520, 1340), ATH, GOLD, n=(5, 3), s=2.2, hat="shako", t=t)
    T.year_card(im, W / 2, 540, "~40 KM", "ZIRHLI ORDUNUN HIZLI YÜRÜYÜŞÜ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im, d = field(t)
    T.army(im, (W / 2, 1360), ATH, GOLD, n=(5, 3), s=2.3, hat="shako", t=t)
    K.big_text(im, (W / 2, 510), "MARATON", size=120, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "MÖ 490 · ASIL KOŞU ORDUNUNDU", bg=ATH, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_forces), (3, sc_formation), (4, sc_pincer),
        (5, sc_losses), (6, sc_sparta), (7, sc_ships), (8, sc_march), (9, sc_end)]
heads = {0: ("MÖ 490", "Maraton", "YUNANİSTAN"), 3: ("TAKTİK", "Kıskaç Planı", "MİLTİADES"),
         5: ("KAYIPLAR", "Herodot Kaydı", "MARATON"), 6: ("HABERCİ", "Sparta Koşusu", "~240 KM"),
         8: ("DÖNÜŞ", "Atina'ya Yarış", "~40 KM"), 9: ("MÖ 490", "Maraton", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 90, fc=520), 0.14); m.bed(K.gallop(dur, 90, bpm=240), 0.06)
    m.add(ep.s(4), K.hit(90, 140, 0.3), 0.2)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
