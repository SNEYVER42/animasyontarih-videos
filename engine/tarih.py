"""@animasyontarih ortak çizim motoru: harita, globe, kamera, işaretler, kartlar, altyazı, fon sesi.
1080x1920, 30 fps. Haritalar büyük ölçekte bir kez çizilir, kare başına warpAffine ile kırpılır (titremesiz)."""
import json, math, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
cv2.setNumThreads(1)  # çoğaltılan süreçlerde OpenCV'nin kendi iş parçacıkları kilitleniyor; paralellik kit.paralel_yaz'da
HERE = os.path.dirname(os.path.abspath(__file__))
GF = os.path.join(HERE, "fonts") + "/"
FONT = {
    "serif": GF + "CrimsonText-SemiBold.ttf",
    "serif_b": GF + "CrimsonText-Bold.ttf",
    "serif_i": GF + "CrimsonText-Italic.ttf",
    "sans_b": GF + "FiraSans-Bold.ttf",
    "sans": GF + "FiraSans-Medium.ttf",
    "num": GF + "CrimsonText-Bold.ttf",
}
_fc = {}
def font(k, s):
    if (k, s) not in _fc: _fc[(k, s)] = ImageFont.truetype(FONT[k], s)
    return _fc[(k, s)]

# ---------- zaman yardımcıları ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eio(x): x = clamp(x); return 0.5 - 0.5 * math.cos(math.pi * x)
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def fade(t, a, b, d=0.35):  # a-b arası görünür, kenarlarda yumuşak
    return min(ease(prog(t, a, a + d)), 1 - ease(prog(t, b - d, b)))

# ---------- renkler (T1: soluk bej harita) ----------
LAND = (226, 214, 186); LAND2 = (210, 196, 164); SEA = (176, 196, 200); SEA2 = (160, 182, 190)
COAST = (120, 104, 80); RED = (196, 52, 40); GOLD = (214, 170, 82); INK = (44, 36, 28); DARK = (30, 28, 26)

def load_world():
    p = os.path.join(HERE, "world-110m.geojson")
    polys = []
    for f in json.load(open(p))["features"]:
        g = f["geometry"]; cs = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in cs: polys.append(np.array(poly[0], float))
    return polys

def noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    n = r.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)

