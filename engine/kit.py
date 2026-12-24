"""Bölüm iskeleti: ses (aud/<ad>.json) -> cümle zamanları, sahne kesmeleri, başlık, altyazı, fon sesi, render.
Bölüm dosyası yalnız sahne fonksiyonlarını ve cümle numarasına bağlı kesmeleri tanımlar.
Kullanım: python3 ep_x.py words.json out.mp4 [--still t1,t2,...]  (words.json yok sayılır, aud/<ad>.json okunur)"""
import json, math, multiprocessing as mp, os, sys, threading
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import tarih as T
from tarih import W, H, FPS, ease, eio, prog, fade, clamp

ROOT = os.path.dirname(T.HERE)

class Ep:
    def __init__(self, name):
        aj = json.load(open(os.path.join(ROOT, "aud", name + ".json")))
        self.name, self.words = name, aj["words"]
        self.cap = T.Words(self.words)
        self.S = []; st = None
        for w in self.words:
            if st is None: st = w["start"]
            if w["text"].rstrip("\"'”’").endswith((".", "?", "!")):
                self.S.append((st, w["end"])); st = None
        if st is not None: self.S.append((st, self.words[-1]["end"]))
        self.DUR = round(self.words[-1]["end"] + 0.9, 2)
    def s(self, i):  # kesirli i: cümlenin içindeki en yakın kelime başı (örn. 3.5)
        if i == int(i): return self.S[int(i)][0]
        a, b = self.S[int(i)]; x = a + (i - int(i)) * (b - a); return min((w["start"] for w in self.words), key=lambda s: abs(s - x))
    def e(self, i): return self.S[i][1]
    def at(self, frag, after=0.0):
        """frag ile başlayan ilk kelimenin başlangıcı (after'dan sonra)."""
        tl = lambda x: x.replace("İ", "i").replace("I", "ı").lower()
        f = tl(frag)
        for w in self.words:
            if w["start"] >= after - 1e-6 and tl(w["text"]).strip("\"'“”.,:;!?").startswith(f): return w["start"]
        raise KeyError(frag)


_KARE = None
def _kare_ciz(i): return _KARE(i)
def paralel_yaz(kare, n, boru, parca=8):
    """kare(0..n-1) -> bytes; bütün çekirdeklerde çizilir, boruya sırayla yazılır. En çok 64 kare bellekte bekler."""
    global _KARE
    _KARE = kare; sira = threading.Semaphore(64)
    def isler():
        for i in range(n): sira.acquire(); yield i
    with mp.get_context("fork").Pool(os.cpu_count() or 2, initializer=cv2.setNumThreads, initargs=(1,)) as havuz:
        try:
            for i, b in enumerate(havuz.imap(_kare_ciz, isler(), chunksize=parca)):
                boru.write(b); sira.release()
                if i % 300 == 0: print(i, flush=True)
        finally: sira.release(n)  # hata olursa iş dağıtıcı kilitli kalmasın

def run(ep, cuts, heads, audio_fn, vig=0.4):
    """cuts: [(cümle_no, sahne_fn)] -> sahne_fn(t, a, b). heads: {cümle_no: (sol, başlık, sağ)}."""
    A = [0.0] + [ep.s(i) - 0.12 for i, _ in cuts[1:]]
    B = A[1:] + [ep.DUR]
    SC = [(a, b, f) for a, b, (_, f) in zip(A, B, cuts)]
    hk = sorted(heads); HT = [((0.0 if i == hk[0] else ep.s(i) - 0.12), heads[i]) for i in hk]
    VIG = T.vignette(None, vig)
    def scene(t):
        for a, b, f in SC:
            if a <= t < b: return f(t, a, b)
        a, b, f = SC[-1]; return f(t, a, b)
    def frame(t):
        im = scene(t).convert("RGBA")
        for k, (a, b, f) in enumerate(SC):
            if k and a <= t < a + 0.3:
                pa, pb, pf = SC[k - 1]; im = Image.blend(pf(a - 0.01, pa, pb).convert("RGBA"), im, ease((t - a) / 0.3))
        img = (T.from_pil(im).astype(np.float32) * VIG).astype(np.uint8); im = T.to_pil(img)
        h = None
        for a, v in HT:
            if t >= a: h = v
        if h: T.header(im, *h)
        T.caption_w(im, ep.cap.at(t)); return T.from_pil(im)
    OUT = sys.argv[2]
    if "--still" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")]
        ims = [cv2.resize(frame(t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts]
        cols = 6; rows = [np.hstack(ims[i:i + cols] + [np.zeros_like(ims[0])] * (cols - len(ims[i:i + cols]))) for i in range(0, len(ims), cols)]
        os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
        cv2.imwrite(OUT, np.vstack(rows)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 85]); return
    wav = OUT + ".wav"; T.write_audio(wav, audio_fn(ep.DUR))
    vid = OUT + ".v.mp4"; p = T.encoder(vid)
    paralel_yaz(lambda i: frame(i / FPS).tobytes(), int(ep.DUR * FPS), p.stdin)
    p.stdin.close(); assert p.wait() == 0
    os.system(f'ffmpeg -y -v error -i {vid} -i {wav} -c:v copy -c:a aac -b:a 160k -shortest {OUT} && rm {vid} {wav}')

# ================= SES =================
SR = T.SR
def lp(x, fc):
    """Hızlı tek kutuplu alçak geçiren (FFT)."""
    n = len(x); a = math.exp(-2 * math.pi * fc / SR); L = int(min(n, 8 * SR / (2 * math.pi * fc) + 16))
    k = (1 - a) * a ** np.arange(L); N = 1 << int(math.ceil(math.log2(n + L)))
    return np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(k, N), N)[:n]
