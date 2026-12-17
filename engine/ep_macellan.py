"""Macellan 1519-1522 — dönen renkli dünya küresi üzerinde rota, liman, Pasifik, Mactan, Victoria, 270 -> 18."""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw
import tarih as T, kit as K
from tarih import W, H, ease, prog, fade, clamp

ep = K.Ep("s48_macellan")
SPA = (190, 40, 40); GOLD = (214, 170, 82)
G = T.Globe(); G.m = T.color_map(-180, 180, -90, 90, 14, seed=8)
SPACE = np.clip(T.vgrad((8, 14, 36), (30, 44, 90)), 0, 255).astype(np.uint8)
_st = Image.fromarray(SPACE).convert("RGBA"); K.stars(_st, 1.0, 3, H); SPACE = np.array(_st.convert("RGB"))
# rota (batıya doğru kesintisiz boylam)
R = [(-6.3, 36.8), (-15.5, 28), (-30, 5), (-43, -23), (-56, -35), (-67.7, -49.3), (-70.5, -53.5), (-75, -52), (-80, -40), (-95, -25), (-120, -15),
     (-150, -5), (-180, 8), (-215.2, 13.4), (-236, 10.3), (-232.6, 0.7), (-236, -9), (-280, -25), (-320, -37), (-340, -35.5), (-350, -10), (-383.5, 15), (-366.3, 36.8)]
IDX = {"can": 1, "plata": 4, "sj": 5, "strait": 7, "pac": 8, "guam": 13, "mactan": 14, "tidore": 15, "cape": 19, "cv": 21, "end": 22}
def dense(pts, k=24):
    out = []
    for p, q in zip(pts, pts[1:]):
        for i in range(k): u = i / k; out.append((p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u))
    out.append(pts[-1]); return np.array(out)
RD = dense(R)
def rpos(f):  # f: rota indeksi (kesirli) -> lon,lat
    i = clamp(f, 0, len(R) - 1) * 24; j = int(min(i, len(RD) - 2)); u = i - j; return RD[j] * (1 - u) + RD[j + 1] * u

def proj(lon, lat, lon0, lat0, Rr, cx, cy):
    la, lo, la0 = np.radians(lat), np.radians(lon - lon0), math.radians(lat0)
    x = Rr * np.cos(la) * np.sin(lo); y = Rr * (math.cos(la0) * np.sin(la) - math.sin(la0) * np.cos(la) * np.cos(lo))
    vis = math.sin(la0) * np.sin(la) + math.cos(la0) * np.cos(la) * np.cos(lo)
    return np.stack([cx + x, cy - y], -1), vis

def globe(t, lon0, lat0, Rr=640, cy=1000, upto=0.0, extra=None, back=None):
    img = SPACE.copy().astype(np.float32); cx = W / 2
    x0, y0, out, edge = G.render(lon0, lat0, Rr, cx, cy)
    h, w = out.shape[:2]; reg = img[y0:y0 + h, x0:x0 + w]; img[y0:y0 + h, x0:x0 + w] = reg * (1 - edge) + out * edge
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = K.layer(); d = ImageDraw.Draw(lay)
    for (lo, la) in ((-6.3, 36.8), (125, 3)):
        pass
    if upto > 0:
        n = int(upto * 24) + 1; pts = np.vstack([RD[:n], [rpos(upto)]])
        P, V = proj(pts[:, 0], pts[:, 1], lon0, lat0, Rr, cx, cy)
        seg = []
        for p, v in zip(P, V):
            if v > 0.02: seg.append(tuple(p))
            elif seg:
                if len(seg) > 1: d.line(seg, fill=(250, 220, 120, 240), width=9, joint="curve")
                seg = []
        if len(seg) > 1:
            d.line(seg, fill=(30, 20, 10, 120), width=16, joint="curve"); d.line(seg, fill=(250, 214, 110, 250), width=9, joint="curve")
    im.alpha_composite(lay)
    def at(lo, la):
        p, v = proj(np.array([lo]), np.array([la]), lon0, lat0, Rr, cx, cy); return p[0], v[0] > 0.05
    if upto > 0:
        p, ok = at(*rpos(upto))
        if ok: K.ship_icon(im, p + (0, -6), 70, col=SPA, t=t)
    if extra: extra(im, at, t)
    return im

