"""Cezayir 1541 — Şarlken'in donanması, Hasan Ağa, fırtına, geri çekilme."""
import kit as K, tarih as T
from kit3 import *
ep = K.Ep("s130_cezayir")
M = T.color_map(-10, 34, 28, 48, 34, seed=130, kx=.79)
CEZ, IST, SPE, MAY = (3.06, 36.77), (28.98, 41.01), (9.8, 44.1), (2.65, 39.57)
SP = ("x", (246, 214, 90), (190, 40, 44)); PUR = (120, 50, 60)
sarl = dict(robe=(44, 40, 60), hat="bonnet", length=60, beard=(120, 78, 44), trim=(240, 200, 90), pants=(150, 40, 50))
hasan = dict(robe=(30, 116, 96), hat="turban", length=22, stache=(40, 28, 24), sash=(240, 200, 90), hatc=(180, 40, 40))
cortes = dict(robe=(90, 40, 44), hat="hair", hatc=(130, 124, 120), beard=(150, 144, 138), armor=True, sash=(90, 60, 40), pants=(60, 50, 60))
WET = ((74, 92, 106), (24, 38, 54))
def alg(s=1.0, dark=False, y=900):
    def f(c):
        k = .55 if dark else 1; w = lambda *q: tuple(v * k for v in q)
        ridge(c, y - 10, 210, w(150, 170, 120), 5)
        for j in range(4): houses(c, y - 20 - (3 - j) * 58, 12 - j, 3 + j, .62, (w(246, 242, 230), w(236, 228, 208), w(250, 248, 240)), flat=True, x0=140 + 60 * (3 - j), x1=940 - 60 * (3 - j), lit=(255, 210, 120) if dark else None)
        mosque(c, 620, y - 180, .34, w(244, 240, 226), w(90, 150, 130), 1); wall(c, 60, 1020, y + 6, 74, w(232, 216, 180), 4)
        for x in (60, 360, 720, 1020): tower(c, x, y + 10, 80, 130, w(232, 216, 180), seed=x)
    return f
sunny = seabg(DAY, ((60, 160, 176), (18, 84, 116)), 900, cl=4, extra=alg())
def d0(S, c, q, u): ripples(c, q, 900, 1200); [(nef(c, x + 40 * q, y, L, q + x, cross=(190, 40, 44), flag=SP), waves(c, q, y + L * .035, cc, L * .02)) for x, y, L, cc in ((160, 1010, 260, (50, 146, 168)), (560, 1020, 280, (50, 146, 168)), (820, 1140, 420, (40, 126, 152)), (230, 1230, 560, (32, 108, 138)), (640, 1420, 820, (24, 88, 120)))]
def d0b(S, c, q, u): human(c, 360 + 200 * u, 1470, 1.5, **sarl, walk=q * 5, mood=2, ra=60, re=50, cape=(120, 40, 50)); crowd(S, "ispanyol", 1210, 1250, 2, 6, .6, .68, q, 70, prop=None, mood=2); rain(c, q)
def d1(S, c, q, u): human(c, 340, 1440, 1.45, **sarl, ra=62 + 10 * ease(u), re=20, mood=-1); human(c, 850, 1440, 1.3, flip=True, **who("ispanyol", ra=40, re=50)); table(c, 560, 1560, 700)
def d2(S, c, P, q, u): e = ease(u * 1.3); [arrow(c, [P(*a), P(*b), P(*g)], e, (190, 130, 30), 26) for a, b, g in ((SPE, (6, 41.4), (3.6, 39.7)), ((-1, 37.6), (1, 38.6), (2.2, 39.3)), ((12, 38), (8, 38.9), (3.6, 39.3)))]; arrow(c, [P(2.7, 39.1), P(2.8, 38), P(3.0, 37.1)], on(q, 2.2, 1.2), RED, 32); dot(c, P(*CEZ), 1, GREEN, 17, q); S.tag(P(*CEZ)[0], P(*CEZ)[1] + 54, "CEZAYİR", GREEN, 34)
def d3(S, c, q, u): human(c, 470, 1470, 1.65, **cortes, ra=20, la=-30, prop="lsword"); human(c, 860, 1480, 1.3, flip=True, **who("ispanyol", prop="spear", ra=40, re=90))
def d4(S, c, q, u): human(c, 360, 1470, 1.6, robe=(160, 34, 40), hat="turban", length=22, beard=(176, 70, 34), sash=(240, 200, 90), ra=40, re=30); ripples(c, q, 1120, 1210)
def d5(S, c, q, u): human(c, 420, 1430, 1.7, **hasan, ra=30 + 40 * ease(u), re=40, prop="sword", mood=-1); human(c, 850, 1430, 1.4, **who("yeniceri", prop="spear", ra=40, re=80)); wall(c, -20, W + 20, 1960, 640, (232, 216, 180), 8); flagpole(c, 120, 1350, 460, q, GREEN, 1.1)
def d6(S, c, q, u): human(c, 760, 1470, 1.45, flip=True, **who("ispanyol", armor=False, prop="paper", ra=78, re=0)); human(c, 300, 1470, 1.55, **hasan, ra=90, re=10, mood=-1); speech(S, 380, 760, ["HAYIR!"], q, 1.9, 84, (-70, 90))
def d7(S, c, q, u):
    ripples(c, q, 900, 1180); [nef(c, x, 1010, 300, q + x, flag=SP) for x in (180, 540, 900)]; waves(c, q, 1024, (50, 140, 160), 8)
    [(rowboat(c, x, y + 40 * (1 - ease(u)), s, q + x, ("bonnet", "bonnet", "bonnet"), robe=(190, 160, 60)), waves(c, q, y + 36 * s, cc, 10)) for x, y, s, cc in ((300, 1190, .9, (50, 134, 156)), (760, 1330, 1.15, (60, 146, 160)))]; ground(c, 1440, (232, 206, 146), (190, 150, 96), 3); crowd(S, "ispanyol", 1500, 1510, 1, 6, .7, .72, q, 60)
