"""Vasa Savaş Gemisi (1628) — T8/T2 Stockholm limanı, 64 toplu büyük kalyon, yan yatış ve batış, 1961 müze."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s68_vasa")
k = lambda f, i: Q.k(ep, f, i)
SE, GOLD = (24, 98, 168), (236, 190, 60)

def harbor(t, tilt=0.0, sink=0.0, water_high=False):
    im = K.sea_side(t, hz=900, sky=((132, 188, 224), (246, 228, 190)), water=((36, 122, 152), (16, 68, 96)))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 820, 280, 900), fill=(156, 118, 76)); d.rectangle((0, 720, 120, 820), fill=(166, 94, 68))
    T.galleon(im, 580, 1260 + sink, 780, hull=(140, 88, 44), sail=(246, 238, 214), cross=None, flag="se" if False else SE, t=t, tilt=tilt)
    if water_high:
        lay = Q.layer(); dl = ImageDraw.Draw(lay); dl.rectangle((0, 1340, W, H), fill=(24, 86, 118, 150)); im.alpha_composite(lay)
    return im

def sc_hook(t, a, b):
    u = ease(prog(t, a + 0.3, b - 0.1))
    im = harbor(t, tilt=0.42 * u, sink=140 * u, water_high=u > 0.3)
    T.tag(im, (W / 2, 430), "İLK YOLCULUKTA YAN YATTI", bg=SE, size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_crowd(t, a, b):
    im = harbor(t, tilt=0.0)
    d = ImageDraw.Draw(im)
    for j in range(6): Q.person(im, 140 + j * 155, 1620, 0.58, (80 + j * 14, 70, 90), head=None, a=1.0)
    T.year_card(im, W / 2, 540, "1628", "STOCKHOLM LİMANI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_cannons(t, a, b):
    im = K.bg((40, 44, 52), (76, 68, 60))
    T.galleon(im, 540, 1260, 880, hull=(140, 88, 44), sail=(244, 234, 208), cross=None, flag=SE, t=t)
    Q.counter(im, (W / 2, 520), "64 TOP", "GÖVDE BU AĞIRLIĞI TAŞIYAMADI", a=ease(prog(t, a + 0.1, a + 0.4)), size=135)
    return im

def sc_wind(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = harbor(t, tilt=0.35 * u, sink=40 * u)
    T.arrow(im, [(100, 740), (420, 760)], u, col=(230, 240, 250), w=20)
    T.tag(im, (W / 2, 460), "HAFİF RÜZGÂR DENGEYİ BOZDU", bg=SE, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_sink(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = harbor(t, tilt=0.52, sink=180 + 260 * u, water_high=True)
    T.tag(im, (W / 2, 460), "DAKİKALAR İÇİNDE BATTI", bg=(190, 34, 42), size=38, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_envoys(t, a, b):
    im, d = Q.room(wall=(196, 206, 214), floor=(132, 114, 90))
    Q.person(im, 270, 1490, 0.95, (44, 58, 92), head="cap", look=1, mouth=0.7)
    Q.person(im, 810, 1490, 0.95, (124, 44, 44), head="cap", look=-1, mouth=0.7)
    Q.flag(im, 210, 620, "nl", s=0.9, t=t); Q.flag(im, 800, 620, "fr", s=0.9, t=t)
    T.tag(im, (W / 2, 460), "RAKİP ELÇİLER KIYIDAN İZLEDİ", bg=(40, 36, 34), size=32)
    return im

def sc_trial(t, a, b):
    im, d = Q.room(wall=(218, 198, 166), floor=(118, 82, 54))
    d.rectangle((240, 1220, 840, 1450), fill=(104, 70, 44))
    Q.person(im, 540, 1460, 1.0, (44, 44, 52), head=None, beard=(180, 174, 166), arm=0.5)
    T.card(im, (160, 460, W - 160, 740), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 560), "SORUŞTURMA", font=T.font("serif_b", 54), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 660), "KİMSE MAHKÛM EDİLMEDİ", font=T.font("sans_b", 32), fill=GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_cold(t, a, b):
    im = K.bg((16, 46, 72), (10, 26, 44))
    T.galleon(im, 540, 1180, 760, hull=(110, 76, 48), sail=(120, 140, 150), cross=None, flag=None, t=t * 0.4, tilt=0.22)
    T.tag(im, (W / 2, 460), "SOĞUK SULAR AHŞABI KORUDU", bg=(24, 98, 140), size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_museum(t, a, b):
    im, d = Q.room(wall=(50, 54, 62), floor=(74, 64, 56), y=1480)
    T.galleon(im, 540, 1340, 780, hull=(120, 82, 48), sail=(210, 198, 174), cross=None, flag=SE, t=0.0)
    T.year_card(im, W / 2, 520, "1961", "VASA MÜZESİ", ease(prog(t, a + 0.1, a + 0.5)), sub="333 yıl sonra çıkarıldı")
    return im

def sc_end(t, a, b):
    im = harbor(t, tilt=0.45, sink=220, water_high=True)
    K.big_text(im, (W / 2, 520), "VASA (1628)", size=120, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "GÖSTERİŞ UĞRUNA FEDA EDİLEN DENGE", bg=SE, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_crowd), (2, sc_cannons), (3, sc_wind), (4, sc_sink), (5, sc_envoys), (6, sc_trial), (7, sc_cold), (8, sc_museum), (9, sc_end)]
heads = {0: ("10 AĞUSTOS 1628", "Vasa Gemisi", "STOCKHOLM"), 2: ("64 TOP", "Denge Sorunu", "İSVEÇ"), 4: ("BATIŞ", "İlk Yolculuk", "STOCKHOLM"),
         6: ("SONRASI", "Soruşturma", "İSVEÇ"), 8: ("1961", "Kurtarma", "VASA MÜZESİ"), 9: ("1628", "Vasa", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 68), 0.24); m.bed(K.wind(dur, 18, fc=450), 0.10)
    m.add(ep.s(4), K.boom(1.8, 68, 42), 0.38)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
