"""Yam Posta Sistemi (13. yüzyıl) — T1 Avrasya haritası + 40 km posta istasyonları + atlı haberciler."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s78_yam")
k = lambda f, i: Q.k(ep, f, i)
MOG, GOLD = (156, 72, 38), (220, 176, 60)
KAR, BEJ, SAM, TAB = (102.8, 47.2), (116.4, 39.9), (66.9, 39.6), (46.3, 38.1)
MAP = T.Map(20, 136, 16, 64, 18, seed=78, grid=15, kx=0.82, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def steppe_bg(t):
    im = K.bg((142, 190, 224), (244, 224, 182)); d = ImageDraw.Draw(im)
    K.mountains(d, 1080, 220, (146, 136, 126), seed=78, peaks=5, snow=(240, 240, 240))
    d.rectangle((0, 1080, W, H), fill=(182, 168, 100))
    return im, d

def sc_hook(t, a, b):
    im, d = steppe_bg(t)
    u = (t - a) * 140
    for j in range(3): T.rider(d, (200 + j * 280 + u) % (W + 200) - 100, 1320 + (j % 2) * 80, 1.5, coat=MOG, wings=False, t=t + j)
    T.chip(im, (W / 2, 430), "BİNLERCE POSTA İSTASYONU", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_yam(t, a, b):
    def ex(im, P, t):
        pts = [P(BEJ), P(KAR), P(SAM), P(TAB)]
        T.arrow(im, pts, 1.0, col=MOG, w=18)
        for pt in (BEJ, KAR, SAM, TAB): Q.marker(im, P(pt), a + 0.1, t, col=GOLD, r=14)
        T.chip(im, (W / 2, 440), "YAM HABERLEŞME AĞI", a=ease(prog(t, a + 0.1, a + 0.5)), size=34)
    return mp(t, [(a, 82, 42, 74), (b, 78, 42, 68)], ex)

def sc_khan(t, a, b):
    im, d = steppe_bg(t)
    Q.person(im, 540, 1480, 1.05, MOG, head="turban", beard=(50, 42, 36), arm=0.6)
    T.tag(im, (W / 2, 460), "CENGİZ HAN VE HALEFLERİ", bg=MOG, size=36)
    return im

def sc_stations(t, a, b):
    im, d = steppe_bg(t)
    for x in (220, 540, 860):
        d.rectangle((x - 70, 1180, x + 70, 1300), fill=(156, 116, 72), outline=(90, 64, 36), width=5)
        d.polygon([(x - 86, 1180), (x, 1110), (x + 86, 1180)], fill=(120, 74, 44))
    Q.counter(im, (W / 2, 500), "~40 KM", "HER İSTASYON ARASI MESAFE", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_relay(t, a, b):
    im, d = steppe_bg(t)
    u = ease(prog(t, a + 0.1, b - 0.1))
    T.rider(d, 160 + 760 * u, 1320, 1.8, coat=MOG, wings=False, t=t)
    d.rectangle((500, 1200, 620, 1310), fill=(156, 116, 72))
    T.chip(im, (W / 2, 440), "İSTASYONDA AT DEĞİŞTİRDİLER", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_far(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(KAR), P(SAM), P(TAB)], u, col=GOLD, w=20)
        T.chip(im, (W / 2, 440), "TEK ATIN AŞAMAYACAĞI MESAFELER", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return mp(t, [(a, 74, 42, 64), (b, 66, 40, 56)], ex)

def sc_supply(t, a, b):
    im, d = Q.room(wall=(218, 198, 162), floor=(132, 92, 58))
    d.rectangle((220, 1240, 860, 1440), fill=(116, 78, 46))
    Q.person(im, 320, 1480, 0.95, MOG, head="fur" if False else "turban", look=1, arm=0.5)
    Q.person(im, 760, 1480, 0.95, (90, 110, 74), head="cap", look=-1, arm=0.5)
    T.chip(im, (W / 2, 440), "YİYECEK VE DİNLENME İMKÂNI", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_ulag(t, a, b):
    im, d = steppe_bg(t)
    for j in range(4): T.rider(d, 180 + j * 220, 1340, 1.35, coat=(110, 86, 56), wings=False, t=t + j * 0.5)
    T.tag(im, (W / 2, 460), "ULAG SİSTEMİ: YEDEK AT VE ERZAK", bg=MOG, size=32)
    return im

def sc_empire(t, a, b):
    def ex(im, P, t):
        for pt in (BEJ, KAR, SAM, TAB): Q.marker(im, P(pt), a, t, col=MOG, r=14)
        T.arrow(im, [P(BEJ), P(KAR), P(SAM), P(TAB)], 1.0, col=GOLD, w=16)
        T.chip(im, (W / 2, 440), "DEVASA KARA İMPARATORLUĞU", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, 82, 42, 74), (b, 80, 42, 70)], ex)

def sc_end(t, a, b):
    im, d = steppe_bg(t)
    T.rider(d, 540, 1360, 2.0, coat=MOG, wings=False, t=t)
    K.big_text(im, (W / 2, 520), "YAM AĞI", size=130, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.chip(im, (W / 2, 660), "KITALARI BAĞLAYAN ATLI HABERCİLER", a=ease(prog(t, a + 0.3, a + 0.7)), size=28)
    return im

cuts = [(0, sc_hook), (1, sc_yam), (2, sc_khan), (3, sc_stations), (4, sc_relay), (5, sc_far), (6, sc_supply), (7, sc_ulag), (8, sc_empire), (9, sc_end)]
heads = {0: ("13. YÜZYIL", "Yam Posta Sistemi", "MOĞOL"), 3: ("~40 KM", "Posta İstasyonları", "BOZKIR"), 5: ("HABERCİLER", "Hızlı İletim", "AVRASYA"),
         7: ("ULAG", "Yedek At ve Erzak", "SİSTEM"), 9: ("13. YÜZYIL", "Yam Sistemi", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 78, fc=520), 0.16); m.bed(K.gallop(dur, 78, bpm=290), 0.08)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