def noise(n, seed): return np.random.default_rng(seed).standard_normal(n)
class Mix:
    def __init__(self, dur): self.n = int(dur * SR); self.x = np.zeros(self.n)
    def add(self, t0, s, g=1.0):
        i = int(t0 * SR); j = min(self.n, i + len(s))
        if j > i: self.x[i:j] += s[: j - i] * g
    def bed(self, s, g=1.0): self.add(0, np.resize(s, self.n), g)
    def out(self):
        n = self.n; fi = np.minimum(1, np.arange(n) / (0.8 * SR)); fo = np.minimum(1, (n - np.arange(n)) / (1.5 * SR))
        return self.x * fi * fo
def sea(dur, seed=1):  # dalga: yavaş kabaran yumuşak gürültü
    n = int(dur * SR); t = np.arange(n) / SR; s = lp(noise(n, seed), 500)
    sw = 0.55 + 0.45 * np.sin(2 * math.pi * t / 6.5) ** 2; return s / (np.abs(s).max() + 1e-9) * sw
def wind(dur, seed=2, fc=700):
    n = int(dur * SR); t = np.arange(n) / SR; s = lp(noise(n, seed), fc)
    g = 0.6 + 0.4 * np.sin(2 * math.pi * t / 9 + 1) * np.sin(2 * math.pi * t / 4.3); return s / (np.abs(s).max() + 1e-9) * g
def drone(dur, f=55, seed=3):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * math.pi * f * t) + 0.5 * np.sin(2 * math.pi * f * 1.5 * t) + 0.3 * np.sin(2 * math.pi * f * 2.01 * t)
    return s * (0.7 + 0.3 * np.sin(2 * math.pi * t / 7)) * 0.5
def boom(dur=1.2, seed=0, f=48): return T.boom(dur, seed, f)
def hit(seed=0, f=110, dur=0.35): return T.boom(dur, seed, f)
def crackle(dur, seed=5, rate=14):
    n = int(dur * SR); r = np.random.default_rng(seed); s = np.zeros(n)
    for i in r.integers(0, n - 400, int(dur * rate)): s[i:i + 300] += r.standard_normal(300) * np.hanning(300) * r.random()
    return lp(s, 3000)
def gallop(dur, seed=6, bpm=330):
    n = int(dur * SR); s = np.zeros(n); k = 0; r = np.random.default_rng(seed); step = 60 / bpm
    while k * step < dur - 0.2:
        i = int(k * step * SR); c = T.boom(0.12, seed + k, 140 + 30 * r.random()); s[i:i + len(c)] += c[: n - i] * (0.6 + 0.4 * (k % 3 == 0)); k += 1
    return s
def bell(f=420, dur=2.5):
    t = np.arange(int(dur * SR)) / SR; return (np.sin(2 * math.pi * f * t) + 0.4 * np.sin(2 * math.pi * f * 2.76 * t)) * np.exp(-t * 2.2)
def tone(f, dur, a=0.02, r=0.4):
    t = np.arange(int(dur * SR)) / SR; env = np.minimum(1, t / a) * np.minimum(1, (dur - t) / r)
    return np.sin(2 * math.pi * f * t) * env

# ================= GÖRSEL BLOKLAR =================
def bg(c1, c2):
    return Image.fromarray(np.clip(T.vgrad(c1, c2), 0, 255).astype(np.uint8)).convert("RGBA")
def layer(): return Image.new("RGBA", (W, H))

