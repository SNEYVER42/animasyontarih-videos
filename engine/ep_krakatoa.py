"""Krakatoa 1883 — T1 sade harita + bilgi kartları. Kullanım: python3 ep_krakatoa.py words.json out.mp4 [--still t1,t2,..]"""
import json, math, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import tarih as T
from tarih import W, H, FPS, ease, eio, prog, fade, clamp

words = T.Words(json.load(open(sys.argv[1])))
OUT = sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")] if "--still" in sys.argv else None
DUR = 47.4

ROD, MAU, KRA = (63.42, -19.72), (57.55, -20.25), (105.42, -6.10)
def blob(c, rx, ry, n=18, seed=0):
    r = np.random.default_rng(seed)
    return [(c[0] + rx * math.cos(a) * (0.85 + 0.3 * r.random()), c[1] + ry * math.sin(a) * (0.85 + 0.3 * r.random())) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
MAP = T.Map(40, 125, -70, 40, 50, extra=[blob(ROD, 0.12, 0.06, seed=1), blob(MAU, 0.3, 0.35, seed=2), blob(KRA, 0.06, 0.05, seed=3)], seed=11)
VIG = T.vignette(None, 0.55)

# ---------- kamera: Hint Okyanusu ----------
CAMK = [(6.5, ROD[0], ROD[1], 12), (10.0, ROD[0] + 1, ROD[1] + 0.5, 20), (18.4, ROD[0] + 2.2, ROD[1] + 0.8, 24),
        (23.0, 85.0, -13.0, 62), (25.8, 85.0, -13.0, 62), (29.6, 85.0, -13.0, 62), (33.0, 85.5, -12.8, 63)]

def icon_badge(im, c, kind, a, cross_u):
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); x, y = c; R = 92
    d.ellipse((x - R, y - R, x + R, y + R), fill=(246, 238, 218, int(240 * a)), outline=T.INK + (int(255 * a),), width=5)
    col = T.INK + (int(255 * a),)
    if kind == "ship":
        d.polygon([(x - 58, y + 18), (x + 58, y + 18), (x + 40, y + 46), (x - 40, y + 46)], fill=col)
        d.line([(x, y + 18), (x, y - 58)], fill=col, width=6)
        d.polygon([(x + 4, y - 54), (x + 46, y + 8), (x + 4, y + 8)], fill=(200, 186, 150, int(255 * a)), outline=col)
        d.polygon([(x - 4, y - 44), (x - 40, y + 8), (x - 4, y + 8)], fill=(200, 186, 150, int(255 * a)), outline=col)
    else:
        d.rectangle((x - 56, y - 20, x + 56, y + 48), fill=col)
        for k in range(4): d.rectangle((x - 56 + k * 32, y - 42, x - 56 + k * 32 + 18, y - 20), fill=col)
        d.rectangle((x - 16, y + 12, x + 16, y + 48), fill=(246, 238, 218, int(255 * a)))
    im.alpha_composite(lay)
    if cross_u > 0:
        lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); u = ease(cross_u); k = 70
        d.line([(x - k, y - k), (x - k + 2 * k * u, y - k + 2 * k * u)], fill=T.RED + (255,), width=16)
        if u > 0.5: v = (u - 0.5) * 2; d.line([(x + k, y - k), (x + k - 2 * k * v, y - k + 2 * k * v)], fill=T.RED + (255,), width=16)
        im.alpha_composite(lay)

def swords(im, c, a):
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); x, y = c; col = (90, 80, 70, int(255 * a))
    for s in (1, -1):
        d.line([(x - 60 * s, y - 60), (x + 50 * s, y + 50)], fill=col, width=12)
        d.line([(x + 30 * s, y + 18), (x + 18 * s, y + 30)], fill=col, width=0)
        d.line([(x + 36 * s, y + 22), (x + 22 * s, y + 36)], fill=col, width=0)
        d.line([(x + 30 * s, y + 52), (x + 54 * s, y + 28)], fill=col, width=10)
    d.ellipse((x - 100, y - 100, x + 100, y + 100), outline=T.RED + (int(255 * a),), width=12)
    d.line([(x - 70, y + 70), (x + 70, y - 70)], fill=T.RED + (int(255 * a),), width=12)
    im.alpha_composite(lay)