class Map:
    """Equirect büyük harita. ppd = derece başına piksel."""
    def __init__(self, lon0, lon1, lat0, lat1, ppd, extra=(), seed=1, grid=10, world=True, kx=1.0, relief=False, land=None, sea=None):
        global LAND, SEA
        self.lon0, self.lat1, self.ppd, self.kx = lon0, lat1, ppd, kx
        _L, _S = LAND, SEA
        if land: LAND = land
        if sea: SEA = sea
        w, h = int((lon1 - lon0) * ppd * kx), int((lat1 - lat0) * ppd)
        self.w, self.h = w, h
        sea = np.zeros((h, w, 3), np.float32); sea[:] = SEA
        n = noise(h, w, 60, seed)[..., None]; sea = sea * (0.975 + 0.035 * n) * (0.985 + 0.03 * noise(h, w, 4, seed + 5)[..., None])
        # seyrek kısa dalga işaretleri
        wv = np.zeros((h, w), np.uint8); r = np.random.default_rng(seed + 9)
        n_marks = int(w * h / 9000)
        for x, y in zip(r.integers(0, w, n_marks), r.integers(0, h, n_marks)):
            cv2.ellipse(wv, (int(x), int(y)), (9, 4), 0, 200, 340, 255, 1, cv2.LINE_AA)
            cv2.ellipse(wv, (int(x) + 16, int(y)), (9, 4), 0, 200, 340, 255, 1, cv2.LINE_AA)
        sea = sea * (1 - 0.10 * wv[..., None].astype(np.float32) / 255)
        mask = np.zeros((h, w), np.uint8)
        pts = ([self.xy(p) for p in load_world()] if world else []) + [self.xy(np.array(e, float)) for e in extra]
        for p in pts: cv2.fillPoly(mask, [np.round(p * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        m = cv2.GaussianBlur(mask, (0, 0), 0.6).astype(np.float32)[..., None] / 255
        land = np.zeros((h, w, 3), np.float32); land[:] = LAND
        ln = noise(h, w, 25, seed + 1)[..., None]; ln2 = noise(h, w, 140, seed + 2)[..., None]
        land = land * (0.9 + 0.1 * ln) - np.array(LAND) * 0.06 * ln2 + np.array(LAND2) * 0.0
        # kıyı içi koyu şerit (kâğıt harita hissi)
        def sblur(a, sig):  # geniş bulanıklık küçük ölçekte
            k = max(1, int(sig / 8)); sm = cv2.resize(a, (max(2, w // k), max(2, h // k)), interpolation=cv2.INTER_AREA)
            return cv2.resize(cv2.GaussianBlur(sm, (0, 0), max(0.5, sig / k)), (w, h), interpolation=cv2.INTER_LINEAR)
        rad = min(ppd, 120)
        inner = sblur(mask, rad * 0.25 + 2).astype(np.float32)[..., None] / 255
        land = land * (0.9 + 0.1 * inner)
        # sığ su açık halka
        halo = sblur(mask, rad * 0.5 + 3).astype(np.float32)[..., None] / 255
        sea = sea + (np.array((215, 226, 224)) - sea) * np.clip(halo * 1.4, 0, 0.55)
        if relief:
            dist = cv2.distanceTransform((mask > 127).astype(np.uint8), cv2.DIST_L2, 5)
            hgt = np.sqrt(np.clip(dist / (rad * 0.8 + 1), 0, 1)) + 0.18 * noise(h, w, max(40, int(ppd * 0.02)), seed + 7) + 0.25 * noise(h, w, max(80, int(ppd * 0.07)), seed + 8)
            hgt = cv2.GaussianBlur(hgt.astype(np.float32), (0, 0), 3.0)
            gy, gx = np.gradient(hgt * 40)
            shade = np.clip(1 + (-gx * 0.7 - gy * 0.7) * 0.6, 0.7, 1.25)[..., None]
            land = land * shade
        img = sea * (1 - m) + land * m
        edge = cv2.morphologyEx(mask, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)).astype(np.float32)[..., None] / 255
        img = img * (1 - edge * 0.7) + np.array(COAST) * edge * 0.7
        if grid:
            g = np.zeros((h, w), np.uint8)
            for lo in range(int(math.ceil(lon0 / grid)) * grid, int(lon1) + 1, grid):
                x = int((lo - lon0) * ppd); cv2.line(g, (x, 0), (x, h), 255, 1)
            for la in range(int(math.ceil(lat0 / grid)) * grid, int(lat1) + 1, grid):
                y = int((lat1 - la) * ppd); cv2.line(g, (0, y), (w, y), 255, 1)
            img = img * (1 - g[..., None] / 255 * 0.08)
        self.img = np.clip(img, 0, 255).astype(np.uint8)
        self.mask = mask; LAND, SEA = _L, _S

    def xy(self, lonlat):
        a = np.asarray(lonlat, float)
        return np.stack([(a[..., 0] - self.lon0) * self.ppd * self.kx, (self.lat1 - a[..., 1]) * self.ppd], -1)

class Cam:
    """Haritada merkez (lon,lat) ve görünür genişlik (derece) -> çıktı."""
    def __init__(self, m, lon, lat, span):
        self.m = m; s = W / (span * m.ppd * m.kx)
        cx, cy = m.xy((lon, lat))
        self.A = np.array([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]], np.float64)
    def render(self):
        return cv2.warpAffine(self.m.img, self.A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    def p(self, lonlat):
        x, y = self.m.xy(lonlat)
        return np.array([self.A[0, 0] * x + self.A[0, 2], self.A[1, 1] * y + self.A[1, 2]])

def lerp_cam(m, keys, t):
    """keys: [(t, lon, lat, span)], log-span ve merkez eio ile interpolasyon."""
    if t <= keys[0][0]: k = keys[0]; return Cam(m, k[1], k[2], k[3])
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            u = eio(prog(t, a[0], b[0]))
            sp = math.exp(math.log(a[3]) * (1 - u) + math.log(b[3]) * u)
            return Cam(m, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, sp)
    k = keys[-1]; return Cam(m, k[1], k[2], k[3])

# ---------- çizim (BGR değil RGB; cv2 ile AA) ----------
S = 16
def P(p): return (int(round(p[0] * S)), int(round(p[1] * S)))
def circle(img, c, r, col, th=-1, a=1.0):
    if a <= 0: return
    o = img.copy() if a < 1 else img
    cv2.circle(o, P(c), int(r * S), col, th if th < 0 else max(1, int(th)), cv2.LINE_AA, 4)
    if a < 1: cv2.addWeighted(o, a, img, 1 - a, 0, img)
def line(img, pts, col, th, a=1.0):
    if a <= 0 or len(pts) < 2: return
    o = img.copy() if a < 1 else img
    cv2.polylines(o, [np.array([P(p) for p in pts], np.int32)], False, col, max(1, int(th)), cv2.LINE_AA, 4)
    if a < 1: cv2.addWeighted(o, a, img, 1 - a, 0, img)

def marker(img, c, t0, t, col=RED, r=13):
    """Kırmızı nokta + nabız halkası."""
    u = prog(t, t0, t0 + 0.4)
    if u <= 0: return
    rr = r * (0.3 + 0.7 * ease(u) + 0.15 * math.sin(min(u, 1) * math.pi))
    ph = ((t - t0) % 1.4) / 1.4
    circle(img, c, r + 40 * ph, col, 3, a=(1 - ph) * 0.8 * ease(u))
    circle(img, c, rr + 4, (250, 244, 230), -1, a=ease(u)); circle(img, c, rr, col, -1, a=ease(u))

def dashed(img, a, b, u, col, th=5, dash=22, gap=14):
    """a->b kesikli çizgi, u oranında çizilmiş."""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a)
    if L < 1 or u <= 0: return
    d = (b - a) / L; s = 0.0; end = L * clamp(u)
    while s < end:
        e = min(s + dash, end); line(img, [a + d * s, a + d * e], col, th); s += dash + gap

# ---------- PIL katmanları ----------
def to_pil(img): return Image.fromarray(img).convert("RGBA")
def from_pil(im): return np.array(im.convert("RGB"))

def text_size(f, s):
    b = f.getbbox(s); return b[2] - b[0], b[3] - b[1], b
def label(im, xy, s, size=34, col=(60, 48, 36), k="sans_b", a=1.0, anchor="mm", spacing=3, halo=(240, 232, 214)):
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay)
    f = font(k, size)
    s2 = " ".join(s) if spacing and k.startswith("sans") and s.isupper() and len(s) < 22 else s
    d.text(xy, s2, font=f, fill=halo + (int(220 * a),), anchor=anchor, stroke_width=5, stroke_fill=halo + (int(200 * a),))
    d.text(xy, s2, font=f, fill=col + (int(255 * a),), anchor=anchor)
    im.alpha_composite(lay)

def chip(im, xy, s, a=1.0, size=30, bg=(38, 34, 30), fg=(240, 226, 190), border=GOLD):
    """Üstte küçük başlık rozeti (T1 tarzı)."""
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); f = font("sans_b", size)
    s = "  ".join(s.split(" ")); w, h, b = text_size(f, s)
    x, y = xy; pad = 22
    box = (x - w / 2 - pad, y - h / 2 - 14, x + w / 2 + pad, y + h / 2 + 16)
    d.rounded_rectangle(box, 12, fill=bg + (int(230 * a),), outline=border + (int(255 * a),), width=3)
    d.text((x, y), s, font=f, fill=fg + (int(255 * a),), anchor="mm")
    im.alpha_composite(lay)

def card(im, box, a=1.0, bg=(36, 33, 30), border=GOLD, r=18):
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).rounded_rectangle((x0 + 8, y0 + 14, x1 + 8, y1 + 14), r, fill=(0, 0, 0, int(110 * a)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle(box, r, fill=bg + (int(236 * a),), outline=border + (int(255 * a),), width=3)
    im.alpha_composite(lay)

def year_card(im, cx, cy, big, small, a, sub=None):
    if a <= 0: return
    f = font("num", 170); w, h, _ = text_size(f, big)
    bw = max(w + 120, 520); card(im, (cx - bw / 2, cy - 150, cx + bw / 2, cy + 150 + (40 if sub else 0)), a)
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay)
    d.text((cx, cy - 92), "  ".join(small.split(" ")), font=font("sans_b", 30), fill=GOLD + (int(255 * a),), anchor="mm")
    d.text((cx, cy + 20), big, font=f, fill=(246, 236, 210, int(255 * a)), anchor="mm")
    if sub: d.text((cx, cy + 140), sub, font=font("serif_i", 40), fill=(220, 206, 176, int(255 * a)), anchor="mm")
    im.alpha_composite(lay)

def caption(im, word, a=1.0, y=1560):
    """Tek kelime altyazı: küçük, serif, koyu yarı saydam şerit."""
    if not word or a <= 0: return
    f = font("serif_b", 64); w, h, b = text_size(f, word)
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((W / 2 - w / 2 - 30, y - 50, W / 2 + w / 2 + 30, y + 46), 16, fill=(24, 22, 20, int(200 * a)))
    d.text((W / 2, y), word, font=f, fill=(250, 242, 222, int(255 * a)), anchor="mm")
    im.alpha_composite(lay)

def vignette(img, k=0.55):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2)
    v = np.clip(1 - k * np.clip(r - 0.55, 0, 1) ** 1.6, 0, 1)
    top = np.clip(yy / 260, 0.72, 1); bot = np.clip(1 - (yy - (H - 420)) / 420 * 0.45, 0.55, 1)
    return (v * top * np.where(yy > H - 420, bot, 1))[..., None].astype(np.float32)

class Words:
    def __init__(self, words): self.w = [w for w in words if w.get("type", "word") == "word"]
    def at(self, t):
        for x in self.w:
            if x["start"] - 0.02 <= t < x["end"] + 0.12:
                s = x["text"].strip("\"'“”.,:;!?")
                return s
        return None

# ---------- globe (ortografik, kare başına remap) ----------
class Globe:
    def __init__(self, tex_ppd=12, seed=5):
        self.m = Map(-180, 180, -90, 90, tex_ppd, seed=seed, grid=15)
    def render(self, lon0, lat0, R, cx, cy, ring_fn=None):
        xs = np.arange(W, dtype=np.float32); ys = np.arange(H, dtype=np.float32)
        x0, x1 = int(max(0, cx - R - 2)), int(min(W, cx + R + 2)); y0, y1 = int(max(0, cy - R - 2)), int(min(H, cy + R + 2))
        X, Y = np.meshgrid((xs[x0:x1] - cx) / R, -(ys[y0:y1] - cy) / R)
        rho2 = X * X + Y * Y; inside = rho2 <= 1
        Z = np.sqrt(np.clip(1 - rho2, 0, 1))
        la0, lo0 = math.radians(lat0), math.radians(lon0)
        lat = np.arcsin(np.clip(Z * math.sin(la0) + Y * math.cos(la0), -1, 1))
        lon = lo0 + np.arctan2(X, Z * math.cos(la0) - Y * math.sin(la0))
        mx = ((np.degrees(lon) + 180) % 360) * self.m.ppd; my = (90 - np.degrees(lat)) * self.m.ppd
        out = cv2.remap(self.m.img, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32)
        shade = (0.55 + 0.45 * Z)[..., None]
        out = out * shade
        if ring_fn is not None: out = ring_fn(out, lat, lon)
        # yumuşak kenar
        edge = np.clip((1 - np.sqrt(rho2)) * R / 1.5, 0, 1)[..., None]
        return (x0, y0, out, edge * inside[..., None])

def ang_dist(lat, lon, lat0d, lon0d):
    la0, lo0 = math.radians(lat0d), math.radians(lon0d)
    c = np.sin(lat) * math.sin(la0) + np.cos(lat) * math.cos(la0) * np.cos(lon - lo0)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))