def follow(u, k=0.55): lo, la = rpos(u); return lo, la * k

# ---------- sahneler ----------
def sc_hook(t, a, b):
    im = K.sea_side(t, hz=900, sky=((20, 30, 60), (90, 70, 90)), water=((30, 60, 90), (8, 20, 40)), swell=1.4)
    K.stars(im, 0.6); K.moon(im, 820, 420, 60)
    T.galleon(im, 540 + (t - a) * 10, 1300, 860, flag=SPA, t=t, sail=(220, 210, 190))
    T.tag(im, (W / 2, 560), "1519 → 1522", bg=(30, 40, 70), size=48, a=ease(prog(t, a + 0.3, a + 0.8)))
    T.tag(im, (W / 2, 680), "KAPTAN DÖNEMEDİ", bg=(150, 30, 30), size=40, a=ease(prog(t, ep.at("dönüşü"), ep.at("dönüşü") + 0.4)))
    return im

NAMES = ["TRINIDAD", "SAN ANTONIO", "CONCEPCIÓN", "VICTORIA", "SANTIAGO"]
def sc_port(t, a, b):
    im = K.sea_side(t, hz=1060, sky=((150, 196, 226), (250, 226, 180)))
    lay = K.layer(); d = ImageDraw.Draw(lay)
    for i in range(12):  # Sevilla kıyısı
        x = i * 96; h = 80 + (i * 37) % 90
        d.rectangle((x, 1060 - h, x + 90, 1060), fill=[(236, 214, 170), (226, 190, 140), (246, 236, 210)][i % 3]); d.polygon([(x - 4, 1060 - h), (x + 45, 1060 - h - 34), (x + 94, 1060 - h)], fill=(180, 90, 60))
    d.rectangle((640, 860, 700, 1060), fill=(232, 210, 160)); d.polygon([(630, 860), (670, 790), (710, 860)], fill=(200, 160, 90))
    im.alpha_composite(lay)
    for k in range(5):
        x = 150 + k * 200 + (t - a) * 25; y = 1200 + (k % 2) * 170; u = ease(prog(t, a + 0.3 + k * 0.25, a + 0.8 + k * 0.25))
        T.galleon(im, x, y, 300 + (k % 2) * 60, flag=SPA, t=t + k, a=u)
        T.tag(im, (x, y + 70 + (k % 2) * 10), NAMES[k], bg=(40, 50, 80), size=20, a=u)
    T.tag(im, (W / 2, 560), "5 GEMİ", bg=SPA, size=52, a=ease(prog(t, ep.at("beş"), ep.at("beş") + 0.4)))
    T.tag(im, (W / 2, 680), "≈ 270 KİŞİ", bg=(40, 50, 80), size=40, a=ease(prog(t, ep.at("yaklaşık"), ep.at("yaklaşık") + 0.4)))
    return im

def sc_goal(t, a, b):
    u = ease(prog(t, a, b)) * 1.0
    def ex(im, at, t):
        T.tag(im, (W / 2, 470), "HEDEF: BAHARAT ADALARI", bg=(150, 90, 30), size=40, a=ease(prog(t, a + 0.3, a + 0.8)))
        T.tag(im, (W / 2, 1720), "BATIDAN GİDEREK", bg=SPA, size=36, a=ease(prog(t, ep.at("batıdan"), ep.at("batıdan") + 0.4)))
        p, ok = at(-6.3, 36.8)
        if ok: T.tag(im, tuple(p + (0, -60)), "İSPANYA", bg=SPA, size=26)
    return globe(t, -20 - 10 * u, 20, upto=u, extra=ex)

def sc_south(t, a, b):
    u = 1 + (IDX["sj"] - 1) * ease(prog(t, a, b - 0.3))
    def ex(im, at, t):
        tb, ti = ep.at("battı"), ep.at("isyan")
        p, ok = at(-58, -40)
        if ok and t > tb: T.tag(im, tuple(p + (-40, 120)), "SANTIAGO BATTI", bg=(60, 60, 70), size=26, a=ease(prog(t, tb, tb + 0.4)))
        p, ok = at(-67.7, -49.3)
        if ok and t > ti:
            T.tag(im, tuple(p + (60, -200)), "SAN ANTONIO: İSYAN, GERİ DÖNDÜ", bg=(150, 30, 30), size=24, a=ease(prog(t, ti, ti + 0.4)))
            q, ok2 = at(-40, -10)
            T.arrow(im, [p, q], ease(prog(t, ti, ti + 1.5)), col=(150, 30, 30), w=12)
    lo, la = follow(u); return globe(t, lo, la, upto=u, extra=ex)

