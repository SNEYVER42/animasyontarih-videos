"""Seyit Onbaşı 1915 — Rumeli Mecidiye Tabyası, kırık vinç, Ocean, tahta mermi, sessiz hayat."""
import kit as K, tarih as T
from kit3 import *
ep = K.Ep("s134_seyit")
LL = lambda lo, la: (540 + (lo - 26.36) * 2500, 1010 - (la - 40.13) * 3260)
TAB = (26.366, 40.135)
def bogaz(c):
    """Çanakkale Boğazı (yaklaşık kıyı çizgisi)."""
    c.set_source(lg(0, 0, 0, H, (0, (54, 138, 164)), (1, (28, 96, 128)))); c.paint()
    EU = [(26.17, 40.045), (26.20, 40.06), (26.28, 40.09), (26.335, 40.115), (26.372, 40.143), (26.36, 40.18), (26.40, 40.21), (26.47, 40.25), (26.6, 40.33), (26.75, 40.42), (26.8, 40.7), (26.4, 40.6), (26.33, 40.36), (26.22, 40.31), (26.27, 40.24), (26.215, 40.14)]
    AS = [(26.20, 40.005), (26.26, 39.998), (26.32, 40.03), (26.375, 40.075), (26.405, 40.13), (26.402, 40.16), (26.415, 40.195), (26.5, 40.225), (26.65, 40.3), (26.8, 40.36), (27, 40), (26.9, 39.5), (26.1, 39.5), (26.15, 39.8), (26.155, 39.93)]
    for Q_ in (EU, AS):
        pts = [LL(*k) for k in Q_]
        for w, col, a in ((90, (120, 200, 214), .22), (46, (150, 216, 224), .35), (14, (240, 226, 180), 1)): smooth(c, pts); setc(c, col, a); c.set_line_width(w); c.stroke()
        smooth(c, pts); c.save(); c.clip(); c.set_source(lg(0, 200, 0, 1700, (0, (150, 168, 92)), (1, (186, 162, 96)))); c.paint(); r = np.random.default_rng(3)
        for _ in range(150): x, y = r.random() * W, r.random() * H; ell(c, x, y, 40 + 60 * r.random(), 14 + 18 * r.random(), -.5); setc(c, (70, 100, 50) if r.random() < .6 else (240, 220, 150), .13); c.fill()
        c.restore()
sey = dict(robe=(158, 140, 100), hat="kabalak", length=110, sash=(80, 56, 38), pants=(150, 132, 94), boots=(70, 50, 38), stache=(40, 28, 24))
koy = dict(robe=(236, 226, 204), hat="turban", length=110, sash=(150, 40, 44), pants=(90, 74, 60), boots=(80, 56, 40), stache=(90, 80, 76), hatc=(150, 40, 44), trim=(120, 90, 60))
strait = seabg(((90, 120, 160), (210, 190, 170), (250, 220, 170)), ((80, 140, 160), (24, 66, 92)), 900, cl=5, extra=lambda c: ridge(c, 905, 130, (128, 140, 104), 5))
def bat(dusk=False):
    def f(c):
        seabg(DUSK if dusk else ((96, 120, 150), (206, 186, 160), (246, 214, 160)), ((90, 130, 150), (30, 66, 90)), 860, cl=5, clc=(214, 200, 190), extra=lambda c: ridge(c, 865, 90, (120, 130, 104), 3))(c)
        ground(c, 1120, (166, 144, 98), (104, 82, 56), stones=22, tuft=(120, 120, 64)); c.rectangle(-10, 1150, 260, 260); fs(c, (176, 170, 156), lw=4); bricks(c, -10, 1150, 260, 260, (176, 170, 156), 4); c.new_sub_path(); c.arc(120, 1290, 60, math.pi, 0); c.line_to(180, 1410); c.line_to(60, 1410); c.close_path(); fs(c, (50, 42, 40), lw=3)
    return f
