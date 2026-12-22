"""Ridaniye 1517 — Sina çölü, Tomanbay'ın gömülü topları, Mukattam çevresinden dolaşma."""
import kit as K, tarih as T
from kit3 import *
ep = K.Ep("s129_ridaniye")
M = T.color_map(26, 42, 26, 39, 44, seed=129, kx=.86)
GAZ, CAI = (34.45, 31.5), (31.25, 30.05)
MEM = (214, 170, 50)
yavuz = dict(robe=(160, 32, 42), hat="sultan", length=22, stache=(40, 28, 24), sash=(236, 200, 90))
toman = dict(robe=(200, 156, 48), hat="turban", length=22, beard=(50, 36, 30), sash=(120, 40, 70), skin=(212, 164, 124), hatc=(120, 40, 70))
desert = land(((70, 140, 206), (190, 214, 206), (250, 224, 160)), [(1060, 120, (226, 186, 120), 3), (1110, 80, (212, 166, 98), 7)], ((232, 194, 124), (180, 130, 74)), sunp=(800, 480), y=1160)
hot = land(((210, 140, 80), (244, 196, 120), (255, 232, 170)), [(1040, 130, (220, 164, 96), 5), (1100, 90, (204, 146, 84), 2)], ((230, 180, 108), (170, 112, 62)), sunp=(300, 560, 90), y=1150)
def cairo_(y=1120, s=1.0):
    def f(c): ridge(c, y - 20, 170, (216, 174, 120), 4); houses(c, y, 12, 5, .8, ((236, 206, 154), (224, 186, 130), (244, 220, 176)), flat=True); mosque(c, 300, y - 40, .8 * s, (226, 200, 156), (206, 170, 110)); mosque(c, 800, y - 20, .62 * s, (232, 210, 170), (196, 160, 104), 1)
    return f
city = land(((84, 150, 206), (226, 222, 196), (255, 232, 180)), [], ((226, 190, 126), (170, 124, 74)), y=1120, extra=cairo_(), front=lambda c: trees(c, 1170, 7, 3, (80, 120, 60), .8))
def plan_(c):
    c.set_source(lg(0, 0, 0, H, (0, (230, 196, 132)), (1, (208, 164, 100)))); c.paint()
    r = np.random.default_rng(3)
    for _ in range(60): x, y = r.random() * W, r.random() * H; ell(c, x, y, 90 + 90 * r.random(), 10 + 10 * r.random()); setc(c, (160, 116, 66), .10); c.fill()
    smooth(c, [(-80, -40), (150, -40), (180, 400), (120, 900), (190, 1300), (150, H + 40), (-80, H + 40)]); fs(c, (118, 160, 84), lw=0); smooth(c, [(-80, -40), (90, -40), (120, 400), (60, 900), (126, 1300), (90, H + 40), (-80, H + 40)]); c.set_source(lg(-60, 0, 130, 0, (0, (40, 110, 150)), (1, (90, 170, 190)))); c.fill()
    for i, (x, y, w) in enumerate(((880, 1010, 170), (980, 1130, 190), (820, 1180, 150), (930, 1290, 180))): poly(c, [(x - w, y + 60), (x - w * .4, y - 70), (x, y - 150), (x + w * .5, y - 60), (x + w, y + 60)]); c.set_source(shade((190, 138, 88), x - w, x + w)); c.fill_preserve(); setc(c, (90, 60, 40), .6); c.set_line_width(3); c.stroke()
    houses(c, 1480, 7, 6, .55, ((240, 214, 164), (228, 190, 134)), x0=250, x1=650, flat=True); mosque(c, 450, 1450, .34, (232, 210, 170), (196, 160, 104))
def hendek(c, u):
    c.move_to(190, 1000); c.line_to(190 + 520 * clamp(u), 1000); setc(c, (110, 74, 44)); c.set_line_width(34); c.set_line_cap(C.LINE_CAP_BUTT); c.stroke(); c.move_to(190, 1000); c.line_to(190 + 520 * clamp(u), 1000); setc(c, (70, 44, 28)); c.set_line_width(14); c.stroke()