def sc_strait(t, a, b):
    u = IDX["sj"] + (IDX["pac"] - IDX["sj"]) * ease(prog(t, a, b - 0.5))
    def ex(im, at, t):
        p, ok = at(-70.5, -53.5)
        if ok: T.tag(im, tuple(p + (0, 110)), "MACELLAN BOĞAZI", bg=(40, 50, 80), size=32, a=ease(prog(t, a + 0.5, a + 1.0)))
        p, ok = at(-90, -40)
        if ok and t > ep.at("okyanusa"): T.tag(im, tuple(p), "BÜYÜK OKYANUS", bg=(30, 90, 130), size=32, a=ease(prog(t, ep.at("okyanusa"), ep.at("okyanusa") + 0.4)))
    k = ease(prog(t, a, a + 2)); return globe(t, -70, -45, Rr=640 + 420 * k, cy=1000 - 160 * k, upto=u, extra=ex)

def sc_calm(t, a, b):
    im = K.sea_side(t, hz=820, sky=((150, 200, 236), (232, 240, 236)), water=((60, 150, 190), (20, 70, 120)), swell=0.3, speed=0.4)
    T.galleon(im, 540, 1260, 620, flag=SPA, t=t * 0.4)
    T.tag(im, (W / 2, 520), "PASİFİK = BARIŞÇIL", bg=(30, 110, 150), size=44, a=ease(prog(t, ep.at("pasifik"), ep.at("pasifik") + 0.4)))
    tg = ep.at("geçiş"); u = prog(t, tg, b - 0.3)
    if t > tg:
        lay = K.layer(); d = ImageDraw.Draw(lay); cx, cy = W / 2, 760
        d.rounded_rectangle((cx - 220, cy - 120, cx + 220, cy + 160), 20, fill=(246, 240, 226, 240)); d.rectangle((cx - 220, cy - 120, cx + 220, cy - 50), fill=(30, 110, 150, 255))
        d.text((cx, cy - 85), "DENİZDE", font=T.font("sans_b", 34), fill=(255, 255, 255), anchor="mm")
        d.text((cx, cy + 50), f"{int(1 + 2.4 * ease(u))}+ AY" if u > 0.6 else f"{int(1 + 2.4 * ease(u))}. AY", font=T.font("num", 110), fill=(40, 34, 30), anchor="mm")
        im.alpha_composite(lay)
    return im

def sc_hunger(t, a, b):
    im = K.bg((30, 26, 30), (70, 56, 46)); d = ImageDraw.Draw(im)
    lay = K.layer(); dl = ImageDraw.Draw(lay)  # fener ışığı
    for k in range(8): dl.ellipse((540 - 200 - k * 60, 760 - 200 - k * 60, 540 + 200 + k * 60, 760 + 200 + k * 60), fill=(255, 200, 120, 16))
    im.alpha_composite(lay)
    d.rectangle((0, 1180, W, H), fill=(80, 56, 36)); [d.line([(0, 1180 + k * 70), (W, 1180 + k * 70)], fill=(60, 40, 26), width=4) for k in range(10)]
    d.ellipse((470, 520, 610, 640), fill=(255, 220, 140)); d.line([(540, 400), (540, 520)], fill=(60, 50, 40), width=5)
    u = ease(prog(t, ep.at("birçoğu"), ep.at("birçoğu") + 1.5))
    K.people(d, 220, 1000, 20, cols=10, s=2.0, col=(200, 170, 130), gone=int(9 * u), gone_col=(80, 70, 66))
    T.tag(im, (W / 2, 1380), "DERİ KEMİRDİLER", bg=(120, 70, 40), size=42, a=ease(prog(t, ep.at("deri"), ep.at("deri") + 0.4)))
    T.tag(im, (W / 2, 1480), "HASTALIK: İSKORBÜT", bg=(150, 30, 30), size=34, a=ease(prog(t, ep.at("hastalıktan"), ep.at("hastalıktan") + 0.4)))
    return im

