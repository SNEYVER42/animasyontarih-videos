"""Myeongnyang Boğazı (1597) — T2 kabartmalı harita + 13 vs 133 + Panokseon & Atakebune + T4 Yi Sun-sin."""
import math
import numpy as np
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog, fade

ep = K.Ep("s59_myongnyang")
k = lambda f, i: Q.k(ep, f, i)
KOR, JAP, GOLD = (36, 94, 166), (190, 32, 44), (220, 176, 80)
MYO, CHI, BUS = (126.31, 34.57), (128.62, 34.91), (129.04, 35.1)
MAP = T.color_map(124, 134, 32, 38, 120, seed=59, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def strait_top(t, rot=0.0, hit=0.0):
    """Üstten yüksek çözünürlüklü Myeongnyang (Uldolmok) Boğazı."""
    im = Image.fromarray(T.sea_bg(59, top=(34, 114, 146), bot=(22, 86, 118))).convert("RGBA"); d = ImageDraw.Draw(im)
    # akan akıntı çizgileri
    dirn = -1 if rot < 0.5 else 1
    for j in range(18):
        y = (j * 120 + dirn * t * 240) % H; x = 360 + (j % 5) * 90
        d.line([(x, y), (x, y + 65 * dirn)], fill=(140, 214, 232, 160), width=6)
    # sol Jindo adası, sağ anakara (ortada dar ~300 m boğaz)
    d.polygon([(0, 0), (280, 0), (380, 700), (410, 1020), (360, 1360), (250, H), (0, H)], fill=(146, 164, 92), outline=(90, 104, 56), width=8)
    d.polygon([(W, 0), (800, 0), (700, 700), (670, 1020), (720, 1360), (830, H), (W, H)], fill=(154, 170, 96), outline=(90, 104, 56), width=8)
    return im

def sc_hook(t, a, b):
    im = K.sea_side(t, hz=920, sky=((120, 160, 190), (220, 224, 226)), water=((36, 116, 146), (18, 70, 98)))
    for j in range(5): Q.panokseon(im, 140 + j * 200, 1280 + (j % 2) * 180, 320, t=t + j)
    K.big_text(im, (W / 2, 560), "13 GEMİ", size=140, col=(255, 248, 226), a=ease(prog(t, k("on", 0), k("on", 0) + 0.4)))
    T.tag(im, (W / 2, 700), "1597 · KORE", bg=KOR, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_prev(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P((128.45, 34.45)), a + 0.2, t, col=JAP, r=16)
        for j in range(4):
            q = P((128.45, 34.45)) + ((j - 1.5) * 80, (j % 2) * 50)
            Q.panokseon(im, q[0], q[1], 140, t=t + j, tilt=0.45 * (1 if j % 2 else -1), a=0.75)
        K.smoke(im, [P((128.45, 34.45))], t, a + 0.2, col=(70, 66, 64), rise=260)
        T.tag(im, tuple(P((128.45, 34.45)) + (-40, 130)), "CHİLCHEOLLYANG MUHAREBESİ", bg=JAP, size=26)
        T.tag(im, (W / 2, 560), "KORE DONANMASI YOK OLDU", bg=(40, 36, 34), size=36, a=ease(prog(t, k("yok", 1), k("yok", 1) + 0.4)))
    return mp(t, [(a, 128.4, 34.8, 5.2), (b, 128.6, 34.9, 4.0)], ex)

def sc_yi(t, a, b):
    im, d = Q.room(wall=(214, 194, 160), floor=(136, 94, 62))
    d.rectangle((220, 440, 860, 1140), fill=(244, 234, 210), outline=(120, 86, 56), width=8)  # kâğıt paravan
    for gx in range(280, 860, 120): d.line([(gx, 440), (gx, 1140)], fill=(190, 174, 146), width=3)
    for gy in range(520, 1140, 140): d.line([(220, gy), (860, gy)], fill=(190, 174, 146), width=3)
    Q.person(im, 280, 1480, 1.0, (186, 38, 42), head="crown", beard=(40, 36, 34), look=1, arm=0.2)
    Q.person(im, 790, 1520, 1.08, KOR, head="gat", beard=(40, 36, 34), look=-1, arm=0.8, mouth=0.6)
    Q.bubble(im, (W / 2, 660), "HÂLÂ GEMİLERİM VAR!", ease(prog(t, k("hâlâ", 2), k("hâlâ", 2) + 0.35)), w=760, size=48)
    T.tag(im, (790, 1180), "AMİRAL Yİ SUN-SİN", bg=KOR, size=30)
    return im

def sc_vs(t, a, b):
    im = K.sea_side(t, hz=980, sky=((130, 180, 210), (242, 224, 186)), water=((34, 120, 150), (16, 68, 96)))
    for j in range(6): Q.atakebune(im, 140 + j * 165, 1180 + (j % 3) * 140, 260, t=t + j, flip=True)
    Q.panokseon(im, 240, 1560, 320, t=t)
    Q.vs_card(im, "13", "133", KOR, JAP, a=ease(prog(t, a + 0.15, a + 0.5)), y=620, lsub="KORE GEMİSİ", rsub="JAPON GEMİSİ")
    T.tag(im, (W / 2, 860), "KORE KAYITLARINA GÖRE", bg=(40, 36, 34), size=28, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_strait_map(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.2, b - 0.2))
        T.arrow(im, [P((127.8, 34.1)), P((126.9, 34.2)), P(MYO)], u, col=JAP, w=22)
        Q.marker(im, P(MYO), a + 0.1, t, col=KOR, r=15)
        T.tag(im, tuple(P(MYO) + (40, -100)), "MYEONGNYANG BOĞAZI", bg=KOR, size=28)
        T.tag(im, (W / 2, 560), "AKINTI YÖN DEĞİŞTİRİYOR", bg=(30, 100, 140), size=34, a=ease(prog(t, k("akıntısı", 4), k("akıntısı", 4) + 0.4)))
    return mp(t, [(a, 127.4, 34.4, 5.5), (b, 126.4, 34.55, 3.2)], ex)

def sc_jam(t, a, b):
    im = strait_top(t, rot=0.0)
    d = ImageDraw.Draw(im)
    # dar boğazda sıkışan Japon gemileri
    for j in range(9):
        bx = 440 + (j % 3) * 100 + math.sin(t * 2 + j) * 6; by = 780 + (j // 3) * 210
        d.polygon([(bx - 24, by - 54), (bx + 24, by - 54), (bx + 20, by + 54), (bx - 20, by + 54)], fill=(120, 40, 40), outline=(240, 220, 180), width=3)
    d.polygon([(520, 480), (560, 480), (556, 580), (524, 580)], fill=KOR, outline=(250, 244, 230), width=4)
    T.tag(im, (W / 2, 420), "DAR BOĞAZ ≈ 300 m · AÇILAMADILAR", bg=JAP, size=34, a=ease(prog(t, a + 0.2, a + 0.6)))
    return im

def sc_solo(t, a, b):
    im = K.sea_side(t, hz=900, sky=((150, 190, 214), (240, 222, 186)), water=((34, 118, 148), (16, 66, 94)))
    Q.panokseon(im, 80, 1180, 220, t=t, a=0.75); Q.panokseon(im, 210, 1120, 200, t=t + 1, a=0.75)
    Q.panokseon(im, 330, 1420, 560, t=t)
    Q.atakebune(im, 820, 1340, 500, t=t, flip=True); Q.atakebune(im, 980, 1520, 440, t=t + 1, flip=True)
    Q.gunflash(im, 530, 1370, t, a + 0.8, 70); Q.gunflash(im, 560, 1380, t, a + 1.8, 70)
    T.tag(im, (330, 1130), "AMİRAL GEMİSİ", bg=KOR, size=30)
    T.tag(im, (W / 2, 540), "NEREDEYSE TEK BAŞINA", bg=(40, 36, 34), size=42, a=ease(prog(t, k("tek", 6), k("tek", 6) + 0.4)))
    return im

def sc_turn(t, a, b):
    im = K.sea_side(t, hz=900, sky=((180, 150, 140), (246, 196, 140)), water=((34, 110, 140), (14, 58, 86)), swell=1.8, speed=2.4)
    cl = ease(prog(t, k("birbirine", 7), b - 0.1))
    Q.panokseon(im, 260, 1480, 560, t=t)
    Q.atakebune(im, 760 - 100 * cl, 1360, 480, t=t, flip=True, tilt=-0.18 * cl, broken=cl)
    Q.atakebune(im, 880 - 150 * cl, 1440, 460, t=t + 1, flip=True, tilt=0.22 * cl, broken=cl)
    for j in range(4): Q.gunflash(im, 640 + j * 60, 1330, t, k("topları", 7) + j * 0.3, 66)
    K.smoke(im, [(740, 1280)], t, k("birbirine", 7), col=(80, 74, 70), rise=260)
    T.tag(im, (W / 2, 540), "AKINTI DÖNDÜ", bg=KOR, size=48, a=ease(prog(t, a + 0.15, a + 0.5)))
    return im

def sc_result(t, a, b):
    im = K.sea_side(t, hz=940, sky=((210, 110, 80), (250, 190, 120)), water=((40, 96, 120), (18, 48, 70)))
    for j in range(3): Q.atakebune(im, 240 + j * 300, 1420, 380, t=t + j, tilt=0.32 * (1 if j % 2 else -1), broken=1.0, a=0.85)
    K.smoke(im, [(280, 1340), (760, 1340)], t, a + 0.1, col=(70, 64, 60), rise=240)
    Q.vs_card(im, "0", "31", KOR, JAP, a=ease(prog(t, a + 0.15, a + 0.5)), y=620, lsub="KORE KAYBI", rsub="JAPON GEMİSİ SAF DIŞI")
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=900, sky=((120, 180, 220), (246, 230, 196)), water=((36, 128, 158), (18, 72, 100)))
    u = ease(prog(t, a + 0.2, b))
    Q.atakebune(im, 820 + 220 * u, 1140, 260, t=t, a=0.75)
    Q.panokseon(im, 540, 1420, 860, t=t)
    K.big_text(im, (W / 2, 560), "13 vs 133", size=140, a=ease(prog(t, a + 0.15, a + 0.5)))
    T.tag(im, (W / 2, 700), "TEK GEMİ KAYBETMEDEN ZAFER", bg=KOR, size=36, a=ease(prog(t, a + 0.4, a + 0.8)))
    return im

cuts = [(0, sc_hook), (1, sc_prev), (2, sc_yi), (3, sc_vs), (4, sc_strait_map), (5, sc_jam), (6, sc_solo), (7, sc_turn), (8, sc_result), (9, sc_end)]
heads = {0: ("1597", "Myeongnyang", "KORE"), 2: ("1597", "Amiral Yi Sun-sin", "CHOSUN"), 3: ("26 EKİM 1597", "13 vs 133", "MYEONGNYANG"),
         5: ("26 EKİM 1597", "Dar Boğaz", "ULDOLMOK"), 7: ("26 EKİM 1597", "Akıntı Döndü", "MYEONGNYANG"), 8: ("AKŞAM", "Sonuç", "KORE"), 9: ("1597", "Myeongnyang", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 59), 0.28)
    for j in range(int(dur / 1.1)): m.add(j * 1.1, K.hit(j, 62 if j % 2 == 0 else 94, 0.28), 0.14 if j % 2 == 0 else 0.07)
    for j in range(4): m.add(k("topları", 7) + j * 0.3, K.boom(1.2, j + 10, 48), 0.4)
    m.add(ep.s(8), K.boom(1.6, 50, 40), 0.35)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