# ---------- ses ----------
SR = 44100
def brown(n, seed):
    r = np.random.default_rng(seed); x = np.cumsum(r.standard_normal(n)); x -= np.convolve(x, np.ones(4410) / 4410, "same")
    return x / (np.abs(x).max() + 1e-9)
def lowpass(x, fc):
    a = math.exp(-2 * math.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(0, len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def boom(dur, seed, f=45.0):
    n = int(dur * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    env = np.exp(-t * 2.2) * (1 - np.exp(-t * 60))
    s = np.sin(2 * math.pi * f * t * (1 - 0.25 * t / dur)) * 0.8 + r.standard_normal(n) * 0.25
    k = np.ones(40) / 40; s = np.convolve(s, k, "same")
    return s * env

def write_audio(path, sig):
    sig = sig / (np.abs(sig).max() + 1e-9) * 0.7
    st = np.stack([sig, sig], 1); pcm = (st * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def encoder(path):
    return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", path], stdin=subprocess.PIPE)

# ================= RENKLİ KİT (referans: renkli harita + yakın gemiler) =================
C_SEA = (38, 118, 140); C_LAND = (178, 172, 104)
def color_map(lon0, lon1, lat0, lat1, ppd, extra=(), seed=3, world=True, kx=1.0):
    """Renkli kabartmalı harita: turkuaz deniz, yeşil-hardal kara, dağ gölgeleri."""
    m = Map(lon0, lon1, lat0, lat1, ppd, extra=extra, seed=seed, grid=0, world=world, kx=kx, relief=True, land=C_LAND, sea=C_SEA)
    h, w = m.h, m.w; img = m.img.astype(np.float32); msk = (m.mask.astype(np.float32) / 255)[..., None]
    veg = noise(h, w, max(60, int(ppd * 1.2)), seed + 20)[..., None]
    green = np.array((96, 140, 72), np.float32); ochre = np.array((196, 170, 96), np.float32)
    tint = green * veg + ochre * (1 - veg)
    img = img * (1 - msk * 0.45) + (img / np.array(C_LAND) * tint) * msk * 0.45
    m.img = np.clip(img, 0, 255).astype(np.uint8); return m

def header(im, left, title, right, a=1.0):
    """Üst başlık: sol tarih, orta başlık, sağ yer (referans düzeni)."""
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); A = int(255 * a)
    top = Image.new("RGBA", im.size); ImageDraw.Draw(top).rectangle((0, 0, W, 260), fill=(10, 20, 30, int(110 * a))); im.alpha_composite(top.filter(ImageFilter.GaussianBlur(40)))
    d.text((40, 150), left, font=font("sans_b", 30), fill=(236, 200, 120, A), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, int(160 * a)))
    d.text((W - 40, 150), right, font=font("sans_b", 30), fill=(236, 200, 120, A), anchor="rm", stroke_width=3, stroke_fill=(0, 0, 0, int(160 * a)))
    if title:
        d.text((W / 2, 230), title, font=font("serif_b", 52), fill=(255, 250, 238, A), anchor="mm", stroke_width=4, stroke_fill=(10, 14, 20, int(200 * a)))
        d.line([(W / 2 - 60, 272), (W / 2 + 60, 272)], fill=(236, 200, 120, A), width=3); d.regular_polygon((W / 2, 272, 7), 4, fill=(236, 200, 120, A))
    im.alpha_composite(lay)

def caption_w(im, word, a=1.0, y=1600):
    """Referans altyazı: beyaz kalın, gölgeli, kutusuz, küçük."""
    if not word or a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay)
    d.text((W / 2 + 3, y + 4), word, font=font("sans_b", 60), fill=(0, 0, 0, int(140 * a)), anchor="mm")
    d.text((W / 2, y), word, font=font("sans_b", 60), fill=(255, 255, 255, int(255 * a)), anchor="mm", stroke_width=4, stroke_fill=(16, 20, 26, int(220 * a)))
    im.alpha_composite(lay)

def tag(im, xy, s, bg=(150, 30, 30), fg=(255, 255, 255), size=30, a=1.0):
    """Haritada renkli etiket kutusu (Preveze/İspanya etiketleri gibi)."""
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); f = font("sans_b", size); w, h, _ = text_size(f, s)
    x, y = xy; d.rounded_rectangle((x - w / 2 - 14, y - h / 2 - 10, x + w / 2 + 14, y + h / 2 + 12), 6, fill=bg + (int(240 * a),), outline=(255, 255, 255, int(200 * a)), width=2)
    d.text((x, y), s, font=f, fill=fg + (int(255 * a),), anchor="mm"); im.alpha_composite(lay)

