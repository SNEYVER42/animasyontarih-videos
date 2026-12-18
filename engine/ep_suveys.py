"""Süveyş Kanalı (1869) — T2 dünya küresi + Afrika vs Süveyş rotası + göller + 1875 Britanya."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s69_suveys")
k = lambda f, i: Q.k(ep, f, i)
EG, FR, UK, GOLD = (196, 36, 40), (36, 70, 160), (26, 52, 126), (220, 176, 60)
SUEZ, PORTS = (32.55, 29.97), (32.31, 31.26)
CAPE_R = [(5, 36), (-10, 35), (-18, 14), (18, -35), (42, -18), (58, 12), (72, 18)]
SUEZ_R = [(5, 36), (18, 35), (32.3, 31.2), (34.5, 26), (44, 12), (72, 18)]
G = T.Globe(tex_ppd=10, seed=69)
MAP = T.color_map(18, 46, 20, 42, 72, seed=69, kx=0.88)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def globe_sc(t, lon0, lat0, u_c, u_s):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=69, ymax=H)
    im = Q.globe_img(G, lon0, lat0, 560, W / 2, 1020, bg)
    if u_c > 0: Q.globe_route(im, CAPE_R, u_c, lon0, lat0, 560, W / 2, 1020, col=(180, 70, 60), w=10)
    if u_s > 0: Q.globe_route(im, SUEZ_R, u_s, lon0, lat0, 560, W / 2, 1020, col=(60, 210, 160), w=14)
    return im

def sc_hook(t, a, b):
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = globe_sc(t, 20 + 20 * u, 4, 1.0, u)
    T.tag(im, (W / 2, 430), "AFRİKA'YI DOLAŞMAK BİTTİ", bg=(30, 130, 100), size=36, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_dig(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(SUEZ), a + 0.1, t, col=EG, r=16)
        T.tag(im, tuple(P(SUEZ) + (0, -70)), "SÜVEYŞ KISTAĞI", bg=EG, size=30)
        T.year_card(im, W / 2, 540, "1859-1869", "10 YIL KAZI", ease(prog(t, a + 0.1, a + 0.5)), size=None if False else None) if False else T.year_card(im, W / 2, 540, "1859", "10 YILLIK KAZI", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 30, 30, 18), (b, 32.4, 30.6, 12)], ex)

def sc_partners(t, a, b):
    im, d = Q.room(wall=(228, 208, 172), floor=(138, 96, 62))
    d.rectangle((220, 1220, 860, 1450), fill=(118, 80, 48))
    d.rectangle((380, 1160, 700, 1220), fill=(246, 236, 210))
    Q.person(im, 270, 1490, 0.95, FR, head=None, beard=(80, 64, 52), look=1, arm=0.5)
    Q.person(im, 810, 1490, 0.95, EG, head="fez", beard=(40, 36, 30), look=-1, arm=0.5)
    Q.flag(im, 200, 620, "fr", s=0.9, t=t); Q.flag(im, 800, 620, "eg", s=0.9, t=t)
    T.tag(im, (W / 2, 460), "LESSEPS VE MISIR ORTAKLIĞI", bg=FR, size=34)
    return im

def sc_sealevel(t, a, b):
    im = K.bg((136, 188, 224), (242, 224, 186)); d = ImageDraw.Draw(im)
    d.rectangle((0, 960, W, 1340), fill=(212, 192, 148))
    d.rectangle((0, 1080, W, 1220), fill=(36, 134, 162))  # düz deniz seviyesi kanalı
    Q.warship(im, 540, 1120, 360, (100, 106, 116), "fr", t, kind="cruiser", smoke=False)
    T.tag(im, (W / 2, 480), "KİLİT YOK · DENİZ SEVİYESİNDE SU YOLU", bg=(30, 110, 140), size=32, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_lakes(t, a, b):
    im = K.paper(base=(214, 196, 152)); d = ImageDraw.Draw(im)
    # üst Akdeniz, ortada doğal göller, alt Kızıldeniz
    d.rectangle((0, 260, W, 560), fill=(38, 128, 158))
    d.rectangle((0, 1340, W, H), fill=(38, 128, 158))
    for cy, rx in ((780, 130), (1080, 160)): d.ellipse((540 - rx, cy - 80, 540 + rx, cy + 80), fill=(44, 144, 174), outline=(140, 120, 86), width=6)
    u = ease(prog(t, a + 0.15, b - 0.15))
    d.rectangle((508, 550, 572, 550 + 800 * u), fill=(38, 128, 158))
    T.tag(im, (W / 2, 430), "AKDENİZ ↔ GÖLLER ↔ KIZILDENİZ", bg=(30, 110, 140), size=32)
    return im

def sc_1869(t, a, b):
    im = K.sea_side(t, hz=920, sky=((136, 190, 226), (248, 228, 188)), water=((36, 132, 160), (16, 72, 102)))
    for j in range(3): Q.warship(im, 180 + j * 340, 1340 + (j % 2) * 140, 440, (96, 102, 112), "fr" if j % 2 == 0 else "eg", t + j, kind="cruiser")
    T.year_card(im, W / 2, 520, "1869", "17 KASIM · AÇILIŞ", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_debt(t, a, b):
    im, d = Q.room(wall=(34, 40, 48), floor=(24, 28, 34), y=1560)
    Q.chart(im, (180, 560, 900, 1060), [0.85, 0.72, 0.50, 0.30, 0.16], ease(prog(t, a + 0.1, b - 0.1)), col=EG, label="MISIR MALİYESİ · HİSSE DEVRİ", ylab=("1869", "1875"))
    return im

def sc_britain(t, a, b):
    im, d = Q.room(wall=(218, 206, 180), floor=(132, 94, 62))
    Q.cball(im, 280, 1380, 120, "eg", look=0.5, t=t); Q.cball(im, 800, 1380, 120, "uk", look=-0.5, t=t)
    T.year_card(im, W / 2, 540, "1875", "BRİTANYA HİSSELERİ ALDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_hub(t, a, b):
    def ex(im, P, t):
        T.arrow(im, [P((22, 35)), P(PORTS), P(SUEZ), P((36, 24))], 1.0, col=GOLD, w=22)
        for j in range(3):
            p = P(PORTS) + (P(SUEZ) - P(PORTS)) * ((t * 0.4 + j * 0.33) % 1.0)
            Q.warship(im, p[0], p[1], 140, (98, 104, 114), "uk", t + j, kind="cruiser", smoke=False)
        T.tag(im, (W / 2, 480), "KÜRESEL EKONOMİNİN NABZI", bg=(30, 110, 140), size=36)
    return mp(t, [(a, 32, 30, 16), (b, 33, 29, 13)], ex)

def sc_end(t, a, b):
    im = globe_sc(t, 36, 6, 1.0, 1.0)
    K.big_text(im, (W / 2, 520), "SÜVEYŞ 1869", size=125, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "DENİZ TİCARETİNİN YENİ HARİTASI", bg=(30, 130, 100), size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_dig), (2, sc_partners), (3, sc_sealevel), (4, sc_lakes), (5, sc_1869), (6, sc_debt), (7, sc_britain), (8, sc_hub), (9, sc_end)]
heads = {0: ("1869", "Süveyş Kanalı", "MISIR"), 2: ("1859", "Ferdinand de Lesseps", "PROJE"), 4: ("TASARIM", "Göller Birleşti", "SÜVEYŞ"),
         5: ("17 KASIM 1869", "Açılış", "MISIR"), 7: ("1875", "Britanya Alımı", "LONDRA"), 9: ("1869", "Süveyş Kanalı", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 69), 0.20)
    for j in range(int(dur / 1.5)): m.add(j * 1.5, K.tone(246.9 if j % 2 == 0 else 293.7, 1.2, 0.05, 0.6), 0.06)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
