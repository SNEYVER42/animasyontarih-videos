"""Viyana 1683 — renkli harita + kuşatma + kanatlı süvari hücumu. python3 ep_viyana.py words.json out.mp4 [--still ...]"""
import json, math, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw
import tarih as T
from tarih import W, H, FPS, ease, eio, prog, fade, clamp

words = T.Words(json.load(open(sys.argv[1])))
OUT = sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")] if "--still" in sys.argv else None
DUR = 46.8
RED, REDF, POL, POLF, AUS, AUSF = (176, 40, 36), (200, 30, 30), (200, 50, 56), (250, 250, 250), (230, 190, 60), (40, 40, 40)
VIE, BUDA, BELG, KRAK, KAHL, PASS = (16.37, 48.21), (19.04, 47.50), (20.46, 44.80), (19.94, 50.06), (16.33, 48.30), (12.0, 48.6)
MAP = T.color_map(5, 30, 40, 56, 110, seed=21, kx=0.66)
DANUBE = [(8.6, 48.0), (11.0, 48.7), (13.5, 48.5), (14.9, 48.2), (16.37, 48.21), (17.1, 48.1), (18.8, 47.8), (19.04, 47.5), (18.9, 46.5), (18.9, 45.9), (20.46, 44.8), (22.5, 44.6), (25.0, 43.7), (28.0, 44.2), (29.5, 45.3)]

# ---------- şehir surları (yandan) ----------
def walls_bg(night=False):
    img = T.vgrad((24, 30, 60), (90, 60, 80)) if night else T.vgrad((230, 150, 100), (120, 80, 90))
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    d.polygon([(0, 900), (260, 760), (520, 860), (W, 820), (W, 1000), (0, 1000)], fill=(70, 70, 80) if night else (110, 90, 100))  # Kahlenberg tepeleri
    gy = 1320
    d.rectangle((0, gy - 260, W, gy + 40), fill=(186, 170, 140))
    for x in range(0, W, 60): d.rectangle((x, gy - 300, x + 36, gy - 260), fill=(186, 170, 140))
    for bx in (160, 900): d.polygon([(bx - 130, gy + 40), (bx - 90, gy - 330), (bx + 90, gy - 330), (bx + 130, gy + 40)], fill=(170, 152, 120))
    d.polygon([(560, gy - 260), (560, gy - 640), (600, gy - 900), (640, gy - 640), (640, gy - 260)], fill=(150, 130, 110))  # Stephansdom kulesi
    for k in range(3): d.rectangle((420 + k * 220, gy - 420, 520 + k * 220, gy - 260), fill=(206, 186, 150)); d.polygon([(410 + k * 220, gy - 420), (470 + k * 220, gy - 500), (530 + k * 220, gy - 420)], fill=(160, 70, 60))
    d.rectangle((0, gy + 40, W, H), fill=(110, 120, 70)); d.rectangle((0, gy + 200, W, H), fill=(90, 104, 60))
    return pil
WALL_D, WALL_N = walls_bg(False), walls_bg(True)

def breaches(d, u, gy=1320):
    for i, bx in enumerate((300, 700)):
        r = 40 + 70 * u
        d.polygon([(bx - r, gy - 300), (bx - r * 0.4, gy - 300 + r * 1.6), (bx + r * 0.5, gy - 300 + r * 1.2), (bx + r, gy - 300)], fill=(140, 90, 80))