_SEA = {}
def sea_side(t, hz=900, sky=((120, 176, 214), (236, 214, 170)), water=((46, 128, 150), (18, 60, 84)), seed=3, night=0.0, swell=1.0, speed=1.0):
    """Yandan deniz sahnesi: gök + ufuk + kayan dalga sıraları. PIL RGBA döner."""
    key = (hz, sky, water, seed)
    if key not in _SEA:
        yy = np.linspace(0, 1, H)[:, None, None]
        s = np.array(sky[0]) * (1 - yy / (hz / H)) + np.array(sky[1]) * (yy / (hz / H))
        wy = np.clip((yy - hz / H) / (1 - hz / H), 0, 1); w = np.array(water[0]) * (1 - wy) + np.array(water[1]) * wy
        img = np.where(yy < hz / H, s, w); img = np.broadcast_to(img, (H, W, 3)).astype(np.float32)
        n = T.noise(H, W, 40, seed)[..., None]; img = img * np.where(yy < hz / H, 1.0, 0.94 + 0.1 * n)
        _SEA[key] = np.clip(img, 0, 255).astype(np.uint8)
    base = _SEA[key]
    if night:
        base = (base.astype(np.float32) * (1 - 0.62 * night) + np.array((10, 16, 40)) * 0.62 * night).astype(np.uint8)
    im = Image.fromarray(base).convert("RGBA"); lay = layer(); d = ImageDraw.Draw(lay)
    for r_ in range(26):  # dalga sıraları: uzakta ince, yakında kalın
        k = r_ / 25; y = hz + 8 + (H - hz) * k ** 1.6; amp = 3 + 12 * k * swell; wl = 40 + 160 * k
        off = (t * (20 + 60 * k) * speed + r_ * 37) % wl
        col = (200, 228, 236, int(40 + 90 * k))
        for x0 in np.arange(-wl + off, W + wl, wl):
            d.arc((x0, y - amp, x0 + wl * 0.6, y + amp), 200, 340, fill=col, width=max(1, int(1 + 3 * k)))
    im.alpha_composite(lay); return im

def smoke(im, pts, t, t0, col=(236, 232, 222), n=6, spread=140, rise=260, a=0.8, seed=0):
    """Top dumanı: t0'dan sonra yükselen yuvarlak bulutlar."""
    lay = layer(); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for (x, y) in pts:
        for i in range(n):
            ph = (t - t0) * 0.35 + i / n
            if t < t0: continue
            ph = ph % 1.0; rr = 30 + ph * spread; dx = (r.random() - 0.5) * 80
            d.ellipse((x + dx - rr, y - ph * rise - rr, x + dx + rr, y - ph * rise + rr), fill=col + (int(170 * a * (1 - ph)),))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))

def flash(im, pts, t, times, size=60):
    lay = layer(); d = ImageDraw.Draw(lay)
    for (x, y), t0 in zip(pts, times):
        u = (t - t0) / 0.25
        if 0 <= u < 1:
            s = size * (0.6 + 0.8 * u); d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 214, 120, int(255 * (1 - u))))
    im.alpha_composite(lay)

def fire(d, x, y, s, t, seed=0, a=1.0):
    for k in range(3):
        fl = (70 + 40 * math.sin(t * 9 + seed * 1.7 + k)) * s; w = (46 - k * 12) * s
        d.polygon([(x - w, y), (x + math.sin(t * 7 + k) * 8 * s, y - fl + k * 14 * s), (x + w, y)], fill=[(250, 200, 80), (246, 130, 40), (220, 60, 30)][k] + (int(230 * a),))

def stars(im, a=1.0, seed=2, ymax=800):
    lay = layer(); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for _ in range(140):
        x, y = r.random() * W, r.random() * ymax; s = r.random() * 2.2 + 0.6
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 250, 230, int(200 * a * r.random())))
    im.alpha_composite(lay)

def moon(im, x, y, r=70, a=1.0):
    lay = layer(); d = ImageDraw.Draw(lay)
    for k in range(6): d.ellipse((x - r - k * 18, y - r - k * 18, x + r + k * 18, y + r + k * 18), fill=(255, 246, 210, int(18 * a)))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 244, 220, int(255 * a))); im.alpha_composite(lay)

