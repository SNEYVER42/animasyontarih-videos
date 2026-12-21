"""Panama Kanalı (1914) — Kıstak haritası, Fransa vs ABD, sivrisinek mücadelesi, su asansörü kilit sistemi."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s114_panama")
US, FR, TEAL, GOLD = (32, 68, 152), (30, 64, 160), (34, 128, 156), (222, 180, 68)
PAN = (-79.9, 9.1)
MAP = T.color_map(-98, -58, -16, 36, 26, seed=114, kx=0.92)
G = T.Globe(tex_ppd=10, seed=114)
OLD_R = [(-74, 40), (-60, 12), (-38, -14), (-67, -56), (-80, 8)]
NEW_R = [(-74, 40), (-75, 22), (-79.9, 9.1), (-86, 12)]

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((138, 188, 224), (228, 218, 188)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.rectangle((0, 1180, 380, H), fill=TEAL)
    d.rectangle((380, 1020, 700, H), fill=(48, 156, 186))
    d.rectangle((700, 1180, W, H), fill=TEAL)
    Q.warship(im, 540, 1020 - u * 60, 210, flag_kind="us", t=t)
    T.tag(im, (W / 2, 430), "SU ASANSÖRLERİYLE DAĞ AŞAN GEMİLER", bg=US, size=32)
    return im

def sc_fr(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(PAN)[0]) - 20, int(P(PAN)[1]) - 150, "fr", s=0.95, t=t)
        Q.marker(im, P(PAN), a + 0.1, t, col=FR, r=18)
        T.tag(im, tuple(P(PAN) + (0, 68)), "PANAMA KISTAĞI", bg=FR, size=26)
        T.year_card(im, W / 2, 520, "1880'LER", "FRANSA'NIN DENİZ SEVİYESİ DENEMESİ", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, -80, 9, 26), (b, -80, 9, 22)], ex)

def sc_fail(t, a, b):
    im = K.bg((38, 36, 30), (62, 54, 42))
    for i, nm in enumerate(("YAĞIŞ", "HEYELAN", "SALGIN")):
        cx = 220 + i * 320
        T.tag(im, (cx, 920), nm, bg=(186, 48, 42), size=36)
    T.tag(im, (W / 2, 430), "FRANSIZ PROJESİ ÇÖKTÜ", bg=(186, 48, 42), size=36)
    return im

def sc_1904(t, a, b):
    im = K.bg((22, 34, 52), (14, 22, 36))
    Q.cball(im, 300, 1080, 108, "fr", look=0.4, t=t)
    Q.cball(im, 780, 1080, 118, "us", look=-0.4, t=t + 1)
    T.year_card(im, W / 2, 520, "1904", "ABD PROJEYİ DEVRALDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_mosquito(t, a, b):
    im = K.bg((24, 38, 34), (16, 26, 24)); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 140, 740, W / 2 + 140, 1020), fill=(52, 134, 92), outline=(186, 228, 174), width=8)
    d.line([(W / 2 - 110, 770), (W / 2 + 110, 990)], fill=(208, 44, 42), width=18)
    d.line([(W / 2 + 110, 770), (W / 2 - 110, 990)], fill=(208, 44, 42), width=18)
    T.tag(im, (W / 2, 430), "SARIHUMMA VE SITMA KONTROL ALTINDA", bg=(44, 146, 86), size=30)
    return im

def sc_locks(t, a, b):
    im = K.bg((138, 186, 222), (222, 212, 182)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.1, b - 0.1))
    d.rectangle((0, 1220, 360, H), fill=TEAL)
    d.rectangle((360, 1080, 720, H), fill=(44, 152, 182))
    d.rectangle((720, 960, W, H), fill=(56, 172, 202))
    Q.warship(im, 200 + u * 640, 1220 - u * 260, 190, flag_kind="us", t=t)
    T.tag(im, (W / 2, 430), "KİLİT SİSTEMİ: KADEMELİ YÜKSELİŞ", bg=US, size=32)
    return im

def sc_lake(t, a, b):
    def ex(im, P, t):
        Q.marker(im, P(PAN), a + 0.1, t, col=GOLD, r=18)
        T.tag(im, tuple(P(PAN) + (0, -68)), "GATUN YAPAY GÖLÜ", bg=TEAL, size=26)
        T.tag(im, (W / 2, 430), "ATLANTİK VE PASİFİK BAĞLANDI", bg=TEAL, size=34)
    return mp(t, [(a, -79.9, 9.1, 14), (b, -79.9, 9.1, 10)], ex)

def sc_1914(t, a, b):
    im = T.to_pil(T.sea_bg(114, top=(42, 128, 166), bot=(18, 64, 96), hz=880))
    Q.warship(im, 540, 1140, 240, flag_kind="us", t=t)
    T.year_card(im, W / 2, 500, "1914", "AĞUSTOS · KANAL AÇILDI", ease(prog(t, a + 0.1, a + 0.5)))
    return im

def sc_shortcut(t, a, b):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=114, ymax=H)
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = Q.globe_img(G, -72, -10, 500, W / 2, 1020, bg)
    Q.globe_route(im, OLD_R, 1.0, -72, -10, 500, W / 2, 1020, col=(186, 56, 52), w=10)
    Q.globe_route(im, NEW_R, u, -72, -10, 500, W / 2, 1020, col=(56, 212, 152), w=14)
    T.tag(im, (W / 2, 420), "BİNLERCE KİLOMETRE KISALAN ROTA", bg=(44, 146, 92), size=32)
    return im

def sc_end(t, a, b):
    im = K.bg((18, 32, 48), (30, 56, 78))
    K.big_text(im, (W / 2, 510), "PANAMA 1914", size=102, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "DÜNYA TİCARETİNİN AKIŞI DEĞİŞTİ", bg=US, size=32, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_fr), (2, sc_fail), (3, sc_1904), (4, sc_mosquito),
        (5, sc_locks), (6, sc_lake), (7, sc_1914), (8, sc_shortcut), (9, sc_end)]
heads = {0: ("1914", "Panama Kanalı", "OKYANUSLAR"), 3: ("1904", "ABD Devraldı", "STRATEJİ"),
         5: ("MÜHENDİSLİK", "Kilit Sistemi", "SU ASANSÖRÜ"), 8: ("SONUÇ", "Kısalan Rota", "TİCARET"),
         9: ("1914", "Panama", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 114), 0.14); m.bed(K.drone(dur, 72), 0.08)
    m.add(ep.s(7), K.hit(114, 200, 0.28), 0.18)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