def guns(c, n=5):
    for i in range(n): x = 240 + i * 105; c.save(); c.translate(x, 1060); c.rotate(-1.45); cannon(c, 0, 0, .3, 0); c.restore()
def ordu(c, x, y): [(ell(c, x + (i % 5 - 2) * 34, y + (i // 5) * 28, 12, 12), fs(c, (186, 36, 44), lw=2)) for i in range(15)]
def lab(S, *k): [S.tag(*q) for q in dict(n=(100, 640, "NİL", BLUE), m=(900, 1370, "MUKATTAM", (110, 74, 44)), k=(450, 1500, "KAHİRE", DARK)).values()]
def d0(S, c, q, u): [cannon(c, x, y, s, -.1) for x, y, s in ((760, 1210, .8), (560, 1330, 1.1), (300, 1480, 1.55))]; human(c, 760, 1500, 1.35, **who("memluk", ra=80, re=10)); arrow(c, [(420, 860), (640, 800), (860, 790)], on(q, .5, 1), (226, 150, 30), 34); 
def d1(S, c, P, q, u): dot(c, P(*GAZ), 1, RED, 18, q); S.tag(P(*GAZ)[0] + 10, P(*GAZ)[1] - 56, "GAZZE", RED, 34); arrow(c, [P(36.2, 36.2), P(36.5, 34), P(35.6, 32.6), P(34.7, 31.7)], ease(u * 1.6), RED, 26)
def d2(S, c, P, q, u): dot(c, P(*GAZ), 1, RED); dot(c, P(*CAI), on(q, 1.8), GOLD, 18, q); S.tag(*P(33.6, 29.9), "SİNA ÇÖLÜ", (170, 116, 40), 40, on(q, .2)); S.tag(P(*GAZ)[0], P(*GAZ)[1] - 50, "GAZZE", RED); S.tag(P(*CAI)[0], P(*CAI)[1] + 56, "KAHİRE", GOLD, 34, on(q, 1.8))
def d3(S, c, q, u): [camel(c, (x + 70 * q) % 1500 - 200, 1230, .62, q + x) for x in (0, 380, 760, 1140)]; crowd(S, ["yeniceri", "yenicer2"], 1340, 1360, 1, 8, .75, .8, q, 80); cannon(c, 200 + 60 * q, 1490, 1.15); human(c, 470 + 60 * q, 1500, 1.15, **who("yeniceri", ra=-50, re=20, walk=q * 6)); dust(c, [(100 + i * 220, 1470) for i in range(5)], q)
def d4(S, c, q, u): cavalry(S, "sipahi", 1330, 1330, 1, 3, .9, .9, q, 70, gait=.35, cloth=(160, 34, 44), prop="spear"); crowd(S, ["yeniceri", "yenicer2"], 1470, 1490, 1, 6, .95, 1, q, 70)
def d5(S, c, q, u): human(c, 400, 1480, 1.65, **toman, ra=60 + 30 * ease(u), re=40, mood=-1); human(c, 860, 1500, 1.35, flip=True, **who("memluk", ra=40, re=50))
def d6(S, c, q, u): hendek(c, q / 2.8); lab(S); ordu(c, 450, 640); S.tag(450, 570, "OSMANLI", RED)
def d7(S, c, q, u):
    for x, y, s in ((800, 1230, .75), (420, 1340, 1.05), (760, 1500, 1.35)): cannon(c, x, y, s, -.02, True); ell(c, x + 30 * s, y + 6 * s, 210 * s, 46 * s * (.9 + .5 * u)); fs(c, (226, 184, 114), lw=0); ell(c, x + 30 * s, y - 8 * s, 150 * s, 38 * s * (.6 + .6 * u)); fs(c, (236, 198, 130), lw=0)
    human(c, 170, 1490, 1.2, **who("memluk", prop="shovel", ra=50 + 18 * math.sin(q * 4), re=20))
def d8(S, c, q, u): crowd(S, ["yeniceri", "yenicer2"], 1180, 1480, 3, 7, .5, 1.05, q, 130); flagpole(c, 200 + 100 * q, 1400, 460, q, (196, 30, 40))
def d9(S, c, q, u): hendek(c, 1); guns(c); lab(S); ordu(c, 450, 520 + 130 * ease(prog(q, 0, 1.6))); [(c.new_sub_path(), c.arc(450, 1000, 230, math.pi * 1.1, math.pi * 1.9), setc(c, (226, 60, 30), .8), c.set_line_width(7), c.stroke())]; S.tag(450, 860, "TOP MENZİLİ", (206, 70, 30)); arrow(c, [(560, 660), (760, 640), (980, 720)], on(q, 2.6, 1.2), RED, 32)
def d10(S, c, q, u): hendek(c, 1); guns(c); lab(S); ordu(c, 450, 640); arrow(c, [(560, 640), (860, 640), (975, 860), (985, 1200), (860, 1440), (600, 1240)], ease(u * 1.25), RED, 36)
def d11(S, c, q, u): cannon(c, 420, 1420, 1.5, -.04, False); ell(c, 440, 1440, 330, 62); fs(c, (232, 190, 120), lw=0); [human(c, x, 1480, 1.2, flip=f, **who("memluk", ra=85 + 6 * math.sin(q * 6 + x), re=5, la=60, mood=2, lean=.12)) for x, f in ((150, False), (860, True), (980, True))]; S.tag(560, 860, "DÖNMÜYOR!", RED, 44, on(q, .8))
def d12(S, c, q, u): cavalry(S, "memluk", 1220, 1460, 2, 3, .8, 1.25, q, 560, prop="sword", ra=110, re=20, cloth=(120, 40, 70)); dust(c, [(100 + i * 200, 1480) for i in range(5)], q, a=.55)
def d12b(S, c, q, u): e = ease(prog(q, .8, 1.8)); c.save(); c.translate(820, 1470); c.rotate(-1.45 * e); human(c, 0, 0, 1.45, robe=(40, 96, 90), hat="turban", length=22, beard=(200, 196, 190), blink=e, ra=40); c.restore(); crowd(S, "yeniceri", 1240, 1260, 1, 6, .75, .8, q, 0, walk=False)
def d13(S, c, q, u): hendek(c, 1); lab(S); [smoke(c, 260 + i * 120, 1010, q + 4, 0, .7, (120, 100, 84)) for i in range(4)]; arrow(c, [(700, 1330), (560, 1220), (440, 1090)], 1, RED, 34); arrow(c, [(450, 700), (450, 940)], ease(u * 1.5), RED, 40)
def street(c):
    sky(c, *DUSK, y1=1100); mosque(c, 540, 1130, .8, (200, 160, 130), (150, 110, 100)); ground(c, 1120, (190, 144, 100), (110, 76, 56), stones=12)
    for k in (0, 1):
        for i in range(3): x = (0 if not k else W - 330 + i * 80); w = 330 - i * 80; c.rectangle(x, 560 + i * 110, w, 800 - i * 170); c.set_source(shade((214 - i * 14, 172 - i * 12, 124 - i * 8), x, x + w)); c.fill_preserve(); setc(c, (90, 60, 44)); c.set_line_width(3); c.stroke(); [(c.rectangle(x + w * .2 + j * 90 * (1 - i * .2), 640 + i * 110, 44, 80), fs(c, (110, 70, 44)), 0) for j in range(2)]
def d14(S, c, q, u): crowd(S, ["yeniceri", "yenicer2"], 1470, 1490, 1, 3, 1.0, 1.05, q, 60, x0=-80, x1=560, prop="spear"); crowd(S, "memluk", 1470, 1490, 1, 3, 1.0, 1.05, q, -40, True, x0=560, x1=1180, prop="sword", ra=100, re=20); smoke(c, 220, 700, q + 4, col=(90, 76, 70)); smoke(c, 860, 660, q + 5, col=(90, 76, 70)); fire(c, 940, 720, .7, q)
def d15(S, c, q, u): human(c, 540, 1480, 1.5, **dict(toman, ra=20, la=20, mood=0)); [human(c, x, 1500, 1.4, flip=f, **who("yeniceri", prop="spear", ra=40, re=90)) for x, f in ((180, False), (900, True))]
def d16(S, c, q, u): hendek(c, 1); guns(c); lab(S); arrow(c, [(450, 560), (860, 600), (975, 860), (985, 1200), (860, 1440), (600, 1240)], ease(u * 1.5), RED, 40); S.tag(450, 1130, "TOPLAR", DARK); S.tag(840, 540, "BAKILMAYAN YOL", RED, 38, on(q, 1.5))
P2 = ("plan", plan_)
cuts = [(0, sc("a", hot, d0, tag="YANLIŞ YÖNE BAKAN TOPLAR")), (1, mp(M, (34.4, 33.4, 8), (34.4, 32.4, 6), d1, card=("1517", "OCAK · GAZZE"), cy=480)), (2, mp(M, (32.8, 30.8, 6.6), (32.6, 30.6, 5.6), d2)), (3, sc("b", desert, d3, pan=(-40, 0), z=(1.05, 1.08), tag="SİNA ÇÖLÜ", tc=(170, 116, 40))), (4, sc("c", city, d4, card=("~2 HAFTA", "ÇÖL GEÇİŞİ"), cy=470)), (5, sc("d", lambda c: hall(c, (150, 110, 50), rug=(110, 36, 60)), d5, tag="SULTAN TOMANBAY", tc=GOLD)), (6, sc(*P2, d6, tag="RİDANİYE HENDEĞİ", tc=DARK)), (7, sc("a", hot, d7, tag="KUMA GÖMÜLÜ TOPLAR")), (8, sc("b", desert, d8)),
        (9, sc(*P2, d9, tag="22 OCAK 1517")), (10, sc(*P2, d10, (1.05, 1.12), at=(760, 900), tag="DAĞIN ÇEVRESİNDEN")), (11, sc("e", land(DAY, [(1050, 120, (220, 180, 116), 6)], ((236, 198, 128), (184, 136, 80)), y=1140), d11)), (12, sc("a", hot, d12, tag="MEMLÜK SÜVARİSİ", tc=GOLD)), (12.5, sc("f", land(DUSK, [(1060, 110, (170, 100, 90), 4)], ((206, 150, 96), (120, 80, 56)), sunp=(820, 700), y=1140, extra=lambda c: tent(c, 260, 1170, 360, 340)), d12b, tag="SADRAZAM SİNAN PAŞA", tc=GREEN)), (13, sc(*P2, d13, tag="SAVUNMA ÇÖKTÜ")), (14, sc("g", street, d14, tag="KAHİRE SOKAKLARI", tc=DARK)), (15, sc("c", city, d15, tag="NİSAN 1517 · MEMLÜK DEVLETİ'NİN SONU", tc=GOLD)), (16, sc(*P2, d16, (1, 1.08), at=(700, 900)))]
heads = {0: ("1517", "Ridaniye", "MISIR"), 3: ("OCAK", "Çölü Aşan Ordu", "SİNA"), 5: ("TUZAK", "Tomanbay'ın Hendeği", "RİDANİYE"), 9: ("22 OCAK", "Dolaşan Kol", "MUKATTAM"), 14: ("1517", "Kahire", "MISIR"), 16: ("1517", "Topun Bakmadığı Yol", "")}
def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 29, 900), .2); m.bed(K.drone(dur, 65), .1)
    m.add(ep.s(12), K.gallop(3.2, 4, 360), .32); [m.add(ep.s(i), K.hit(int(i), 70, .6), .4) for i in (7, 13)]; m.add(ep.s(14), K.crackle(3), .2); m.add(ep.s(16) + 2, K.boom(1.4, 5), .35); return m.out()
if __name__ == "__main__": K.run(ep, cuts, heads, audio)
