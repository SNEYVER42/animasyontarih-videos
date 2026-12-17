"""Piri Reis haritası 1513 — parşömen harita, arşiv, rota, Kolomb kalyonu, Topkapı. python3 ep_piri.py words.json out.mp4 [--still ...]"""
import json, math, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw
import tarih as T
from tarih import W, H, FPS, ease, eio, prog, fade, clamp

words = T.Words(json.load(open(sys.argv[1])))
OUT = sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")] if "--still" in sys.argv else None
DUR = 48.6

# ---------- parşömen dünya haritası (portolan) ----------
PM = T.Map(-100, 45, -45, 60, 36, seed=31, grid=0, land=(196, 160, 100), sea=(234, 214, 168))
def portolan(m):
    img = m.img.copy(); r = np.random.default_rng(4)
    roses = [(-35, 15), (-15, 35), (-55, -5), (0, -20), (20, 40)]
    cols = [(170, 40, 36), (40, 110, 60), (40, 40, 40)]
    for i, (lo, la) in enumerate(roses):
        c = m.xy((lo, la))
        for k in range(32):
            ang = k * math.pi / 16; e = c + (math.cos(ang) * 4000, math.sin(ang) * 4000)
            cv2.line(img, tuple(int(v) for v in c), tuple(int(v) for v in e), cols[k % 3], 1, cv2.LINE_AA)
        cv2.circle(img, tuple(int(v) for v in c), 46, (170, 40, 36), 3, cv2.LINE_AA)
        for k in range(8):
            ang = k * math.pi / 4; L = 70 if k % 2 == 0 else 40
            p1 = c + (math.cos(ang) * L, math.sin(ang) * L); p2 = c + (math.cos(ang + 0.3) * 14, math.sin(ang + 0.3) * 14); p3 = c + (math.cos(ang - 0.3) * 14, math.sin(ang - 0.3) * 14)
            cv2.fillPoly(img, [np.array([p1, p2, c, p3], np.int32)], (60, 40, 30) if k % 2 else (200, 150, 60), cv2.LINE_AA)
    stain = T.noise(m.h, m.w, 120, 9)[..., None]; img = (img.astype(np.float32) * (0.86 + 0.18 * stain)).clip(0, 255).astype(np.uint8)
    m.img = img; return m
PM = portolan(PM)

def scene_parch(t, keys, labels=(), ships=False, fade_east=0.0):
    cam = T.lerp_cam(PM, keys, t); img = cam.render()
    if fade_east > 0:
        x0 = cam.p((-38, 0))[0]; xs = np.arange(W)[None, :, None]; mask = np.clip((xs - x0) / 200, 0, 1) * fade_east
        img = (img * (1 - mask * 0.85) + np.array((60, 48, 36)) * mask * 0.85).astype(np.uint8)
    im = T.to_pil(img)
    if ships:
        for i, (lo, la) in enumerate(((-40, 22), (-25, 5), (-50, 30))):
            p = cam.p((lo + (t - 15) * 0.6, la)); T.galleon(im, p[0], p[1], 140, flag=(200, 40, 40), t=t)
    for (s, ll, t0, bg) in labels:
        T.tag(im, tuple(cam.p(ll)), s, bg=bg, size=36, a=ease(prog(t, t0, t0 + 0.4)))
    return im

def scene_open(t): return scene_parch(t, [(0, -62, 15, 40), (5.7, -55, 12, 55)], labels=(("AMERİKA", (-62, 5), 2.8, (40, 100, 60)),))
def scene_atlas(t):
    return scene_parch(t, [(15.3, -40, 15, 70), (20.9, -30, 12, 85)], ships=True,
                       labels=(("ATLAS OKYANUSU", (-38, 25), 16.1, (40, 80, 130)), ("AFRİKA", (5, 12), 17.4, (150, 90, 40)), ("AMERİKA", (-65, 0), 19.3, (40, 100, 60))))
def scene_third(t):
    return scene_parch(t, [(38.2, -20, 15, 140), (42.5, -25, 12, 120)], fade_east=ease(prog(t, 39.6, 41.4)),
                       labels=(("≈ 1/3 GÜNÜMÜZE ULAŞTI", (-45, 40), 40.8, (150, 30, 30)),))