def scene_map(t):
    cam = T.lerp_cam(MAP, CAMK, t)
    img = cam.render()
    pr, pk, pm = cam.p(ROD), cam.p(KRA), cam.p(MAU)
    # ses yayları (12.2-15.4): Krakatoa merkezli çemberler Rodrigues'ten geçer
    if 12.0 < t < 15.6:
        D = np.linalg.norm(pk - pr)
        for k in range(4):
            ph = ((t - 12.0) * 0.9 + k * 0.25) % 1.0
            r = D + 320 - ph * 640
            a = fade(t, 12.1, 15.5) * (1 - abs(ph - 0.5) * 1.6)
            if r > 0: T.circle(img, pk, r, (150, 60, 40), 5, a=max(0, a) * 0.7)
    # mesafe çizgisi
    if t >= 19.0:
        T.dashed(img, pr, pk, eio(prog(t, 19.0, 21.2)), T.RED, th=6)
    # ses yolculuğu noktası (29.6-32.6): Krakatoa -> Rodrigues
    if 29.8 <= t <= 33.2:
        u = eio(prog(t, 30.0, 32.4)); p = pk + (pr - pk) * u
        for j in range(6): T.circle(img, pk + (pr - pk) * clamp(u - j * 0.02), 14 - j * 2, (230, 120, 60), -1, a=0.8 - j * 0.12)
        T.circle(img, p, 18, (250, 200, 120), -1); T.circle(img, p, 30 + 6 * math.sin(t * 9), (230, 120, 60), 4, a=0.7)
    T.marker(img, pr, 7.0, t); T.marker(img, pk, 23.1, t)
    im = T.to_pil(img)
    span = math.exp(math.log(CAMK[0][3]))  # yalnız etiket boyutu için
    a_ocean = fade(t, 7.2, 25.6, 0.6)
    T.label(im, (W / 2, 330), "HİNT  OKYANUSU", 40, (70, 96, 110), "serif_i", a=a_ocean * 0.9, halo=(196, 212, 214))
    T.label(im, tuple(pr + (0, 70)), "RODRİGUES", 34, a=ease(prog(t, 7.6, 8.3)))
    if t > 9.5: T.label(im, tuple(pm + (70, -56)), "MAURİTİUS", 28, (90, 80, 70), a=ease(prog(t, 18.6, 19.6)) * 0.9)
    if t > 23.0:
        T.label(im, tuple(pk + (-110, -62)), "KRAKATOA", 38, T.RED, a=ease(prog(t, 23.3, 23.9)))
        T.label(im, tuple(cam.p((99.0, 2.5))), "BUGÜNKÜ ENDONEZYA", 26, (90, 80, 70), a=ease(prog(t, 21.8, 22.6)) * 0.9)
    # mesafe sayacı
    if t >= 19.2:
        mid = (pr + pk) / 2 + (0, 90); u = eio(prog(t, 19.0, 21.2))
        T.chip(im, tuple(mid), f"≈ {int(round(4800 * u / 100.0)) * 100:,} KM".replace(",", "."), a=ease(prog(t, 19.2, 19.6)) * (1 - ease(prog(t, 29.4, 29.8))), size=36)
    # savaş yok
    a_sw = fade(t, 9.9, 12.0, 0.3)
    if a_sw > 0:
        c = tuple(pr + (0, -300)); swords(im, c, a_sw); T.label(im, (c[0], c[1] + 150), "SAVAŞ YOK", 38, T.RED, a=a_sw)
    # gemi / kale ikonları
    if 15.4 < t < 18.6:
        icon_badge(im, (W / 2 - 170, 760), "ship", fade(t, 15.5, 18.5, 0.3), prog(t, 16.3, 16.8))
        icon_badge(im, (W / 2 + 170, 760), "castle", fade(t, 15.5, 18.5, 0.3), prog(t, 17.3, 17.8))
    # 4 saat saati
    a_c = fade(t, 30.0, 33.0, 0.3)
    if a_c > 0:
        cx, cy = W / 2 - 60, 560; T.card(im, (cx - 220, cy - 150, cx + 220, cy + 150), a_c)
        lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); al = int(255 * a_c)
        ox = cx - 95; d.ellipse((ox - 85, cy - 85, ox + 85, cy + 85), outline=(240, 226, 190, al), width=6)
        hours = 4 * eio(prog(t, 30.0, 32.4)); ang = math.radians(-90 + hours * 30); mang = math.radians(-90 + hours * 360)
        d.line([(ox, cy), (ox + 45 * math.cos(ang), cy + 45 * math.sin(ang))], fill=(240, 226, 190, al), width=8)
        d.line([(ox, cy), (ox + 68 * math.cos(mang), cy + 68 * math.sin(mang))], fill=T.GOLD + (al,), width=5)
        d.text((cx + 90, cy - 30), "≈ 4", font=T.font("sans_b", 92), fill=(246, 236, 210, al), anchor="mm")
        d.text((cx + 90, cy + 62), "SAAT", font=T.font("sans_b", 36), fill=T.GOLD + (al,), anchor="mm")
        im.alpha_composite(lay)
    T.chip(im, (W / 2, 190), "1883 · HİNT OKYANUSU", a=fade(t, 6.8, 25.4, 0.4))
    T.chip(im, (W / 2, 190), "SES YOLDA", a=fade(t, 29.8, 33.0, 0.3))
    return T.from_pil(im)

