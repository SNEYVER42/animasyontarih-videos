"""Alaska'nın Satışı (1867) — ru/us countryball, 7.2M $ satış, Sitka bayrak değişimi, altın ve petrol."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s112_alaska")
RU, US, GOLD, ICE = (186, 44, 42), (32, 68, 152), (222, 180, 68), (82, 156, 204)
SIT = (-135.33, 57.05)
MAP = T.color_map(-178, -110, 32, 86, 22, seed=112, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((20, 32, 48), (34, 52, 76))
    Q.vs_card(im, "1.7 M", "7.2 M $", ICE, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="KM² ALASKA", rsub="SATIŞ FİYATI", size=92)
    T.tag(im, (W / 2, 430), "KM² BAŞINA BEŞ DOLARDAN UCUZ", bg=RU, size=32)
    return im

def sc_1867(t, a, b):
    im = K.bg((24, 34, 50), (16, 24, 38))
    Q.cball(im, 280, 1080, 118, "ru", look=0.5, t=t)
    Q.cball(im, 800, 1080, 118, "us", look=-0.5, t=t + 1)
    T.year_card(im, W / 2, 520, "1867", "ALASKA SATIŞ ANTLAŞMASI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_crimea(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(SIT), a + 0.1, t, col=RU, r=18)
        T.tag(im, tuple(P(SIT) + (0, -68)), "ALASKA · UZAK TOPRAK", bg=RU, size=24)
        T.tag(im, (W / 2, 430), "SAVUNMAK ZOR · KIRIM YORGUNLUĞU", bg=RU, size=30)
    return mp(t, [(a, -148, 59, 40), (b, -148, 59, 36)], ex)

def sc_uk_fear(t, a, b):
    im = K.bg((24, 32, 48), (38, 46, 62))
    Q.cball(im, 320, 1040, 116, "ru", look=0.5, t=t)
    Q.cball(im, 760, 1040, 116, "uk", look=-0.5, t=t + 1)
    Q.sweat(im, 250, 960, 1.0)
    T.tag(im, (W / 2, 430), "İNGİLTERE'YE GEÇME KORKUSU", bg=RU, size=34)
    return im

def sc_price(t, a, b):
    im = K.bg((20, 28, 40), (32, 42, 56))
    Q.coin_rain(im, t, a, n=22, seed=112)
    T.year_card(im, W / 2, 620, "7.2 M $", "30 MART 1867 · İMZALANDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_seward(t, a, b):
    im = K.bg((224, 212, 184), (178, 154, 122)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 620, W - 170, 1160), radius=16, fill=(246, 240, 224), outline=(44, 40, 36), width=6)
    d.text((W / 2, 760), "GAZETELERDE ALAY", font=T.font("serif_b", 46), fill=RU, anchor="mm")
    d.text((W / 2, 920), "SEWARD'IN BUZ DOLABI", font=T.font("sans_b", 38), fill=US, anchor="mm")
    T.tag(im, (W / 2, 430), "DIŞİŞLERİ BAKANI WILLIAM SEWARD", bg=US, size=30)
    return im

def sc_senate(t, a, b):
    im = K.bg((22, 32, 46), (14, 22, 34))
    Q.vs_card(im, "37", "2", (48, 162, 96), RU, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="EVET OYU", rsub="HAYIR OYU", size=140)
    T.tag(im, (W / 2, 430), "SENATO BÜYÜK ÇOĞUNLUKLA ONAYLADI", bg=US, size=30)
    return im

def sc_sitka(t, a, b):
    im = K.bg((138, 184, 222), (222, 236, 246)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1220, W, H), fill=(214, 224, 236))
    u = ease(prog(t, a + 0.15, b - 0.15))
    Q.flag(im, 320, 760 + u * 240, "ru", s=1.0, t=t, a=max(0.2, 1 - u * 0.7))
    Q.flag(im, 680, 1000 - u * 240, "us", s=1.0, t=t)
    T.year_card(im, W / 2, 500, "18 EKİM", "SİTKA'DA BAYRAK DEĞİŞİMİ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_gold_oil(t, a, b):
    im = K.bg((20, 26, 38), (34, 40, 52))
    Q.vs_card(im, "ALTIN", "PETROL", GOLD, (62, 66, 74), a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="1890'LAR", rsub="1968 · PRUDHOE BAY", size=96)
    T.tag(im, (W / 2, 430), "DEV ZENGİNLİKLER SONRADAN BULUNDU", bg=GOLD, size=30)
    return im

def sc_end(t, a, b):
    im = K.bg((18, 30, 48), (32, 52, 78))
    Q.cball(im, W / 2, 1040, 124, "us", look=0.0, t=t)
    K.big_text(im, (W / 2, 500), "ALASKA 1867", size=106, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "TARİHİN EN KÂRLI ALIŞVERİŞLERİNDEN", bg=GOLD, size=30, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1867), (2, sc_crimea), (3, sc_uk_fear), (4, sc_price),
        (5, sc_seward), (6, sc_senate), (7, sc_sitka), (8, sc_gold_oil), (9, sc_end)]
heads = {0: ("1867", "Alaska Satışı", "RUSYA · ABD"), 4: ("FİYAT", "7.2 Milyon $", "30 MART"),
         7: ("18 EKİM", "Sitka Devri", "BAYRAK"), 8: ("SONUÇ", "Altın ve Petrol", "ALASKA"),
         9: ("1867", "Alaska", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 72), 0.1); m.bed(K.wind(dur, 112, fc=520), 0.12)
    m.add(ep.s(8), K.hit(112, 220, 0.28), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
