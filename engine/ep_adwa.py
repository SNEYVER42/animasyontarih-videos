"""Adwa Muharebesi (1896) — T2 Etiyopya rölyef haritası + II. Menelik & Taytu + 1 Mart 1896 zaferi."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s80_adwa")
k = lambda f, i: Q.k(ep, f, i)
ET, IT, GOLD = (24, 138, 66), (34, 118, 76), (230, 186, 46)
DARK_SKIN = (106, 68, 44)
ADW, ADD = (38.9, 14.16), (38.74, 9.03)
MAP = T.color_map(18, 62, -16, 40, 30, seed=80, kx=0.95)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def highlands(t):
    im = K.bg((136, 188, 224), (246, 224, 184)); d = ImageDraw.Draw(im)
    K.mountains(d, 1100, 240, (124, 118, 92), seed=80, peaks=5)
    d.rectangle((0, 1100, W, H), fill=(154, 166, 92))
    return im, d

def sc_hook(t, a, b):
    im, d = highlands(t)
    T.army(im, (280, 1360), ET, ET, n=(4, 3), s=2.2, hat="turban", label="ETİYOPYA", t=t)
    T.army(im, (800, 1360), (80, 96, 120), IT, n=(4, 3), s=2.2, hat="shako", label="İTALYA", t=t)
    T.tag(im, (W / 2, 430), "SÖMÜRGECİ GÜCÜ DURDURAN ZAFER", bg=ET, size=34)
    return im

def sc_map(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((39.4, 15.6)), P(ADW)], ease(prog(t, a + 0.15, b - 0.15)), col=(180, 44, 40), w=20)
        Q.marker(im, P(ADW), a, t, col=ET, r=16)
        T.tag(im, tuple(P(ADW) + (0, 60)), "ADWA", bg=ET, size=28)
        T.year_card(im, W / 2, 540, "1896", "ETİYOPYA", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 39, 13, 18), (b, 39, 14, 13)], ex)

def sc_menelik(t, a, b):
    im, d = highlands(t)
    Q.person(im, 540, 1480, 1.05, ET, head="crown", skin=DARK_SKIN, beard=(30, 26, 22), arm=0.6)
    Q.flag(im, 200, 640, "et", s=1.0, t=t)
    T.tag(im, (W / 2, 450), "İMPARATOR II. MENELİK", bg=ET, size=38)
    return im

def sc_taytu(t, a, b):
    im, d = Q.room(wall=(226, 208, 174), floor=(134, 94, 58))
    Q.person(im, 320, 1480, 0.98, ET, head="crown", skin=DARK_SKIN, beard=(30, 26, 22), look=1)
    Q.person(im, 760, 1480, 0.94, (140, 86, 46), head="hood", skin=DARK_SKIN, look=-1, arm=0.5)
    T.tag(im, (W / 2, 450), "İMPARATORİÇE TAYTU DA SAHADAYDI", bg=ET, size=32)
    return im

def sc_march1(t, a, b):
    im, d = highlands(t)
    T.army(im, (260, 1360), ET, ET, n=(4, 3), s=2.2, hat="turban", t=t, march=True)
    T.army(im, (820, 1360), (80, 96, 120), IT, n=(4, 3), s=2.2, hat="shako", t=t, march=True)
    T.year_card(im, W / 2, 540, "1 MART", "1896 · ADWA", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_defeat(t, a, b):
    im, d = highlands(t)
    T.army(im, (340, 1340), ET, ET, n=(5, 3), s=2.3, hat="turban", t=t)
    T.arrow(im, [(380, 1320), (820, 1320)], ease(prog(t, a + 0.15, b - 0.15)), col=ET, w=24)
    for j in range(3): Q.gunflash(im, 640 + j * 80, 1300, t, a + 0.4 + j * 0.4, 60)
    T.tag(im, (W / 2, 450), "İTALYAN KUVVETLERİNE AĞIR YENİLGİ", bg=ET, size=32)
    return im

def sc_blow(t, a, b):
    im = K.bg((34, 42, 54), (58, 72, 92))
    Q.cball(im, 280, 1240, 130, "et", look=0.5, t=t); Q.cball(im, 800, 1240, 130, "it", look=-0.5, scared=True, t=t)
    T.tag(im, (W / 2, 520), "AFRİKA'DAKİ GENİŞLEME PLANI KIRILDI", bg=ET, size=32)
    return im

def sc_symbol(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(ADW), a, t, col=GOLD, r=20)
        T.tag(im, tuple(P(ADW) + (0, -70)), "BAĞIMSIZLIK SİMGESİ", bg=ET, size=30)
    return mp(t, [(a, 38, 12, 24), (b, 38, 11, 28)], ex)

def sc_treaty(t, a, b):
    im = K.paper(base=(226, 210, 174)); d = ImageDraw.Draw(im)
    T.card(im, (170, 520, 910, 1220), 1.0, bg=(246, 238, 216), border=(120, 96, 60))
    d.text((W / 2, 620), "ADİS ABABA ANTLAŞMASI", font=T.font("serif_b", 42), fill=(40, 34, 30), anchor="mm")
    for y in range(720, 1100, 68): d.line([(230, y), (850, y)], fill=(150, 134, 112), width=5)
    T.tag(im, (W / 2, 430), "ETİYOPYA'NIN BAĞIMSIZLIĞI TANINDI", bg=ET, size=32)
    return im

def sc_end(t, a, b):
    im, d = highlands(t)
    Q.flag(im, 500, 740, "et", s=1.4, t=t)
    K.big_text(im, (W / 2, 520), "ADWA 1896", size=125, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "BAĞIMSIZLIĞINI SAVUNAN ZAFER", bg=ET, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_map), (2, sc_menelik), (3, sc_taytu), (4, sc_march1), (5, sc_defeat), (6, sc_blow), (7, sc_symbol), (8, sc_treaty), (9, sc_end)]
heads = {0: ("1 MART 1896", "Adwa Muharebesi", "ETİYOPYA"), 2: ("1896", "II. Menelik ve Taytu", "ETİYOPYA"), 4: ("1 MART 1896", "Meydan Muharebesi", "ADWA"),
         8: ("ANTLAŞMA", "Tanınan Bağımsızlık", "ETİYOPYA"), 9: ("1896", "Adwa", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 80, fc=520), 0.16)
    for j in range(int(dur / 0.8)): m.add(j * 0.8, K.hit(j, 74 if j % 2 == 0 else 104, 0.25), 0.12 if j % 2 == 0 else 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
