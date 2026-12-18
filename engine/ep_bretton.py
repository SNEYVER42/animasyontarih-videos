"""Bretton Woods Konferansı (1944) — T8 dağ oteli + 44 ülke masası + dolar-altın şeması + IMF/Dünya Bankası."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s83_bretton")
k = lambda f, i: Q.k(ep, f, i)
US, GOLD = (30, 56, 130), (220, 176, 60)

def hotel_room(t):
    im, d = Q.room(wall=(214, 198, 168), floor=(118, 82, 54))
    d.rectangle((180, 1200, 900, 1450), fill=(104, 70, 44))
    return im, d

def sc_hook(t, a, b):
    im, d = hotel_room(t)
    Q.person(im, 270, 1490, 0.9, US, head=None, look=1)
    Q.person(im, 810, 1490, 0.9, (40, 86, 130), head=None, look=-1)
    Q.counter(im, (W / 2, 520), "44 ÜLKE", "PARANIN YENİ KURALINI YAZDI", a=ease(prog(t, a + 0.1, a + 0.4)), size=135)
    return im

def sc_hotel(t, a, b):
    im = K.bg((130, 180, 218), (242, 224, 186)); d = ImageDraw.Draw(im)
    K.mountains(d, 1180, 260, (124, 136, 112), seed=83, peaks=4, snow=(240, 240, 240))
    d.rectangle((220, 960, 860, 1220), fill=(240, 232, 212), outline=(140, 100, 60), width=6)
    d.polygon([(190, 960), (540, 820), (890, 960)], fill=(176, 56, 48))
    T.year_card(im, W / 2, 520, "TEMMUZ", "1944 · NEW HAMPSHIRE", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_aim(t, a, b):
    im, d = Q.room(wall=(34, 40, 50), floor=(24, 28, 34), y=1560)
    Q.chart(im, (180, 560, 900, 1060), [0.8, 0.25, 0.5, 0.5, 0.5], ease(prog(t, a + 0.1, b - 0.1)), col=(80, 200, 140), label="ANİ KUR ÇÖKÜŞÜNÜ ÖNLEME", ylab=("KRİZ", "İSTİKRAR"))
    return im

def sc_gold(t, a, b):
    im = K.bg((28, 38, 54), (48, 66, 94))
    Q.vs_card(im, "DOLAR", "ALTIN", (70, 160, 90), GOLD, a=ease(prog(t, a + 0.1, a + 0.4)), y=660, lsub="SABİT KUR DÜZENİ", rsub="ONS BAŞI BAĞLANTI", size=95)
    return im

def sc_imf(t, a, b):
    im, d = hotel_room(t)
    Q.coin_rain(im, t, a + 0.1, n=30, a=0.9, x0=240, x1=840, y_end=1320)
    T.tag(im, (W / 2, 500), "ORTAK KREDİ HAVUZU · IMF", bg=US, size=36)
    return im

def sc_wb(t, a, b):
    im, d = hotel_room(t)
    T.card(im, (160, 480, W - 160, 820), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 600), "DÜNYA BANKASI", font=T.font("serif_b", 60), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 710), "YENİDEN YAPILANMA PROJELERİ", font=T.font("sans_b", 32), fill=GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_gradual(t, a, b):
    im = K.paper(base=(226, 210, 174)); d = ImageDraw.Draw(im)
    T.card(im, (170, 520, 910, 1220), 1.0, bg=(246, 238, 216), border=(120, 96, 60))
    d.text((W / 2, 640), "ONAY SÜRECİ", font=T.font("serif_b", 54), fill=(40, 34, 30), anchor="mm")
    d.text((W / 2, 820), "KURUMLAR KADEMELİ DEVREYE GİRDİ", font=T.font("sans_b", 30), fill=US, anchor="mm")
    return im

def sc_decades(t, a, b):
    im = K.bg((26, 36, 52), (48, 66, 94))
    Q.counter(im, (W / 2, 620), "1944-1971", "KÜRESEL TİCARETTE ÖNGÖRÜLEBİLİRLİK", a=ease(prog(t, a + 0.1, a + 0.4)), size=115)
    return im

def sc_1971(t, a, b):
    im, d = Q.room(wall=(34, 38, 46), floor=(24, 26, 32), y=1560)
    Q.chart(im, (180, 560, 900, 1060), [0.85, 0.85, 0.85, 0.4, 0.15], ease(prog(t, a + 0.1, b - 0.1)), col=(200, 44, 40), label="1971 · ALTIN BAĞI SONA ERDİ", ylab=("1944", "1971"))
    return im

def sc_end(t, a, b):
    im, d = hotel_room(t)
    K.big_text(im, (W / 2, 520), "BRETTON WOODS", size=95, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "BUGÜNKÜ FİNANS KURUMLARININ TEMELİ", bg=US, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_hotel), (2, sc_aim), (3, sc_gold), (4, sc_imf), (5, sc_wb), (6, sc_gradual), (7, sc_decades), (8, sc_1971), (9, sc_end)]
heads = {0: ("TEMMUZ 1944", "Bretton Woods", "44 ÜLKE"), 3: ("SİSTEM", "Dolar ve Altın", "SABİT KUR"), 5: ("KURUMLAR", "IMF ve Dünya Bankası", "FİNANS"),
         8: ("1971", "Sistemin Sonu", "ALTIN BAĞI"), 9: ("1944", "Bretton Woods", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 58), 0.10)
    for j in range(int(dur / 1.5)): m.add(j * 1.5, K.tone(330 if j % 2 == 0 else 440, 0.8, 0.02, 0.4), 0.05)
    m.add(ep.s(8), K.boom(1.4, 83, 46), 0.30)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
