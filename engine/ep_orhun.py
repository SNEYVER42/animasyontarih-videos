"""Orhun Yazıtları 732 / 1893."""
from kit4 import *
ep = K.Ep("s143_orhun")
bilge = dict(robe=(150, 50, 44), hat="crown", hatc=(120, 80, 50), length=24, beard=(50, 38, 32), sash=(236, 200, 90), cape=(90, 70, 56), trim=(236, 200, 100))
turk = lambda i, **k: dict(dict(robe=((60, 100, 110), (130, 90, 50), (150, 60, 50))[i % 3], hat="helm", length=44, stache=(44, 32, 26), sash=(180, 140, 80)), **k)
thom = dict(robe=(56, 60, 76), hat="hair", hatc=(150, 130, 110), length=60, beard=(150, 130, 110), buttons=True, sash=None, trim=(120, 124, 140), pants=(50, 52, 64))
yad = dict(robe=(110, 96, 70), hat="peak", hatc=(90, 80, 60), length=60, beard=(110, 74, 46), sash=(70, 50, 36), belt=True)
# Göktürk harf biçimleri (çizgi parçaları, 0-1 kare)
HRF = {"T": [((.5, 0), (.5, 1)), ((.5, 0), (.12, .42)), ((.5, 0), (.88, .42))], "Ü": [((.2, 0), (.2, 1)), ((.2, 0), (.8, .5)), ((.8, .5), (.8, 1))], "R": [((.5, 0), (.5, 1)), ((.5, .1), (.15, .5)), ((.5, .1), (.85, .5)), ((.15, .5), (.5, .75)), ((.85, .5), (.5, .75))], "K": [((.2, 0), (.2, 1)), ((.8, 0), (.8, 1)), ((.2, .3), (.8, .7))], "N": [((.25, 0), (.75, .5)), ((.75, .5), (.25, 1))], "G": [((.2, 0), (.8, 1)), ((.8, 0), (.2, 1))], "L": [((.3, 0), (.3, 1)), ((.3, 1), (.8, .7))], "İ": [((.5, 0), (.5, 1)), ((.5, 0), (.8, .25))]}
def harf(c, k, x, y, s, col=(70, 56, 44), w=9, e=1.0):
    c.set_line_cap(C.LINE_CAP_ROUND); L = HRF[k]
    for i, (a, b) in enumerate(L):
        v = clamp(e * len(L) - i)
        if v > 0: c.move_to(x + a[0] * s, y + a[1] * s); c.line_to(x + (a[0] + (b[0] - a[0]) * v) * s, y + (a[1] + (b[1] - a[1]) * v) * s); setc(c, col); c.set_line_width(w); c.stroke()
