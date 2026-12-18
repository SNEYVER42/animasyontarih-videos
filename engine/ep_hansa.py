"""Hansa Birliği (14–16. yüzyıl) — T3 Kuzey Avrupa/Baltık ticaret ağı + Bergen & Lübeck + kurutulmuş balık."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s85_hansa")
k = lambda f, i: Q.k(ep, f, i)
HAN, SEA, GOLD = (196, 44, 38), (36, 118, 148), (220, 176, 60)
LUB, BERG, LON, NOV = (10.68, 53.87), (5.32, 60.39), (-0.1, 51.5), (31.27, 58.52)
MAP = T.color_map(-16, 46, 28, 83, 28, seed=85, kx=0.68)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    def ex(im, P, t):
        for pt in (BERG, LON, NOV): T.arrow(im, [P(LUB), P(pt)], ease(prog(t, a + 0.15, b - 0.15)), col=GOLD, w=16)
        Q.cball(im, *(P(LUB)), 85, (206, 36, 40), t=t)
        T.tag(im, (W / 2, 430), "KRALLARI ETKİLEYEN TÜCCAR AĞI", bg=HAN, size=34)
    return mp(t, [(a, 12, 56, 42), (b, 12, 56, 38)], ex)

def sc_name(t, a, b):
    im = K.paper(base=(226, 210, 172))
    Q.cball(im, 540, 1140, 170, (206, 36, 40), t=t)
    K.big_text(im, (W / 2, 540), "HANSA BİRLİĞİ", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
    return im

def sc_cities(t, a, b):
    def ex(im, P, t):
        for pt, nm in ((LON, "LONDRA"), (BERG, "BERGEN"), (LUB, "LÜBECK"), (NOV, "NOVGOROD")):
            Q.marker(im, P(pt), a + 0.1, t, col=HAN, r=14); T.tag(im, tuple(P(pt) + (0, -48)), nm, bg=HAN, size=24)
    return mp(t, [(a, 14, 56, 42), (b, 15, 56, 40)], ex)

def sc_lubeck(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(LUB), a, t, col=GOLD, r=18)
        T.tag(im, tuple(P(LUB) + (0, -70)), "MERKEZ: LÜBECK", bg=HAN, size=32)
    return mp(t, [(a, 11, 54, 22), (b, 10.7, 53.9, 14)], ex)

def sc_seas(t, a, b):
    im = K.sea_side(t, hz=920, sky=((132, 186, 220), (242, 222, 184)), water=((34, 118, 148), (16, 66, 94)))
    for j in range(3): T.galleon(im, 180 + j * 330, 1340 + (j % 2) * 140, 440, hull=(120, 74, 44), sail=(244, 234, 210), cross=None, flag=HAN, t=t + j)
    T.tag(im, (W / 2, 440), "BALTIK VE KUZEY DENİZİ TİCARETİ", bg=SEA, size=32)
    return im

def sc_goods(t, a, b):
    im = K.bg((34, 42, 54), (56, 70, 90))
    T.card(im, (140, 480, W - 140, 1180), 1.0)
    lay = Q.layer(); dl = ImageDraw.Draw(lay)
    dl.text((W / 2, 580), "BAŞLICA ÜRÜNLER", font=T.font("sans_b", 36), fill=GOLD, anchor="mm")
    for j, nm in enumerate(("TAHIL VE KERESTE", "TUZ VE KÜRK", "KURUTULMUŞ MORİNA BALIĞI")):
        dl.text((W / 2, 740 + j * 140), nm, font=T.font("serif_b", 46), fill=(246, 238, 218), anchor="mm")
    im.alpha_composite(lay)
    return im

def sc_bergen(t, a, b):
    im = K.sea_side(t, hz=920, sky=((132, 186, 220), (242, 222, 184)), water=((34, 118, 148), (16, 66, 94)))
    d = ImageDraw.Draw(im)
    for j in range(4):
        x0 = 140 + j * 210
        d.rectangle((x0, 740, x0 + 180, 980), fill=(186, 92, 54) if j % 2 == 0 else (214, 170, 62))
        d.polygon([(x0, 740), (x0 + 90, 640), (x0 + 180, 740)], fill=(120, 64, 40))
    T.tag(im, (W / 2, 440), "BERGEN · BRYGGEN İSKELESİ", bg=HAN, size=34)
    return im

def sc_quarter(t, a, b):
    im, d = Q.room(wall=(218, 198, 162), floor=(130, 90, 56))
    Q.cball(im, 320, 1280, 115, (206, 36, 40), look=0.5, t=t)
    Q.cball(im, 760, 1280, 115, (30, 68, 156), look=-0.5, t=t)
    T.tag(im, (W / 2, 460), "AYRI TİCARET BÖLGESİ", bg=HAN, size=36)
    return im

def sc_400(t, a, b):
    im = K.bg((28, 38, 52), (48, 66, 92))
    Q.counter(im, (W / 2, 620), "~400 YIL", "BERGEN'DE KESİNTİSİZ FAALİYET", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_end(t, a, b):
    def ex(im, P, t):
        for pt in (BERG, LON, NOV): T.arrow(im, [P(LUB), P(pt)], 1.0, col=GOLD, w=16)
        K.big_text(im, (W / 2, 520), "HANSA BİRLİĞİ", size=110, a=ease(prog(t, a + 0.1, a + 0.45)))
        T.tag(im, (W / 2, 660), "KRALLIKLARDAN BAĞIMSIZ TİCARET AĞI", bg=HAN, size=28, a=ease(prog(t, a + 0.3, a + 0.7)))
    return mp(t, [(a, 12, 56, 42), (b, 14, 56, 38)], ex)

cuts = [(0, sc_hook), (1, sc_name), (2, sc_cities), (3, sc_lubeck), (4, sc_seas), (5, sc_goods), (6, sc_bergen), (7, sc_quarter), (8, sc_400), (9, sc_end)]
heads = {0: ("14-16. YY", "Hansa Birliği", "KUZEY AVRUPA"), 3: ("MERKEZ", "Lübeck", "BALTIK"), 6: ("NORVEÇ", "Bergen", "MORİNA BALIĞI"),
         8: ("~400 YIL", "Kalıcı Ticaret", "AVRUPA"), 9: ("14-16. YY", "Hansa", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 85), 0.20)
    notes = [246.9, 293.7, 369.9, 440.0]
    for j in range(int(dur / 1.2)): m.add(j * 1.2, K.tone(notes[j % len(notes)], 1.0, 0.03, 0.6), 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
