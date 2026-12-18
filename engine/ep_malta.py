"""Malta Kuşatması (1565) — T2 Akdeniz haritası + Osmanlı kadırgaları + Büyük Liman surları + Valletta."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s76_malta")
k = lambda f, i: Q.k(ep, f, i)
OTT, MAL, GOLD = (196, 32, 38), (56, 86, 152), (220, 176, 60)
MAL_P, IST_P = (14.51, 35.90), (28.98, 41.01)
MAP = T.color_map(4, 38, 28, 48, 62, seed=76, kx=0.82)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.sea_side(t, hz=940, sky=((140, 192, 226), (248, 228, 188)), water=((36, 134, 162), (18, 74, 102)))
    d = ImageDraw.Draw(im)
    Q.wall_seg(d, 560, W, 1040, 380, col=(216, 198, 162))
    T.galleon(im, 280, 1340, 540, hull=(120, 68, 42), sail=(246, 238, 214), cross=None, flag=OTT, t=t, oars=True)
    T.tag(im, (W / 2, 440), "4 AY SÜREN KAYALIK DİRENİŞ", bg=OTT, size=36)
    return im

def sc_fleet(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(IST_P), P((22, 36.5)), P(MAL_P)], u, col=OTT, w=22)
        Q.marker(im, P(MAL_P), a, t, col=MAL, r=16); T.tag(im, tuple(P(MAL_P) + (0, -70)), "MALTA", bg=MAL, size=30)
        T.year_card(im, W / 2, 540, "1565", "MAYIS · OSMANLI DONANMASI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 20, 37.5, 18), (b, 16, 36.5, 12)], ex)

def sc_harbor(t, a, b):
    im = K.sea_side(t, hz=940, sky=((144, 194, 226), (246, 226, 186)), water=((36, 132, 160), (18, 72, 100)))
    d = ImageDraw.Draw(im)
    Q.wall_seg(d, 160, 920, 1040, 320, col=(214, 196, 158))
    Q.flag(im, 540, 600, MAL, s=1.1, t=t)
    T.tag(im, (W / 2, 440), "BÜYÜK LİMAN TAHKİMATI", bg=MAL, size=36)
    return im

def sc_valette(t, a, b):
    im, d = Q.room(wall=(206, 192, 162), floor=(124, 92, 62))
    Q.person(im, 320, 1480, 1.0, (44, 44, 48), head=None, beard=(190, 184, 174), look=1, arm=0.6)
    Q.person(im, 760, 1480, 0.92, MAL, head=None, look=-1, arm=0.5)
    T.tag(im, (W / 2, 460), "JEAN DE VALETTE VE ŞÖVALYELER", bg=MAL, size=34)
    return im

def sc_siege(t, a, b):
    im = K.sea_side(t, hz=940, sky=((196, 136, 100), (246, 206, 146)), water=((36, 114, 144), (18, 60, 88)))
    d = ImageDraw.Draw(im)
    Q.wall_seg(d, 560, W, 1040, 340, col=(212, 192, 154))
    for j in range(4): Q.gunflash(im, 500 + j * 110, 880, t, a + 0.3 + j * 0.45, 70)
    K.smoke(im, [(620, 780), (840, 780)], t, a + 0.1, col=(90, 84, 80), rise=260)
    T.army(im, (240, 1360), OTT, OTT, n=(4, 3), s=2.2, hat="turban", t=t)
    T.tag(im, (W / 2, 440), "YAZ SICAĞI VE AĞIR TOP ATEŞİ", bg=OTT, size=34)
    return im

def sc_relief(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P((14.9, 37.5)), P(MAL_P)], u, col=MAL, w=22)
        T.galleon(im, *(P((14.7, 36.8))), 180, hull=(110, 70, 44), sail=(230, 234, 244), cross=OTT, flag=MAL, t=t, oars=True)
        T.tag(im, (W / 2, 480), "YARDIM BİRLİĞİ YAKLAŞTI", bg=MAL, size=36)
    return mp(t, [(a, 14.8, 36.6, 6.5), (b, 14.6, 36.3, 5.2)], ex)

def sc_retreat(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(MAL_P), P((22, 36.5)), P(IST_P)], u, col=OTT, w=20)
        T.year_card(im, W / 2, 540, "EYLÜL", "1565 · GERİ ÇEKİLME", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 17, 36.5, 14), (b, 22, 37.5, 18)], ex)

def sc_cost(t, a, b):
    im = K.bg((40, 42, 48), (74, 70, 66))
    Q.vs_card(im, "AĞIR", "BEDEL", OTT, MAL, a=ease(prog(t, a + 0.1, a + 0.4)), y=660, lsub="OSMANLI KAYIPLARI", rsub="SAVUNANLAR VE HALK", size=115)
    return im

def sc_forts(t, a, b):
    im = K.bg((130, 184, 218), (242, 222, 184)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(36, 126, 156))
    Q.wall_seg(d, 100, W - 100, 1280, 440, col=(218, 202, 168))
    T.tag(im, (W / 2, 450), "SURLAR DAHA GÜÇLÜ ÖRÜLDÜ", bg=MAL, size=34)
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=940, sky=((130, 184, 220), (244, 224, 186)), water=((36, 126, 156), (18, 70, 98)))
    d = ImageDraw.Draw(im); Q.wall_seg(d, 180, 900, 1080, 320, col=(218, 202, 168))
    K.big_text(im, (W / 2, 520), "VALLETTA", size=130, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "MALTA'NIN YENİ BAŞKENTİ (1566)", bg=MAL, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_fleet), (2, sc_harbor), (3, sc_valette), (4, sc_siege), (5, sc_relief), (6, sc_retreat), (7, sc_cost), (8, sc_forts), (9, sc_end)]
heads = {0: ("1565", "Malta Kuşatması", "AKDENİZ"), 2: ("MAYIS 1565", "Büyük Liman", "MALTA"), 4: ("YAZ 1565", "Kuşatma", "MALTA"),
         6: ("EYLÜL 1565", "Çekilme", "AKDENİZ"), 8: ("SONRASI", "Valletta", "MALTA"), 9: ("1565", "Malta", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 76), 0.22)
    for j in range(4): m.add(ep.s(4) + j * 0.45, K.boom(1.2, j + 76, 46), 0.36)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