# ---------- arşiv odası 1929 ----------
def archive(t):
    img = T.vgrad((120, 70, 50), (70, 40, 32)); pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    d.rectangle((0, 1280, W, H), fill=(90, 54, 36))
    for sx in (40, 700):
        d.rectangle((sx, 300, sx + 340, 1280), fill=(70, 42, 28))
        for row in range(6):
            y = 340 + row * 150; d.rectangle((sx + 10, y + 120, sx + 330, y + 132), fill=(110, 70, 44)); x = sx + 20; rr = np.random.default_rng(row + sx)
            while x < sx + 320:
                w = int(rr.integers(16, 30)); h = int(rr.integers(70, 115)); col = [(150, 40, 40), (40, 80, 120), (60, 110, 60), (190, 150, 60), (110, 60, 100)][int(rr.integers(0, 5))]
                d.rectangle((x, y + 120 - h, x + w, y + 120), fill=col); d.line([(x + 3, y + 120 - h + 10), (x + w - 3, y + 120 - h + 10)], fill=(230, 200, 120), width=2); x += w + 3
    d.rectangle((420, 340, 660, 900), fill=(160, 200, 220)); d.pieslice((420, 220, 660, 460), 180, 360, fill=(160, 200, 220))
    d.line([(540, 230), (540, 900)], fill=(80, 50, 36), width=10); d.line([(420, 600), (660, 600)], fill=(80, 50, 36), width=10)
    lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay); dl.polygon([(420, 900), (660, 900), (900, 1500), (200, 1500)], fill=(255, 240, 200, 40)); pil.alpha_composite(lay)
    d.rectangle((150, 1180, 930, 1240), fill=(120, 72, 44)); d.rectangle((190, 1240, 230, 1500), fill=(100, 60, 38)); d.rectangle((850, 1240, 890, 1500), fill=(100, 60, 38))
    u = ease(prog(t, 12.8, 14.8)); pw = 40 + 560 * u
    d.rectangle((540 - pw / 2, 1090, 540 + pw / 2, 1185), fill=(214, 180, 120)); d.ellipse((540 - pw / 2 - 20, 1080, 540 - pw / 2 + 20, 1195), fill=(196, 160, 104)); d.ellipse((540 + pw / 2 - 20, 1080, 540 + pw / 2 + 20, 1195), fill=(196, 160, 104))
    if u > 0.3:
        for k in range(6): d.line([(540, 1137), (540 + math.cos(k) * pw * 0.4, 1137 + math.sin(k) * 40)], fill=(170, 40, 36), width=2)
    # Halil Edhem Bey: fesli, takım elbiseli figür
    hx, hy = 300, 1180
    d.rectangle((hx - 40, hy - 180, hx + 40, hy - 20), fill=(50, 52, 60)); d.ellipse((hx - 30, hy - 250, hx + 30, hy - 190), fill=(230, 196, 160))
    d.polygon([(hx - 26, hy - 240), (hx - 20, hy - 285), (hx + 20, hy - 285), (hx + 26, hy - 240)], fill=(170, 30, 30)); d.line([(hx + 18, hy - 285), (hx + 30, hy - 255)], fill=(20, 20, 20), width=3)
    d.line([(hx + 30, hy - 150), (hx + 120, hy - 70)], fill=(50, 52, 60), width=18); d.ellipse((hx - 14, hy - 216, hx - 4, hy - 206), fill=(30, 30, 30)); d.ellipse((hx + 4, hy - 216, hx + 14, hy - 206), fill=(30, 30, 30))
    T.tag(pil, (hx, hy - 330), "HALİL EDHEM BEY", bg=(60, 60, 80), size=30, a=ease(prog(t, 11.9, 12.4)))
    return pil

