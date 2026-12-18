"""İngiliz-Zanzibar Savaşı (1896) — T3 countryball + 38-40 dk saat sayacı + liman bombardımanı."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s67_zanzibar")
k = lambda f, i: Q.k(ep, f, i)
UK, TZ = (26, 52, 126), (196, 28, 38)
ZAN = (39.19, -6.16)
MAP = T.color_map(26, 52, -18, 6, 48, seed=67, kx=0.98)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.sea_side(t, hz=920, sky=((136, 188, 224), (246, 224, 186)), water=((36, 128, 158), (18, 72, 102)))
    for j in range(3): Q.warship(im, 180 + j * 330, 1340 + (j % 2) * 140, 440, (108, 114, 122), "uk", t + j, kind="cruiser")
    for j in range(4): Q.gunflash(im, 280 + j * 220, 1300, t, a + 0.4 + j * 0.5, 68)
    Q.counter(im, (W / 2, 540), "~40 DK", "TARİHİN EN KISA SAVAŞI", a=ease(prog(t, a + 0.1, a + 0.45)), size=130)
    return im

def sc_throne(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(ZAN), a + 0.1, t, col=TZ, r=18)
        T.tag(im, tuple(P(ZAN) + (0, -70)), "ZANZİBAR", bg=TZ, size=32)
        T.year_card(im, W / 2, 540, "1896", "DOĞU AFRİKA", ease(prog(t, a + 0.1, a + 0.5)), sub="Taht kavgası")
    return mp(t, [(a, 38, -5, 22), (b, 39.2, -6.2, 14)], ex)

def sc_khalid(t, a, b):
    im, d = Q.room(wall=(232, 212, 174), floor=(146, 104, 68))
    d.rectangle((420, 1120, 660, 1420), fill=(166, 120, 46), outline=(100, 70, 24), width=6)
    Q.person(im, 540, 1460, 1.0, TZ, head="turban", beard=(40, 36, 30), arm=0.6)
    Q.cball(im, 210, 680, 95, "uk", look=0.6, angry=True, t=t)
    T.tag(im, (W / 2, 430), "PRENS HALİD YÖNETİMİ ALDI", bg=TZ, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_ships(t, a, b):
    im = K.sea_side(t, hz=960, sky=((140, 192, 226), (246, 224, 186)), water=((36, 134, 162), (18, 76, 104)))
    d = ImageDraw.Draw(im)
    Q.wall_seg(d, 720, W, 1020, 300, col=(226, 212, 184))
    Q.warship(im, 320, 1320, 680, (108, 114, 122), "uk", t, kind="cruiser")
    Q.warship(im, 140, 1520, 520, (100, 106, 114), "uk", t + 1, kind="battle")
    for j in range(5): Q.gunflash(im, 560, 1280, t, a + 0.5 + j * 0.45, 76)
    T.tag(im, (W / 2, 450), "ÜLTİMATOM DOLDU · ATEŞ BAŞLADI", bg=UK, size=34, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_palace(t, a, b):
    im = K.bg((180, 130, 100), (246, 214, 170)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1320, W, H), fill=(36, 118, 148))
    Q.wall_seg(d, 160, 920, 1200, 420, col=(222, 206, 176))
    for j in range(4): K.fire(d, 260 + j * 180, 1020, 1.3, t, seed=j)
    K.smoke(im, [(380, 820), (700, 820)], t, a + 0.1, col=(70, 64, 60), rise=320)
    Q.warship(im, 520, 1500, 540, (140, 90, 60), "tz", t, kind="cruiser", fire=0.8, tilt=0.25)
    T.tag(im, (W / 2, 430), "SARAY VE YAT VURULDU", bg=TZ, size=38, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_40min(t, a, b):
    im = K.bg((30, 38, 52), (56, 70, 94)); d = ImageDraw.Draw(im)
    cx, cy, r = 540, 960, 260
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(244, 236, 218), outline=T.GOLD, width=14)
    u = ease(prog(t, a + 0.1, b - 0.1))
    ang = math.radians(-90 + 230 * u)
    d.line([(cx, cy), (cx + 190 * math.cos(ang), cy + 190 * math.sin(ang))], fill=TZ, width=14)
    Q.counter(im, (W / 2, 500), f"{int(40 * u)} DK", "SAVUNMA ÇÖZÜLDÜ", a=ease(prog(t, a + 0.1, a + 0.4)), size=130)
    return im

def sc_losses(t, a, b):
    im = K.bg((34, 42, 54), (58, 72, 92))
    Q.cball(im, 280, 1140, 130, "uk", look=0.4, t=t); Q.cball(im, 800, 1140, 130, "tz", look=-0.4, scared=True, t=t)
    Q.vs_card(im, "1", "~500", UK, TZ, a=ease(prog(t, a + 0.1, a + 0.4)), y=620, lsub="BRİTANYA YARALI", rsub="ZANZİBAR KAYBI", size=125)
    return im

def sc_exile(t, a, b):
    im, d = Q.room(wall=(214, 206, 186), floor=(126, 94, 62))
    Q.flag(im, 220, 620, "de", s=1.1, t=t)
    Q.person(im, 640, 1480, 1.0, TZ, head="turban", beard=(40, 36, 30), look=-1, arm=0.2)
    T.tag(im, (W / 2, 460), "KONSOLOSLUĞA SIĞINDI · SÜRGÜN", bg=(40, 36, 34), size=32, a=ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_treaty(t, a, b):
    im = K.paper(base=(226, 212, 178)); d = ImageDraw.Draw(im)
    T.card(im, (170, 520, 910, 1260), 1.0, bg=(246, 238, 216), border=(130, 100, 60))
    d.text((W / 2, 620), "HİMAYE ŞARTLARI", font=T.font("serif_b", 52), fill=(50, 40, 32), anchor="mm")
    for y in range(720, 1140, 70): d.line([(240, y), (840, y)], fill=(150, 134, 110), width=5)
    Q.cball(im, 820, 1160, 96, "uk", look=-0.5, t=t)
    T.tag(im, (W / 2, 430), "BRİTANYA DENETİMİ PEKİŞTİ", bg=UK, size=34)
    return im

def sc_end(t, a, b):
    im = K.sea_side(t, hz=940, sky=((120, 178, 216), (244, 224, 186)), water=((36, 122, 152), (16, 68, 96)))
    Q.warship(im, 540, 1380, 720, (108, 114, 122), "uk", t, kind="cruiser")
    K.big_text(im, (W / 2, 520), "38-40 DK", size=140, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "27 AĞUSTOS 1896 · ZANZİBAR", bg=TZ, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_throne), (2, sc_khalid), (3, sc_ships), (4, sc_palace), (5, sc_40min), (6, sc_losses), (7, sc_exile), (8, sc_treaty), (9, sc_end)]
heads = {0: ("27 AĞUSTOS 1896", "İngiliz-Zanzibar", "TARİHİN EN KISA SAVAŞI"), 2: ("1896", "Taht Krizi", "ZANZİBAR"), 3: ("09:02", "Bombardıman", "LİMAN"),
         5: ("~40 DAKİKA", "Kısa Süren Direniş", "ZANZİBAR"), 7: ("SONRASI", "Sürgün", "ZANZİBAR"), 9: ("1896", "Zanzibar", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 67), 0.18)
    for j in range(int(dur / 0.5)): m.add(j * 0.5, K.tone(920 if j % 2 == 0 else 740, 0.04, 0.005, 0.015), 0.025)
    for j in range(5): m.add(ep.s(3) + j * 0.55, K.boom(1.1, j + 1, 50), 0.32)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
