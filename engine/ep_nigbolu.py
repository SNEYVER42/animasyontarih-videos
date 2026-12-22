"""Niğbolu 1396 — Haçlı kuşatması, Doğan Bey, 'Bre Doğan!', kazıklar, sipahi hücumu, fidye."""
import kit as K, tarih as T
from kit3 import *
ep = K.Ep("s127_nigbolu")
M = T.color_map(12, 36, 36, 52, 34, seed=127, kx=.74)
NIG, IST, BUD, EDR = (24.9, 43.7), (28.98, 41.01), (19.05, 47.5), (26.56, 41.68)
CRU = ("x", (246, 244, 236), (190, 34, 40))
plain = land(DAY, [(1000, 160, (128, 150, 160), 3), (1070, 90, (112, 146, 104), 5)], ((152, 170, 88), (92, 116, 56)), cl=4, sunp=(860, 460), tre=dict(n=18, s=.7), tuft=(96, 128, 52))
dusty = land(DAWN, [(1010, 130, (150, 112, 120), 7), (1080, 80, (140, 120, 90), 4)], ((188, 164, 98), (120, 94, 56)), sunp=(280, 620), stones=24, tuft=(130, 112, 56))
def river(c):
    sky(c, *DAY, y1=1000); clouds(c, 380, 640, 5, 6); ridge(c, 1000, 150, (126, 152, 120), 4); castle(c, 560, 1010, .95, seed=4); ground(c, 1000, (142, 160, 90), (110, 132, 70), tuft=(96, 124, 54))
    smooth(c, [(-60, 1180), (300, 1140), (700, 1176), (1140, 1130), (1140, 1330), (760, 1350), (320, 1310), (-60, 1360)]); c.set_source(lg(0, 1130, 0, 1350, (0, (96, 170, 190)), (1, (40, 112, 142)))); c.fill_preserve(); setc(c, (226, 214, 160)); c.set_line_width(9); c.stroke()
    ground(c, 1350, (150, 158, 84), (92, 110, 52), 5, tuft=(96, 124, 54))
def d0(S, c, q, u): cavalry(S, "sovalye", 1180, 1180, 1, 4, .7, .7, q, 330, cloth=(60, 84, 160), barding=True); cavalry(S, "sovalye2", 1450, 1450, 1, 3, 1.25, 1.25, q + 2, 520, cloth=(180, 44, 54), barding=True, seed=5); dust(c, [(120 + i * 210, 1480) for i in range(5)], q)
def d0b(S, c, q, u):
    cavalry(S, "sovalye", 1270, 1270, 1, 3, .8, .8, q, 60, gait=0, cloth=(60, 84, 160), barding=True, seed=9); fallen(c, 560, 1400, 1.0, "sovalye"); stakes(c, 1470, 13, 1.25); arrows(c, q, -.6, 34, 1200, 640, 420, 1240); smoke(c, 800, 1200, q + 3, col=(190, 170, 150))
def d1(S, c, P, q, u): arrow(c, [P(*BUD), P(20.6, 45.2), P(22.6, 44.4), P(24.4, 43.95)], ease(u * 1.5), BLUE, 30); dot(c, P(*BUD), 1, BLUE); S.tag(*[P(*BUD)[0], P(*BUD)[1] - 48], "MACARİSTAN", BLUE); castle(c, P(*NIG)[0] + 40, P(*NIG)[1] + 10, .34); S.tag(P(*NIG)[0] + 40, P(*NIG)[1] + 50, "NİĞBOLU", RED)
def d1b(S, c, q, u):
    for i, x in enumerate((130, 420, 720, 980)): tent(c, x, 1480 + (i % 2) * 30, 230, 230, ((60, 84, 160), (230, 226, 210))[i % 2]); flagpole(c, x + 110, 1490, 260, q + i, CRU, .6)
    crowd(S, ["sovalye", "sovalye2"], 1530, 1580, 2, 9, .5, .56, q, 0, walk=False)
def d2(S, c, q, u): human(c, 560, 1420, 1.75, **who("sipahi", robe=(36, 100, 92), hat="turban", prop="sword", ra=70 + 30 * ease(u), re=50, length=60, mood=-1, beard=(50, 36, 28), cape=(150, 34, 40))); wall(c, -20, W + 20, 1960, 640, (200, 184, 152), 7); flagpole(c, 900, 1330, 480, q, (196, 30, 40), 1.1)
def bwall(c):
    sky(c, *DUSK, y1=1100); ridge(c, 1080, 70, (110, 70, 90), 8)
    for x in (110, 400, 690, 980): tower(c, x, 1120, 170, 400, (206, 178, 150), seed=x)
    wall(c, -20, W + 20, 1120, 250, (206, 178, 150), 5, 540); ground(c, 1115, (150, 126, 80), (84, 66, 46), stones=16, tuft=(110, 96, 50))
