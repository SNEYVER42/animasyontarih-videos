"""Napolyon 1812 — renkli harita + ordu blokları + Moskova sahneleri. python3 ep_napolyon.py words.json out.mp4 [--still ...]"""
import json, math, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import tarih as T
from tarih import W, H, FPS, ease, eio, prog, fade, clamp

words = T.Words(json.load(open(sys.argv[1])))
OUT = sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")] if "--still" in sys.argv else None
DUR = 49.8
BLUE, BLUE_F, GREEN, GREEN_F = (44, 74, 160), (40, 70, 170), (62, 116, 66), (250, 250, 250)
NEMAN, SMOL, MOSK, BORO = (23.9, 54.9), (32.05, 54.78), (37.62, 55.75), (35.82, 55.52)
MAP = T.color_map(5, 50, 42, 64, 120, seed=12, kx=0.6)
def vgrad(c1, c2, w=W, h=H):
    yy = np.linspace(0, 1, h)[:, None, None]; return np.broadcast_to(np.array(c1) * (1 - yy) + np.array(c2) * yy, (h, w, 3)).copy()

# ---------- Moskova silueti ----------
def skyline(seed=3):
    w2, h2 = int(W * 1.15), H
    sky = vgrad((150, 190, 214), (236, 214, 170), w2, h2)
    pil = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil); r = np.random.default_rng(seed)
    gy = 1260
    d.rectangle((0, gy, w2, h2), fill=(164, 150, 120)); d.rectangle((0, gy + 180, w2, h2), fill=(140, 126, 100))
    for i in range(16):  # ahşap evler arka sıra
        x = i * 82 + r.integers(-10, 10); hh = r.integers(120, 220); col = [(196, 120, 80), (210, 180, 110), (150, 110, 80), (190, 150, 100)][i % 4]
        d.rectangle((x, gy - hh, x + 74, gy), fill=col); d.polygon([(x - 6, gy - hh), (x + 37, gy - hh - 50), (x + 80, gy - hh)], fill=(110, 70, 50))
        for k in range(2): d.rectangle((x + 12 + k * 30, gy - hh + 40, x + 28 + k * 30, gy - hh + 66), fill=(250, 232, 170))
    # Kremlin duvarı
    d.rectangle((0, gy - 130, w2, gy + 10), fill=(176, 52, 44))
    for x in range(0, w2, 36): d.polygon([(x, gy - 130), (x + 10, gy - 160), (x + 22, gy - 160), (x + 32, gy - 130)], fill=(176, 52, 44))
    for tx, th in ((120, 520), (520, 640), (980, 480)):  # kuleler
        d.rectangle((tx - 50, gy - th, tx + 50, gy - 120), fill=(186, 60, 50)); d.polygon([(tx - 60, gy - th), (tx, gy - th - 150), (tx + 60, gy - th)], fill=(60, 110, 70))
        d.ellipse((tx - 10, gy - th - 175, tx + 10, gy - th - 150), fill=(230, 190, 80))
    # katedral soğan kubbeler
    cx = 760; d.rectangle((cx - 120, gy - 420, cx + 120, gy - 130), fill=(240, 232, 214))
    for k, (dx, s, col) in enumerate(((-90, 0.7, (60, 120, 170)), (0, 1.0, (226, 180, 64)), (90, 0.7, (200, 70, 70)))):
        bx = cx + dx; by = gy - 420 - 60 * s
        d.rectangle((bx - 30 * s, by, bx + 30 * s, gy - 420), fill=(240, 232, 214))
        d.polygon([(bx - 55 * s, by), (bx - 50 * s, by - 60 * s), (bx, by - 130 * s), (bx + 50 * s, by - 60 * s), (bx + 55 * s, by)], fill=col)
        d.line([(bx, by - 130 * s), (bx, by - 175 * s)], fill=(230, 190, 80), width=5); d.line([(bx - 15, by - 160 * s), (bx + 15, by - 160 * s)], fill=(230, 190, 80), width=4)
    return np.array(pil)
SKY = skyline()
FLAMES = [(int(x), int(y)) for x, y in zip(np.linspace(40, W * 1.1, 14), [1100 - (i % 3) * 60 for i in range(14)])]