def scene_walls(t):
    pil = WALL_D.copy(); breaches(ImageDraw.Draw(pil), 1.0); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    for i in range(6):  # top dumanı
        ph = ((t * 0.5 + i / 6) % 1); x = 120 + i * 160; r = 40 + ph * 120
        d.ellipse((x - r, 1000 - ph * 300 - r, x + r, 1000 - ph * 300 + r), fill=(200, 196, 190, int(160 * (1 - ph))))
    for k, (fx, fy) in enumerate(((240, 770), (300, 790), (360, 800))):  # tepede ateşler
        a = ease(prog(t, 4.8 + k * 0.2, 5.4 + k * 0.2))
        if a > 0:
            fl = 30 + 10 * math.sin(t * 10 + k)
            d.ellipse((fx - 50, fy - 50, fx + 50, fy + 50), fill=(255, 200, 100, int(90 * a))); d.polygon([(fx - 14, fy + 10), (fx, fy - fl), (fx + 14, fy + 10)], fill=(255, 160, 50, int(255 * a)))
    pil.alpha_composite(lay)
    for k in range(4): T.army(pil, (140 + k * 250, 1600), RED, REDF, n=(4, 2), s=3.0, hat="turban", t=t)
    return pil

def scene_tunnel(t):
    img = T.vgrad((214, 190, 150), (214, 190, 150)); pil = Image.fromarray(img.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    d.rectangle((0, 0, W, 700), fill=(150, 190, 214)); d.rectangle((0, 700, W, H), fill=(140, 104, 70))
    for y in range(760, H, 90): d.line([(0, y), (W, y + 20)], fill=(120, 88, 60), width=3)
    u = ease(prog(t, 13.9, 16.2)); boom = prog(t, 16.3, 17.4)
    d.rectangle((560, 340, 1000, 700), fill=(186, 170, 140)); [d.rectangle((560 + x, 300, 590 + x, 340), fill=(186, 170, 140)) for x in range(0, 440, 60)]
    x1 = 120 + 640 * u; d.rectangle((60, 1060, x1, 1160), fill=(60, 44, 32)); d.rectangle((40, 700, 140, 1160), fill=(60, 44, 32))
    for k in range(3): T.soldier(d, x1 - 30 - k * 60, 1150, 3.0, RED, "turban", 255, pose=math.sin(t * 6 + k) * 2)
    T.tag(pil, (420, 1230), "LAĞIM", bg=(90, 60, 40), size=34)
    if boom > 0:
        lay = Image.new("RGBA", (W, H)); d0 = d; d = ImageDraw.Draw(lay)
        R = 80 + 600 * boom; d.ellipse((780 - R, 1100 - R, 780 + R, 1100 + R * 0.6), fill=(255, 200, 110, int(230 * (1 - boom))))
        for k in range(8): ang = k * 0.8; d.rectangle((780 + math.cos(ang) * R * 0.6 - 20, 600 + math.sin(ang) * R * 0.4 - 20, 780 + math.cos(ang) * R * 0.6 + 20, 600 + math.sin(ang) * R * 0.4 + 20), fill=(170, 150, 120, int(255 * (1 - boom))))
        pil.alpha_composite(lay)
        d0.polygon([(700, 340), (760, 520), (720, 700), (840, 700), (800, 500), (860, 340)], fill=(150, 190, 214) if boom > 0.3 else (186, 170, 140))
    return pil

def scene_map(t):
    keys = [(6.2, 17.5, 46.8, 12.0), (12.0, 16.9, 47.8, 8.0), (13.8, 16.9, 47.8, 8.0), (17.5, 17.0, 48.8, 11.0), (22.9, 16.8, 48.4, 8.0),
            (38.2, 16.8, 48.2, 7.0), (42.6, 17.2, 47.6, 9.0), (46.8, 17.0, 47.8, 8.5)]
    cam = T.lerp_cam(MAP, keys, t); img = cam.render()
    T.line(img, [cam.p(p) for p in DANUBE], (60, 130, 170), 9); T.line(img, [cam.p(p) for p in DANUBE], (120, 180, 210), 4)
    im = T.to_pil(img); pV = cam.p(VIE)
    for nm, p in (("Buda", BUDA), ("Belgrad", BELG), ("Krakov", KRAK)): T.tag(im, tuple(cam.p(p) + (0, -40)), nm, bg=(90, 70, 50), size=26)
    if t < 17.5:
        u = ease(prog(t, 6.5, 11.8))
        T.arrow(im, [cam.p(BELG), cam.p(BUDA), cam.p(VIE)], u, col=RED, w=30)
        if u < 1: T.army(im, tuple(cam.p(BELG) + (cam.p(BUDA) - cam.p(BELG)) * min(1, u * 2) + (0, 60)), RED, REDF, n=(6, 3), s=3.0, hat="turban", t=t, march=True)
        ring = ease(prog(t, 11.8, 13.0))
        if ring > 0:
            for k in range(8):
                ang = k * math.pi / 4; T.army(im, tuple(pV + (math.cos(ang) * 230, math.sin(ang) * 190)), RED, REDF, n=(3, 2), s=2.4, hat="turban", a=ring, t=t)
            T.tag(im, (W / 2, 1300), "YÜZ BİNİ AŞKIN ORDU", bg=RED, size=40, a=ring)
    elif t < 38.2:
        u = ease(prog(t, 17.8, 22.4))
        T.arrow(im, [cam.p(KRAK), cam.p((18.0, 49.2)), cam.p(KAHL)], u, col=(220, 220, 230), w=26)
        T.arrow(im, [cam.p(PASS), cam.p((14.5, 48.4)), cam.p(KAHL)], u, col=AUS, w=26)
        T.army(im, tuple(cam.p(KRAK) + (cam.p(KAHL) - cam.p(KRAK)) * u + (0, -60)), POL, POLF, n=(5, 3), s=2.8, hat="fur", label="JAN SOBIESKI", t=t, march=True)
        T.army(im, tuple(cam.p(PASS) + (cam.p(KAHL) - cam.p(PASS)) * u + (0, 60)), (60, 60, 70), AUS, n=(5, 3), s=2.8, label="ALMAN · AVUSTURYA", t=t, march=True)
        for k in range(8):
            ang = k * math.pi / 4; T.army(im, tuple(pV + (math.cos(ang) * 120, math.sin(ang) * 100)), RED, REDF, n=(3, 2), s=2.0, hat="turban", t=t)
    else:
        u = ease(prog(t, 38.4, 41.6))
        for k in range(8):
            ang = k * math.pi / 4; p0 = pV + (math.cos(ang) * 150, math.sin(ang) * 120); p1 = p0 + (420, 520)
            T.army(im, tuple(p0 + (p1 - p0) * u), RED, REDF, n=(3, 2), s=2.4, hat="turban", a=1 - 0.5 * u, t=t, march=True)
        T.arrow(im, [pV + (60, 60), pV + (300, 400), pV + (420, 700)], u, col=RED, w=30)
        if t > 42.6:
            T.tag(im, (W / 2, 1300), "BİR DAHA GELİNEMEDİ", bg=RED, size=44, a=ease(prog(t, 43.8, 44.4)))
    T.tag(im, tuple(pV + (0, -60)), "Viyana", bg=(150, 30, 30), size=30)
    return im

def scene_fires(t):
    pil = WALL_N.copy(); breaches(ImageDraw.Draw(pil), 1.0); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    for k in range(9):
        a = ease(prog(t, 23.2 + k * 0.25, 23.8 + k * 0.25)); fx = 120 + k * 100; fy = 820 - 40 * math.sin(k)
        if a > 0:
            fl = 40 + 14 * math.sin(t * 9 + k)
            d.ellipse((fx - 45, fy - 45, fx + 45, fy + 45), fill=(255, 190, 90, int(60 * a))); d.polygon([(fx - 20, fy + 14), (fx, fy - fl), (fx + 20, fy + 14)], fill=(255, 170, 60, int(255 * a)))
    pil.alpha_composite(lay); d = ImageDraw.Draw(pil)
    for k in range(20): d.rectangle((60 + k * 50, 1150 + (k % 3) * 30, 72 + k * 50, 1166 + (k % 3) * 30), fill=(255, 220, 140))
    T.tag(pil, (W / 2, 520), "YARDIM GELİYOR", bg=(40, 90, 50), size=48, a=ease(prog(t, 26.4, 27.0)))
    return pil

def scene_charge(t):
    img = T.vgrad((240, 170, 110), (200, 120, 90)); pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil)
    d.ellipse((760, 260, 940, 440), fill=(255, 220, 150))
    d.polygon([(0, 600), (W, 1300), (W, H), (0, H)], fill=(110, 130, 70)); d.polygon([(0, 900), (W, 1600), (W, H), (0, H)], fill=(90, 112, 58))
    # Osmanlı ordugâhı altta
    for k in range(6): x = 640 + k * 90; y = 1620 + (k % 2) * 30; d.polygon([(x - 50, y), (x, y - 70), (x + 50, y)], fill=(236, 226, 200)); d.line([(x, y - 70), (x, y - 100)], fill=(200, 40, 40), width=4)
    n_wave = 1 + int(4 * ease(prog(t, 31.0, 34.0)))
    for wv in range(n_wave):
        for k in range(5):
            u = ((t - 28.0) * 0.12 + wv * 0.07 + k * 0.03)
            x = -150 + u * 900 + k * 80 - wv * 120; y = 600 + (x + 150) * 0.68 + k * 40 + wv * 30
            T.rider(d, x, y, 2.2 - 0.25 * wv, coat=POL if wv == 0 else (80, 80, 110), wings=(wv == 0), t=t)
    lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay)
    for k in range(10):
        ph = ((t * 0.5 + k / 10) % 1); x = 60 + k * 100 + ph * 80; y = 560 + k * 70; r = 20 + ph * 70
        dl.ellipse((x - r, y - r, x + r, y + r), fill=(230, 214, 186, int(70 * (1 - ph))))
    pil.alpha_composite(lay)
    T.tag(pil, (W / 2, 1180 - 600), "≈ 3.000 KANATLI SÜVARİ", bg=POL, size=40, a=fade(t, 30.6, 32.4, 0.3))
    T.tag(pil, (W / 2, 1180 - 600), "≈ 18.000 ATLI", bg=(60, 60, 90), size=48, a=fade(t, 32.5, 35.0, 0.3))
    T.tag(pil, (W / 2, 1180 - 600), "TARİHİN EN BÜYÜK SÜVARİ HÜCUMU", bg=(150, 30, 30), size=36, a=fade(t, 35.1, 38.3, 0.3))
    return pil

