"""Utrecht Antlaşması (1713) — T3 1701–1713 Avrupa countryball haritası + Cebelitarık & Minorka."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s86_utrecht")
k = lambda f, i: Q.k(ep, f, i)
FR, ES, UK, AT, GOLD = (36, 70, 160), (210, 150, 30), (26, 52, 126), (196, 36, 44), (220, 176, 60)
UTR, GIB, MIN = (5.12, 52.09), (-5.35, 36.14), (4.05, 39.95)
MAP = T.color_map(-18, 30, 28, 64, 34, seed=86, kx=0.78)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(UTR), a + 0.1, t, col=GOLD, r=16)
        Q.cball(im, *(P((2.3, 48.8))), 78, "fr", look=-0.4, t=t)
        Q.cball(im, *(P((-1.5, 52.5))), 78, "uk", look=0.4, t=t)
        Q.cball(im, *(P((-4.0, 40.4))), 78, "es", look=0.4, t=t)
        T.tag(im, (W / 2, 430), "AVRUPA SINIRLARINI ÇİZEN ANTLAŞMALAR", bg=UK, size=30)
    return mp(t, [(a, 4, 46, 34), (b, 4, 46, 30)], ex)

def sc_1701(t, a, b):
    im = K.bg((34, 40, 52), (56, 68, 90))
    Q.cball(im, 280, 1180, 120, "fr", look=0.6, angry=True, t=t); Q.cball(im, 800, 1180, 120, "at", look=-0.6, angry=True, t=t)
    T.year_card(im, W / 2, 520, "1701", "İSPANYA VERASET SAVAŞI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_power(t, a, b):
    def ex(im, P, t):
        Q.cball(im, *(P((-4.0, 40.4))), 96, "es", look=0.2, t=t)
        T.tag(im, tuple(P((-4.0, 40.4)) + (0, 130)), "İSPANYA TAHTI", bg=ES, size=30)
        T.tag(im, (W / 2, 460), "BÜYÜK GÜÇ MÜCADELESİ", bg=FR, size=36)
    return mp(t, [(a, -2, 42, 26), (b, -3, 41, 22)], ex)

def sc_france(t, a, b):
    im, d = Q.room(wall=(224, 206, 170), floor=(132, 92, 58))
    Q.cball(im, 280, 1280, 120, "fr", look=0.5, t=t); Q.cball(im, 800, 1280, 120, "es", look=-0.5, t=t)
    T.tag(im, (W / 2, 460), "FRANSA · BOURBON ADAYI FELİPE", bg=FR, size=32)
    return im

def sc_austria(t, a, b):
    im, d = Q.room(wall=(214, 198, 168), floor=(124, 86, 56))
    Q.cball(im, 280, 1280, 120, "at", look=0.5, angry=True, t=t); Q.cball(im, 800, 1280, 120, "uk", look=-0.5, angry=True, t=t)
    T.tag(im, (W / 2, 460), "AVUSTURYA VE MÜTTEFİKLERİ KARŞI ÇIKTI", bg=AT, size=30)
    return im

def sc_utrecht(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(UTR), a, t, col=GOLD, r=18)
        T.tag(im, tuple(P(UTR) + (0, -70)), "UTRECHT, HOLLANDA", bg=FR, size=28)
        T.tag(im, (W / 2, 460), "BARIŞ GÖRÜŞMELERİ", bg=UK, size=36)
    return mp(t, [(a, 5, 51, 18), (b, 5.1, 52, 12)], ex)

def sc_1713(t, a, b):
    im = K.paper(base=(226, 210, 174))
    T.card(im, (170, 520, 910, 1180), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 660), "1713", font=T.font("num", 170), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 840), "UTRECHT ANTLAŞMALARI İMZALANDI", font=T.font("sans_b", 30), fill=GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_gibraltar(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(GIB), a + 0.1, t, col=UK, r=16); Q.marker(im, P(MIN), a + 0.2, t, col=UK, r=14)
        T.tag(im, tuple(P(GIB) + (0, 60)), "CEBELİTARIK", bg=UK, size=28)
        T.tag(im, tuple(P(MIN) + (40, -50)), "MİNORKA", bg=UK, size=26)
        T.tag(im, (W / 2, 460), "BRİTANYA STRATEJİK ÜSLER KAZANDI", bg=UK, size=30)
    return mp(t, [(a, -1, 38, 18), (b, -1, 38, 15)], ex)

def sc_nosplit(t, a, b):
    im = K.bg((34, 42, 54), (58, 72, 92))
    Q.cball(im, 280, 1160, 120, "fr", look=0.5, t=t); Q.cball(im, 800, 1160, 120, "es", look=-0.5, t=t)
    d = ImageDraw.Draw(im)
    d.line([(540, 920), (540, 1380)], fill=(210, 40, 44), width=14)
    T.tag(im, (W / 2, 500), "İKİ KRALLIK BİRLEŞEMEDİ", bg=AT, size=36)
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        K.big_text(im, (W / 2, 520), "UTRECHT 1713", size=115, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.tag(im, (W / 2, 660), "AVRUPA GÜÇ DENGESİ YENİDEN KURULDU", bg=UK, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return mp(t, [(a, 4, 46, 36), (b, 5, 46, 32)], ex)

cuts = [(0, sc_hook), (1, sc_1701), (2, sc_power), (3, sc_france), (4, sc_austria), (5, sc_utrecht), (6, sc_1713), (7, sc_gibraltar), (8, sc_nosplit), (9, sc_end)]
heads = {0: ("1713", "Utrecht Antlaşması", "AVRUPA"), 1: ("1701", "Veraset Savaşı", "İSPANYA"), 5: ("1713", "Barış Görüşmeleri", "UTRECHT"),
         7: ("KAZANIM", "Cebelitarık ve Minorka", "BRİTANYA"), 9: ("1713", "Utrecht", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.wind(dur, 86, fc=450), 0.14)
    notes = [293.7, 369.9, 440.0, 587.3]
    for j in range(int(dur / 1.1)): m.add(j * 1.1, K.tone(notes[j % len(notes)], 0.9, 0.02, 0.5), 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