def tas(c, x, y, s=1.0, e=1.0, yan=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(yan); ell(c, 0, 6, 220, 26); setc(c, (0, 0, 0), .25); c.fill(); c.rectangle(-190, -70, 380, 76); fs(c, (140, 132, 120), lw=4); smooth(c, [(-130, -70), (-138, -400), (-132, -700), (-90, -790), (0, -820), (90, -790), (132, -700), (138, -400), (130, -70)]); c.set_source(shade((186, 176, 160), -140, 150)); c.fill_preserve(); setc(c, (90, 82, 72)); c.set_line_width(5); c.stroke()
    ks = list(HRF); n = 0
    for col in range(4):
        for r in range(11):
            if n / 44 < e: harf(c, ks[(n * 7 + r) % 8], -108 + col * 58, -680 + r * 54, 34, (66, 54, 44), 6)
            n += 1
    c.restore()
boz = land(((96, 156, 206), (206, 220, 210), (246, 226, 170)), [(1010, 170, (150, 160, 130), 4), (1070, 70, (166, 170, 100), 7)], ((190, 182, 100), (126, 116, 60)), y=1110, cl=5, tuft=(150, 146, 70))
bozd = land(DUSK, [(1010, 170, (110, 76, 100), 4), (1070, 70, (110, 80, 80), 7)], ((130, 110, 74), (60, 50, 46)), y=1110, sunp=(230, 800), tuft=(110, 96, 56))
def d0(S, c, q, u): c.set_source(lg(0, 0, W, 0, (0, (196, 186, 168)), (1, (140, 130, 116)))); c.paint(); T_ = "TÜRÜK"; [harf(c, k, 120 + i * 174, 860, 150, (56, 44, 36), 20, prog(q, .3 + i * .3, .8 + i * .3)) for i, k in enumerate(T_)]; S.txt(540, 1190, "TÜRK", 190, (255, 226, 120), on(q, 1.9))
def d1(S, c, q, u): tas(c, 540, 1450, 1.0); S.txt(540, 480, "1.000 YIL SESSİZLİK", 80, (255, 226, 120), on(q, .3))
def d2(S, c, q, u): tas(c, 720, 1430, .95, .0); human(c, 270, 1500, 1.55, **bilge, ra=70, re=20, mood=-1); [human(c, x, 1430, .8, **turk(i, ra=60 + 40 * math.sin(q * 5 + i), re=20, prop="hammer"), flip=f) for i, (x, f) in enumerate(((560, False), (930, True)))]
def d3(S, c, q, u): tas(c, 640, 1500, 1.15, ease(u * 1.15)); human(c, 230, 1500, 1.45, **turk(1, hat="turban", ra=95 + 14 * math.sin(q * 9), re=10, prop="hammer"))
def d4(S, c, q, u): tas(c, 320, 1440, .85); tas(c, 780, 1440, .85, ease(u * 1.4)); S.tag(320, 690, "KÜL TİGİN · 732", RED, 36); S.tag(780, 690, "BİLGE KAĞAN · 735", BLUE, 36, on(q, .7))
def d5(S, c, q, u): e = ease(u); [human(c, x - 40 * q, 1420, .9, walk=q * 4, flip=True, a=1 - e, **turk(i)) for i, x in enumerate((200, 420, 960))]; tas(c, 640, 1480, 1.0, 1, .05 * e); dust(c, [(100 + i * 220, 1500) for i in range(5)], q, a=.35)
def d6(S, c, q, u): tas(c, 540, 1440, .9, 1, .05); snow(c, q, 190); [(c.move_to(200 + k * 170, 1500), c.curve_to(196 + k * 170, 1470, 210 + k * 170 + 8 * math.sin(q * 3 + k), 1440, 216 + k * 170 + 14 * math.sin(q * 3 + k), 1420), setc(c, (170, 160, 90)), c.set_line_width(6), c.stroke()) for k in range(5)]
def d7(S, c, q, u): tas(c, 760, 1460, 1.0, 1, .05); human(c, 360, 1500, 1.5, **yad, ra=110, re=10, mood=2); camel(c, 90, 1470, .8, q * .3)
def d8(S, c, q, u): ks = list(HRF); [harf(c, ks[(i * 5 + int(i / 5)) % 8], 150 + (i % 5) * 170, 480 + (i // 5) * 180, 110, (240, 244, 236), 11, prog(q, i * .05, .3 + i * .05)) for i in range(20)]; S.txt(540, 1330, "?", 260, (255, 226, 120), on(q, 1.3))
masab = oda((120, 104, 80), (100, 70, 50), pencere=((130, 150, 180), (206, 200, 190)))
def d9(S, c, q, u): human(c, 420, 1420, 1.6, **thom, ra=70 + 5 * math.sin(q * 5), re=20); masa(c, 620, 1580, 900, 220); mektup(c, 760, 1340, 260, 110, 0, 4); [S.tag(690 + (i % 2) * 210, 660 + (i // 2) * 130, f"{'TÜRK'[i]} × {int(n * ease(prog(q, .8, 3.6)))}", (DARK, BLUE, GREEN, RED)[i], 46, on(q, .5 + i * .3)) for i, n in enumerate((112, 86, 140, 97))] if False else None
def d9b(S, c, q, u): ks = list(HRF)[:5]; [(harf(c, k, 130, 500 + i * 190, 110, (240, 244, 236), 11), c.rectangle(300, 520 + i * 190, (620 - 90 * i) * T.eio(prog(q, .1 + i * .15, 1.2 + i * .15)), 70), setc(c, ((214, 90, 80), (90, 150, 210), (236, 190, 90), (110, 180, 120), (180, 120, 200))[i], .9), c.fill()) for i, k in enumerate(ks)]
def d10(S, c, q, u): c.save(); tas(c, 300, 1450, .95); c.restore(); c.save(); c.translate(780, 1450); c.scale(.95, .95); tas(c, 0, 0, 1, 0); c.restore(); [S.txt(780, 780 + i * 130, k, 100, (110, 30, 30), on(q, .4 + i * .3), "serif_b", None) for i, k in enumerate(())]; [(c.move_to(730, 780 + i * 110), c.line_to(830, 780 + i * 110), c.move_to(780, 750 + i * 110), c.line_to(780, 830 + i * 110), c.move_to(740, 830 + i * 110), c.line_to(820, 830 + i * 110), i % 2 and (c.move_to(745, 800 + i * 110), c.line_to(815, 800 + i * 110)), setc(c, (90, 40, 34)), c.set_line_width(8), c.stroke()) for i in range(5)]; S.tag(300, 640, "BİLİNMEYEN YAZI", DARK, 36); S.tag(780, 640, "ÇİNCE", RED, 36); arrow(c, [(640, 1000), (560, 1000), (450, 1000)], on(q, 1.6, .8), GOLD, 26); S.txt(540, 540, "KÜL TİGİN", 90, (255, 226, 120), on(q, 2.4))
def coz(kel, anl, harfler):
    def f(S, c, q, u): n = len(harfler); s = min(150, 820 / n - 24); [harf(c, k, 540 - n * (s + 24) / 2 + i * (s + 24), 760, s, (240, 244, 236), 15, prog(q, i * .1, .25 + i * .1)) for i, k in enumerate(harfler)]; S.txt(540, 1080, kel, 150, (255, 226, 120), on(q, .5)); anl and S.txt(540, 1210, anl, 56, (255, 250, 238), on(q, 1.4), "sans_b")
    return f
def d11(S, c, q, u): human(c, 420, 1420, 1.6, **thom, ra=150, re=20, mood=1); masa(c, 620, 1580, 900, 220); glow(c, 540, 700, 420, (255, 236, 160), .5 * on(q, .6)); S.txt(700, 640, "1893", 150, (255, 226, 120), on(q, .3))
def d15(S, c, q, u): ks = list(HRF); [(harf(c, k, 170 + (i % 2) * 420, 470 + (i // 2) * 230, 120, (240, 244, 236), 12), S.txt(400 + (i % 2) * 420, 530 + (i // 2) * 230, k, 110, (255, 226, 120), on(q, .1 + i * .15))) for i, k in enumerate(ks)]
def d16(S, c, q, u): human(c, 300, 1500, 1.6, **bilge, ra=130, re=20); crowd(S, "sipahi", 1230, 1250, 1, 8, .55, .55, q, 0, walk=False); tas(c, 760, 1470, .95); flagpole(c, 520, 1240, 400, q, (70, 150, 200))
def d17(S, c, q, u): tas(c, 540, 1470, 1.12); glow(c, 540, 1000, 560, (255, 226, 140), .55 * ease(u)); [(ell(c, 540, 960, 200 + k * 130 + (q * 130) % 130, (200 + k * 130 + (q * 130) % 130) * .8), setc(c, (255, 240, 190), .4 * (1 - k / 3)), c.set_line_width(7), c.stroke()) for k in range(3)]
Bz, Bd = ("bz", boz), ("bd", bozd)
cuts = [(0, clip("orhun_k")), (.55, sc("ts", boz, d0)), (1, sc(*Bd, d1)), (2, sc(*Bz, d2, card=("732", "BİLGE KAĞAN"), cy=480)), (3, sc(*Bz, d3, (1.05, 1.12), tag="GÖKTÜRKLER", tc=BLUE)), (4, sc("bz2", boz, d4)), (5, sc(*Bd, d5, (1.04, 1))), (6, clip("orhun_h", 3.6)), (6.65, sc("ks", land(WINTER, [(1010, 170, (190, 204, 220), 4)], ((230, 236, 244), (160, 176, 200)), y=1110, cl=5), d6)), (7, sc(*Bz, d7, (1, 1.08), card=("1889", "YADRİNTSEV"), cy=480)), (8, sc("th", tahta, d8)), (9, sc("ms", masab, d9, tag="VILHELM THOMSEN · DANİMARKA", tc=DARK)), (9.6, sc("th", tahta, d9b)), (10, sc("mz", lambda c: (c.set_source(lg(0, 0, 0, H, (0, (90, 110, 130)), (1, (60, 60, 70)))), c.paint(), glow(c, 540, 900, 700, (220, 230, 240), .3)), d10)),
        (11, sc("ms", masab, d11, (1.06, 1.1))), (12, sc("gk", lambda c: (sky(c, (24, 50, 110), (60, 120, 190), (180, 214, 230), y1=H), stars(c, 90, 700), clouds(c, 1300, 1600, 6, 4)), coz("TENGRİ", "gök ve Tanrı", "TNGRİ"))), (13, sc("eb", lambda c: ebru(c, ((40, 60, 80), (60, 100, 120), (200, 180, 130), (130, 60, 50))), coz("KÜL TİGİN", "", "KÜLTGN"))), (14, sc("kr", lambda c: (c.set_source(rg(540, 900, 1100, (0, (214, 44, 50)), (1, (96, 14, 22)))), c.paint()), coz("TÜRK", "", "TÜRÜK"))), (15, sc("th", tahta, d15)), (16, minya(sc(*Bz, d16), (30, 80, 90))), (17, sc(*Bd, d17, (1, 1.12)))]
heads = {0: ("732", "Çözülen Ses", "ORHUN"), 2: ("732", "Taşa Yazılan Sözler", "GÖKTÜRK"), 5: ("ASIRLAR", "Unutulan Yazı", "MOĞOLİSTAN"), 7: ("1889", "Taşlar Bulundu", "ORHUN VADİSİ"), 9: ("1893", "Harfleri Sayan Adam", "KOPENHAG"), 12: ("1893", "İlk Kelimeler", ""), 16: ("732", "Sonsuza Kadar", "ORHUN")}
audio = ses(ep, "bozkir", [(3, tara(10, .28), .3), (5, K.wind(5, 6, 900), .3), (6.65, K.wind(3, 7, 900), .3), (12, K.bell(392, 2.6), .14), (13, K.bell(440, 1.6), .14), (14, K.bell(523, 2.4), .18), (14, K.boom(1.6, 4), .4), (17, K.boom(2, 5), .35)])
if __name__ == "__main__": run(ep, cuts, heads, audio, ("ORHUN", "1.000 YIL OKUNAMAYAN TAŞ"))