def scene_sign(t):
    img = T.vgrad((222, 196, 146), (196, 164, 112)); img = img * (0.9 + 0.12 * T.noise(H, W, 40, 7)[..., None])
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    for k in range(6): d.line([(0, 300 + k * 230), (W, 200 + k * 260)], fill=(150, 110, 70), width=2)
    u = ease(prog(t, 21.4, 23.4))
    txt = "Piri Reis"[: int(9 * u)]
    d.text((W / 2, 760), txt, font=T.font("serif_i", 150), fill=(90, 50, 30), anchor="mm")
    v = ease(prog(t, 24.4, 25.2)); d.text((W / 2, 980), "1513", font=T.font("num", 170), fill=(150, 30, 30, int(255 * v)), anchor="mm")
    if t > 25.4:
        s = ease(prog(t, 25.4, 25.8)); R = 110 * (1.6 - 0.6 * s); cx, cy = 820, 1200
        lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay); dl.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(170, 30, 30, int(230 * s))); dl.ellipse((cx - R * 0.7, cy - R * 0.7, cx + R * 0.7, cy + R * 0.7), outline=(240, 200, 120, int(230 * s)), width=6)
        pil.alpha_composite(lay)
    return pil

MED = T.color_map(10, 45, 25, 46, 70, seed=8, kx=0.82)
GEL, CAI = (26.67, 40.41), (31.24, 30.04)
def scene_route(t):
    cam = T.lerp_cam(MED, [(26.1, 27.5, 37, 18), (32.3, 29, 34, 15)], t); im = T.to_pil(cam.render())
    path = [cam.p(GEL), cam.p((25.5, 38)), cam.p((26, 35)), cam.p((29.5, 32)), cam.p(CAI)]
    u = ease(prog(t, 28.4, 31.4)); T.arrow(im, path, u, col=(170, 30, 30), w=24)
    P = np.array(path); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); L = seg.sum() * u; acc = 0; pos = P[0]
    for p, q, l in zip(P, P[1:], seg):
        if acc + l >= L: pos = p + (q - p) * ((L - acc) / l); break
        acc += l; pos = q
    T.galleon(im, pos[0] + 120, pos[1] - 30, 300, hull=(170, 40, 40), cross=None, oars=True, flag=(200, 20, 30), t=t)
    T.tag(im, tuple(cam.p(GEL) + (0, -50)), "GELİBOLU · 1513", bg=(40, 80, 130), size=30, a=ease(prog(t, 27.6, 28.0)))
    T.tag(im, tuple(cam.p(CAI) + (0, 60)), "MISIR · 1517", bg=(150, 90, 40), size=30, a=ease(prog(t, 29.8, 30.2)))
    T.tag(im, (W / 2, 1320), "YAVUZ SULTAN SELİM'E SUNULDU", bg=(150, 30, 30), size=34, a=ease(prog(t, 30.6, 31.2)))
    return im

SEA = T.sea_bg(seed=11)
def scene_columbus(t):
    im = Image.fromarray(SEA).convert("RGBA"); x = 300 + (t - 32.3) * 90
    T.galleon(im, x, 1150, 760, flag=(200, 40, 40), t=t)
    T.galleon(im, x - 520, 900, 300, flag=(200, 40, 40), t=t); T.galleon(im, x + 480, 920, 280, flag=(200, 40, 40), t=t)
    T.tag(im, (W / 2, 560), "KOLOMB'UN KAYIP HARİTASI", bg=(150, 30, 30), size=40, a=ease(prog(t, 36.0, 36.6)))
    a = ease(prog(t, 36.3, 36.9))
    if a: d = ImageDraw.Draw(im); d.text((W / 2, 400), "?", font=T.font("sans_b", 200), fill=(255, 255, 255, int(230 * a)), anchor="mm", stroke_width=6, stroke_fill=(20, 30, 40))
    return im