def soldier(d, x, y, s, coat, hat="shako", a=255, pose=0.0):
    """Küçük renkli asker figürü (ordu bloklarında)."""
    d.rectangle((x - 4 * s, y - 10 * s, x + 4 * s, y + 2 * s), fill=coat + (a,))
    d.line([(x - 2 * s, y + 2 * s), (x - 3 * s + pose * s, y + 12 * s)], fill=(40, 34, 30, a), width=max(1, int(2 * s)))
    d.line([(x + 2 * s, y + 2 * s), (x + 3 * s - pose * s, y + 12 * s)], fill=(40, 34, 30, a), width=max(1, int(2 * s)))
    d.ellipse((x - 3 * s, y - 16 * s, x + 3 * s, y - 10 * s), fill=(236, 200, 168, a))
    if hat == "shako": d.rectangle((x - 3 * s, y - 21 * s, x + 3 * s, y - 15 * s), fill=(30, 30, 34, a))
    elif hat == "turban": d.ellipse((x - 4 * s, y - 21 * s, x + 4 * s, y - 14 * s), fill=(246, 244, 236, a))
    elif hat == "fur": d.ellipse((x - 4 * s, y - 22 * s, x + 4 * s, y - 14 * s), fill=(70, 50, 36, a))
    d.line([(x + 5 * s, y - 18 * s), (x + 5 * s, y + 4 * s)], fill=(70, 60, 50, a), width=max(1, int(s)))