# ---------- defter ----------
PAPER = None
def paper():
    global PAPER
    if PAPER is None:
        p = np.zeros((H, W, 3), np.float32); p[:] = (236, 222, 190)
        p *= (0.9 + 0.12 * T.noise(H, W, 6, 3)[..., None]); p *= (0.93 + 0.08 * T.noise(H, W, 200, 4)[..., None])
        pil = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil)
        for y in range(520, 1500, 74): d.line([(90, y), (W - 70, y)], fill=(150, 170, 190), width=2)
        d.line([(170, 380), (170, 1560)], fill=(200, 120, 110), width=3)
        d.text((W / 2, 430), "RODRİGUES  ·  POLİS  KAYDI", font=T.font("sans_b", 34), fill=(110, 84, 60), anchor="mm")
        PAPER = np.array(pil)
    return PAPER
NOTE = "Doğudan ağır top sesleri geliyor."
def scene_book(t, final=False):
    img = paper().copy()
    # lamba ışığı
    yy, xx = np.mgrid[0:H:8, 0:W:8]
    g = np.exp(-(((xx - 300) / 700.0) ** 2 + ((yy - 500) / 800.0) ** 2))
    g = cv2.resize(g.astype(np.float32), (W, H))[..., None]
    img = np.clip(img * (0.72 + 0.4 * g), 0, 255).astype(np.uint8)
    im = T.to_pil(img); d = ImageDraw.Draw(im)
    d.text((200, 560), "27 Ağustos 1883", font=T.font("serif_i", 54), fill=(70, 50, 34))
    n = len(NOTE) if final else int(len(NOTE) * prog(t, 4.2, 6.3))
    f = T.font("serif_i", 74)
    line1, line2 = "Doğudan ağır top", "sesleri geliyor."
    s1 = NOTE[:n][:len(line1)]; s2 = NOTE[len(line1) + 1:n] if n > len(line1) + 1 else ""
    d.text((200, 690), s1, font=f, fill=(40, 34, 60)); d.text((200, 690 + 148), s2, font=f, fill=(40, 34, 60))
    if n > 0 and n < len(NOTE):  # kalem ucu
        x = 200 + f.getlength(s2 if s2 else s1); y = 690 + (148 if s2 else 0) + 70
        d.line([(x + 4, y - 6), (x + 60, y - 110)], fill=(60, 50, 40), width=6)
    if final:
        u = ease(prog(t, 41.6, 42.3))
        if u > 0:
            x0 = 200 + f.getlength("Doğudan ağır "); x1 = 200 + f.getlength("Doğudan ağır top")
            x2 = 200 + f.getlength("sesleri")
            d.line([(x0, 790), (x0 + (x1 - x0) * u, 790)], fill=T.RED, width=7)
            d.line([(200, 938), (200 + (x2 - 200) * u, 938)], fill=T.RED, width=7)
        u = prog(t, 44.6, 45.0)
        if u > 0:
            st = Image.new("RGBA", (860, 300)); sd = ImageDraw.Draw(st)
            sd.rounded_rectangle((10, 10, 850, 290), 26, outline=T.RED + (230,), width=12)
            sd.text((430, 105), "TARİHTE EN UZAKTAN", font=T.font("sans_b", 58), fill=T.RED + (230,), anchor="mm")
            sd.text((430, 200), "DUYULAN SES", font=T.font("sans_b", 74), fill=T.RED + (230,), anchor="mm")
            sc = 1.6 - 0.6 * ease(u); st = st.resize((int(860 * sc), int(300 * sc))).rotate(-8, expand=True, resample=Image.BICUBIC)
            a = np.array(st); a[..., 3] = (a[..., 3] * ease(u)).astype(np.uint8); st = Image.fromarray(a)
            im.alpha_composite(st, (int(W / 2 - st.width / 2), int(1200 - st.height / 2)))
    else:
        T.year_card(im, W / 2, 1250, "1883", "HİNT  OKYANUSU", fade(t, 0.2, 4.0, 0.4))
    return T.from_pil(im)