def palace(t):
    img = T.vgrad((240, 160, 110), (120, 80, 110)); pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    gy = 1300; d.rectangle((0, gy, W, H), fill=(90, 110, 70))
    d.rectangle((140, gy - 360, 940, gy), fill=(236, 226, 206)); d.rectangle((420, gy - 260, 660, gy), fill=(120, 70, 50)); d.pieslice((420, gy - 380, 660, gy - 140), 180, 360, fill=(120, 70, 50))
    for tx in (180, 900):
        d.rectangle((tx - 50, gy - 560, tx + 50, gy), fill=(226, 214, 192)); d.polygon([(tx - 60, gy - 560), (tx, gy - 720), (tx + 60, gy - 560)], fill=(90, 90, 100))
    for dx, r in ((-240, 80), (0, 130), (240, 80)): d.pieslice((540 + dx - r, gy - 360 - r, 540 + dx + r, gy - 360 + r), 180, 360, fill=(140, 150, 160))
    for k in range(9): d.rectangle((180 + k * 85, gy - 320, 210 + k * 85, gy - 270), fill=(70, 90, 120))
    # parlayan harita parçası
    s = 0.9 + 0.05 * math.sin(t * 2); cx, cy = 540, 760
    lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay); dl.ellipse((cx - 330, cy - 260, cx + 330, cy + 260), fill=(255, 230, 160, 70)); pil.alpha_composite(lay)
    piece = cv2.resize(PM.img[int(PM.h * 0.25):int(PM.h * 0.75), int(PM.w * 0.08):int(PM.w * 0.45)], (int(420 * s), int(360 * s)))
    pil.paste(Image.fromarray(piece), (int(cx - piece.shape[1] / 2), int(cy - piece.shape[0] / 2)))
    T.tag(pil, (W / 2, gy + 120), "TOPKAPI SARAYI", bg=(150, 30, 30), size=40, a=ease(prog(t, 46.2, 46.8)))
    return pil

SC = [(0.0, 5.7, scene_open), (5.7, 15.3, archive), (15.3, 20.9, scene_atlas), (20.9, 26.1, scene_sign), (26.1, 32.3, scene_route),
      (32.3, 38.2, scene_columbus), (38.2, 42.5, scene_third), (42.5, DUR, palace)]
HEAD = [(0, 5.7, "1513", "Piri Reis haritası", "DERİ PARŞÖMEN"), (5.7, 15.3, "1929", "Topkapı Sarayı", "İSTANBUL"), (15.3, 20.9, "1513", "Haritanın içi", "ATLAS"),
        (20.9, 26.1, "919 HİCRİ", "İmza", "1513"), (26.1, 32.3, "1513 → 1517", "Gelibolu'dan Mısır'a", "AKDENİZ"), (32.3, 38.2, "1492 SONRASI", "Kaynak", "KOLOMB"),
        (38.2, 42.5, "BUGÜN", "Kalan parça", "≈ 1/3"), (42.5, DUR, "1513 → 1929", "Sarayda saklı", "İSTANBUL")]
VIG = T.vignette(None, 0.4)
def scene(t):
    for a, b, f in SC:
        if a <= t < b: return f(t)
    return SC[-1][2](t)
def frame(t):
    im = scene(t)
    for a, b, f in SC:
        if a > 0 and a <= t < a + 0.25: im = Image.blend(scene(a - 0.01).convert("RGBA"), im.convert("RGBA"), (t - a) / 0.25)
    im = T.to_pil((T.from_pil(im).astype(np.float32) * VIG).astype(np.uint8))
    for a, b, l, c, r in HEAD:
        if a <= t < b: T.header(im, l, c, r)
    T.caption_w(im, words.at(t)); return T.from_pil(im)

def audio(path):
    n = int(DUR * T.SR); r = np.random.default_rng(3); sig = T.lowpass(T.brown(n, 21), 420) * 0.05
    tt = np.arange(n) / T.SR; drone = (np.sin(2 * math.pi * 147 * tt) * 0.5 + np.sin(2 * math.pi * 220.5 * tt) * 0.3) * 0.02 * (0.6 + 0.4 * np.sin(2 * math.pi * 0.07 * tt))
    sig += drone
    def add(t0, s, g):
        i = int(t0 * T.SR); j = min(n, i + len(s)); sig[i:j] += s[: j - i] * g
    for k in range(18): add(12.8 + k * 0.11, T.lowpass(r.standard_normal(int(0.12 * T.SR)), 3000) * np.hanning(int(0.12 * T.SR)), 0.05)  # parşömen hışırtısı
    add(25.4, T.boom(0.8, 3, 80), 0.3)
    wav = T.lowpass(T.brown(int(6 * T.SR), 4), 500) * np.hanning(int(6 * T.SR)); add(32.3, wav, 0.5)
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
