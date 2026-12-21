"""Thermopylae Geçidi (MÖ 480) — Rölyef harita, ~7.000 Yunan, Phokis duvarı, Efialtes patikası, son direniş."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s117_thermopylae")
SPA, PER, GOLD, ALLY = (186, 36, 40), (138, 62, 122), (222, 180, 68), (44, 96, 166)
TH, AT, SP = (22.54, 38.80), (23.73, 37.98), (22.43, 37.07)
MAP = T.color_map(10, 40, 26, 52, 40, seed=117, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def field():
    im = K.bg((138, 182, 218), (234, 214, 174)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1080), (W, 1060), (W, H), (0, H)], fill=(122, 144, 84))
    return im, d

def sc_hook(t, a, b):
    im, d = field()
    d.polygon([(0, 600), (240, 600), (300, 1140), (0, 1140)], fill=(104, 96, 84))
    d.polygon([(820, 620), (W, 620), (W, 1160), (760, 1160)], fill=(96, 88, 78))
    T.army(im, (540, 1280), SPA, GOLD, n=(4, 3), s=2.2, hat="shako", t=t)
    T.year_card(im, W / 2, 500, "MÖ 480", "300 KİŞİ TEK BAŞINA MI?", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_xerxes(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((24.8, 40.6)), P(TH)], ease(prog(t, a + 0.15, b - 0.15)), col=PER, w=22)
        Q.marker(im, P(TH), a + 0.2, t, col=SPA, r=16)
        T.tag(im, tuple(P(TH) + (0, 68)), "TERMOFİL", bg=SPA, size=26)
        T.tag(im, (W / 2, 430), "PERS KRALI SERHAS İLERLİYOR", bg=PER, size=34)
    return mp(t, [(a, 23.6, 39.2, 12), (b, 22.8, 38.8, 10)], ex)

def sc_leonidas(t, a, b):
    im, d = field()
    d.rectangle((0, 1180, 320, H), fill=(36, 98, 146))
    d.polygon([(760, 620), (W, 620), (W, 1200), (700, 1200)], fill=(108, 96, 82))
    Q.person(im, 540, 1430, 1.08, SPA, head="greek", beard=(52, 40, 32), arm=0.55)
    T.tag(im, (W / 2, 430), "KRAL LEONİDAS · DAR GEÇİT", bg=SPA, size=34)
    return im

def sc_allies(t, a, b):
    im = K.bg((24, 30, 44), (38, 48, 66))
    Q.vs_card(im, "~7.000", "300", ALLY, SPA, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="YUNAN İTTİFAKI", rsub="SPARTALILAR", size=118)
    T.tag(im, (W / 2, 430), "BAŞLANGIÇ SAVUNMA GÜCÜ", bg=ALLY, size=34)
    return im

def sc_wall(t, a, b):
    im, d = field()
    Q.wall_seg(d, 160, 920, 1200, 180, col=(168, 152, 128), crenel=True)
    T.army(im, (360, 1340), SPA, GOLD, n=(4, 2), s=2.2, hat="shako", t=t)
    T.army(im, (760, 1340), PER, GOLD, n=(4, 2), s=2.1, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "DAR BOĞAZ · PHOKİS DUVARI", bg=SPA, size=34)
    return im

def sc_twodays(t, a, b):
    im, d = field()
    u = ease(prog(t, a + 0.1, b - 0.15))
    T.army(im, (340, 1300), ALLY, GOLD, n=(4, 3), s=2.2, hat="shako", t=t)
    T.army(im, (780 - u * 120, 1300), PER, GOLD, n=(5, 3), s=2.2, hat="shako", t=t)
    Q.counter(im, (W / 2, 520), "2 GÜN", "DALGALAR PÜSKÜRTÜLDÜ", ease(prog(t, a + 0.1, a + 0.45)), size=120)
    return im

def sc_path(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P((22.2, 39.2)), P((21.9, 38.7)), P((22.6, 38.5))], u, col=GOLD, w=18)
        Q.marker(im, P(TH), a + 0.1, t, col=SPA, r=16)
        T.tag(im, tuple(P(TH) + (60, -64)), "GEÇİT", bg=SPA, size=24)
        T.tag(im, (W / 2, 430), "EFİALTES · GİZLİ DAĞ PATİKASI", bg=PER, size=32)
    return mp(t, [(a, 22.5, 38.8, 9), (b, 22.5, 38.8, 8)], ex)

def sc_stand(t, a, b):
    im, d = field()
    T.army(im, (280, 1320), SPA, GOLD, n=(3, 2), s=2.2, hat="shako", label="SPARTA", t=t)
    T.army(im, (540, 1360), ALLY, GOLD, n=(3, 2), s=2.1, hat="shako", label="THESPİA", t=t)
    T.army(im, (800, 1320), (84, 118, 86), GOLD, n=(3, 2), s=2.1, hat="shako", label="THEBAİ", t=t)
    T.tag(im, (W / 2, 430), "SON DİRENİŞ: YALNIZ SPARTA DEĞİL", bg=SPA, size=32)
    return im

def sc_time(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P(TH), P(AT)], ease(prog(t, a + 0.15, b - 0.15)), col=PER, w=18)
        Q.marker(im, P(AT), a + 0.25, t, col=ALLY, r=16)
        Q.marker(im, P(SP), a + 0.35, t, col=SPA, r=16)
        T.tag(im, tuple(P(AT) + (50, -60)), "ATİNA", bg=ALLY, size=24)
        T.tag(im, tuple(P(SP) + (0, 62)), "SPARTA", bg=SPA, size=24)
        T.tag(im, (W / 2, 430), "KAZANILAN KRİTİK ZAMAN", bg=ALLY, size=34)
    return mp(t, [(a, 22.8, 38.0, 9.5), (b, 23.0, 37.9, 8.5)], ex)

def sc_end(t, a, b):
    im = K.bg((36, 20, 22), (66, 28, 28))
    K.big_text(im, (W / 2, 520), "THERMOPYLAE", size=88, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "MÖ 480 · COĞRAFYA VE ORTAK DİRENİŞ", bg=SPA, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_xerxes), (2, sc_leonidas), (3, sc_allies), (4, sc_wall),
        (5, sc_twodays), (6, sc_path), (7, sc_stand), (8, sc_time), (9, sc_end)]
heads = {0: ("MÖ 480", "Thermopylae", "YUNANİSTAN"), 4: ("GEÇİT", "Dar Savunma", "PHOKİS"),
         7: ("SON GÜN", "Ortak Direniş", ""), 9: ("MÖ 480", "Thermopylae", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 54), 0.1); m.bed(K.wind(dur, 108, fc=450), 0.08)
    m.add(ep.s(5), K.hit(110, 130, 0.4), 0.2)
    m.add(ep.s(7), K.hit(86, 108, 0.45), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