# ---------- yanardağ ----------
VOL = None
def volcano_bg():
    global VOL
    if VOL is None:
        h2, w2 = int(H * 1.12), int(W * 1.12)
        yy = np.linspace(0, 1, h2)[:, None, None]
        sky = (np.array((242, 196, 140)) * (1 - yy * 1.6) + np.array((196, 150, 120)) * yy * 1.6)
        img = np.zeros((h2, w2, 3), np.float32); img[:] = np.clip(sky, 0, 255)
        hz = int(h2 * 0.62); sea = np.zeros((h2 - hz, w2, 3), np.float32)
        sy = np.linspace(0, 1, h2 - hz)[:, None, None]; sea[:] = np.array((120, 150, 156)) * (1 - sy) + np.array((70, 100, 110)) * sy
        img[hz:] = sea
        pil = Image.fromarray(img.astype(np.uint8)); d = ImageDraw.Draw(pil)
        cx = w2 / 2; base = hz + 30
        d.polygon([(cx - 520, base), (cx - 180, base - 330), (cx - 60, base - 390), (cx + 70, base - 380), (cx + 200, base - 300), (cx + 560, base)], fill=(96, 104, 70))
        d.polygon([(cx - 180, base - 330), (cx - 60, base - 390), (cx + 70, base - 380), (cx + 30, base - 200), (cx - 120, base - 160)], fill=(84, 72, 58))
        d.polygon([(cx - 520, base), (cx - 300, base - 120), (cx - 100, base - 60), (cx + 100, base - 80), (cx + 560, base)], fill=(72, 86, 58))
        d.rectangle((0, base, w2, base + 8), fill=(214, 220, 206))
        for k in range(40):
            y = hz + 40 + k * 22; d.line([(cx - 900 + (k * 53) % 300, y), (cx - 700 + (k * 53) % 300, y)], fill=(150, 176, 180), width=2)
        VOL = np.array(pil)
    return VOL