B1, B2 = ("bat", bat()), ("bat2", bat(True))
def carry(c, x, y, s, q=None, lean=.24, tilt_=-1.2, **k): human(c, x, y, s, **sey, walk=q, lean=lean, ra=150, re=50, la=-150, le=-50, mood=-1, **k); c.save(); c.translate(x + lean * 330 * s - 26 * s, y - 330 * s); shell(c, -30 * s, -4 * s, 1.25 * s, tilt_); c.restore()
def crane(c, x, y, s): limb(c, [(x, y), (x, y - 330 * s)], 20 * s, (90, 96, 104)); limb(c, [(x, y - 330 * s), (x + 90 * s, y - 380 * s)], 15 * s, (90, 96, 104)); limb(c, [(x + 110 * s, y - 350 * s), (x + 190 * s, y - 200 * s)], 15 * s, (90, 96, 104)); c.move_to(x + 190 * s, y - 200 * s); c.line_to(x + 194 * s, y - 60 * s); setc(c, (60, 60, 66)); c.set_line_width(5 * s); c.stroke()
def d0(S, c, q, u): coastgun(c, 800, 1360, .8, ang=-.3); carry(c, 330 + 90 * u, 1490, 1.45, q * 3); [splash(c, 520, 1080, (q * .7) % 1.6, 1), smoke(c, 940, 1180, q + 5, 0, 1.1, (120, 104, 96))]
def d0b(S, c, q, u): human(c, 420, 1490, 1.5, **sey, lean=.45, ra=60 + 4 * math.sin(q * 14), re=10, la=50, mood=2); shell(c, 690, 1400, 1.5); S.tag(690, 840, "KIPIRDAMIYOR", RED, 40, on(q, .6))
def d1(S, c, q, u):
    P = LL; arrow(c, [P(26.1, 39.99), P(26.19, 40.025), P(26.3, 40.06), P(26.375, 40.105)], ease(u * 1.4), BLUE, 40); dot(c, P(*TAB), 1, RED, 16, q); S.tag(P(*TAB)[0] - 120, P(*TAB)[1] - 70, "RUMELİ MECİDİYE", RED); S.tag(*P(26.475, 40.15), "ÇANAKKALE", DARK, 36)
def d1b(S, c, q, u): ripples(c, q, 900, 1200); [(ironclad(c, x + 24 * q, y, L, q + x), waves(c, q, y + L * .035, cc, L * .016)) for x, y, L, cc in ((240, 1010, 360, (72, 132, 154)), (720, 1040, 440, (66, 126, 150)), (300, 1220, 700, (50, 104, 130)), (680, 1430, 900, (34, 82, 108)))]
def d2(S, c, q, u): coastgun(c, 620, 1400, .95); [blast(c, x, y, (q + o) % 1.7, 0, s) for x, y, o, s in ((260, 1240, .2, 1.6), (850, 1280, 1.0, 1.9), (540, 1440, .6, 1.5))]
def d3(S, c, q, u): [fallen(c, x, y, s, "mehmet", flip=f) for x, y, s, f in ((560, 1250, .9, False), (820, 1340, 1.0, True), (480, 1470, 1.2, False))]; [smoke(c, x, 1240, q + 5, 0, 1, (120, 106, 98)) for x in (200, 640, 940)]
def d4(S, c, q, u): coastgun(c, 640, 1420, 1.0); crane(c, 240, 1460, 1.25); S.tag(400, 960, "VİNÇ KIRIK", RED, 40, on(q, .9)); shell(c, 420, 1480, .8, 1.5)
def d5(S, c, q, u):
    human(c, 800, 1490, 1.4, flip=True, **who("mehmet", robe=(146, 130, 96)), ra=110, re=10, mood=-1); e = ease(prog(q, .4, 2.4)); human(c, 470, 1490, 1.5, **sey, lean=.42 - .2 * e, ra=60 + 90 * e, re=50 * e, la=-150 * e + 40 * (1 - e), le=-50 * e, mood=-1); shell(c, 660 - 130 * e, 1380 - 390 * e, 1.7, -1.2 * e)