def army(im, c, coat, flag, n=(4, 3), s=2.2, hat="shako", label=None, a=1.0, t=0.0, march=False):
    """Bayraklı renkli ordu bloğu."""
    if a <= 0: return
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); A = int(255 * a); x0, y0 = c
    cols, rows = n; dx, dy = 14 * s, 13 * s
    d.ellipse((x0 - cols * dx * 0.62, y0 + rows * dy * 0.35, x0 + cols * dx * 0.62, y0 + rows * dy * 0.75), fill=(0, 0, 0, int(60 * a)))
    for r in range(rows):
        for k in range(cols):
            x = x0 + (k - (cols - 1) / 2) * dx + (r % 2) * dx * 0.3; y = y0 + (r - (rows - 1) / 2) * dy
            soldier(d, x, y, s * 0.9, coat, hat, A, pose=(math.sin(t * 8 + k + r) * 1.5 if march else 0))
    fx, fy = x0 - cols * dx * 0.5, y0 - rows * dy * 0.5 - 30 * s
    d.line([(fx, fy), (fx, fy + 34 * s)], fill=(60, 50, 40, A), width=max(2, int(1.5 * s)))
    d.polygon([(fx, fy), (fx + 20 * s, fy + 3 * s + math.sin(t * 5) * s), (fx, fy + 11 * s)], fill=flag + (A,))
    im.alpha_composite(lay)
    if label: tag(im, (x0, y0 + rows * dy * 0.5 + 34 * s), label, bg=coat, size=26, a=a)