def sc_pacific(t, a, b):
    u = IDX["pac"] + (IDX["mactan"] - IDX["pac"]) * ease(prog(t, a - 0.5, b - 0.3))
    def ex(im, at, t):
        p, ok = at(124, 10.3)
        if ok: T.tag(im, tuple(p + (0, -80)), "FİLİPİNLER 1521", bg=(150, 90, 30), size=30, a=ease(prog(t, ep.at("filipinler"), ep.at("filipinler") + 0.4)))
    lo, la = follow(u, 0.3); return globe(t, lo, la, upto=u, extra=ex)

def sc_mactan(t, a, b):
    im = K.bg((250, 180, 110), (255, 226, 170)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1000, W, 1200), fill=(50, 150, 170)); d.polygon([(0, 1150), (W, 1080), (W, H), (0, H)], fill=(236, 210, 150))
    for x, h in ((120, 520), (300, 600), (900, 560)):  # palmiyeler
        d.line([(x, 1150), (x + 40, 1150 - h)], fill=(110, 80, 50), width=22)
        for k in range(6):
            ang = math.radians(200 + k * 28); d.line([(x + 40, 1150 - h), (x + 40 + math.cos(ang) * 170, 1150 - h - math.sin(ang) * -60 + math.sin(ang) * 80)], fill=(50, 130, 60), width=18)
    T.galleon(im, 760, 1010, 300, flag=SPA, t=t)
    for k in range(9):  # yerel savaşçılar
        x = 160 + k * 60 + (t - a) * 30; y = 1420 + (k % 3) * 40
        d.ellipse((x - 14, y - 70, x + 14, y - 42), fill=(120, 80, 50)); d.rectangle((x - 16, y - 42, x + 16, y + 10), fill=(170, 60, 40)); d.line([(x + 20, y - 90), (x + 20, y + 20)], fill=(90, 70, 50), width=5)
    T.tag(im, (W / 2, 520), "MACTAN ADASI", bg=(150, 90, 30), size=44, a=ease(prog(t, a + 0.3, a + 0.8)))
    T.tag(im, (W / 2, 640), "LAPULAPU", bg=(60, 40, 30), size=36, a=ease(prog(t, ep.at("lapulapu"), ep.at("lapulapu") + 0.4)))
    T.tag(im, (W / 2, 760), "MACELLAN ÖLDÜ", bg=(20, 20, 24), size=40, a=ease(prog(t, ep.at("öldü", ep.s(9)), ep.at("öldü", ep.s(9)) + 0.4)))
    return im

def sc_lost(t, a, b):
    im = K.sea_side(t, hz=900, sky=((200, 120, 90), (246, 200, 150)))
    tb = ep.at("yakıldı"); tc = ep.at("ele", ep.s(10))
    T.galleon(im, 300, 1240, 520, flag=SPA, t=t, sail=(80, 60, 50) if t > tb else (236, 222, 186))
    if t > tb:
        lay = K.layer(); d = ImageDraw.Draw(lay)
        for k in range(6): K.fire(d, 170 + k * 55, 1180 - (k % 2) * 60, 1.4, t, seed=k, a=ease(prog(t, tb, tb + 0.6)))
        im.alpha_composite(lay); K.smoke(im, [(300, 1000)], t, tb, col=(70, 60, 56), seed=3)
    T.galleon(im, 800, 1300, 520, flag=(40, 90, 50) if t > tc else SPA, t=t)
    T.tag(im, (300, 1460), "CONCEPCIÓN: YAKILDI", bg=(150, 30, 30), size=26, a=ease(prog(t, tb, tb + 0.4)))
    T.tag(im, (800, 1500), "TRINIDAD: ELE GEÇİRİLDİ", bg=(40, 90, 50), size=26, a=ease(prog(t, tc, tc + 0.4)))
    return im

def sc_victoria(t, a, b):
    im = K.sea_side(t, hz=880, sky=((90, 150, 210), (240, 220, 180)), swell=1.2)
    T.galleon(im, 540, 1300, 960, flag=SPA, t=t)
    K.big_text(im, (W / 2, 600), "VICTORIA", size=120, a=ease(prog(t, ep.at("victoria"), ep.at("victoria") + 0.4)))
    T.tag(im, (W / 2, 520), "TEK GEMİ", bg=SPA, size=40, a=ease(prog(t, ep.at("tek"), ep.at("tek") + 0.4)))
    return im