PUFFS = [(np.random.default_rng(k).normal(0, 1, 2), 0.6 + np.random.default_rng(k + 99).random() * 0.8) for k in range(70)]
def scene_volcano(t):
    bg = volcano_bg(); s = 1.0 + 0.06 * prog(t, 25.4, 29.8)
    h2, w2 = bg.shape[:2]
    A = np.array([[1 / 1.12 * s, 0, W / 2 - w2 / 2 / 1.12 * s], [0, 1 / 1.12 * s, H / 2 - h2 / 2 / 1.12 * s + 120]])
    img = cv2.warpAffine(bg, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    top = A[1, 1] * (h2 * 0.62 + 30 - 390) + A[1, 2]; cx = W / 2
    u = prog(t, 28.6, 29.9)
    if t < 28.6:  # öncesi: ince duman
        for k in range(6):
            ph = ((t * 0.3 + k / 6) % 1)
            cv2.circle(img, (int(cx + 20 * math.sin(k + t)), int(top - ph * 260)), int(20 + 50 * ph), (120, 110, 104), -1, cv2.LINE_AA)
    else:
        lay = np.zeros_like(img); al = np.zeros(img.shape[:2], np.float32)
        for (o, sz) in PUFFS:
            r = (40 + 260 * u) * sz; y = top - (80 + 1100 * u) * (0.5 + 0.5 * abs(o[1])) ; x = cx + o[0] * 160 * (0.4 + u)
            cv2.circle(lay, (int(x), int(y)), int(r), (78, 70, 66), -1, cv2.LINE_AA); cv2.circle(al, (int(x), int(y)), int(r), 1.0, -1, cv2.LINE_AA)
            cv2.circle(lay, (int(x - r * 0.25), int(y - r * 0.3)), int(r * 0.62), (128, 116, 106), -1, cv2.LINE_AA)
        al = cv2.GaussianBlur(al, (0, 0), 6)[..., None]
        shade = cv2.GaussianBlur(lay, (0, 0), 6)
        img = img * (1 - al * 0.95) + shade * al * 0.95
        fl = max(0.0, 1 - (t - 28.7) / 0.5) if t >= 28.7 else 0
        img = img + fl * 160
        ring = (t - 28.7) * 900
        if 0 < ring < 1500: cv2.circle(img, (int(cx), int(top + 60)), int(ring), (250, 236, 210), 6, cv2.LINE_AA)
        glow = np.zeros(img.shape[:2], np.float32); cv2.circle(glow, (int(cx), int(top + 30)), int(90 + 60 * u), 1.0, -1, cv2.LINE_AA)
        glow = cv2.GaussianBlur(glow, (0, 0), 40)[..., None]; img = img + glow * np.array((255, 120, 40)) * 0.9
        img = img * (1 - 0.35 * u * (1 - np.linspace(0, 1, H)[:, None, None] * 0.5))  # kül gökyüzünü karartır
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = T.to_pil(img)
    T.chip(im, (W / 2, 190), "27 AĞUSTOS 1883 · KRAKATOA", a=fade(t, 25.6, 29.7, 0.3))
    return T.from_pil(im)

# ---------- globe ----------
GL = None
def scene_globe(t):
    global GL
    if GL is None: GL = T.Globe(12, seed=21)
    lon0 = 105 - 70 * eio(prog(t, 32.6, 40.6)); lat0 = 5
    R = 440; cx, cy = W / 2, 820
    passes = [(33.0, 35.0, 0, 180), (35.0, 36.8, 180, 0), (36.8, 38.6, 0, 180)]
    def rings(out, lat, lon):
        dd = T.ang_dist(lat, lon, KRA[1], KRA[0])
        for (a, b, r0, r1) in passes:
            if a <= t <= b + 0.3:
                r = r0 + (r1 - r0) * prog(t, a, b)
                g = np.exp(-((dd - r) / 2.2) ** 2)[..., None]
                out = out * (1 - g * 0.8) + np.array((214, 70, 50)) * g * 0.8
        k = np.exp(-(dd / 1.4) ** 2)[..., None]
        return out * (1 - k) + np.array((196, 52, 40)) * k
    x0, y0, g, msk = GL.render(lon0, lat0, R, cx, cy, rings)
    img = np.zeros((H, W, 3), np.float32); yy = np.linspace(0, 1, H)[:, None, None]
    img[:] = np.array((40, 44, 52)) * (1 - yy) + np.array((22, 24, 30)) * yy
    sub = img[y0:y0 + g.shape[0], x0:x0 + g.shape[1]]
    img[y0:y0 + g.shape[0], x0:x0 + g.shape[1]] = sub * (1 - msk) + g * msk
    halo = np.zeros((H, W), np.float32); cv2.circle(halo, (int(cx), int(cy)), R + 6, 1.0, 10, cv2.LINE_AA)
    halo = cv2.GaussianBlur(halo, (0, 0), 14)[..., None]; img = img + halo * np.array((120, 150, 170)) * 0.6
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = T.to_pil(img)
    k = sum(1 for (a, b, _, _) in passes if t >= a)
    T.chip(im, (W / 2, 190), "BASINÇ DALGASI", a=fade(t, 32.8, 40.8, 0.3))
    if k: T.label(im, (W / 2, 1330), f"{k}. TUR" + (" +" if k == 3 else ""), 52, (246, 236, 210), "sans_b", a=fade(t, 33.0, 37.9, 0.3), halo=(30, 30, 34))
    # barograf kartı
    a_b = fade(t, 37.7, 40.8, 0.35)
    if a_b > 0:
        T.card(im, (110, 1190, W - 110, 1440), a_b, bg=(240, 230, 206), border=T.INK)
        lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); al = int(255 * a_b)
        for gy in range(1230, 1420, 30): d.line([(140, gy), (W - 140, gy)], fill=(180, 160, 140, al), width=1)
        u = prog(t, 37.9, 40.2); pts = []
        for i in range(int(400 * u) + 1):
            x = 150 + i * (W - 300) / 400; y = 1315 + 6 * math.sin(i / 9)
            for c in (0.12, 0.35, 0.58, 0.8):
                y -= 70 * math.exp(-((i / 400 - c) / 0.012) ** 2) * (1 if c < 0.5 else 0.6)
            pts.append((x, y))
        if len(pts) > 1: d.line(pts, fill=T.RED + (al,), width=5)
        d.text((W / 2, 1218), "BAROMETRE  KAYDI", font=T.font("sans_b", 26), fill=T.INK + (al,), anchor="mm")
        im.alpha_composite(lay)
    return T.from_pil(im)

