"""Nusret 1915 — T2 kabartmalı harita, filolar, mayınlar. python3 ep_nusret.py words.json out.mp4 [--still ...]"""
import json, math, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw
import tarih as T
from tarih import W, H, FPS, ease, eio, prog, fade, clamp

words = T.Words(json.load(open(sys.argv[1])))
OUT = sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")] if "--still" in sys.argv else None
DUR = 52.6

# Boğaz (şematik, yaklaşık kıyılar)
EUROPE = [(26.17, 40.04), (26.21, 40.055), (26.27, 40.08), (26.33, 40.12), (26.38, 40.15), (26.37, 40.19), (26.41, 40.23), (26.50, 40.30),
          (26.62, 40.37), (26.72, 40.44), (26.80, 40.50), (26.86, 40.70), (25.90, 40.70), (26.05, 40.50), (26.22, 40.36), (26.26, 40.30),
          (26.28, 40.23), (26.22, 40.15), (26.17, 40.08)]
ASIA = [(26.15, 39.99), (26.21, 40.005), (26.26, 40.012), (26.30, 40.02), (26.335, 40.045), (26.355, 40.075), (26.37, 40.105), (26.40, 40.14),
        (26.415, 40.16), (26.42, 40.19), (26.45, 40.22), (26.55, 40.28), (26.68, 40.36), (26.85, 40.45), (27.0, 40.42), (27.0, 39.75),
        (26.0, 39.75), (26.08, 39.90), (26.12, 39.97)]
def chaikin(p, k=3):
    for _ in range(k):
        q = []
        for a, b in zip(p, p[1:] + p[:1]): q += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        p = q
    return p
EUROPE, ASIA = chaikin(EUROPE), chaikin(ASIA)
KX = math.cos(math.radians(40.15))
MAP = T.Map(25.9, 26.95, 39.8, 40.62, 3400, extra=[EUROPE, ASIA], seed=31, grid=0, world=False, kx=KX, relief=True,
            land=(196, 112, 88), sea=(118, 168, 178))
NIGHT = None

# mayın hattı: Erenköy Koyu, Anadolu kıyısına paralel
MINE_A, MINE_B = np.array((26.268, 40.032)), np.array((26.342, 40.088))
MINES = [MINE_A + (MINE_B - MINE_A) * (i / 25) for i in range(26)]
OLD_LINES = [((26.30, 40.13), (26.36, 40.105)), ((26.335, 40.15), (26.385, 40.13)), ((26.36, 40.17), (26.405, 40.155))]
NUSRET_PATH = [(26.415, 40.175), (26.385, 40.12), (26.355, 40.09), MINE_B, MINE_A, (26.25, 40.025)]

def is_sea(p):
    x, y = MAP.xy(p); x = int(np.clip(x, 0, MAP.w - 1)); y = int(np.clip(y, 0, MAP.h - 1)); return MAP.mask[y, x] < 100
def snap(p, sea=True, margin=0.014):
    """Noktayı en yakın deniz (veya kara) noktasına taşı; kıyıdan biraz içeri."""
    p = np.array(p, float)
    def ok(q): return all(is_sea(q + d) == sea for d in ((0, 0), (margin, 0), (-margin, 0), (0, margin), (0, -margin)))
    if ok(p): return p
    for r in np.arange(0.002, 0.08, 0.002):
        for a in np.linspace(0, 2 * math.pi, 24, endpoint=False):
            q = p + (math.cos(a) * r, math.sin(a) * r)
            if ok(q): return q
    return p

def path_at(path, u):
    pts = [np.array(p, float) for p in path]; L = [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])]; tot = sum(L); d = clamp(u) * tot
    for a, b, l in zip(pts, pts[1:], L):
        if d <= l: return a + (b - a) * (d / l), (b - a) / l
        d -= l
    return pts[-1], (pts[-1] - pts[-2]) / L[-1]

CAMK = [(0.0, 26.32, 40.18, 0.80), (5.6, 26.32, 40.16, 0.72), (8.9, 26.36, 40.13, 0.42), (12.8, 26.33, 40.08, 0.30),
        (18.8, 26.32, 40.08, 0.32), (23.9, 26.31, 40.09, 0.40), (26.2, 26.27, 40.07, 0.55), (32.0, 26.29, 40.07, 0.40),
        (39.3, 26.29, 40.08, 0.42), (43.0, 26.30, 40.13, 0.70), (52.6, 26.31, 40.10, 0.50)]