SC = [(0.0, 6.2, scene_walls), (6.2, 13.8, scene_map), (13.8, 17.5, scene_tunnel), (17.5, 22.9, scene_map), (22.9, 27.8, scene_fires),
      (27.8, 38.2, scene_charge), (38.2, DUR, scene_map)]
HEAD = [(0, 6.2, "EYLÜL 1683", "Viyana surları", "VİYANA"), (6.2, 13.8, "TEMMUZ 1683", "Kuşatma", "VİYANA"), (13.8, 17.5, "1683", "Lağımlar", "VİYANA"),
        (17.5, 22.9, "EYLÜL 1683", "Yardım ordusu", "ORTA AVRUPA"), (22.9, 27.8, "11 EYLÜL 1683", "Kahlenberg", "VİYANA"),
        (27.8, 38.2, "12 EYLÜL 1683", "Hücum", "KAHLENBERG"), (38.2, DUR, "12 EYLÜL 1683", "Kuşatma çöktü", "VİYANA")]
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
    n = int(DUR * T.SR); sig = T.lowpass(T.brown(n, 13), 260) * 0.06
    def add(t0, s, g):
        i = int(t0 * T.SR); j = min(n, i + len(s)); sig[i:j] += s[: j - i] * g
    for k in range(40): add(0.3 + k * 0.6, T.boom(0.5, 70 + k, 65), 0.18 if k % 2 == 0 else 0.1)  # mehter davulu
    add(16.3, T.boom(3.0, 5, 35), 0.8)
    for k in range(70): add(28 + k * 0.14, T.boom(0.25, 200 + k, 140), 0.12)  # nal sesleri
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
