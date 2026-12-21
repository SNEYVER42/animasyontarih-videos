"""Kut'ül Amare Kuşatması (1916) — ott vs uk countryball, Dicle haritası, uçak ikmali, 2M £ ret, ~147 gün."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s115_kutul_amare")
OTT, UK, GOLD, SAND = (186, 34, 40), (24, 52, 126), (222, 180, 68), (214, 180, 122)
KUT, BAG = (45.83, 32.51), (44.36, 33.31)
MAP = T.color_map(28, 64, 16, 48, 40, seed=115, kx=0.84)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((30, 26, 28), (58, 40, 36))
    Q.cball(im, 280, 1080, 112, "uk", look=0.5, t=t)
    Q.cball(im, 800, 1080, 112, "ott", look=-0.5, t=t + 1)
    T.year_card(im, W / 2, 520, "2 MN £", "ESİR ORDU İÇİN TEKLİF", ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_1915(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((47.8, 30.5)), P(BAG)], ease(prog(t, a + 0.15, b - 0.15)), col=UK, w=20)
        Q.marker(im, P(BAG), a + 0.1, t, col=OTT, r=15)
        T.tag(im, tuple(P(BAG) + (0, -64)), "BAĞDAT", bg=OTT, size=24)
        T.year_card(im, W / 2, 520, "1915", "İNGİLİZ-HİNT ORDUSU · DİCLE", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 46.0, 32.2, 16), (b, 45.8, 32.5, 13)], ex)

def sc_retreat(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((44.6, 33.1)), P(KUT)], ease(prog(t, a + 0.15, b - 0.15)), col=UK, w=20)
        Q.marker(im, P(KUT), a + 0.1, t, col=OTT, r=18)
        T.tag(im, tuple(P(KUT) + (0, 68)), "KUT'ÜL AMARE", bg=OTT, size=26)
        T.tag(im, (W / 2, 430), "TOWNSHEND KUT ŞEHRİNE ÇEKİLDİ", bg=UK, size=32)
    return mp(t, [(a, 45.2, 32.8, 14), (b, 45.8, 32.5, 10)], ex)

def sc_siege(t, a, b):
    im = K.bg((142, 186, 218), (240, 218, 174)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1080), (W, 1060), (W, H), (0, H)], fill=SAND)
    d.ellipse((340, 880, 740, 1280), outline=OTT, width=18)
    Q.cball(im, W / 2, 1080, 86, "uk", look=0.0, t=t)
    Q.sweat(im, W / 2 + 56, 1010, 0.9)
    T.tag(im, (W / 2, 430), "ARALIK 1915: DÖRT YANDAN KUŞATMA", bg=OTT, size=32)
    return im

def sc_relief(t, a, b):
    im = K.bg((142, 186, 218), (236, 214, 172)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1080, W, H), fill=SAND)
    T.army(im, (280, 1280), UK, UK, n=(4, 3), s=2.1, hat="shako", t=t)
    T.army(im, (760, 1280), OTT, OTT, n=(4, 3), s=2.2, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "YARDIM BİRLİKLERİ PÜSKÜRTÜLDÜ", bg=OTT, size=34)
    return im

def sc_airdrop(t, a, b):
    im = K.bg((138, 186, 224), (236, 218, 182)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, H), fill=SAND)
    u = ease(prog(t, a + 0.05, b - 0.05))
    Q.plane(im, 200 + u * 620, 680, 160, col=(82, 92, 108))
    d.rectangle((500, 740 + u * 360, 548, 788 + u * 360), fill=(196, 152, 92))
    T.tag(im, (W / 2, 430), "İLK HAVADAN İKMAL DENEMELERİ", bg=UK, size=32)
    return im

def sc_offer(t, a, b):
    im = K.bg((24, 30, 42), (38, 44, 56))
    Q.vs_card(im, "1 MN £", "2 MN £", GOLD, GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="İLK TEKLİF", rsub="İKİNCİ TEKLİF", size=96)
    T.tag(im, (W / 2, 430), "HALİL PAŞA'YA SUNULAN RÜŞVET TEKLİFİ", bg=UK, size=30)
    return im

def sc_reject(t, a, b):
    im, d = Q.room(wall=(224, 208, 174), floor=(118, 86, 54))
    Q.flag(im, 200, 620, "ott", s=0.95, t=t)
    Q.person(im, 540, 1430, 1.05, OTT, head="fez", beard=(42, 34, 28), arm=0.6)
    Q.bubble(im, (W / 2, 660), "TEKLİF REDDEDİLDİ", ease(prog(t, a + 0.1, a + 0.45)), w=640, size=44)
    return im

def sc_surrender(t, a, b):
    im = K.bg((28, 30, 38), (48, 38, 36))
    T.year_card(im, W / 2, 560, "~147 GÜN", "29 NİSAN 1916 · TESLİM", ease(prog(t, a + 0.1, a + 0.45)))
    Q.vs_card(im, "~13 BİN", "ESİR", OTT, UK, a=ease(prog(t, a + 0.25, a + 0.65)), y=960, lsub="İNGİLİZ · HİNT", rsub="OSMANLI ZAFERİ", size=88)
    return im

def sc_end(t, a, b):
    im = K.bg((38, 22, 24), (68, 28, 30))
    Q.cball(im, W / 2, 1080, 122, "ott", look=0.0, t=t)
    K.big_text(im, (W / 2, 500), "KUT 1916", size=116, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 640), "PARAYLA KURTARILAMAYAN YENİLGİ", bg=OTT, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1915), (2, sc_retreat), (3, sc_siege), (4, sc_relief),
        (5, sc_airdrop), (6, sc_offer), (7, sc_reject), (8, sc_surrender), (9, sc_end)]
heads = {0: ("1916", "Kut'ül Amare", "IRAK"), 3: ("KUŞATMA", "Dicle Kıvrımı", "OSMANLI"),
         6: ("TEKLİF", "1 -> 2 Milyon £", "RED"), 8: ("29 NİSAN", "~147 Gün", "ZAFER"),
         9: ("1916", "Kut'ül Amare", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 64), 0.1); m.bed(K.wind(dur, 115, fc=480), 0.1)
    m.add(ep.s(8), K.hit(115, 130, 0.35), 0.22)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