def ship_icon(im, p, L, col=(150, 40, 40), sail=(250, 246, 236), a=1.0, t=0.0, oars=False, flip=False):
    """Haritada küçük yandan gemi simgesi (gölgeli, büyük okunur)."""
    lay = layer(); d = ImageDraw.Draw(lay); x, y = p; s = L / 100.0; A = int(255 * a); f = -1 if flip else 1
    y += math.sin(t * 2 + x * 0.05) * 2
    d.ellipse((x - 55 * s, y + 6 * s, x + 55 * s, y + 20 * s), fill=(0, 0, 0, int(60 * a)))
    d.polygon([(x - 50 * s * f, y - 8 * s), (x + 55 * s * f, y - 8 * s), (x + 40 * s * f, y + 10 * s), (x - 42 * s * f, y + 10 * s)], fill=(110, 70, 40, A))
    if oars:
        for i in range(6): d.line([(x - 30 * s + i * 12 * s, y + 6 * s), (x - 36 * s + i * 12 * s, y + 20 * s)], fill=(80, 56, 36, A), width=max(1, int(2 * s)))
        d.line([(x, y - 8 * s), (x, y - 62 * s)], fill=(80, 56, 36, A), width=max(2, int(3 * s)))
        d.polygon([(x - 2 * s, y - 60 * s), (x + 30 * s * f, y - 16 * s), (x - 2 * s, y - 16 * s)], fill=sail + (A,))
    else:
        for mx, h in ((-20, 60), (8, 74), (34, 56)):
            mx *= f; d.line([(x + mx * s, y - 8 * s), (x + mx * s, y - h * s)], fill=(80, 56, 36, A), width=max(2, int(3 * s)))
            d.rectangle((x + (mx - 11) * s, y - (h - 6) * s, x + (mx + 11) * s, y - 16 * s), fill=sail + (A,))
    d.polygon([(x + (8 * f) * s, y - 74 * s), (x + (8 + 18 * f) * s, y - 70 * s), (x + 8 * f * s, y - 64 * s)], fill=col + (A,))
    im.alpha_composite(lay)

def fleet(im, c, n, L, col, t, a=1.0, oars=False, flip=False, seed=0, spread=(260, 160)):
    r = np.random.default_rng(seed); pts = [(c[0] + (r.random() - 0.5) * spread[0], c[1] + (r.random() - 0.5) * spread[1]) for _ in range(n)]
    for p in sorted(pts, key=lambda q: q[1]): ship_icon(im, p, L, col=col, a=a, t=t, oars=oars, flip=flip)

def people(d, x0, y0, n, cols=10, s=1.0, col=(60, 50, 40), gone=0, gone_col=(190, 180, 170), a=255):
    """İnsan simgesi ızgarası (sayı karşılaştırma)."""
    for i in range(n):
        x = x0 + (i % cols) * 34 * s; y = y0 + (i // cols) * 54 * s; c = gone_col if i >= n - gone else col
        d.ellipse((x - 8 * s, y - 30 * s, x + 8 * s, y - 14 * s), fill=c + (a,)); d.rounded_rectangle((x - 11 * s, y - 12 * s, x + 11 * s, y + 16 * s), 6, fill=c + (a,))

def big_text(im, xy, s, size=96, col=(255, 248, 232), a=1.0, k="serif_b", stroke=(20, 16, 12)):
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text(xy, s, font=T.font(k, size), fill=col + (int(255 * a),), anchor="mm", stroke_width=max(3, size // 18), stroke_fill=stroke + (int(220 * a),))
    im.alpha_composite(lay)

def paper(w=W, h=H, seed=7, base=(236, 220, 186)):
    img = np.ones((h, w, 3), np.float32) * np.array(base); n = T.noise(h, w, 50, seed)[..., None]; n2 = T.noise(h, w, 6, seed + 1)[..., None]
    img = img * (0.88 + 0.12 * n) * (0.97 + 0.04 * n2); return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")

def mountains(d, y, h, col, seed=0, peaks=7, snow=None, w=W, x0=0):
    r = np.random.default_rng(seed); xs = np.linspace(x0 - 100, x0 + w + 100, peaks * 2 + 1); pts = [(x0 - 100, y + 400)]
    tops = []
    for i, x in enumerate(xs):
        yy = y - (h * (0.55 + 0.45 * r.random()) if i % 2 else h * 0.15 * r.random()); pts.append((x, yy))
        if i % 2: tops.append((x, yy))
    pts.append((x0 + w + 100, y + 400)); d.polygon(pts, fill=col)
    if snow:
        for (x, yy) in tops:
            d.polygon([(x, yy), (x - 70, yy + 90), (x - 30, yy + 70), (x, yy + 100), (x + 35, yy + 72), (x + 70, yy + 90)], fill=snow)

def snowfall(im, t, n=220, a=1.0, seed=1, speed=1.0):
    lay = layer(); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for _ in range(n):
        x0, y0, v, s = r.random() * W, r.random() * H, 0.5 + r.random(), 2 + r.random() * 5
        x = (x0 + t * 50 * v * speed + math.sin(t + y0) * 20) % W; y = (y0 + t * 200 * v * speed) % H
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, int(220 * a)))
    im.alpha_composite(lay)

def tilt(im, ang, scale=1.0):
    """Hafif dönme/yakınlaşma (titreşimsiz, alt-piksel)."""
    M = cv2.getRotationMatrix2D((W / 2, H / 2), ang, scale)
    return Image.fromarray(cv2.warpAffine(np.array(im), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))

def zoom(im, s, cx=W / 2, cy=H / 2):
    M = np.array([[s, 0, cx - s * cx], [0, s, cy - s * cy]], np.float32)
    return Image.fromarray(cv2.warpAffine(np.array(im), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