def ship(img, c, ang, L, col=(96, 100, 108), a=1.0, tilt=0.0):
    """Üstten görünüş zırhlı: sivri gövde + taretler."""
    if a <= 0: return
    ca, sa = math.cos(ang), math.sin(ang); f = np.array((ca, sa)); n = np.array((-sa, ca)); c = np.array(c, float)
    hull = [c + f * L * 0.5, c + f * L * 0.25 + n * L * 0.13, c - f * L * 0.45 + n * L * 0.11, c - f * L * 0.5, c - f * L * 0.45 - n * L * 0.11, c + f * L * 0.25 - n * L * 0.13]
    o = img.copy() if a < 1 else img
    cv2.fillPoly(o, [np.array([T.P(p) for p in hull], np.int32)], tuple(int(v * (1 - tilt * 0.4)) for v in col), cv2.LINE_AA, 4)
    cv2.polylines(o, [np.array([T.P(p) for p in hull], np.int32)], True, (40, 40, 44), 2 * T.S // 8 or 1, cv2.LINE_AA, 4)
    for k in (0.28, -0.3): T.circle(o, c + f * L * k, L * 0.06, (60, 62, 68), -1)
    T.line(o, [c + f * L * 0.05, c - f * L * 0.1], (50, 50, 54), max(2, L * 0.05))
    T.line(o, [c + f * L * 0.42, c + f * L * 0.18], (220, 220, 214), max(2, L * 0.025))
    if a < 1: cv2.addWeighted(o, a, img, 1 - a, 0, img)

def boom(img, c, t, t0, R=90):
    u = (t - t0) / 1.2
    if not 0 <= u <= 1.6: return
    if u < 0.35: T.circle(img, c, R * (0.3 + u * 2), (255, 220, 140), -1, a=1 - u / 0.35 * 0.6)
    for k in range(7):
        ang = k * 0.9 + 0.3; r = R * (0.4 + 0.9 * min(u, 1))
        T.circle(img, np.array(c) + (math.cos(ang) * r * 0.5, math.sin(ang) * r * 0.5 - u * 40), R * 0.45 * (0.6 + u * 0.6), (70, 68, 66), -1, a=0.75 * (1 - u / 1.6))
    T.circle(img, c, R * 1.5 * u, (240, 240, 230), 4, a=max(0, 0.8 - u))

def mine_icon(img, c, a, r=9):
    if a <= 0: return
    T.circle(img, c, r + 3, (240, 230, 210), -1); T.circle(img, c, r, (30, 28, 26), -1)
    for k in range(6):
        ang = k * math.pi / 3; T.line(img, [c + np.array((math.cos(ang), math.sin(ang))) * r, c + np.array((math.cos(ang), math.sin(ang))) * (r + 5)], (30, 28, 26), 3)

ALLIED = [  # (ad, sıra, dönüş noktası, batış zamanı)
    ("BOUVET", 0, (26.284, 40.044), 33.5), ("IRRESISTIBLE", 1, (26.312, 40.066), 35.5), ("OCEAN", 2, (26.336, 40.084), 36.6),
    ("INFLEXIBLE", 3, (26.258, 40.070), None), (None, 4, (26.236, 40.046), None), (None, 5, (26.215, 40.036), None)]
MIDS = [np.array(snap(m, margin=0.022)) for m in [(26.20, 40.025), (26.218, 40.041), (26.236, 40.057), (26.20, 40.06), (26.19, 40.035), (26.175, 40.025)]]
def allied_raw(k, t, turn):
    start = np.array((26.13 - k * 0.03, 39.985 - k * 0.012)); mid = MIDS[k]
    u1 = eio(prog(t, 26.2, 29.5)); u2 = eio(prog(t, 29.3, 32.3))
    if t < 29.3: p = start + (mid - start) * u1; d = mid - start
    else: p = mid + (np.array(turn) - mid) * u2; d = np.array(turn) - mid
    ur = eio(prog(t, 41.0, 45.5))
    if ur > 0: back = np.array((26.10, 39.98)); d = back - p; p = p + (back - p) * ur
    return snap(p, margin=0.022)

def smooth_track(fn, t0, t1, sig=8):
    # konumları önceden hesapla, zamanda yumuşat: titreme/zıplama olmasın
    ts = np.arange(t0, t1 + 1e-6, 1 / FPS); P = np.array([fn(t) for t in ts], float)
    k = np.exp(-0.5 * (np.arange(-3 * sig, 3 * sig + 1) / sig) ** 2); k /= k.sum()
    pad = np.pad(P, ((3 * sig, 3 * sig), (0, 0)), mode="edge")
    S = np.stack([np.convolve(pad[:, i], k, "valid") for i in range(2)], 1)
    V = np.gradient(S, axis=0); A = np.zeros(len(S)); last = None
    for i, v in enumerate(V):
        if np.hypot(v[0] * KX, v[1]) > 1e-6: last = math.atan2(-v[1], v[0] * KX)
        A[i] = last if last is not None else 0.0
    if A[0] == 0.0 and last is not None:
        first = next(a for a in A if a != 0.0); A[:np.argmax(A != 0.0)] = first
    A = np.unwrap(A); pa = np.pad(A, (3 * sig, 3 * sig), mode="edge"); A = np.convolve(pa, k, "valid")
    return ts, S, A

TRACKS = {}
OPEN0 = [snap((25.97 + k * 0.03, 39.95 + k * 0.006)) for k in range(6)]  # bir kez
def allied_pos(k, t, turn):
    if k not in TRACKS: TRACKS[k] = smooth_track(lambda tt: allied_raw(k, tt, turn), 25.5, 46.5)
    ts, S, A = TRACKS[k]; i = int(np.clip(round((t - ts[0]) * FPS), 0, len(ts) - 1)); return S[i], A[i]
NUS = None
def nusret_pos(t):
    global NUS
    if NUS is None: NUS = smooth_track(lambda tt: snap(path_at(NUSRET_PATH, prog(tt, 9.0, 18.7))[0]), 8.5, 19.5, sig=6)
    ts, S, A = NUS; i = int(np.clip(round((t - ts[0]) * FPS), 0, len(ts) - 1)); return S[i], A[i], i

def scene_map(t):
    cam = T.lerp_cam(MAP, CAMK, t); img = cam.render(); px = W / cam.m.ppd / 1  # noqa
    ppd_out = cam.A[0, 0] * MAP.ppd  # derece başına çıktı pikseli (enlem)
    night = 1 - ease(prog(t, 23.0, 24.6)) if t > 5.5 else 0.15
    if night > 0:
        f = img.astype(np.float32); f = f * (1 - 0.55 * night) + np.array((20, 34, 60)) * 0.35 * night; img = np.clip(f, 0, 255).astype(np.uint8)
    # eski dik mayın hatları
    a_old = fade(t, 19.1, 24.0, 0.4) + (fade(t, 0.0, 5.6, 0.4) * 0.6)
    for (p, q) in OLD_LINES:
        if a_old > 0:
            T.dashed(img, cam.p(p), cam.p(q), 1, (60, 60, 64), th=4, dash=14, gap=8)
    # Nusret
    if 8.9 <= t <= 19.0:
        pos, ang, i0 = nusret_pos(t); q = cam.p(pos)
        for j in range(1, 12):
            pp = NUS[1][max(0, i0 - j * 3)]; T.circle(img, cam.p(pp), 4 + j * 0.6, (220, 230, 232), -1, a=0.35 - j * 0.028)
        ship(img, q, ang, max(90, ppd_out * 0.035), col=(40, 44, 50), a=fade(t, 8.9, 19.0, 0.3))
    # mayınlar
    n_drop = int(26 * prog(t, 16.9, 18.7)) if t < 19 else 26
    glow = fade(t, 3.9, 5.7, 0.3) + ease(prog(t, 20.5, 21.3)) * (1 - ease(prog(t, 23.5, 24.5))) + ease(prog(t, 46.2, 47.0))
    if glow > 0:
        T.line(img, [cam.p(MINE_A), cam.p(MINE_B)], (255, 90, 60), 10, a=min(1, glow) * (0.6 + 0.3 * math.sin(t * 6)))
    mr = max(9, min(16, ppd_out * 0.003))
    for i, m in enumerate(MINES):
        a = 1.0 if (t >= 19 or i < n_drop) else 0
        if t < 16.5: a = 0
        mine_icon(img, cam.p(m), a, r=mr)
    # müttefik filo
    if 0 <= t <= 5.6:
        for k in range(6):
            p = cam.p(OPEN0[k] + (0, 0.02 * eio(prog(t, 0, 5.6)))); ship(img, p, math.radians(-35), 80, a=fade(t, 0, 5.6, 0.4))
    if 26.0 <= t <= 46.0:
        for (nm, k, turn, sink) in ALLIED:
            p, ang = allied_pos(k, t, turn); q = cam.p(p); L = max(110, ppd_out * 0.045); a = fade(t, 26.0, 46.0, 0.4)
            if sink and t > sink:
                s = prog(t, sink + 0.3, sink + 2.4); a *= 1 - s
                ship(img, q + (0, s * 10), ang + s * 0.5, L * (1 - 0.3 * s), col=(120, 70, 60), a=a, tilt=s)
                if s < 1:
                    for j in range(5): T.circle(img, q + (math.sin(j * 2 + t * 3) * 20, -j * 12 - (t - sink) * 20), 6 + j * 3, (230, 238, 240), 2, a=(1 - s) * 0.6)
            else:
                ship(img, q, ang, L, a=a)
            if sink: boom(img, q, t, sink, 150)
            if nm == "INFLEXIBLE": boom(img, q, t, 37.4, 120)
    # kıyı topçusu
    BAT = [snap(b, sea=False, margin=0.006) for b in [(26.36, 40.10), (26.40, 40.14), (26.36, 40.165), (26.33, 40.13), (26.22, 40.05)]]
    if 39.2 < t < 43.5:
        for i, b in enumerate(BAT):
            q = cam.p(b); ph = ((t - 39.3) * 1.3 + i * 0.37) % 1
            T.circle(img, q, 14, (40, 34, 30), -1, a=fade(t, 39.3, 43.4, 0.3))
            if ph < 0.15: T.circle(img, q, 26, (255, 210, 120), -1, a=1 - ph / 0.15)
            tgt, _ = allied_pos(i % 6, t, ALLIED[i % 6][2]); tq = cam.p(tgt); u = (ph * 1.5)
            if u < 1:
                pt = q + (tq - q) * u + (0, -80 * math.sin(math.pi * u)); T.circle(img, pt, 6, (250, 220, 160), -1)
    im = T.to_pil(img)
    # etiketler
    if t < 26 or t > 42.8:
        T.label(im, tuple(cam.p((26.30, 40.40))), "GELİBOLU YARIMADASI", 30, (250, 236, 220), "sans_b", a=0.85, halo=(120, 60, 46))
        T.label(im, tuple(cam.p((26.62, 40.05))), "ANADOLU", 34, (250, 236, 220), "sans_b", a=0.85, halo=(120, 60, 46))
        T.label(im, tuple(cam.p((26.03, 40.00))), "EGE  DENİZİ", 34, (225, 240, 244), "serif_i", a=0.8, halo=(70, 120, 130))
    if 12.8 < t < 26:
        T.label(im, tuple(cam.p((26.285, 40.005))), "ERENKÖY KOYU", 34, (255, 244, 220), "sans_b", a=ease(prog(t, 13.4, 14.2)), halo=(60, 70, 90))
    if 8.9 < t < 19.0:
        pos = nusret_pos(t)[0]; T.label(im, tuple(cam.p(pos) + (0, -50)), "NUSRET", 32, (255, 230, 120), "sans_b", a=fade(t, 9.0, 19.0, 0.3), halo=(20, 20, 30))
    if 16.9 < t < 19.6 or 46 < t:
        T.chip(im, (W / 2, 1420), f"{max(1, int(26 * prog(t, 16.9, 18.7))) if t < 20 else 26} MAYIN", a=fade(t, 16.9, 19.6, 0.3) + ease(prog(t, 46.4, 47.0)), size=40)
    a_d = fade(t, 19.2, 21.4, 0.3); a_p = fade(t, 20.6, 23.9, 0.3)
    if a_d > 0: T.label(im, tuple(cam.p((26.39, 40.16)) + (0, -60)), "ESKİ HATLAR: DİK", 30, (240, 236, 230), "sans_b", a=a_d, halo=(40, 40, 50))
    if a_p > 0: T.label(im, tuple(cam.p((MINE_A + MINE_B) / 2) + (40, 70)), "YENİ HAT: SAHİLE PARALEL", 32, (255, 120, 90), "sans_b", a=a_p, halo=(30, 30, 40))
    if 21.5 < t < 23.9: T.chip(im, (W / 2, 1290), "DÜŞMAN HABERSİZ", a=fade(t, 21.5, 23.9, 0.3), size=36)
    for (nm, k, turn, sink) in ALLIED:
        if nm and 32.3 < t < 39.4 and (sink is None or t > sink - 0.2):
            p, _ = allied_pos(k, t, turn)
            T.label(im, tuple(cam.p(p) + {"BOUVET": (-150, 40), "IRRESISTIBLE": (60, 110), "OCEAN": (160, -30), "INFLEXIBLE": (-90, -90)}[nm]), nm, 32, (255, 255, 255), "sans_b", a=fade(t, (sink or 37.3) - 0.2, 39.4, 0.3), halo=(150, 40, 30) if sink else (60, 60, 70))
    if 42.9 < t < 46.2: T.chip(im, (W / 2, 1290), "BOĞAZ DENİZDEN GEÇİLEMEDİ", a=fade(t, 42.9, 46.2, 0.3), size=34)
    # yuvarlak vinyet: Bouvet batıyor (yandan)
    a_v = 0  # vinyet artık ayrı batış sahnesinde
    if a_v > 0:
        R = 230; cx, cy = W / 2, 520
        vin = np.zeros((2 * R, 2 * R, 3), np.uint8); yy = np.linspace(0, 1, 2 * R)[:, None, None]
        vin[:] = np.clip(np.array((206, 196, 176)) * (1 - yy) + np.array((180, 170, 150)) * yy, 0, 255)
        sea_y = int(R * 1.15); vin[sea_y:] = (88, 120, 128)
        s = prog(t, 33.6, 35.3); tilt = s * 0.6; sink = s * 140
        hull = np.array([(-150, 0), (150, 0), (120, 40), (-130, 40)], float); sup = np.array([(-60, -50), (40, -50), (40, 0), (-60, 0)], float)
        rot = np.array([[math.cos(tilt), -math.sin(tilt)], [math.sin(tilt), math.cos(tilt)]])
        for poly, col in ((hull, (60, 60, 66)), (sup, (90, 90, 96))):
            pts = (poly @ rot.T) + (R, sea_y - 20 + sink); cv2.fillPoly(vin, [np.round(pts * 16).astype(np.int32)], col, cv2.LINE_AA, 4)
        cv2.rectangle(vin, (0, sea_y), (2 * R, 2 * R), (88, 120, 128), -1)
        for k in range(5): cv2.circle(vin, (int(R + 40 * math.sin(k * 2.1)), int(sea_y - 30 - k * 40 - s * 60)), 30 + k * 10, (80, 76, 72), -1, cv2.LINE_AA)
        msk = Image.new("L", (2 * R, 2 * R)); ImageDraw.Draw(msk).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=int(255 * a_v))
        ring = Image.new("RGBA", im.size); ImageDraw.Draw(ring).ellipse((cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8), fill=(244, 236, 214, int(255 * a_v)))
        im.alpha_composite(ring); im.paste(Image.fromarray(vin), (int(cx - R), int(cy - R)), msk)
        T.label(im, (cx, cy + R + 50), "BOUVET", 40, (255, 255, 255), "sans_b", a=a_v, halo=(150, 40, 30))
    # kartlar
    T.chip(im, (W / 2, 190), "ÇANAKKALE BOĞAZI", a=fade(t, 0.2, 52.6, 0.4))
    return T.from_pil(im)