def d6(S, c, q, u): ell(c, 540, 1470, 330, 46); fs(c, (90, 96, 108)); c.rectangle(240, 1400, 600, 66); fs(c, (150, 156, 168)); shell(c, 540, 1270, 2.1); [S.txt(540, 690, "215 - 276 KG", 130, (255, 240, 206), on(q, .2)), S.tag(540, 810, "KAYNAKLARA GÖRE", DARK, 36, on(q, .2))]
def stairs(c): land(((90, 110, 140), (200, 180, 160), (246, 214, 160)), [], ((150, 134, 100), (90, 74, 54)), y=1200, cl=4)(c); [(c.rectangle(260 + i * 150, 1450 - i * 86, 900, 600), c.set_source(lg(0, 1450 - i * 86, 0, 1560 - i * 86, (0, (206, 198, 182)), (1, (140, 132, 118)))), c.fill_preserve(), setc(c, (80, 74, 66)), c.set_line_width(4), c.stroke()) for i in range(6)]
def d7(S, c, q, u): coastgun(c, 960, 1030, .62); v = 3.6 * u; i = int(v); f = ease(v - i); x = 210 + (i + f) * 150; y = 1500 - (i + f) * 86; carry(c, x, y - 14, 1.15, v * 3.14)
def d8(S, c, q, u): [(carry(c, x, 1420, .95, None), S.txt(x, 860, str(i + 1), 130, (255, 226, 150), on(q, i * .5)), glow(c, x, 1200, 240 * on(q, i * .5), (255, 210, 130), .3)) for i, x in enumerate((180, 520, 860)) if q > i * .5]
def d9(S, c, q, u): coastgun(c, 330, 1450, 1.15, q - .3, ang=-.2); blast(c, 890, 1140, q, .3, 2.2); human(c, 160, 1500, 1.15, **sey, ra=130, re=20, mood=-1)
def d9b(S, c, q, u): ripples(c, q, 900, 1200); ironclad(c, 520, 1270, 980, q, burn=on(q, .5)); blast(c, 560, 1160, q, .3, 2.4); waves(c, q, 1310, (44, 96, 122), 18); splash(c, 180, 1330, q - .1, 1.4)
def mine(c, x, y, s): c.move_to(x, y); c.line_to(x + 10, H); setc(c, (30, 40, 50)); c.set_line_width(5); c.stroke(); [limb(c, [(x, y), (x + 86 * s * math.cos(k * .785), y + 86 * s * math.sin(k * .785))], 11 * s, (70, 74, 82)) for k in range(8)]; ell(c, x, y, 62 * s, 62 * s); c.set_source(shade((80, 86, 96), x - 62 * s, x + 66 * s)); c.fill_preserve(); setc(c, (24, 28, 34)); c.set_line_width(4); c.stroke()
def d10(S, c, q, u): e = ease(prog(q, 1.0, 2.8)); ironclad(c, 500, 1130 + 130 * e, 940, q, tilt=.04 + .22 * e, burn=.8); waves(c, q, 1170, (60, 120, 146), 18); [mine(c, x, y, s) for x, y, s in ((760, 1340, 1.0), (230, 1430, .8))]; blast(c, 700, 1200, q, .7, 2.6); splash(c, 700, 1190, q - .7, 2.4)
def d11(S, c, q, u): human(c, 360, 1470, 1.6, **sey, ra=20, mood=1); human(c, 820, 1470, 1.5, flip=True, **who("mehmet", hat="kalpak", buttons=True), ra=78, re=6); [(c.move_to(270, 1130 + k * 26), c.line_to(300, 1150 + k * 26), c.line_to(330, 1130 + k * 26), setc(c, (226, 40, 44)), c.set_line_width(11), c.stroke()) for k in range(1)]
def camera(c, x, y, s): [limb(c, [(x, y - 190 * s), (x + dx * s, y)], 9 * s, (110, 74, 46)) for dx in (-90, 0, 90)]; c.rectangle(x - 80 * s, y - 330 * s, 150 * s, 140 * s); fs(c, (120, 74, 44), lw=4); poly(c, [(x + 70 * s, y - 320 * s), (x + 130 * s, y - 300 * s), (x + 130 * s, y - 220 * s), (x + 70 * s, y - 200 * s)]); fs(c, (50, 40, 40)); ell(c, x + 134 * s, y - 260 * s, 14 * s, 34 * s); fs(c, (190, 160, 90))
def d12(S, c, q, u): camera(c, 190, 1500, 1.35); human(c, 640, 1490, 1.45, **sey, lean=.42, ra=60 + 4 * math.sin(q * 14), re=10, la=50, mood=2); shell(c, 890, 1400, 1.45)
def d13(S, c, q, u): v = max(0, 1 - q / .45); camera(c, 190, 1500, 1.35); human(c, 700, 1490, 1.5, **sey, lean=.2, ra=150, re=50, la=-150, le=-50); shell(c, 720, 1000, 1.8, -1.2, (176, 124, 76)); S.tag(720, 800, "TAHTA MERMİ", (120, 80, 46), 40, on(q, .5)); setc(c, (255, 255, 255), .9 * v); c.paint()
def d14(S, c, q, u): human(c, 330, 1480, 1.65, **sey, ra=100 + 14 * math.sin(q * 3), re=40, mood=-1); speech(S, 640, 660, ["YİNE SAVAŞ ÇIKSIN,", "YİNE KALDIRIRIM."], q, .9, 60, (-170, 110))
def d15(S, c, q, u): a = 100 + 34 * math.sin(q * 4); human(c, 400, 1480, 1.45, **koy, ra=a, re=20, prop="hammer"); poly(c, [(640, 1500), (700, 700), (790, 700), (860, 1500)]); c.set_source(shade((130, 90, 58), 640, 860)); c.fill_preserve(); setc(c, (60, 40, 26)); c.set_line_width(4); c.stroke(); [(ell(c, x, 1490, 60, 24), fs(c, (150, 104, 66)), limb(c, [(x - 90, 1500), (x + 90, 1486)], 34, (140, 98, 62))) for x in (150,)]
def d16(S, c, q, u): coastgun(c, 800, 1380, .9, ang=-.32, col=(60, 50, 60)); carry(c, 380 + 50 * u, 1490, 1.6, q * 1.6); 
ph = land(((130, 160, 190), (220, 214, 196), (246, 230, 190)), [(1040, 130, (150, 150, 110), 6)], ((170, 154, 108), (108, 88, 60)), y=1130, cl=3, stones=12, tuft=(126, 128, 70))
cuts = [(0, sc(*B1, d0)), (.6, sc("sky", land(DAY, [(1030, 120, (140, 156, 120), 4)], ((166, 150, 104), (104, 86, 58)), cl=5, y=1120, tuft=(120, 126, 66)), d0b)), (1, sc("bogaz", bogaz, d1, (1, 1.12), at=(500, 1050), card=("18 MART", "1915 · ÇANAKKALE"), cy=480)), (1.55, sc("st", strait, d1b)), (2, sc(*B1, d2, (1.05, 1.12), tag="RUMELİ MECİDİYE TABYASI")), (3, sc(*B2, d3, (1.1, 1))), (4, sc(*B1, d4)), (5, sc(*B1, d5, (1.12, 1.16), at=(540, 1300), tag="HAVRANLI TOPÇU ERİ SEYİT")), (6, sc("grey", lambda c: (c.set_source(lg(0, 0, 0, H, (0, (40, 60, 84)), (1, (120, 100, 80)))), c.paint(), glow(c, 540, 1200, 700, (255, 210, 140), .5)), d6)), (7, sc("stairs", stairs, d7, (1, 1.04))), (8, sc(*B2, d8, tag="ÜÇ KEZ (ANLATILARA GÖRE)", tc=DARK)),
        (9, sc(*B1, d9, (1.04, 1.1))), (9.5, sc("st", strait, d9b, tag="OCEAN VURULDU")), (10, sc("st2", seabg(DUSK, ((100, 130, 150), (20, 46, 72)), 880, cl=4, extra=lambda c: ridge(c, 885, 110, (110, 80, 90), 5)), d10, tag="MAYIN · OCEAN BATTI", tc=DARK)), (11, sc("tent", lambda c: tentin(c, (110, 110, 70), night=False), d11, tag="ONBAŞI SEYİT")), (12, sc("photo", ph, d12)), (13, sc("photo", ph, d13, (1.05, 1.08))), (14, sc(*B2, d14, tag="RİVAYET", tc=DARK)), (15, sc("forest", lambda c: (land(((120, 180, 200), (210, 226, 190), (246, 236, 190)), [(1000, 150, (110, 146, 110), 4)], ((130, 150, 80), (74, 92, 46)), y=1130, tuft=(90, 124, 56))(c), trees(c, 1150, 9, 2, (50, 90, 60), 3.2, True), trees(c, 1200, 7, 5, (66, 110, 66), 2.2, True), ground(c, 1190, (130, 150, 80), (74, 92, 46), tuft=(90, 124, 56))), d15, tag="HAVRAN", tc=GREEN)), (16, sc(*B2, d16, (1.12, 1), tag="18 MART 1915"))]
heads = {0: ("1915", "Seyit Onbaşı", "ÇANAKKALE"), 4: ("18 MART", "Kırık Vinç", "TABYA"), 9: ("18 MART", "Ocean", "BOĞAZ"), 11: ("1915", "Kalkmayan Mermi", "ÇANAKKALE"), 15: ("SONRASI", "Sessiz Bir Hayat", "HAVRAN"), 16: ("1915", "O Günün Gücü", "")}
def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 34), .12); m.bed(K.drone(dur, 44), .13)
    [m.add(ep.s(1.55) + i * .9, K.boom(1.8, i, 40), .5) for i in range(7)]; m.add(ep.s(9) + .3, K.boom(2.4, 8, 36), .8); m.add(ep.s(10) + .7, K.boom(2.6, 9, 34), .8); m.add(ep.s(13), K.hit(2, 500, .1), .25); [m.add(ep.s(15) + i * 1.57, K.hit(i, 240, .15), .25) for i in range(3)]; return m.out()
if __name__ == "__main__": K.run(ep, cuts, heads, audio)
