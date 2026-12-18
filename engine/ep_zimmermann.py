"""Zimmermann Telgrafı (1917) — T8 istihbarat odası + Atlantik telgraf rotası + ABD-Meksika + Nisan 1917."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s71_zimmermann")
k = lambda f, i: Q.k(ep, f, i)
DE, UK, US, MX = (54, 58, 66), (26, 52, 126), (30, 56, 130), (20, 122, 68)
BER, LON, WAS, MEX = (13.4, 52.5), (-0.1, 51.5), (-77.0, 38.9), (-99.1, 19.4)
MAP = T.Map(-130, 34, -15, 84, 16, seed=71, grid=15, kx=0.68, relief=True)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.paper(base=(224, 206, 166)); d = ImageDraw.Draw(im)
    T.card(im, (130, 500, W - 130, 1240), 1.0, bg=(246, 238, 214), border=(110, 90, 60))
    d.text((W / 2, 590), "ŞİFRELİ TELGRAF", font=T.font("sans_b", 40), fill=(180, 32, 36), anchor="mm")
    for j in range(6): d.text((W / 2, 700 + j * 75), f"{1340 + j * 719}  {8901 - j * 313}  {4412 + j * 187}", font=T.font("sans", 38), fill=(50, 44, 38), anchor="mm")
    Q.cball(im, 820, 1180, 92, "us", look=-0.5, angry=True, t=t)
    return im

def sc_1917(t, a, b):
    def ex(im, P, t):
        Q.cball(im, *(P((10, 51))), 85, "de", look=-0.5, t=t); Q.cball(im, *(P((2, 48))), 85, "uk", look=0.5, t=t)
        T.year_card(im, W / 2, 540, "1917", "BİRİNCİ DÜNYA SAVAŞI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 4, 48, 34), (b, 8, 50, 28)], ex)

def sc_send(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.15, b - 0.15))
        T.arrow(im, [P(BER), P(LON), P(WAS), P(MEX)], u, col=DE, w=16)
        Q.marker(im, P(MEX), a + 0.2, t, col=MX, r=15)
        T.tag(im, tuple(P(MEX) + (0, -60)), "MEKSİKA", bg=MX, size=28)
        T.chip(im, (W / 2, 440), "ALMANYA → MEKSİKA GİZLİ MESAJ", a=ease(prog(t, a + 0.1, a + 0.5)), size=28)
    return mp(t, [(a, -22, 42, 66), (b, -72, 28, 66)], ex)

def sc_offer(t, a, b):
    im, d = Q.room(wall=(206, 202, 190), floor=(118, 92, 64))
    Q.cball(im, 280, 1280, 120, "de", look=0.6, t=t); Q.cball(im, 800, 1280, 120, "mx", look=-0.6, t=t)
    Q.bubble(im, (W / 2, 640), "ABD'YE KARŞI İTTİFAK", ease(prog(t, a + 0.15, a + 0.5)), w=740, size=48)
    T.tag(im, (W / 2, 430), "ZİMMERMANN TEKLİFİ", bg=DE, size=34)
    return im

def sc_land(t, a, b):
    def ex(im, P, t):
        for pt, nm in (((-98, 31), "TEKSAS"), ((-106, 34), "NEW MEXICO"), ((-111, 34), "ARIZONA")):
            Q.marker(im, P(pt), a + 0.1, t, col=MX, r=14); T.tag(im, tuple(P(pt) + (0, -48)), nm, bg=MX, size=22)
        T.chip(im, (W / 2, 440), "VAAT EDİLEN TOPRAKLAR", a=ease(prog(t, a + 0.1, a + 0.5)), size=30)
    return mp(t, [(a, -104, 30, 32), (b, -105, 32, 28)], ex)

def sc_room40(t, a, b):
    im, d = Q.room(wall=(194, 198, 186), floor=(108, 80, 56))
    d.rectangle((220, 1220, 860, 1450), fill=(116, 80, 48))
    Q.person(im, 280, 1490, 0.95, UK, head="navy", look=1, arm=0.6)
    Q.person(im, 800, 1490, 0.95, (52, 66, 84), head=None, look=-1, arm=0.5)
    T.card(im, (240, 480, 840, 740), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 570), "ŞİFRE ÇÖZÜLDÜ", font=T.font("serif_b", 52), fill=(246, 236, 210), anchor="mm")
    dl.text((W / 2, 660), "İNGİLİZ İSTİHBARATI", font=T.font("sans_b", 30), fill=T.GOLD, anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_press(t, a, b):
    im = K.paper(base=(232, 224, 202)); d = ImageDraw.Draw(im)
    T.card(im, (110, 460, W - 110, 1340), 1.0, bg=(248, 244, 232), border=(40, 36, 34))
    d.text((W / 2, 550), "THE NEW YORK TIMES", font=T.font("serif_b", 46), fill=(30, 26, 24), anchor="mm")
    d.line([(160, 600), (W - 160, 600)], fill=(40, 36, 34), width=6)
    d.text((W / 2, 710), "ALMAN PLANI ORTAYA ÇIKTI!", font=T.font("sans_b", 42), fill=(190, 30, 36), anchor="mm")
    for y in range(820, 1260, 64): d.line([(180, y), (W - 180, y)], fill=(120, 114, 104), width=5)
    return im

def sc_outrage(t, a, b):
    im = K.bg((110, 40, 40), (190, 110, 70))
    Q.cball(im, 540, 1120, 220, "us", angry=True, t=t)
    Q.bubble(im, (W / 2, 580), "BU KABUL EDİLEMEZ!", ease(prog(t, a + 0.1, a + 0.4)), w=740, size=48)
    return im

def sc_war(t, a, b):
    im = K.bg((26, 36, 56), (48, 66, 98))
    Q.warship(im, 540, 1380, 740, (100, 106, 116), "us", t, kind="battle")
    T.year_card(im, W / 2, 540, "6 NİSAN", "1917 · SAVAŞ İLANI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_end(t, a, b):
    im = K.paper(base=(220, 206, 174))
    Q.cball(im, 300, 1280, 125, "us", look=0.5, angry=True, t=t)
    Q.cball(im, 780, 1280, 125, "de", look=-0.5, scared=True, t=t)
    K.big_text(im, (W / 2, 520), "ZİMMERMANN", size=105, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "SAVAŞ KARARINI HIZLANDIRAN TELGRAF", bg=US, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1917), (2, sc_send), (3, sc_offer), (4, sc_land), (5, sc_room40), (6, sc_press), (7, sc_outrage), (8, sc_war), (9, sc_end)]
heads = {0: ("1917", "Zimmermann Telgrafı", "İSTİHBARAT"), 2: ("OCAK 1917", "Gizli Mesaj", "ATLANTİK"), 5: ("ODA 40", "Şifre Çözüldü", "LONDRA"),
         6: ("MART 1917", "Basın Manşeti", "ABD"), 8: ("6 NİSAN 1917", "Savaş İlanı", "ABD"), 9: ("1917", "Zimmermann", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 48), 0.12)
    for j in range(int(dur / 0.7)): m.add(j * 0.7, K.tone(1100 if j % 3 else 1320, 0.05, 0.005, 0.015), 0.025)
    m.add(ep.s(8), K.boom(1.8, 71, 40), 0.36)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