def scene_moscow(t, enter=True, fire=False):
    pan = 0.12 * W * eio(prog(t, 0, 50) if not fire else prog(t, 25.9, 32.2))
    A = np.array([[1, 0, -pan], [0, 1, 0]], np.float32)
    img = cv2.warpAffine(SKY, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if fire:
        u = ease(prog(t, 26.0, 29.5))
        yy = np.linspace(0, 1, H)[:, None, None]; red = np.array((200, 70, 30)) * (1 - yy) + np.array((80, 30, 20)) * yy
        img = img * (1 - 0.6 * u) + red * 0.6 * u
    im = T.to_pil(np.clip(img, 0, 255).astype(np.uint8))
    if fire:
        lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
        n = int(len(FLAMES) * ease(prog(t, 26.0, 30.5)))
        for i, (x, y) in enumerate(FLAMES[:n]):
            x -= pan
            for k in range(3):
                fl = 90 + 60 * math.sin(t * 9 + i * 1.7 + k); w = 60 - k * 15
                d.polygon([(x - w, y + 60), (x, y - fl + k * 20), (x + w, y + 60)], fill=[(250, 200, 80, 230), (246, 130, 40, 230), (220, 60, 30, 220)][k])
            for j in range(4):
                ph = ((t * 0.4 + j / 4 + i * 0.13) % 1); r = 40 + ph * 140
                d.ellipse((x - r + ph * 60, y - 180 - ph * 600 - r, x + r + ph * 60, y - 180 - ph * 600 + r), fill=(60, 50, 48, int(150 * (1 - ph))))
        im.alpha_composite(lay)
    if enter:
        x0 = -300 + (t - (0 if t < 6 else 20.9)) * 150
        for k in range(3): T.army(im, (x0 - k * 260, 1430 + (k % 2) * 40), BLUE, BLUE_F, n=(5, 3), s=3.4, hat="shako", t=t, march=True)
    return im

def scene_map(t):
    keys = [(6.0, 22, 54.5, 26), (12.0, 28, 55, 30), (15.8, 32, 55.2, 20), (18.8, 33, 55.3, 22), (20.9, 36, 55.6, 16),
            (37.3, 28, 55, 30), (40.8, 25, 55, 32), (45.3, 28, 55.5, 34), (49.8, 30, 55.6, 30)]
    cam = T.lerp_cam(MAP, keys, t); img = cam.render().astype(np.float32)
    snow = ease(prog(t, 37.3, 38.5)) if t >= 37 else 0
    if snow:
        g = img.mean(2, keepdims=True); img = img * (1 - 0.6 * snow) + (g * 0.4 + 150) * 0.6 * snow
    im = T.to_pil(np.clip(img, 0, 255).astype(np.uint8))
    pN, pS, pM, pB = (cam.p(x) for x in (NEMAN, SMOL, MOSK, BORO))
    if t < 37.3:
        u = ease(prog(t, 7.0, 12.0)) * 0.45 + 0.35 * ease(prog(t, 13, 15.5)) + 0.2 * ease(prog(t, 18.8, 20.6))
        T.arrow(im, [pN, pS, pB, pM], u, col=BLUE, w=30)
    else:
        u = ease(prog(t, 37.6, 40.6)); P = [pM, pB, pS, pN]
        T.arrow(im, [pN, pS, pB, pM], 1.0, col=(150, 160, 200), w=12, a=0.6)
        T.arrow(im, P, u, col=(70, 90, 170), w=int(34 - 22 * u))
    for nm, p, bg in (("Moskova", pM, (160, 30, 30)), ("Smolensk", pS, (90, 70, 50)), ("Neman", pN, (40, 80, 120))):
        T.circle  # noqa
        T.tag(im, tuple(p + (0, -40)), nm, bg=bg, size=28)
    if 6.0 <= t < 12.5:
        T.army(im, tuple(pN + (0, 120)), BLUE, BLUE_F, n=(6, 4), s=3.0, label="≈ 600.000", t=t)
    if 12.5 <= t < 15.9:
        k = ease(prog(t, 12.6, 15.6)); rp = pS + (pM - pS) * (0.2 + 0.7 * k)
        T.army(im, tuple(rp + (0, 90)), GREEN, GREEN_F, n=(5, 3), s=3.0, hat="fur", label="RUS ORDUSU", t=t, march=True)
        T.army(im, tuple(pS + (pM - pS) * (0.05 + 0.5 * k) + (0, 260)), BLUE, BLUE_F, n=(5, 3), s=3.0, label="FRANSIZ", t=t, march=True)
    if t >= 37.3 and snow:
        lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); r = np.random.default_rng(1)
        for i in range(260):
            x = (r.random() * W + t * 40 * (0.5 + r.random())) % W; y = (r.random() * H + t * 180 * (0.6 + r.random())) % H; s = 2 + r.random() * 5
            d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, int(220 * snow)))
        im.alpha_composite(lay)
    if t >= 45.3:
        a = ease(prog(t, 45.4, 46.0)); T.tag(im, tuple(pM + (0, 80)), "MOSKOVA: ALINDI", bg=(40, 110, 60), size=34, a=a)
        b = ease(prog(t, 47.4, 48.0)); T.tag(im, (W / 2, 1300), "RUSYA: ALINAMADI", bg=(170, 30, 30), size=44, a=b)
    return im