def arrow(im, pts, u, col=(200, 40, 40), w=26, a=1.0):
    """Çizilerek ilerleyen kalın ok (Bezier/çoklu nokta)."""
    if u <= 0 or a <= 0: return
    P = np.array(pts, float); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); L = seg.sum() * clamp(u)
    out = [P[0]]; acc = 0
    for p, q, l in zip(P, P[1:], seg):
        if acc + l >= L: out.append(p + (q - p) * ((L - acc) / l)); break
        out.append(q); acc += l
    out = np.array(out)
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); A = int(240 * a)
    d.line([tuple(p) for p in out], fill=(20, 16, 14, int(90 * a)), width=int(w + 10), joint="curve")
    d.line([tuple(p) for p in out], fill=col + (A,), width=int(w), joint="curve")
    if len(out) >= 2:
        tip = out[-1]; v = out[-1] - out[-2]; v = v / (np.linalg.norm(v) + 1e-6); n = np.array((-v[1], v[0]))
        d.polygon([tuple(tip + v * w * 1.6), tuple(tip + n * w * 1.3), tuple(tip - n * w * 1.3)], fill=col + (A,))
    im.alpha_composite(lay)

def galleon(im, x, y, L, hull=(130, 80, 44), sail=(236, 222, 186), cross=(200, 40, 40), flag=None, a=1.0, t=0.0, oars=False, tilt=0.0, slack=0.0):
    """Yandan renkli yelkenli (kalyon / kadırga). L = gövde boyu px."""
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); A = int(255 * a); s = L / 600.0
    bob = math.sin(t * 2.2 + x * 0.01) * 6 * s
    def P(px, py):
        c, sn = math.cos(tilt), math.sin(tilt); return (x + (px * c - py * sn) * s, y + bob + (px * sn + py * c) * s)
    if oars:
        for i in range(14):
            ox = -230 + i * 34; ph = math.sin(t * 4 + i * 0.3) * 18
            d.line([P(ox, 10), P(ox - 30 + ph, 95)], fill=(90, 60, 40, A), width=max(2, int(4 * s)))
        d.polygon([P(-300, -10), P(300, -10), P(330, -40), P(260, 40), P(-260, 40), P(-320, -30)], fill=hull + (A,))
        d.line([P(-300, 5), P(300, 5)], fill=(236, 200, 120, A), width=max(2, int(6 * s)))
        for k in range(10): d.ellipse([P(-240 + k * 50 - 9, -28), P(-240 + k * 50 + 9, -10)], fill=(240, 236, 226, A))
        for mx, h in ((-60, 380), (130, 300)):
            d.line([P(mx, -10), P(mx, -h)], fill=(80, 56, 36, A), width=max(3, int(8 * s)))
            d.polygon([P(mx - 10, -h + 10), P(mx + 170 * (1 if mx < 0 else 0.8), -h * 0.25), P(mx - 10, -h * 0.25)], fill=sail + (A,), outline=(150, 130, 100, A))
        d.pieslice([P(200, -160), P(320, -40)], 180, 360, fill=(190, 40, 40, A))
    else:
        d.polygon([P(-300, -60), P(-260, -110), P(-170, -100), P(-150, -40), P(220, -40), P(250, -90), P(320, -80), P(290, 40), P(-250, 50)], fill=hull + (A,))
        d.line([P(-260, 0), P(290, 0)], fill=(60, 40, 26, A), width=max(2, int(5 * s)))
        for k in range(8): d.rectangle([P(-200 + k * 55, -20), P(-188 + k * 55, -8)], fill=(40, 28, 20, A))
        for mx, h, w in ((-180, 330, 110), (0, 420, 140), (170, 340, 110)):
            d.line([P(mx, -40), P(mx, -h)], fill=(80, 56, 36, A), width=max(3, int(8 * s)))
            for j, (top, bot) in enumerate(((-h + 20, -h * 0.62), (-h * 0.58, -h * 0.2))):
                bw = w * (0.85 if j == 0 else 1.0); bot = bot - (bot - top) * 0.35 * slack; bb = bw * (1 - 0.45 * slack)
                d.polygon([P(mx - bw / 2, top), P(mx + bw / 2, top), P(mx + bb / 2 + 8, bot), P(mx - bb / 2 - 8, bot)], fill=sail + (A,), outline=(150, 130, 100, A))
                if cross:
                    cx, cy = mx, (top + bot) / 2; e = (bot - top) * 0.32
                    d.line([P(cx - e, cy - e), P(cx + e, cy + e)], fill=cross + (A,), width=max(3, int(9 * s))); d.line([P(cx + e, cy - e), P(cx - e, cy + e)], fill=cross + (A,), width=max(3, int(9 * s)))
    if flag:
        mx = -60 if oars else 0; h = 380 if oars else 420
        d.polygon([P(mx, -h - 10), P(mx + 70, -h + 10 + math.sin(t * 6) * 6), P(mx, -h + 30)], fill=flag + (A,))
    # su çizgisi köpüğü
    d.line([P(-280, 44), P(280, 44)], fill=(230, 240, 240, int(140 * a)), width=max(2, int(6 * s)))
    im.alpha_composite(lay)