def d3(S, c, q, u): tent(c, 540, 1430, 470, 420, lit=True); [tent(c, x, 1400, 210, 200, (206, 196, 170)) for x in (150, 930)]; crowd(S, ["yeniceri", "yenicer2"], 1480, 1570, 2, 8, .56, .66, q, 0, walk=False); flagpole(c, 830, 1420, 420, q, (196, 30, 40))
def d4(S, c, P, q, u): arrow(c, [P(*IST), P(*EDR), P(25.6, 42.7), P(25, 43.5)], ease(u * 1.25), RED, 34); dot(c, P(*IST), 1, RED, pulse=q); S.tag(P(*IST)[0], P(*IST)[1] + 54, "İSTANBUL", RED); castle(c, *P(*NIG), .32); S.tag(P(*NIG)[0], P(*NIG)[1] - 200, "NİĞBOLU", DARK)
def d4b(S, c, q, u): cavalry(S, "sipahi", 1200, 1450, 2, 3, .75, 1.2, q, 560, cloth=(46, 110, 96), prop="spear"); dust(c, [(100 + i * 220, 1480) for i in range(5)], q, a=.5)
nightc = land(NIGHT, [(1010, 120, (40, 48, 84), 4)], ((60, 72, 78), (28, 34, 46)), moonp=(820, 470, 66), star=True, extra=lambda c: castle(c, 430, 1140, 1.12, (120, 122, 140), seed=6, lit=(255, 206, 110)), y=1130, tuft=(50, 66, 60))
def d5(S, c, q, u): horse(c, 640, 1480, 1.35, (66, 50, 44), q, .0, True, (150, 34, 40), rider=who("sipahi", robe=(150, 34, 40), hat="sultan", ra=110, re=40, length=60, beard=(50, 36, 28))); speech(S, 540, 830, ["BRE DOĞAN!"], q, 3.4, 84, (120, 110))
def d6(S, c, q, u): human(c, 420, 1470, 1.5, robe=(104, 44, 110), hat="crown", length=24, beard=(120, 78, 44), trim=(240, 200, 90), ra=100 + 8 * math.sin(q * 3), re=50, mood=-1); human(c, 850, 1480, 1.4, flip=True, **who("sovalye", ra=30))
def d7(S, c, q, u): human(c, 300, 1490, 1.55, **who("sovalye", hat="hair", hatc=(60, 42, 32), prop="lsword", ra=125, re=20, mood=1)); human(c, 780, 1490, 1.55, flip=True, **who("sovalye2", hat="hair", hatc=(150, 100, 50), prop="lsword", ra=120, re=25, mood=1)); crowd(S, "sovalye", 1200, 1230, 2, 9, .45, .5, q, 0, walk=False); speech(S, 540, 740, ["İLK BİZ!"], q, .3, 78, (-130, 90)); flagpole(c, 540, 1480, 540, q, CRU, 1.1)
def d8(S, c, q, u): cavalry(S, "sovalye2", 1430, 1430, 1, 3, 1.5, 1.5, q + 1, 760, cloth=(230, 226, 214), barding=True, seed=3); dust(c, [(100 + i * 220, 1480) for i in range(5)], q, a=.5)
def d9(S, c, q, u): crowd(S, ["yeniceri", "yenicer2"], 1180, 1240, 2, 9, .5, .58, q, 0, walk=False, prop="bow", ra=80, re=10, flip=False); stakes(c, 1420, 14, 1.3, .5); stakes(c, 1530, 11, 1.6, .5, seed=8); arrows(c, q, -.4, 60, 260, 1080, 1060, 900, h=300)
hill = land(DAY, [(980, 110, (134, 160, 150), 3)], ((150, 172, 88), (90, 116, 54)), y=1090, cl=5, tuft=(96, 128, 52))
def d10(S, c, q, u): y = 1500 - 330 * ease(prog(q, .3, 2.4)); cavalry(S, "sipahi", y, y, 1, 5, .62, .62, q, 0, gait=0, cloth=(150, 34, 40), x0=60, x1=1020, seed=4); cavalry(S, "sipahi", y + 60, y + 60, 1, 4, .8, .8, q, 0, gait=0, cloth=(46, 110, 96), x0=0, x1=1080, seed=7); ground(c, 1190, (142, 164, 80), (86, 110, 50), 6, tuft=(90, 122, 50))
def dan(c): sky(c, *DUSK, y1=1000); ridge(c, 960, 130, (110, 74, 96), 5); ridge(c, 1010, 60, (90, 70, 80), 8); water(c, 1000, H, (176, 116, 120), (50, 54, 90))
def d11(S, c, q, u): ripples(c, q, 1000, 1260); waves(c, q, 1220, (120, 90, 116), 10); rowboat(c, 300 + 260 * u, 1370, 1.35, q, ("hair", "crown", "hair"), robe=[(90, 80, 70), (104, 44, 110), (90, 80, 70)], mood=2); waves(c, q, 1420, (76, 66, 104), 16)
def d12(S, c, q, u): human(c, 760, 1430, 1.5, robe=(170, 36, 46), hat="sultan", length=20, beard=(50, 36, 28), flip=True, ra=70, re=30, sash=(236, 200, 90)); human(c, 330, 1520, 1.35, **who("sovalye", hat="hair", hatc=(120, 80, 44), ra=20, la=20, mood=2)); human(c, 90, 1520, 1.3, **who("yeniceri", prop="spear", ra=30, re=80)); limb(c, [(300, 1250), (380, 1250)], 9, (110, 114, 124))
def d12b(S, c, q, u): crate(c, 540, 1420, 420, 230); coins(c, 540, 1215, int(60 * ease(u * 1.6)), 1.25); [coins(c, x, 1470, int(24 * u) + 4, 1, i) for i, x in enumerate((180, 900))]; glow(c, 540, 1160, 420, (255, 220, 120), .5)
def d13(S, c, q, u): crowd(S, ["yeniceri", "yenicer2"], 1170, 1220, 2, 10, .44, .5, q, 14); stakes(c, 1390, 9, 1.2, .5); fallen(c, 600, 1500, 1.25, "sovalye2"); c.save(); c.translate(760, 1480); c.rotate(.9); flagpole(c, 0, 0, 380, q * .3, CRU, 1.0); c.restore(); flagpole(c, 900, 1260, 430, q, (196, 30, 40), 1.1)
cuts = [(0, sc("a", plain, d0, (1, 1.1))), (.52, sc("b", dusty, d0b, tag="25 EYLÜL 1396", tc=RED)), (1, mp(M, (22, 45.4, 11), (23.4, 44.6, 8), d1, card=("1396", "HAÇLI SEFERİ"), cy=480)), (1.55, sc("c", river, d1b, pan=(60, 0), z=(1.06, 1.1), tag="NİĞBOLU KALESİ")), (2, sc("d", land(DAY, [(1100, 120, (128, 150, 160), 3)], cl=6, y=1300), d2, tag="DOĞAN BEY", tc=GREEN)),
        (3, sc("e", bwall, d3, tag="İSTANBUL KUŞATMASI")), (4, mp(M, (27.2, 42.2, 8), (26.6, 42.5, 6.6), d4)), (4.5, sc("f", land(DUSK, [(1010, 110, (120, 70, 90), 2)], ((120, 96, 70), (60, 46, 40)), sunp=(240, 700), y=1080), d4b, tag="ORDU KUZEYE DÖNÜYOR")), (5, sc("g", nightc, d5, (1, 1.12), at=(600, 1200), tag="RİVAYET", tc=DARK)),
        (6, sc("h", lambda c: tentin(c, (60, 80, 150), night=False), d6, tag="MACAR KRALI SIGISMUND", tc=(104, 44, 110))), (7, sc("i", land(DAWN, [(1010, 120, (160, 120, 130), 6)], ((150, 156, 90), (92, 100, 54)), cl=3, y=1130, tuft=(110, 124, 60)), d7)), (8, sc("a", plain, d8, (1.1, 1.2))), (9, sc("b", dusty, d9, (1.12, 1), tag="KAZIKLAR VE OK YAĞMURU")),
        (10, sc("j", hill, d10, tag="SİPAHİLER", tc=RED)), (11, sc("k", dan, d11, tag="TUNA'DAN KAÇIŞ", tc=(104, 44, 110))), (12, sc("l", lambda c: tentin(c, (150, 44, 46)), d12, tag="BURGONYALI JEAN ESİR", tc=BLUE)), (12.55, sc("m", lambda c: hall(c, (40, 84, 100), rug=None), d12b, tag="AĞIR FİDYE", tc=GOLD)), (13, sc("n", land(DUSK, [(1010, 120, (130, 80, 96), 5)], ((150, 118, 74), (74, 56, 44)), sunp=(760, 760), y=1110, stones=10), d13, (1.1, 1), card=("NİĞBOLU", "25 EYLÜL 1396"), cy=500))]
heads = {0: ("1396", "Niğbolu", "TUNA"), 2: ("KALE", "Doğan Bey", "KUŞATMA"), 3: ("1396", "Yıldırım Geliyor", "RUMELİ"), 6: ("25 EYLÜL", "Meydan Savaşı", "NİĞBOLU"), 11: ("SONUÇ", "Haçlı Yenilgisi", "1396")}
def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 49), .16); m.bed(K.wind(dur, 27, 380), .1)
    for i, d in ((0, 5.5), (4.5, 2.2), (8, 1.8)): m.add(ep.s(i), K.gallop(d, 6, 340), .3)
    for i in (9, 10): m.add(ep.s(i), K.hit(i, 90, .5), .4)
    m.add(ep.s(12.55), K.bell(900, 1.2), .08); m.add(ep.s(13), K.boom(1.4, 3), .4); return m.out()
if __name__ == "__main__": K.run(ep, cuts, heads, audio)