def scene_battle(t):
    img = vgrad((176, 206, 222), (230, 222, 190))
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    d.polygon([(0, 1000), (300, 920), (700, 980), (W, 900), (W, H), (0, H)], fill=(120, 150, 80)); d.polygon([(0, 1200), (W, 1150), (W, H), (0, H)], fill=(96, 130, 64))
    for r_ in range(3):
        T.army(pil, (180 + 30 * r_ + (t - 15.8) * 25, 1250 + r_ * 150), BLUE, BLUE_F, n=(5, 2), s=3.6, t=t, march=True)
        T.army(pil, (880 - 30 * r_, 1250 + r_ * 150), GREEN, GREEN_F, n=(5, 2), s=3.6, hat="fur", t=t)
    lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay)
    for i in range(10):
        ph = ((t - 15.8) * 0.9 + i * 0.27) % 1; x = 200 + (i * 97) % 700; y = 1050 + (i * 53) % 200; r = 30 + ph * 150
        dl.ellipse((x - r, y - r - ph * 200, x + r, y + r - ph * 200), fill=(236, 232, 222, int(170 * (1 - ph))))
        if ph < 0.08: dl.ellipse((x - 50, y - 50, x + 50, y + 50), fill=(255, 210, 120, int(255 * (1 - ph / 0.08))))
    pil.alpha_composite(lay); return pil

