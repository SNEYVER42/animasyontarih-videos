"""Plevne 1877 — siperler, üç Rus saldırısı, kuşatma, yarma harekâtı, geri verilen kılıç."""
import kit as K, tarih as T
from kit3 import *
ep = K.Ep("s132_plevne")
M = T.color_map(18, 36, 38, 50, 42, seed=132, kx=.73)
PLE, IST, ZIS = (24.6, 43.4), (28.98, 41.01), (25.35, 43.65)
RUS = [(248, 248, 248), (40, 80, 170), (206, 40, 50)]; ROM = [(40, 80, 170), (246, 206, 60), (206, 40, 50)]; RG = (46, 96, 66)
osman = dict(robe=(34, 46, 88), hat="fez", length=60, sash=(70, 48, 34), belt=True, buttons=True, beard=(60, 44, 36), pants=(34, 46, 88), boots=(28, 24, 24), trim=(236, 196, 90))
rgen = dict(robe=(70, 104, 78), hat="peak", hatc=(70, 104, 78), length=80, sash=(240, 236, 226), buttons=True, beard=(190, 184, 176), pants=(60, 66, 80), boots=(26, 24, 24), trim=(236, 196, 90))
def town(sn=False):
    return lambda c: (houses(c, 1110, 11, 7, .7, ((240, 226, 196), (226, 200, 160), (236, 214, 184)), (236, 240, 246) if sn else (178, 86, 58)), mosque(c, 330, 1100, .5, minar=1), trees(c, 1120, 14, 3, (150, 160, 160) if sn else (80, 116, 62), .7))
summer = land(DAY, [(990, 150, (128, 158, 130), 4), (1050, 80, (142, 164, 92), 6)], ((160, 170, 86), (100, 112, 50)), y=1110, cl=5, tuft=(104, 126, 50), extra=town())
wint = land(WINTER, [(990, 140, (178, 190, 204), 4), (1050, 80, (200, 208, 218), 6)], ((236, 240, 246), (178, 188, 204)), y=1110, cl=6, clc=(236, 240, 246), extra=town(True))
smk = land(DUSK, [(1000, 130, (130, 84, 90), 5)], ((150, 128, 76), (84, 64, 44)), y=1090, cl=4, clc=(220, 170, 150), stones=14)
def fsnow(x): return x
def swordgive(S, c, q, u): human(c, 300, 1470, 1.55, **osman, ra=70, re=20, la=30); human(c, 800, 1470, 1.55, flip=True, **rgen, prop="sheath", ra=78, re=0, la=70)
def d0(S, c, q, u): swordgive(S, c, q, u)
def d1(S, c, P, q, u): arrow(c, [P(27.6, 46.6), P(26.6, 45), P(25.7, 44.1), P(25.3, 43.4)], ease(u * 1.4), RG, 34); S.tag(P(26.9, 45.6)[0] + 150, P(26.9, 45.6)[1], "RUS ORDUSU", RG, 34); S.tag(P(23.2, 43.95)[0], P(23.2, 43.95)[1], "TUNA", BLUE)
def d2(S, c, P, q, u): arrow(c, [P(25.3, 43.4), P(26, 42.4), P(28.6, 41.3)], ease(prog(q, 0, 1)), RG, 34); dot(c, P(*IST), 1, RED, 18, q); S.tag(P(*IST)[0] - 20, P(*IST)[1] + 56, "İSTANBUL", RED, 36)
def d3(S, c, q, u): S.tag(330, 720, "PLEVNE", RED, 48, on(q, 2.6)); [human(c, x, y, s, robe=r_, hat=h, length=60, walk=q * 4 + x, beard=(80, 60, 50), flip=f) for x, y, s, r_, h, f in ((240 + 30 * q, 1290, .7, (120, 80, 50), "turban", False), (800 - 30 * q, 1340, .8, (70, 90, 120), "fez", True))]
def d4(S, c, q, u): trench(c, 1330); [human(c, x, 1470, 1.05, flip=f, **who("nizam", prop="shovel", ra=60 + 26 * math.sin(q * 5 + x), re=20)) for x, f in ((150, False), (420, False), (930, True))]; human(c, 690, 1290, 1.2, **osman, ra=80, re=10)
def attack(S, c, q, kinds, vx=-150, n=7): crowd(S, kinds, 1150, 1240, 3, n, .42, .56, q, vx, True, prop="aim", ra=86, re=2)
def ottl(S, c, q, n=5):
    trench(c, 1400, dep=170); crowd(S, "nizam", 1530, 1530, 1, n, 1.0, 1.0, q, 0, walk=False, prop="aim", ra=100, re=-6, x0=-40, x1=1120); c.rectangle(0, 1450, W, 0); 
    trench(c, 1450, (120, 92, 58), 480); [blast(c, 170 + i * 225, 1210, (q + i * .43) % 2.3, 0, .5) for i in range(5)]