# ---------- yandan görünüş sahneleri ----------
def side_bg(day=True, seed=0):
    yy = np.linspace(0, 1, H)[:, None, None]
    if day: sky = np.array((214, 206, 188)) * (1 - yy) + np.array((176, 170, 160)) * yy
    else: sky = np.array((28, 36, 58)) * (1 - yy) + np.array((54, 62, 84)) * yy
    img = np.zeros((H, W, 3), np.float32); img[:] = sky
    hz = 1080; sy = np.linspace(0, 1, H - hz)[:, None, None]
    img[hz:] = (np.array((96, 128, 134)) * (1 - sy) + np.array((52, 78, 88)) * sy) if day else (np.array((30, 44, 62)) * (1 - sy) + np.array((14, 22, 34)) * sy)
    r = np.random.default_rng(seed); pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil)
    for _ in range(140):
        x, y = r.integers(0, W), r.integers(hz + 10, H); w = r.integers(20, 90)
        d.line([(x, y), (x + w, y)], fill=(150, 176, 180) if day else (60, 80, 104), width=2)
    if not day:
        d.ellipse((760, 240, 880, 360), fill=(236, 230, 206))
        for _ in range(60): x, y = r.integers(0, W), r.integers(0, 900); d.point((x, y), fill=(220, 220, 230))
    return np.array(pil)
