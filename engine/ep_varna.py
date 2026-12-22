"""Varna 1444 — Segedin barışı, çocuk padişah, Ladislas, II. Murad'ın dönüşü."""
import kit as K, tarih as T
from kit3 import *
ep = K.Ep("s128_varna")
M = T.color_map(12, 38, 34, 52, 34, seed=128, kx=.74)
SEG, EDR, VAR, BUR, GEL = (20.15, 46.25), (26.56, 41.68), (27.9, 43.2), (29.06, 40.18), (29.06, 41.1)
POL = (112, 44, 120)
king = dict(robe=(112, 44, 120), hat="crown", trim=(240, 200, 90), pants=(150, 156, 170), length=110, hatc=(150, 100, 50))
kid = dict(robe=(36, 120, 130), hat="sultan", length=22, trim=(240, 200, 90), sash=(236, 200, 90))
murad = dict(robe=(40, 84, 60), hat="sultan", length=22, beard=(92, 70, 56), sash=(226, 180, 80))
def hallA(c): hall(c, (96, 60, 120), throne=None, rug=(80, 30, 90))
def hallO(c): hall(c, (30, 110, 120), throne=(170, 40, 50))
def hallP(c): hall(c, (60, 70, 130), rug=(130, 40, 50), win=(DUSK[0], DUSK[2]))
def d0(S, c, q, u):
    e = on(q, 1.6, .5); human(c, 540, 1480, 1.7, **king, ra=70 + 30 * e, re=50, la=-60 - 20 * e, le=-20, mood=-1)
    for k in (-1, 1): c.save(); c.translate(540 + k * (90 + 130 * e), 1130 - 50 * e); c.rotate(k * .5 * e); poly(c, [(-70, -110), (70, -110), (60 if k > 0 else 74, 110), (-70, 110)]); fs(c, (246, 234, 200)); [(c.move_to(-50, -80 + j * 24), c.line_to(50, -80 + j * 24), setc(c, (90, 74, 60)), c.set_line_width(4), c.stroke()) for j in range(7)]; ell(c, k * -20, 86, 18, 18); fs(c, (190, 34, 40)); c.restore()
def d0b(S, c, q, u): horse(c, 470 + 120 * u, 1440, 1.55, (226, 220, 210), q, 1, cloth=(112, 44, 120), barding=True, rider=dict(king, armor=True, prop="lsword", ra=110, re=20, mood=-1)); dust(c, [(100 + i * 210, 1480) for i in range(5)], q)
def d1(S, c, q, u):
    human(c, 330, 1470, 1.45, robe=(178, 40, 48), hat="turban", length=22, beard=(70, 50, 40), ra=82, re=0); human(c, 770, 1470, 1.45, flip=True, robe=(70, 76, 150), hat="bonnet", length=60, beard=(120, 80, 46), ra=82, re=0, trim=(240, 200, 90)); flagpole(c, 120, 1400, 520, q, (196, 30, 40)); flagpole(c, 960, 1400, 520, q, POL, flip=True)
def d2(S, c, q, u): human(c, 540, 1330, .95, **kid, look=-1); human(c, 230, 1520, 1.45, **murad, ra=70 + 20 * ease(u), re=30); human(c, 890, 1520, 1.4, flip=True, robe=(150, 90, 40), hat="turban", length=22, beard=(200, 196, 190), ra=40, re=60)
def d3(S, c, q, u): human(c, 300, 1440, 1.35, **king, ra=60, re=40, mood=1); human(c, 800, 1440, 1.35, flip=True, robe=(176, 34, 44), hat="bonnet", hatc=(176, 34, 44), length=22, ra=70, re=30, mood=1); table(c, 540, 1560, 680)
def d4(S, c, q, u): human(c, 540, 1420, 1.35, **kid, ra=14, look=0 if False else 1)
def d5(S, c, P, q, u): arrow(c, [P(*SEG), P(21.4, 44.9), P(23.6, 44), P(26, 43.7), P(27.6, 43.3)], ease(u * 1.3), POL, 32); dot(c, P(*SEG), 1, POL); S.tag(P(*SEG)[0], P(*SEG)[1] - 48, "SEGEDİN", (112, 44, 120)); S.tag(P(23.4, 43.6)[0], P(23.4, 43.6)[1] + 40, "TUNA", BLUE)
def cross(c): sky(c, *DAWN, y1=1020); ridge(c, 1010, 130, (140, 112, 130), 6); trees(c, 1030, 16, s=.7, col=(90, 100, 70)); water(c, 1020, H, (120, 150, 170), (40, 70, 100))
def d5b(S, c, q, u): ripples(c, q, 1020, 1500); [(rowboat(c, x + 160 * u, y, s, q + x, ("knight", "knight", "knight"), robe=(120, 126, 140)), waves(c, q, y + 34 * s, cc, 8 * s)) for x, y, s, cc in ((620, 1130, .8, (100, 134, 158)), (220, 1270, 1.05, (84, 118, 146)), (700, 1450, 1.35, (60, 94, 124)))]; flagpole(c, 760 + 160 * u, 1400, 380, q, POL, .9)
def edirne(c): land(DUSK, [(1000, 80, (120, 74, 96), 3)], ((150, 120, 90), (80, 60, 50)), y=1130, extra=lambda c: (mosque(c, 540, 1080, 1.0), houses(c, 1140, 9, 4, .9, lit=(255, 210, 120))))(c)
def d6(S, c, q, u):
    for i, (x, sp, r_, h) in enumerate(((120, 190, (150, 90, 50), "turban"), (420, 230, (60, 100, 130), "turban"), (700, 200, (120, 50, 70), "turban"), (980, 220, (70, 110, 70), "turban"))): human(c, (x + sp * q) % 1300 - 100, 1440 + (i % 2) * 60, 1.15, robe=r_, hat=h, length=90, walk=q * 10 + i, mood=2, ra=80, re=40, beard=(60, 44, 36) if i % 2 else None)