# ---------- kurgu ----------
SCENES = [(0.0, 6.6, lambda t: scene_book(t)), (6.6, 25.7, scene_map), (25.7, 29.7, scene_volcano),
          (29.7, 32.7, scene_map), (32.7, 40.7, scene_globe), (40.7, DUR, lambda t: scene_book(t, True))]
XF = 0.35
def frame(t):
    for i, (a, b, f) in enumerate(SCENES):
        if a <= t < b:
            img = f(t).astype(np.float32)
            if i > 0 and t < a + XF:
                u = ease((t - a) / XF); prev = SCENES[i - 1][2](t).astype(np.float32); img = prev * (1 - u) + img * u
            break
    img = img * VIG
    im = T.to_pil(np.clip(img, 0, 255).astype(np.uint8))
    T.caption(im, words.at(t))
    return T.from_pil(im)

def audio(path):
    n = int(DUR * T.SR); sig = T.lowpass(T.brown(n, 1), 500) * 0.10
    sw = np.sin(np.arange(n) / T.SR * 2 * math.pi * 0.1) * 0.5 + 0.5; sig *= (0.7 + 0.3 * sw)
    def add(t0, s, g):
        i = int(t0 * T.SR); j = min(n, i + len(s)); sig[i:j] += s[: j - i] * g
    for t0, g in ((4.6, 0.35), (12.4, 0.3), (13.7, 0.25), (14.9, 0.3)): add(t0, T.boom(2.5, int(t0 * 10)), g)
    add(28.7, T.boom(5.0, 7, 32), 0.9)
    wh = T.lowpass(np.random.default_rng(3).standard_normal(int(3 * T.SR)), 900) * np.hanning(int(3 * T.SR)) * 2.5; add(32.8, wh, 0.5)
    add(44.6, T.boom(1.2, 9, 70), 0.35)
    fi = np.minimum(1, np.arange(n) / (0.6 * T.SR)); fo = np.minimum(1, (n - np.arange(n)) / (1.2 * T.SR))
    T.write_audio(path, sig * fi * fo)

if __name__ == "__main__":
    if STILLS:
        ims = [cv2.resize(frame(t), (360, 640)) for t in STILLS]
        cols = 6; rows = [np.hstack(ims[i:i + cols] + [np.zeros_like(ims[0])] * (cols - len(ims[i:i + cols]))) for i in range(0, len(ims), cols)]
        cv2.imwrite(OUT, np.vstack(rows)[..., ::-1]); sys.exit()
    wav = OUT + ".wav"; audio(wav)
    vid = OUT + ".v.mp4"; p = T.encoder(vid)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 150 == 0: print(i, flush=True)
    p.stdin.close(); p.wait()
    os.system(f'ffmpeg -y -v error -i {vid} -i {wav} -c:v copy -c:a aac -b:a 160k -shortest {OUT} && rm {vid} {wav}')