BG_DAY, BG_NIGHT = side_bg(True, 1), side_bg(False, 2)

def side_ship(im, x, y, Lpx, kind="battleship", tilt=0.0, sink=0.0, col=(70, 72, 80), a=1.0, smoke=True, t=0.0):
    """Yandan zırhlı/mayın gemisi profili; tilt radyan, sink piksel."""
    s = Lpx / 700.0
    if kind == "battleship":
        hull = [(-350, 0), (350, 0), (330, 60), (-320, 60), (-345, 25)]
        sup = [(-120, -70), (90, -70), (110, 0), (-140, 0)]
        tops = [(-40, -150), (10, -150), (20, -70), (-50, -70)]
        funnels = [(-20, -70, 28, 120), (50, -70, 28, 105)]
        turrets = [(-250, -30, 90, 30), (200, -30, 90, 30)]
        guns = [((-250, -18), (-340, -26)), ((240, -18), (330, -26))]
        masts = [(-60, -70, -60, -260), (130, -70, 130, -220)]
    else:  # mayın gemisi: küçük, alçak
        hull = [(-300, 0), (300, 0), (280, 55), (-290, 55), (-300, 20)]
        sup = [(-40, -60), (70, -60), (80, 0), (-60, 0)]
        tops = [(0, -110), (40, -110), (45, -60), (-5, -60)]
        funnels = [(-10, -60, 26, 90)]
        turrets = []; guns = []
        masts = [(110, -60, 110, -200), (-150, 0, -150, -150)]
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    ca, sa = math.cos(tilt), math.sin(tilt)
    def tr(p): px, py = p[0] * s, p[1] * s; return (x + px * ca - py * sa, y + sink + px * sa + py * ca)
    A = int(255 * a); dark = tuple(int(c * 0.7) for c in col)
    for (x0, y0, x1, y1) in masts: d.line([tr((x0, y0)), tr((x1, y1))], fill=dark + (A,), width=max(2, int(5 * s)))
    for (cx, cy, w, h) in funnels: d.polygon([tr((cx - w / 2, cy)), tr((cx + w / 2, cy)), tr((cx + w / 2, cy - h)), tr((cx - w / 2, cy - h))], fill=(58, 54, 52, A))
    d.polygon([tr(p) for p in sup], fill=tuple(min(255, c + 25) for c in col) + (A,)); d.polygon([tr(p) for p in tops], fill=tuple(min(255, c + 40) for c in col) + (A,))
    for (cx, cy, w, h) in turrets: d.rounded_rectangle([tr((cx - w / 2, cy)), tr((cx + w / 2, cy + h))], 6, fill=dark + (A,)) if abs(tilt) < 0.02 else d.polygon([tr((cx - w / 2, cy)), tr((cx + w / 2, cy)), tr((cx + w / 2, cy + h)), tr((cx - w / 2, cy + h))], fill=dark + (A,))
    for (p, q) in guns: d.line([tr(p), tr(q)], fill=dark + (A,), width=max(2, int(9 * s)))
    d.polygon([tr(p) for p in hull], fill=col + (A,)); d.line([tr((-345, 22)), tr((345, 22))], fill=(150, 60, 50, A), width=max(2, int(6 * s)))
    for i in range(12): d.ellipse([tr((-280 + i * 48 - 5, 12)), tr((-280 + i * 48 + 5, 22))], fill=(30, 30, 34, A))
    im.alpha_composite(lay)
    if smoke:
        for (cx, cy, w, h) in funnels:
            for j in range(7):
                ph = ((t * 0.6 + j / 7) % 1); px, py = tr((cx - ph * 260, cy - h - ph * 160))
                r = (18 + 60 * ph) * s * 1.6; T.label  # noqa
                sm = Image.new("RGBA", (W, H)); ImageDraw.Draw(sm).ellipse((px - r, py - r, px + r, py + r), fill=(90, 88, 86, int(120 * (1 - ph) * a))); im.alpha_composite(sm)