def sc_home(t, a, b):
    u = IDX["mactan"] + (IDX["end"] - IDX["mactan"]) * ease(prog(t, a, b - 0.5))
    def ex(im, at, t):
        T.tag(im, (W / 2, 470), "KOMUTAN: ELCANO", bg=SPA, size=40, a=ease(prog(t, ep.at("juan"), ep.at("juan") + 0.4)))
        p, ok = at(20, -35)
        if ok and t > ep.at("afrika"): T.tag(im, tuple(p + (0, 70)), "ÜMİT BURNU", bg=(150, 90, 30), size=28, a=ease(prog(t, ep.at("afrika"), ep.at("afrika") + 0.4)))
        p, ok = at(-6.3, 36.8)
        if ok and t > ep.s(13): T.tag(im, tuple(p + (0, -70)), "EYLÜL 1522", bg=SPA, size=32, a=ease(prog(t, ep.s(13), ep.s(13) + 0.4)))
    lo, la = follow(u, 0.4); return globe(t, lo, la, upto=u, extra=ex)

def sc_count(t, a, b):
    im = K.bg((244, 236, 218), (210, 196, 170)); d = ImageDraw.Draw(im)
    u = ease(prog(t, a + 0.2, a + 1.0)); v = ease(prog(t, ep.at("dönen"), ep.at("dönen") + 1.2))
    lay = K.layer(); dl = ImageDraw.Draw(lay)
    K.people(dl, 70, 560, 270, cols=30, s=0.95, col=(170, 160, 150) if v else (60, 70, 110), a=int(255 * u))
    if v: K.people(dl, 70, 560, 18, cols=30, s=0.95, col=SPA, a=int(255 * v))
    im.alpha_composite(lay)
    d.text((W / 2, 1180), "270", font=T.font("num", 150), fill=(60, 70, 110, int(255 * u)), anchor="mm")
    d.text((W / 2, 1290), "YOLA ÇIKTI", font=T.font("sans_b", 40), fill=(60, 70, 110, int(255 * u)), anchor="mm")
    if v:
        d.text((W / 2, 1420), "18", font=T.font("num", 170), fill=SPA + (int(255 * v),), anchor="mm")
        d.text((W / 2, 1530), "DÖNDÜ", font=T.font("sans_b", 40), fill=SPA + (int(255 * v),), anchor="mm")
    return im

def sc_end(t, a, b):
    def ex(im, at, t):
        K.big_text(im, (W / 2, 470), "18 KİŞİ", size=110, a=ease(prog(t, ep.at("on", ep.s(16)), ep.at("on", ep.s(16)) + 0.4)))
    return globe(t, -6 - 90 * prog(t, a, b + 2), 15, upto=len(R) - 1, extra=ex)

cuts = [(0, sc_hook), (1, sc_port), (2, sc_goal), (3, sc_south), (4, sc_strait), (5, sc_calm), (7, sc_hunger), (8, sc_pacific), (9, sc_mactan),
        (10, sc_lost), (11, sc_victoria), (12, sc_home), (14, sc_count), (16, sc_end)]
heads = {0: ("1519", "Macellan", "DÜNYA TURU"), 1: ("EYLÜL 1519", "Yola çıkış", "İSPANYA"), 3: ("1520", "Güney Amerika", "ATLANTİK"),
         4: ("1520", "Boğaz", "GÜNEY AMERİKA"), 5: ("1520-1521", "Pasifik", "OKYANUS"), 8: ("1521", "Filipinler", "ASYA"), 9: ("NİSAN 1521", "Mactan", "FİLİPİNLER"),
         10: ("1521", "Kayıplar", ""), 11: ("1521", "Victoria", ""), 12: ("1521-1522", "Dönüş", "ELCANO"), 14: ("1519-1522", "Bilanço", ""), 16: ("1522", "İlk dünya turu", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.sea(dur, 11), 0.3); m.bed(K.wind(dur, 12, 400), 0.12)
    m.add(ep.s(7), K.drone(ep.e(7) - ep.s(7) + 1, 49), 0.18)
    for k in range(4): m.add(ep.at("çatışırken") + k * 0.4, K.hit(k, 160), 0.2)
    m.add(ep.s(15), K.bell(392, 3), 0.18); m.add(ep.s(16) + 2, K.bell(523, 3), 0.15)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