def d5(S, c, q, u): attack(S, c, q, "rus"); [blast(c, 300 + i * 260, 1180, (q + i * .7) % 2.2, 0, .8) for i in range(3)]; ottl(S, c, q)
def d6(S, c, q, u): attack(S, c, q, ["rus", "rom"], n=11); flagpole(c, 300, 1180, 260, q, RUS, .7); flagpole(c, 800, 1180, 260, q, ROM, .7); [cannon(c, x, 1110, .4, -.2, True) for x in (180, 520, 900)]; [blast(c, x, 1070, (q + i * .6) % 2.0, 0, .6) for i, x in enumerate((120, 460, 840))]; ottl(S, c, q)
P["rom"] = dict(P["rus"], robe=(60, 70, 120), hatc=(60, 70, 120))
def d7(S, c, q, u): [fallen(c, x, y, s, k, flip=f) for x, y, s, k, f in ((420, 1240, .7, "rus", False), (820, 1290, .8, "rom", False), (560, 1370, .9, "rus", True))]; [smoke(c, x, 1240, q + 5, 0, .9, (130, 112, 104)) for x in (200, 560, 900)]; trench(c, 1430, dep=520)
def d8(S, c, q, u): [human(c, x, 1450, 1.4, flip=f, **dict(rgen, **k), ra=60, re=20) for x, f, k in ((250, False, {}), (830, True, dict(robe=(60, 80, 90), beard=(70, 50, 40))))]; table(c, 540, 1570, 760)
def d8b(S, c, P, q, u): dot(c, P(*PLE), 1, RED, 20, q); ring(c, *P(*PLE), 190, ease(prog(q, .1, 1.6)), RG, 34); S.tag(P(*PLE)[0], P(*PLE)[1] - 60, "PLEVNE", RED, 40); S.tag(P(*PLE)[0], P(*PLE)[1] + 270, "KUŞATMA ÇEMBERİ", RG, 36, on(q, 1))
def d9(S, c, q, u): snow(c, q, 240)
def d10(S, c, q, u):
    [human(c, x, 1480, 1.25, flip=f, **who("nizam", hat="fez", ra=ra, re=re, la=20, mood=2 if x == 540 else 0, cape=(90, 84, 80))) for x, f, ra, re in ((200, False, 40, 90), (540, False, 20, 40), (880, True, 50, 80))]; crate(c, 380, 1510, 190, 130); c.rectangle(300, 1380, 160, 12); setc(c, (30, 20, 16)); c.fill(); fire(c, 700, 1500, .6, q); snow(c, q, 120); [S.tag(200 + i * 340, 700, l, DARK, 40, on(q, i * .55)) for i, l in enumerate(("EKMEK YOK", "İLAÇ YOK", "CEPHANE YOK"))]
def d11(S, c, q, u): crowd(S, "nizam", 1200, 1480, 3, 6, .55, 1.0, q, 190, prop="rifle", mood=-1); horse(c, 300 + 90 * q, 1500, 1.25, (120, 74, 46), q, .9, cloth=(150, 34, 44), rider=dict(osman, prop="sword", ra=120, re=20, mood=-1)); flagpole(c, 760 + 60 * q, 1300, 420, q, "ott"); snow(c, q, 100)
def vid(c): wint(c); smooth(c, [(-60, 1210), (400, 1180), (800, 1220), (1140, 1190), (1140, 1330), (700, 1360), (300, 1320), (-60, 1350)]); c.set_source(lg(0, 1180, 0, 1360, (0, (120, 160, 186)), (1, (60, 100, 136)))); c.fill()
def d12(S, c, q, u): c.save(); c.translate(500, 1490); c.rotate(-.22); human(c, 0, 0, 1.45, **osman, ra=20, la=20, mood=2, blink=.4); c.restore(); human(c, 270, 1500, 1.3, **who("nizam", ra=70, re=10)); human(c, 760, 1500, 1.3, flip=True, **who("nizam", ra=70, re=10)); snow(c, q, 90)
def d12b(S, c, q, u): crowd(S, "nizam", 1230, 1470, 2, 6, .75, 1.05, q, 0, walk=False, prop=None, ra=16, re=6, mood=0); c.save(); [(c.save(), c.translate(200 + i * 150, 1530), c.rotate(1.5 + .1 * i), limb(c, [(0, 60), (0, -100)], 8, (112, 72, 42)), c.restore()) for i in range(5)]; c.restore(); snow(c, q, 120)
def desk(c): c.set_source(lg(0, 0, 0, H, (0, (112, 72, 46)), (1, (60, 38, 28)))); c.paint(); [(c.move_to(0, y), c.curve_to(300, y + 14, 700, y - 14, W, y + 6), setc(c, (40, 24, 16), .45), c.set_line_width(5), c.stroke()) for y in range(60, H, 150)]
def d13(S, c, q, u):
    ph = lambda c: (castle(c, 0, 90, .3), human(c, -120, 150, .45, **osman), human(c, 130, 150, .45, flip=True, **rgen)); news(S, 330, 820, 520, 640, "LONDON", "PLEVNA", q, t0=0); news(S, 740, 1000, 520, 640, "PARIS", "OSMAN PACHA", q, t0=.7, img=ph); news(S, 430, 1230, 560, 560, "BERLIN", "PLEWNA", q, t0=1.4)
