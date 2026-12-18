"""Dunkirk Tahliyesi (1940) — T1/T2 Manş Denizi haritası + Dover Kalesi + sivil tekneler + 338 bin asker."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s73_dunkirk")
k = lambda f, i: Q.k(ep, f, i)
UK, DE = (26, 52, 126), (56, 60, 68)
DUN, DOV = (2.38, 51.03), (1.31, 51.13)
MAP = T.Map(-14, 18, 40, 62, 62, seed=73, grid=5, kx=0.72, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.sea_side(t, hz=920, sky=((140, 176, 206), (236, 214, 178)), water=((36, 118, 148), (18, 64, 92)))
    for j in range(4): K.ship_icon(im, (180 + j * 220, 1340 + (j % 2) * 140), 180, col=UK, t=t + j, flip=True)
    T.chip(im, (W / 2, 430), "DENİZ YOLUYLA KURTARILAN ORDU", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return im

def sc_advance(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((6.0, 50.8)), P((4.0, 50.5)), P(DUN)], ease(prog(t, a + 0.15, b - 0.15)), col=DE, w=22)
        T.year_card(im, W / 2, 540, "1940", "ALMAN İLERLEYİŞİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 3.5, 50.5, 14), (b, 2.8, 50.8, 11)], ex)

def sc_trapped(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(DUN), a + 0.1, t, col=UK, r=18)
        T.army(im, P(DUN) + (0, 60), UK, UK, n=(4, 3), s=1.8, hat="shako", t=t)
        T.tag(im, tuple(P(DUN) + (0, -80)), "DUNKİRK KIYISI", bg=UK, size=30)
        T.chip(im, (W / 2, 440), "İNGİLİZ · FRANSIZ · BELÇİKALI", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return mp(t, [(a, 2.4, 51.0, 9), (b, 2.2, 51.05, 7.5)], ex)

def sc_blocked(t, a, b):
    im = K.bg((120, 150, 176), (220, 198, 166)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(154, 150, 112))
    T.army(im, (280, 1380), DE, DE, n=(4, 3), s=2.2, hat="shako", label="ALMAN ORDUSU", t=t)
    T.army(im, (800, 1380), UK, UK, n=(4, 3), s=2.2, hat="shako", label="SIKIŞAN BİRLİKLER", t=t)
    T.chip(im, (W / 2, 440), "KARA YOLU KAPANDI", a=ease(prog(t, a + 0.1, a + 0.5)), size=32)
    return im

def sc_dynamo(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(DOV), P(DUN)], u, col=UK, w=20)
        T.arrow(im, [P(DUN), P(DOV)], u, col=(60, 160, 120), w=16)
        T.tag(im, (W / 2, 480), "BÜYÜK TAHLİYE BAŞLADI", bg=UK, size=36)
    return mp(t, [(a, 1.8, 51.1, 6.5), (b, 1.8, 51.1, 5.5)], ex)

def sc_dover(t, a, b):
    im, d = Q.room(wall=(194, 198, 188), floor=(108, 82, 56))
    Q.person(im, 540, 1480, 1.0, UK, head="navy", arm=0.6)
    T.year_card(im, W / 2, 520, "DYNAMO", "DOVER KALESİ KARARGÂHI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_boats(t, a, b):
    im = K.sea_side(t, hz=900, sky=((140, 186, 220), (244, 224, 186)), water=((36, 126, 156), (16, 70, 98)))
    Q.warship(im, 320, 1220, 560, (108, 114, 122), "uk", t, kind="cruiser", flip=True)
    for j in range(4): Q.warship(im, 180 + j * 240, 1460 + (j % 2) * 110, 280, (140, 90, 54), "uk", t + j, kind="fishing", flip=True)
    T.chip(im, (W / 2, 440), "SAVAŞ GEMİLERİ + SİVİL TEKNELER", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return im

def sc_338k(t, a, b):
    im = K.bg((28, 38, 54), (48, 66, 92)); d = ImageDraw.Draw(im)
    T.card(im, (140, 740, W - 140, 1280), 1.0)
    K.people(d, 220, 860, 40, cols=10, s=1.8, col=(230, 214, 176))
    Q.counter(im, (W / 2, 520), "~338 BİN", "KURTARILAN ASKER", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_return(t, a, b):
    im = K.bg((130, 180, 216), (240, 220, 182)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1280, W, H), fill=(140, 154, 96))
    T.army(im, (540, 1380), UK, UK, n=(5, 3), s=2.4, hat="shako", label="YENİDEN CEPHEDE", t=t, march=True)
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=920, sky=((130, 184, 220), (242, 222, 184)), water=((36, 126, 156), (18, 70, 98)))
    for j in range(3): K.ship_icon(im, (220 + j * 300, 1380 + (j % 2) * 120), 220, col=UK, t=t + j, flip=True)
    K.big_text(im, (W / 2, 520), "DUNKİRK 1940", size=120, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.chip(im, (W / 2, 660), "26 MAYIS - 4 HAZİRAN 1940", a=ease(prog(t, a + 0.3, a + 0.7)), size=28)
    return im

cuts = [(0, sc_hook), (1, sc_advance), (2, sc_trapped), (3, sc_blocked), (4, sc_dynamo), (5, sc_dover), (6, sc_boats), (7, sc_338k), (8, sc_return), (9, sc_end)]
heads = {0: ("1940", "Dunkirk Operasyonu", "MANŞ DENİZİ"), 2: ("MAYIS 1940", "Kuşatma", "DUNKİRK"), 4: ("26 MAYIS 1940", "Tahliye", "MANŞ"),
         6: ("KURTARMA", "Küçük Tekneler", "DUNKİRK"), 7: ("4 HAZİRAN 1940", "Sonuç", "İNGİLTERE"), 9: ("1940", "Dunkirk", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 73), 0.22); m.bed(K.drone(dur, 55), 0.08)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