def water_cover(im, y_line, day=True):
    """Su yüzeyinin altını kapat (batış için)."""
    arr = np.array(im); bg = BG_DAY if day else BG_NIGHT
    y = int(max(0, min(H, y_line))); arr[y:, :, :3] = (arr[y:, :, :3] * 0.25 + bg[y:] * 0.75).astype(np.uint8)
    return Image.fromarray(arr)

def splash(im, x, y, u, R=260):
    if not 0 <= u <= 1.4: return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    hgt = R * 2.4 * math.sin(min(1, u) * math.pi / 2) * (1 - max(0, u - 1) * 2)
    d.polygon([(x - R * 0.5, y), (x - R * 0.2, y - hgt), (x + R * 0.2, y - hgt * 0.92), (x + R * 0.5, y)], fill=(236, 240, 238, int(230 * max(0, 1 - u * 0.7))))
    if u < 0.25: d.ellipse((x - R * 0.7, y - R * 0.7, x + R * 0.7, y + R * 0.4), fill=(255, 214, 140, int(255 * (1 - u / 0.25))))
    for k in range(8):
        ang = -math.pi / 2 + (k - 3.5) * 0.25; r = R * 1.3 * u
        d.ellipse((x + math.cos(ang) * r - 14, y + math.sin(ang) * r - 14, x + math.cos(ang) * r + 14, y + math.sin(ang) * r + 14), fill=(240, 244, 244, int(200 * max(0, 1 - u))))
    im.alpha_composite(lay)