def sea_bg(seed=4, top=(60, 120, 150), bot=(20, 62, 88), hz=None):
    """Referanstaki gibi dokulu mavi deniz arka planı (tam ekran)."""
    yy = np.linspace(0, 1, H)[:, None, None]; img = np.array(top) * (1 - yy) + np.array(bot) * yy
    img = img * (0.92 + 0.12 * noise(H, W, 30, seed)[..., None])
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil); r = np.random.default_rng(seed)
    for _ in range(900):
        x, y = int(r.integers(0, W)), int(r.integers(0, H)); w = int(r.integers(10, 40)); d.arc((x, y, x + w, y + w // 3), 200, 340, fill=(150, 200, 214), width=2)
    return np.array(pil)

def vgrad(c1, c2, w=W, h=H):
    yy = np.linspace(0, 1, h)[:, None, None]; return np.broadcast_to(np.array(c1, np.float32) * (1 - yy) + np.array(c2, np.float32) * yy, (h, w, 3)).copy()

def rider(d, x, y, s, coat=(180, 30, 36), horse=(120, 80, 50), wings=True, t=0.0, a=255):
    """Yandan dörtnala süvari (kanatlı hüsar)."""
    g = math.sin(t * 14 + x * 0.05)
    for k, (lx, ph) in enumerate(((-26, 0), (-18, 1.6), (22, 0.8), (30, 2.4))):
        sw = math.sin(t * 14 + ph + x * 0.05) * 14
        d.line([(x + lx * s, y + 6 * s), (x + (lx + sw) * s, y + 34 * s)], fill=tuple(int(c * 0.8) for c in horse) + (a,), width=max(2, int(5 * s)))
    d.ellipse((x - 36 * s, y - 14 * s + g * s, x + 36 * s, y + 16 * s + g * s), fill=horse + (a,))
    d.polygon([(x + 26 * s, y - 6 * s + g * s), (x + 48 * s, y - 34 * s + g * s), (x + 60 * s, y - 28 * s + g * s), (x + 40 * s, y + 2 * s + g * s)], fill=horse + (a,))
    d.line([(x - 36 * s, y - 4 * s), (x - 52 * s, y + 10 * s)], fill=(60, 40, 30, a), width=max(2, int(5 * s)))
    d.rectangle((x - 8 * s, y - 44 * s + g * s, x + 10 * s, y - 10 * s + g * s), fill=coat + (a,))
    d.ellipse((x - 7 * s, y - 60 * s + g * s, x + 9 * s, y - 44 * s + g * s), fill=(236, 200, 168, a))
    d.pieslice((x - 9 * s, y - 66 * s + g * s, x + 11 * s, y - 50 * s + g * s), 180, 360, fill=(200, 200, 210, a))
    d.line([(x + 6 * s, y - 34 * s + g * s), (x + 70 * s, y - 70 * s + g * s)], fill=(90, 70, 50, a), width=max(2, int(3 * s)))
    d.polygon([(x + 70 * s, y - 70 * s + g * s), (x + 84 * s, y - 72 * s + g * s), (x + 74 * s, y - 62 * s + g * s)], fill=(200, 40, 40, a))
    if wings:
        for j in range(7):
            ang = math.radians(200 + j * 14); r1, r2 = 20 * s, 62 * s
            d.line([(x - 10 * s + math.cos(ang) * r1, y - 30 * s + g * s + math.sin(ang) * r1), (x - 10 * s + math.cos(ang) * r2, y - 30 * s + g * s + math.sin(ang) * r2)], fill=(248, 246, 238, a), width=max(2, int(4 * s)))