def d8(S, c, q, u): setc(c, (20, 26, 40), .5 * ease(u)); c.paint(); [(nef(c, x, y, L, q * 1.6 + x, flag=SP, tilt=.08 * math.sin(q * 2 + x)), waves(c, q * 1.8, y + L * .04, cc, 20)) for x, y, L, cc in ((260, 1080, 440, (62, 82, 98)), (720, 1330, 720, (44, 64, 82)))]; bolt(c, q, (.5,))
def d9(S, c, q, u):
    for i, x in enumerate((170, 560, 930)): e = max(0, q - .5 - i * .35); c.save(); c.translate(x + 330 * e * (1 + .2 * i), 1360 - 300 * e); c.rotate(1.3 * e); tent(c, 0, 0, 300, 280, ((190, 160, 80), (170, 60, 60), (200, 190, 170))[i]); c.restore()
    [human(c, x, 1500, 1.1, **who("ispanyol", ra=130, re=20, la=-90, mood=2, lean=.12, prop=None)) for x in (240, 820)]; crate(c, 540, 1500, 170, 120); rain(c, q, 260, .55, .6); bolt(c, q, (1.2, 2.6))
def d10(S, c, q, u): ripples(c, q, 900, 1200); nef(c, 300, 1110, 520, q, tilt=.32, torn=1, flag=SP); rocks(c, 330, 1180, .9); waves(c, q * 1.8, 1190, (56, 76, 94), 24); nef(c, 730, 1360, 760, q, tilt=-.26 - .08 * u, torn=1, flag=SP, flip=True); rocks(c, 800, 1450, 1.2, 5); waves(c, q * 2, 1460, (40, 58, 76), 30); splash(c, 520, 1450, (q * .8) % 1.6, 1.2); rain(c, q, 240, .5, .5)
def gate(c): land(STORM, [(1000, 90, (90, 104, 100), 4)], ((128, 116, 86), (70, 62, 50)), y=1160, extra=lambda c: ([tower(c, x, 1180, 220, 560, (196, 178, 146), seed=x) for x in (250, 830)], wall(c, -20, W + 20, 1180, 420, (196, 178, 146), 4, 540)))(c)
def d11(S, c, q, u): crowd(S, ["yeniceri", "yenicer2"], 1220, 1490, 3, 3, .6, 1.15, q, 60, x0=180, x1=900, prop="sword", ra=130, re=10, mood=-1); human(c, 540, 1500, 1.4, **hasan, ra=130, re=10, prop="sword", mood=-1, walk=q * 8); rain(c, q, 150, .4)
def d12(S, c, q, u): crowd(S, "ispanyol", 1200, 1490, 3, 5, .6, 1.0, q, 60, prop=None, ra=20, re=10, mood=2, lean=.1); horse(c, 200 + 40 * q, 1360, .9, (96, 70, 52), q * .4, .3, head=.5); rain(c, q, 160, .4)
def d13(S, c, q, u): human(c, 320, 1470, 1.5, **cortes, ra=90 + 10 * math.sin(q * 5), re=10, mood=-1); [human(c, x, 1480, 1.35, robe=r_, hat="bonnet", length=60, beard=(80, 56, 40)) for x, r_ in ((700, (60, 60, 90)), (930, (90, 50, 60)))]; speech(S, 420, 760, ["YENİDEN SALDIRALIM!"], q, .8, 54, (-80, 110))
def d14(S, c, q, u): nef(c, 420 + 220 * u, 1300, 860, q * 1.3, flag=SP, torn=.6); waves(c, q * 1.4, 1340, (50, 76, 100), 24); nef(c, 160 + 90 * u, 1040, 300, q, torn=.7, flag=SP); ripples(c, q, 1420, 1900)
def d15(S, c, q, u): ripples(c, q, 900, 1300); galley(c, 380 + 160 * u, 1180, 620, q, flag=GREEN); waves(c, q, 1200, (40, 132, 156), 12); flagpole(c, 620, 700, 200, q, (196, 30, 40), .7); ripples(c, q, 1260, 1900)
def d16(S, c, q, u): human(c, 540, 1450, 1.85, **hasan, ra=16, la=-40, prop="sword", cape=(160, 34, 40)); wall(c, -20, W + 20, 1960, 600, (232, 216, 180), 8); flagpole(c, 890, 1370, 560, q, (196, 30, 40), 1.2)
SH = ("sea", sunny); stm = seabg(STORM, WET, 900, cl=7, clc=(120, 130, 142), extra=alg(dark=True)); mud = land(STORM, [(1010, 130, (92, 106, 104), 6)], ((112, 98, 74), (62, 54, 44)), cl=7, clc=(130, 138, 148), y=1150, stones=10)
cuts = [(0, sc(*SH, d0)), (.62, sc("mud", mud, d0b, tag="AÇ VE ISLAK", tc=DARK)), (1, sc("h", lambda c: hall(c, (120, 50, 60), rug=(60, 50, 90)), d1, card=("1541", "ŞARLKEN"), cy=480)), (2, mp(M, (5, 40.6, 15), (4, 39.2, 11), d2, tag="~500 GEMİ")), (3, sc("dock", seabg(DAWN, hz=1000, cl=4, extra=lambda c: castle(c, 800, 1000, .5), sunp=(260, 620)), lambda S, c, q, u: (nef(c, 640, 1130, 640, q, flag=SP), waves(c, q, 1160, (90, 130, 150), 12), ground(c, 1300, (170, 140, 104), (110, 84, 60), stones=8), d3(S, c, q, u)), tag="HERNÁN CORTÉS", tc=DARK)),
        (4, sc("ist", seabg(DUSK, ((150, 110, 130), (50, 50, 90)), 1080, cl=3, extra=lambda c: (houses(c, 1090, 11, 3, .7, lit=(255, 210, 120)), mosque(c, 730, 1040, .9))), lambda S, c, q, u: (ground(c, 1250, (150, 116, 90), (84, 60, 54), stones=6), d4(S, c, q, u)), tag="BARBAROS İSTANBUL'DA")), (5, sc("sky", land(DAY, [(1050, 160, (120, 164, 176), 4)], cl=5, y=1300), d5, tag="HASAN AĞA", tc=GREEN)), (6, sc("h2", lambda c: hall(c, (40, 120, 110), rug=(150, 40, 50)), d6, tag="TESLİM OL ÇAĞRISI", tc=DARK)), (7, sc(*SH, d7, (1.05, 1.1), tag="EKİM 1541")), (8, sc("st", stm, d8)),
        (9, sc("mud", mud, d9, (1, 1.04), tag="FIRTINA", tc=DARK)), (10, sc("st", stm, d10, tag="~150 GEMİ PARÇALANDI")), (11, sc("gate", gate, d11, tag="KAPILAR AÇILDI", tc=GREEN)), (12, sc("mud", mud, d12, (1.12, 1.05), tag="GERİ ÇEKİLME", tc=DARK)), (13, sc("tent", lambda c: tentin(c, (150, 110, 50)), d13)), (14, sc("sea3", seabg(STORM, WET, 880, cl=7, clc=(150, 158, 168)), d14, tag="İMPARATOR KAÇIYOR")), (15, sc(*SH, d15, card=("~300 YIL", "OSMANLI CEZAYİRİ"), cy=440)), (16, sc("sky2", land(DUSK, [(1050, 150, (120, 80, 110), 4)], cl=3, y=1300, sunp=(240, 700)), d16, (1.12, 1), tag="HASAN AĞA", tc=GREEN))]
heads = {0: ("1541", "Cezayir Seferi", "AKDENİZ"), 4: ("1541", "Hasan Ağa", "CEZAYİR"), 7: ("EKİM", "Çıkarma ve Fırtına", "CEZAYİR"), 11: ("1541", "Karşı Saldırı", "CEZAYİR"), 14: ("SONUÇ", "İmparatorun Kaçışı", "AKDENİZ"), 16: ("1541", "Teslim Olmayan Şehir", "")}
def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 30), .26); m.bed(K.drone(dur, 46), .08)
    m.add(ep.s(8), K.wind(ep.e(12) - ep.s(8), 5, 1100), .32); [m.add(ep.s(i) + o, K.boom(2.0, int(i), 38), .5) for i, o in ((8, .5), (9, 1.2), (10, .3))]; m.add(ep.s(11), K.hit(3, 80, .5), .35); return m.out()
if __name__ == "__main__": K.run(ep, cuts, heads, audio)