def scene_nusret_night(t):
    im = Image.fromarray(BG_NIGHT).convert("RGBA")
    x = 420 + (t - 8.9) * 70; y = 1100
    side_ship(im, x, y, 760, kind="minelayer", col=(46, 50, 58), t=t)
    # kıçta mayınlar
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    for i in range(5): cx = x - 250 + i * 34; d.ellipse((cx - 14, y - 30, cx + 14, y - 2), fill=(24, 24, 26, 255))
    for k in range(3):  # sis bantları
        yy = 980 + k * 60; off = (t * 30 * (k + 1)) % 400
        d.rectangle((0 - off, yy, W, yy + 40), fill=(120, 130, 150, 34))
    im.alpha_composite(lay)
    T.label(im, (x, y - 300), "NUSRET", 40, (255, 230, 120), "sans_b", a=fade(t, 9.0, 12.9, 0.3), halo=(20, 20, 30))
    T.chip(im, (W / 2, 190), "8 MART 1915 · GECE", a=fade(t, 8.9, 12.9, 0.3))
    return im

def scene_diagram(t):
    p = np.zeros((H, W, 3), np.float32); p[:] = (236, 224, 196); p *= (0.92 + 0.1 * T.noise(H, W, 8, 5)[..., None])
    im = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    # şematik boğaz: iki kıyı bandı
    d.polygon([(0, 300), (330, 300), (430, 1500), (0, 1500)], fill=(196, 120, 96)); d.polygon([(W, 300), (720, 300), (800, 1500), (W, 1500)], fill=(196, 120, 96))
    d.polygon([(330, 300), (720, 300), (800, 1500), (430, 1500)], fill=(150, 190, 196))
    T.label(im, (170, 900), "AVRUPA", 34, (250, 240, 226), "sans_b", halo=(140, 70, 50)); T.label(im, (930, 900), "ASYA", 34, (250, 240, 226), "sans_b", halo=(140, 70, 50))
    a1 = ease(prog(t, 19.2, 19.8))
    for k, yy in enumerate((520, 640, 760)):
        if a1 > 0: T.dashed  # noqa
        lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay)
        for xx in range(350, 760, 40): dl.line([(xx, yy), (xx + 24, yy)], fill=(60, 60, 64, int(255 * a1)), width=8)
        im.alpha_composite(lay)
    T.label(im, (W / 2, 440), "ESKİ HATLAR: DİK", 38, (50, 50, 54), "sans_b", a=a1)
    u = ease(prog(t, 20.6, 21.3)); y0, y1 = 980, 1420
    if u > 0:
        x0 = 700 + (760 - 700) * 0; lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay)
        ya = y0 + (y1 - y0) * u; xa = 690 + (770 - 690) * ((ya - y0) / (y1 - y0))
        dl.line([(690, y0), (xa, ya)], fill=T.RED + (255,), width=14)
        for i in range(int(12 * u)): yy = y0 + i * (y1 - y0) / 11; xx = 690 + 80 * (yy - y0) / (y1 - y0); dl.ellipse((xx - 16, yy - 16, xx + 16, yy + 16), fill=(30, 28, 26, 255))
        im.alpha_composite(lay)
        T.label(im, (520, 1200), "YENİ HAT:", 38, T.RED, "sans_b", a=u); T.label(im, (520, 1250), "SAHİLE PARALEL", 38, T.RED, "sans_b", a=u)
    T.chip(im, (W / 2, 1420 - 60), "DÜŞMAN HABERSİZ", a=fade(t, 21.5, 24.0, 0.3), size=38)
    T.chip(im, (W / 2, 190), "MAYIN HATLARI", a=fade(t, 19.0, 24.0, 0.3))
    return im