def scene_wait(t):
    base = T.from_pil(scene_moscow(31.0, enter=False, fire=True)); bl = cv2.GaussianBlur(cv2.resize(base, (W // 4, H // 4)), (0, 0), 3)
    im = T.to_pil((cv2.resize(bl, (W, H)) * 0.5).astype(np.uint8)); d = ImageDraw.Draw(im)
    days = int(14 + 35 * ease(prog(t, 32.6, 36.3)))  # 14 Eylül -> 19 Ekim
    lab = f"{days} EYLÜL" if days <= 30 else f"{days - 30} EKİM"
    cx, cy = W / 2, 820
    d.rounded_rectangle((cx - 250, cy - 260, cx + 250, cy + 220), 24, fill=(246, 240, 226)); d.rectangle((cx - 250, cy - 260, cx + 250, cy - 150), fill=(170, 40, 36))
    d.text((cx, cy - 205), "1812", font=T.font("sans_b", 48), fill=(255, 255, 255), anchor="mm")
    d.text((cx, cy - 10), lab.split()[0], font=T.font("num", 230), fill=(40, 34, 30), anchor="mm"); d.text((cx, cy + 150), lab.split()[1], font=T.font("sans_b", 56), fill=(170, 40, 36), anchor="mm")
    a = ease(prog(t, 36.4, 36.8))
    if a: T.tag(im, (cx, cy + 340), "BARIŞ TEKLİFİ YOK", bg=(170, 30, 30), size=44, a=a)
    return im

def scene_numbers(t):
    img = vgrad((230, 236, 242), (176, 190, 206))
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    u = ease(prog(t, 41.0, 42.5)); v = ease(prog(t, 43.2, 44.6))
    d.text((W / 2, 520), "BÜYÜK ORDU", font=T.font("sans_b", 46), fill=(40, 50, 90), anchor="mm")
    rows = int(10 * u)
    for r_ in range(rows):
        for k in range(12):
            gone = v and (r_ * 12 + k) % 6 != 0
            T.soldier(d, 150 + k * 70, 700 + r_ * 60, 2.2, (170, 176, 190) if gone else BLUE, "shako", int(255 * (0.35 if gone else 1)))
    d.text((W / 2, 1360), "≈ 600.000", font=T.font("sans_b", 90), fill=(40, 60, 140, int(255 * u)), anchor="mm")
    if v: d.text((W / 2, 1460), "SAĞ DÖNEN ≈ 100.000", font=T.font("sans_b", 52), fill=(170, 30, 30, int(255 * v)), anchor="mm")
    return im

SC = [(0.0, 6.0, lambda t: scene_moscow(t)), (6.0, 15.8, scene_map), (15.8, 18.8, scene_battle), (18.8, 20.9, scene_map),
      (20.9, 25.9, lambda t: scene_moscow(t)), (25.9, 32.2, lambda t: scene_moscow(t, enter=False, fire=True)), (32.2, 37.3, scene_wait),
      (37.3, 40.8, scene_map), (40.8, 45.3, scene_numbers), (45.3, DUR, scene_map)]
HEAD = [(0, 6.0, "14 EYLÜL 1812", "Boş şehir", "MOSKOVA"), (6.0, 15.8, "HAZİRAN 1812", "Büyük Ordu", "RUSYA SEFERİ"), (15.8, 18.8, "7 EYLÜL 1812", "Borodino", "RUSYA"),
        (18.8, 25.9, "14 EYLÜL 1812", "Moskova", "RUSYA"), (25.9, 32.2, "EYLÜL 1812", "Moskova yanıyor", "MOSKOVA"), (32.2, 37.3, "1812", "Bekleyiş", "MOSKOVA"),
        (37.3, 40.8, "19 EKİM 1812", "Geri çekilme", "RUSYA"), (40.8, 45.3, "1812", "Bilanço", ""), (45.3, DUR, "1812", "Sonuç", "RUSYA")]
VIG = T.vignette(None, 0.4)
def scene(t):
    for a, b, f in SC:
        if a <= t < b: return f(t)
    return SC[-1][2](t)
def frame(t):
    im = scene(t)
    for a, b, f in SC:
        if a > 0 and a <= t < a + 0.25: u = (t - a) / 0.25; prev = scene(a - 0.01); im = Image.blend(prev.convert("RGBA"), im.convert("RGBA"), u)
    img = (T.from_pil(im).astype(np.float32) * VIG).astype(np.uint8); im = T.to_pil(img)
    for a, b, l, c, r in HEAD:
        if a <= t < b: T.header(im, l, c, r)
    T.caption_w(im, words.at(t)); return T.from_pil(im)

def audio(path):
    n = int(DUR * T.SR); r = np.random.default_rng(5); sig = T.lowpass(T.brown(n, 8), 300) * 0.06
    def add(t0, s, g):
        i = int(t0 * T.SR); j = min(n, i + len(s)); sig[i:j] += s[: j - i] * g
    for k in range(22): add(0.2 + k * 0.5, T.boom(0.3, k, 110), 0.12)  # trampet
    for k in range(9): add(15.9 + k * 0.33, T.boom(1.6, 40 + k, 50), 0.45)  # toplar
    for k in range(60): add(26 + k * 0.1, T.lowpass(r.standard_normal(int(0.08 * T.SR)), 2500) * np.hanning(int(0.08 * T.SR)), 0.08)  # çıtırtı
    wind = T.lowpass(T.brown(int(4 * T.SR), 9), 700) * np.hanning(int(4 * T.SR)); add(37.2, wind, 0.6)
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