def ist(c): land(DAWN, [], ((190, 160, 120), (120, 90, 70)), y=1130, cl=4, sunp=(820, 600), extra=lambda c: (houses(c, 1140, 9, 5, 1.0), mosque(c, 420, 1080, 1.0)))(c)
def d15(S, c, q, u): [flagpole(c, x, 1330, 520, q + x, "ott", .9) for x in (110, 500, 890)]; crowd(S, "nizam", 1360, 1370, 1, 6, .8, .85, q, 90, prop="rifle"); human(c, 540, 1500, 1.5, **osman, ra=150, re=20, mood=1)
cuts = [(0, sc("w", wint, d0, tag="GERİ VERİLEN KILIÇ")), (1, mp(M, (26, 44.6, 10), (25.6, 44, 8), d1, card=("1877", "TUNA GEÇİLDİ"), cy=480)), (2, mp(M, (26.6, 42.4, 8.5), (27.2, 42, 7.5), d2)), (3, sc("s", summer, d3, (1, 1.12), at=(330, 1000))), (4, sc("s", summer, d4, (1.05, 1.1), tag="SİPER KAZILIYOR", tc=DARK)), (5, sc("k", smk, d5, card=("TEMMUZ", "İKİ SALDIRI DURDURULDU"), cy=480)), (6, sc("k", smk, d6, (1.04, 1.1), tag="EYLÜL · RUS VE ROMEN BİRLİKLERİ", tc=RG)), (7, sc("k", smk, d7, (1.12, 1.05))), (8, sc("t", lambda c: tentin(c, (70, 104, 84), night=False), d8)), (8.5, mp(M, (24.6, 43.4, 6), (24.6, 43.4, 4.4), d8b)),
        (9, sc("w", wint, lambda S, c, q, u: (d9(S, c, q, u)), (1.1, 1.14))), (10, sc("w", wint, d10, (1.16, 1.2), at=(540, 1300))), (11, sc("w", wint, d11, tag="10 ARALIK 1877")), (12, sc("v", vid, d12, tag="VİD NEHRİ", tc=BLUE)), (12.55, sc("v", vid, d12b, (1.1, 1.05))), (13, sc("d", desk, d13, (1, 1.05), tag="~5 AY DİRENİŞ")), (14, sc("h", lambda c: hall(c, (70, 100, 84), rug=(130, 40, 48)), swordgive, tag="KILICI GERİ VERİLDİ", tc=RG)), (15, sc("i", ist, d15, tag="GAZİ OSMAN PAŞA"))]
heads = {0: ("1877", "Plevne", "BULGARİSTAN"), 3: ("TEMMUZ", "Küçük Kasaba", "PLEVNE"), 5: ("1877", "Üç Saldırı", "PLEVNE"), 8: ("SONBAHAR", "Kuşatma", "PLEVNE"), 9: ("KIŞ", "Açlık", "PLEVNE"), 11: ("10 ARALIK", "Son Yarma", "VİD"), 13: ("1877", "Avrupa Konuşuyor", ""), 15: ("1877", "Plevne Marşı", "")}
def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 55), .11); m.bed(K.wind(dur, 32, 600), .1)
    m.add(ep.s(9), K.wind(9, 7, 1200), .22); [m.add(ep.s(5) + i * .6, K.boom(1.3, i, 42), .4) for i in range(12)]; [m.add(ep.s(4) + i * .55, K.hit(i, 170, .15), .2) for i in range(6)]; m.add(ep.s(11), K.gallop(2.5, 3, 330), .25)
    [m.add(ep.s(15) + i * .5, K.hit(9, 130, .2), .3) for i in range(10)]; return m.out()
if __name__ == "__main__": K.run(ep, cuts, heads, audio)