SINKS = [(32.3, 34.6, 33.4, "BOUVET", "FRANSIZ ZIRHLISI", (84, 86, 96), True), (34.6, 36.6, 35.3, "IRRESISTIBLE", "İNGİLİZ ZIRHLISI", (92, 90, 84), True),
         (36.6, 37.6, 36.7, "OCEAN", "İNGİLİZ ZIRHLISI", (80, 84, 90), True), (37.6, 39.4, 37.8, "INFLEXIBLE", "AĞIR HASAR", (96, 96, 100), False)]
def scene_sink(t):
    for (a, b, hit, nm, sub, col, sinks) in SINKS:
        if a <= t < b: break
    im = Image.fromarray(BG_DAY).convert("RGBA"); x = W / 2 + (t - a) * 30; y = 1110
    s_ = ease(prog(t, hit + 0.1, b - 0.05)) if sinks else 0
    tilt = (0.35 * s_) if sinks else 0.06 * ease(prog(t, hit, hit + 0.6)); sink = 260 * s_
    side_ship(im, x, y, 820, col=col, tilt=tilt, sink=sink, t=t)
    if sinks and s_ > 0: im = water_cover(im, y + 50)
    if not sinks and t > hit:
        for j in range(10):
            ph = ((t * 0.5 + j / 10) % 1); px, py = x + 60 - ph * 200, y - 40 - ph * 520; r = 40 + 110 * ph
            sm = Image.new("RGBA", (W, H)); ImageDraw.Draw(sm).ellipse((px - r, py - r, px + r, py + r), fill=(54, 50, 48, int(170 * (1 - ph)))); im.alpha_composite(sm)
    splash(im, x + 60, y + 40, (t - hit) / 1.1)
    T.label(im, (W / 2, 560), nm, 64, (255, 255, 255), "sans_b", a=fade(t, a, b, 0.2), halo=(150, 40, 30) if sinks else (60, 60, 70))
    T.label(im, (W / 2, 630), sub, 32, (60, 50, 44), "sans_b", a=fade(t, a, b, 0.2), halo=(230, 220, 200))
    T.chip(im, (W / 2, 190), "18 MART 1915 · ERENKÖY", a=1.0)
    return im