def d7(S, c, q, u): human(c, 540, 1400, 1.45, **kid, ra=36 + 5 * math.sin(q * 7), re=70, look=1); table(c, 560, 1560, 700, 130, cloth=(248, 238, 206), plan=False); poly(c, [(450, 1400), (690, 1400), (720, 1440), (430, 1440)]); fs(c, (248, 238, 206)); limb(c, [(655, 1400), (700, 1290)], 5, (240, 240, 236), lw=2)
def d7b(S, c, q, u): parchment(c, 540, 1060, 760, 720); [S.txt(540, 860 + i * 120, l, 84, (70, 40, 26), on(q, .1 + i * .4), "serif_i", None) for i, l in enumerate(("Padişah sizseniz", "gelip ordunuzu", "yönetin."))]
def d8(S, c, q, u): human(c, 300, 1480, 1.6, **murad, prop="paper", ra=70, re=30); speech(S, 660, 900, ["PADİŞAH BENSEM", "EMREDİYORUM:", "GELİN."], q, .2, 54, (-190, 130))
def d9(S, c, q, u): ripples(c, q, 900, 1300); galley(c, 300 + 90 * u, 1060, 460, q); waves(c, q, 1080, (60, 130, 156), 9); galley(c, 640 + 120 * u, 1330, 840, q + 2); waves(c, q, 1366, (40, 104, 134), 18); ripples(c, q, 1420, 1900)
def d10(S, c, P, q, u): e = ease(u * 1.6); arrow(c, [P(*BUR), P(*GEL), P(27.6, 42), P(27.8, 42.9)], e, RED, 28); arrow(c, [P(25, 43.8), P(26.6, 43.6), P(27.55, 43.3)], e, POL, 28); dot(c, P(*VAR), 1, GOLD, 18, q); S.tag(P(*VAR)[0] + 30, P(*VAR)[1] - 56, "VARNA", GOLD, 34)
bat = land(DAY, [(1000, 110, (140, 156, 160), 6), (1070, 70, (130, 146, 100), 3)], ((170, 162, 92), (110, 100, 54)), cl=5, stones=12, tuft=(120, 126, 60))
def d11(S, c, q, u): cavalry(S, "sovalye", 1200, 1450, 2, 3, .75, 1.15, q, 420, cloth=(112, 44, 120), barding=True, x0=-300, x1=900); crowd(S, ["yeniceri", "yenicer2"], 1220, 1480, 2, 3, .6, .95, q, 60, x0=640 + 80 * u, x1=1300, prop="spear"); dust(c, [(100 + i * 200, 1450) for i in range(5)], q); arrows(c, q, -.5, 26, 960, 960, 200, 1300)
def d12(S, c, q, u): horse(c, 420 + 200 * u, 1450, 1.6, (226, 220, 210), q, 1, cloth=(112, 44, 120), barding=True, rider=dict(king, armor=True, prop="lance", ra=60, re=40, mood=-1)); dust(c, [(60 + i * 150, 1480) for i in range(5)], q, a=.6)
def d12b(S, c, q, u): horse(c, 560, 1330, 1.1, (90, 62, 46), q, 0, True, (226, 180, 80), rider=dict(murad, prop="sword", ra=60, re=30)); flagpole(c, 860, 1330, 560, q, (196, 30, 40), 1.1); crowd(S, ["yeniceri", "yenicer2"], 1470, 1500, 1, 6, .95, 1.0, q, 0, walk=False, prop="spear", flip=True, ra=70, re=20)
def d13(S, c, q, u): crowd(S, ["yeniceri", "yenicer2"], 1230, 1260, 1, 7, .8, .85, q, 0, walk=False); fallen(c, 800, 1470, 1.2, "sovalye2", robe=(112, 44, 120)); c.save(); c.translate(300, 1500); c.rotate(.5); poly(c, [(-50, 0), (-56, -66), (-26, -34), (0, -80), (26, -34), (56, -66), (50, 0)]); fs(c, (240, 196, 74), lw=4); c.restore()
def d14(S, c, q, u): crowd(S, ["sovalye", "sovalye2"], 1200, 1470, 3, 6, .55, .95, q, -260, True, prop=None, ra=70, mood=2); dust(c, [(100 + i * 200, 1470) for i in range(5)], q)
def ist(c): land(((96, 130, 190), (240, 190, 150), (255, 226, 170)), [], ((160, 150, 96), (96, 84, 56)), y=1130, sunp=(830, 560), cl=4, extra=lambda c: (mosque(c, 560, 960, .8, minar=0), [tower(c, x, 1140, 150, 360, (212, 186, 152), seed=x) for x in (90, 380, 700, 990)], wall(c, -20, W + 20, 1140, 220, (212, 186, 152), 4, 540)))(c)
def d15(S, c, q, u): horse(c, 540, 1470, 1.5, (240, 238, 232), q * .35, .35, cloth=(170, 34, 44), rider=dict(robe=(170, 34, 44), hat="sultan", length=60, beard=(60, 40, 30), sash=(236, 200, 90), ra=70, re=20, cape=(40, 84, 60))); [flagpole(c, x, 1360, 500, q + x, (196, 30, 40)) for x in (100, 860)]
cuts = [(0, sc("a", hallA, d0, tag="KRAL LADISLAS, 20 YAŞINDA", tc=(112, 44, 120))), (.5, sc("b", land(DUSK, [(1010, 110, (130, 80, 100), 4)], ((150, 120, 80), (80, 60, 46)), sunp=(820, 640)), d0b)), (1, sc("c", lambda c: hall(c, (170, 120, 60), rug=(50, 90, 110)), d1, card=("1444", "SEGEDİN BARIŞI"), cy=480)), (2, sc("d", hallO, d2, tag="MEHMED, 12 YAŞINDA", tc=GREEN)), (3, sc("e", hallP, d3)), (4, sc("d", hallO, d4, (1.15, 1.3), at=(540, 1080))),
        (5, mp(M, (23.4, 44.9, 11), (24.4, 44.4, 9.4), d5)), (5.55, sc("f", cross, d5b, tag="TUNA GEÇİLİYOR", tc=POL)), (6, sc("g", edirne, d6, tag="EDİRNE'DE PANİK")), (7, sc("h", lambda c: hall(c, (36, 96, 120), rug=(120, 40, 50), win=(NIGHT[0], NIGHT[2])), d7, tag="RİVAYET", tc=DARK)), (7.55, sc("i", lambda c: hall(c, (110, 50, 50), rug=None), d7b, (1.05, 1.12))), (8, sc("j", lambda c: land(DAY, [(1020, 160, (110, 150, 120), 3)], cl=3, y=1160, tuft=(96, 128, 52), extra=lambda c: mosque(c, 780, 1170, .6, minar=1))(c), d8)),
        (9, sc("k", seabg(DAY, cl=4, extra=lambda c: (ridge(c, 880, 90, (110, 146, 110), 5), castle(c, 830, 880, .3))), d9, tag="ANADOLU'DAN RUMELİ'YE")), (10, mp(M, (27.4, 42.4, 8), (27.7, 42.8, 6.4), d10, card=("10 KASIM", "1444 · VARNA"), cy=460)), (11, sc("l", bat, d11, tag="KANATLAR SARSILIYOR")), (12, sc("b", land(DUSK), d12, (1, 1.12), tag="KRALIN HÜCUMU", tc=(112, 44, 120))), (12.55, sc("m", land(DAWN, [(1020, 120, (150, 110, 130), 3)], ((160, 150, 96), (96, 84, 56)), y=1180, tuft=(120, 116, 60)), d12b, tag="SULTAN MURAD", tc=GREEN)), (13, sc("l", bat, d13, (1.1, 1))), (14, sc("n", land(STORM, [(1010, 120, (100, 104, 116), 8)], ((130, 126, 90), (70, 66, 48)), cl=6, clc=(190, 196, 204)), d14, tag="ORDU DAĞILIYOR", tc=DARK)), (15, sc("o", ist, d15, card=("1453", "DOKUZ YIL SONRA"), cy=490))]
heads = {0: ("1444", "Bozulan Barış", "VARNA"), 2: ("EDİRNE", "Çocuk Padişah", "1444"), 5: ("SEFER", "Tuna Geçiliyor", "MACARİSTAN"), 7: ("MEKTUP", "Mehmed ve Murad", "EDİRNE"), 10: ("10 KASIM", "Varna Savaşı", "KARADENİZ"), 15: ("1453", "Fatih", "İSTANBUL")}
def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 58), .13); m.bed(K.tone(174, 4, 1.4, 1.6), .035); m.bed(K.wind(dur, 28, 520), .07)
    for i in (.5, 12): m.add(ep.s(i), K.gallop(2.4, 8, 350), .32)
    m.add(ep.s(9), K.sea(2.4), .3); m.add(ep.s(13), K.hit(4, 80, .6), .4); m.add(ep.s(15), K.boom(1.5, 2), .4); return m.out()
if __name__ == "__main__": K.run(ep, cuts, heads, audio)