def scene_battery(t):
    im = Image.fromarray(BG_DAY).convert("RGBA"); d = ImageDraw.Draw(im)
    for k in range(3):  # uzaktaki gemiler geri dönüyor
        x = 380 + k * 230 - (t - 39.4) * 50; side_ship(im, x, 1060 + k * 8, 220, col=(110, 112, 118), t=t, smoke=True)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1250), (300, 1150), (620, 1210), (W, 1170), (W, H), (0, H)], fill=(170, 96, 72)); d.polygon([(0, 1380), (W, 1330), (W, H), (0, H)], fill=(146, 82, 62))
    for i, gx in enumerate((210, 560, 900)):
        gy = 1230 - (40 if i == 1 else 0); ang = -0.35
        d.rectangle((gx - 70, gy, gx + 70, gy + 50), fill=(70, 62, 56))
        d.line([(gx, gy), (gx + 160 * math.cos(ang) * (-1 if gx > 700 else 1), gy + 160 * math.sin(ang))], fill=(40, 38, 36), width=22)
        d.ellipse((gx - 40, gy + 10, gx + 40, gy + 90), outline=(40, 36, 32), width=10)
        ph = ((t - 39.4) * 1.1 + i * 0.33) % 1
        mx = gx + 165 * math.cos(ang) * (-1 if gx > 700 else 1); my = gy + 165 * math.sin(ang)
        if ph < 0.12:
            fl = Image.new("RGBA", (W, H)); ImageDraw.Draw(fl).ellipse((mx - 70, my - 70, mx + 70, my + 70), fill=(255, 210, 120, int(255 * (1 - ph / 0.12)))); im.alpha_composite(fl)
        if 0.12 <= ph < 0.6:
            sm = Image.new("RGBA", (W, H)); r = 40 + ph * 160; ImageDraw.Draw(sm).ellipse((mx - r, my - r - ph * 120, mx + r, my + r - ph * 120), fill=(200, 196, 188, int(160 * (1 - ph)))); im.alpha_composite(sm)
        tx = 380 + (i % 3) * 230 - (t - 39.4) * 50
        if ph > 0.55: splash(im, tx + 40, 1080, (ph - 0.55) * 2.2, R=70)
    T.chip(im, (W / 2, 190), "KIYI TOPÇUSU", a=fade(t, 39.3, 42.9, 0.3))
    return im

def scene_card(t, big, small, sub=None):
    base = scene_map(t); bl = cv2.GaussianBlur(cv2.resize(base, (W // 4, H // 4)), (0, 0), 4); bl = cv2.resize(bl, (W, H))
    im = T.to_pil((bl * 0.45).astype(np.uint8)); T.year_card(im, W / 2, H / 2 - 120, big, small, 1.0, sub=sub)
    return im

def scene(t):
    if 5.6 <= t < 8.9: im = scene_card(t, "1915", "8  MART", "şafak öncesi")
    elif 8.9 <= t < 12.9: im = scene_nusret_night(t)
    elif 19.0 <= t < 24.0: im = scene_diagram(t)
    elif 24.0 <= t < 26.2: im = scene_card(t, "1915", "18  MART")
    elif 32.3 <= t < 39.4: im = scene_sink(t)
    elif 39.4 <= t < 42.9: im = scene_battery(t)
    else: return scene_map(t)
    return T.from_pil(im)
CUTS = [5.6, 8.9, 12.9, 19.0, 24.0, 26.2, 32.3, 34.6, 36.6, 37.6, 39.4, 42.9]

VIG = T.vignette(None, 0.6)
def frame(t):
    img = scene(t).astype(np.float32)
    for c in CUTS:  # kısa geçiş
        if c <= t < c + 0.25: u = (t - c) / 0.25; img = scene(c - 0.01).astype(np.float32) * (1 - u) + img * u; break
    img = img * VIG
    im = T.to_pil(np.clip(img, 0, 255).astype(np.uint8)); T.caption(im, words.at(t))
    return T.from_pil(im)

def audio(path):
    n = int(DUR * T.SR); r = np.random.default_rng(2)
    sea = T.lowpass(T.brown(n, 4), 380) * 0.12; sea *= 0.75 + 0.25 * np.sin(np.arange(n) / T.SR * 2 * math.pi * 0.16)
    sig = sea.copy()
    def add(t0, s, g):
        i = int(t0 * T.SR); j = min(n, i + len(s)); sig[i:j] += s[: j - i] * g
    horn = np.sin(2 * math.pi * 110 * np.arange(int(2.5 * T.SR)) / T.SR) * np.hanning(int(2.5 * T.SR)); add(1.0, horn, 0.05)
    for k in range(26): add(16.9 + k * 0.07, T.lowpass(r.standard_normal(int(0.25 * T.SR)), 1200) * np.hanning(int(0.25 * T.SR)), 0.05)
    for t0, g in ((33.6, 0.8), (35.6, 0.7), (36.7, 0.7), (37.5, 0.5)): add(t0, T.boom(3.0, int(t0 * 7), 38), g)
    for k in range(10): add(39.4 + k * 0.38, T.boom(1.5, 50 + k, 60), 0.28)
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
