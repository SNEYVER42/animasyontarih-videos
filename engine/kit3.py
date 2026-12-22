"""kit3: cairo ile gölgeli, katmanlı sahneler — insan, süvari, kalabalık, kale, çadır, şehir, top, doğa.
Sahne: S = Sc(bg("ad", cizim_fn)); S.c üzerine alt-piksel çizim; S.pil(zoom=..) -> PIL RGBA (T.tag vb. ile devam edilir)."""
import math
import numpy as np, cv2
import cairocffi as C
from PIL import Image
import tarih as T
from tarih import W, H, ease, prog, fade, clamp

def rgb(c, k=1.0): return tuple(clamp(v / 255.0 * k) for v in c[:3])
def mix(a, b, u): return tuple(a[i] * (1 - u) + b[i] * u for i in range(3))
def setc(c, col, a=1.0, k=1.0): c.set_source_rgba(*rgb(col, k), a)
def lg(x0, y0, x1, y1, *st):
    g = C.LinearGradient(x0, y0, x1, y1)
    for o, col, *a in st: g.add_color_stop_rgba(o, *rgb(col), a[0] if a else 1.0)
    return g
def rg(x, y, r, *st):
    g = C.RadialGradient(x, y, 0, x, y, r)
    for o, col, *a in st: g.add_color_stop_rgba(o, *rgb(col), a[0] if a else 1.0)
    return g
def poly(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
def smooth(c, pts, close=True):
    """Catmull-Rom -> Bezier yumuşak eğri."""
    n = len(pts); g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n - 1, i))])
    c.move_to(*pts[0])
    for i in range(n if close else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if close: c.close_path()
def fs(c, col, a=1.0, ol=0.32, lw=3.0):
    """Doldur + koyu kontur. col renk ya da gradyan."""
    if isinstance(col, tuple): setc(c, col, a); dk = col
    else: c.set_source(col); dk = (60, 44, 36)
    if lw: c.fill_preserve(); setc(c, dk, a, ol); c.set_line_width(lw); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    else: c.fill()
def shade(col, x0, x1): return lg(x0, 0, x1, 0, (0, mix(col, (255, 255, 255), 0.18)), (0.45, col), (1, tuple(v * 0.6 for v in col)))
def ell(c, x, y, rx, ry, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(max(rx, .01), max(ry, .01)); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def limb(c, pts, w, col, a=1.0, lw=3.0):
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for ww, k in ((w + 2 * lw, 0.32), (w, 1.0)):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; setc(c, col, a, k); c.set_line_width(ww); c.stroke()

# ---------------- yüzey ----------------
_BG, _SP = {}, {}
def bg(key, fn, grain=0.035, seed=1):
    if key not in _BG:
        s = C.ImageSurface(C.FORMAT_ARGB32, W, H); fn(C.Context(s)); s.flush()
        a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32)
        n = T.noise(H, W, 26, seed)[..., None]; n2 = T.noise(H, W, 4, seed + 5)[..., None]
        a[..., :3] *= (1 - grain) + grain * (1.3 * n + 0.7 * n2); a[..., 3] = 255
        _BG[key] = np.clip(a, 0, 255).astype(np.uint8)
    return _BG[key]
class Sc:
    def __init__(self, base): self.a = base.copy(); self.s = C.ImageSurface(C.FORMAT_ARGB32, W, H, self.a.reshape(-1).data, W * 4); self.c = C.Context(self.s)
    def pil(self, z=1.0, cx=W / 2, cy=1000, dx=0.0, dy=0.0):
        self.s.flush(); im = cv2.cvtColor(self.a, cv2.COLOR_BGRA2RGB)
        if z != 1.0 or dx or dy:
            M = np.array([[z, 0, cx - z * cx + dx], [0, z, cy - z * cy + dy]], np.float32)
            im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return Image.fromarray(im).convert("RGBA")
def sprite(key, w, h, ox, oy, fn):
    if key not in _SP:
        s = C.ImageSurface(C.FORMAT_ARGB32, int(w), int(h)); c = C.Context(s); c.translate(ox, oy); fn(c); _SP[key] = (s, ox, oy)
    return _SP[key]
def stamp(c, sp, x, y, s=1.0, flip=False, a=1.0):
    su, ox, oy = sp; c.save(); c.translate(x, y); c.scale(-s if flip else s, s); c.set_source_surface(su, -ox, -oy)
    c.get_source().set_filter(C.FILTER_GOOD if s < 0.6 else C.FILTER_BILINEAR); c.paint_with_alpha(a) if a < 1 else c.paint(); c.restore()

# ---------------- doğa ----------------
def sky(c, *cols, y1=1200):
    c.set_source(lg(0, 0, 0, y1, *[(i / (len(cols) - 1), q) for i, q in enumerate(cols)])); c.paint()
def glow(c, x, y, r, col=(255, 210, 130), a=0.6):
    c.set_source(rg(x, y, r, (0, col, a), (0.35, col, a * 0.45), (1, col, 0.0))); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.fill()
def sun(c, x, y, r=70, col=(255, 236, 190)): glow(c, x, y, r * 7, col, 0.7); ell(c, x, y, r, r); setc(c, col, 0.95); c.fill()
def moon(c, x, y, r=60):
    glow(c, x, y, r * 6, (170, 190, 240), 0.45); ell(c, x, y, r, r); setc(c, (244, 240, 220)); c.fill()
    for dx, dy, q in ((-18, -10, 12), (16, 14, 16), (8, -24, 8)): ell(c, x + dx * r / 60, y + dy * r / 60, q * r / 60, q * r / 60); setc(c, (214, 210, 196), .7); c.fill()
def stars(c, n=150, ymax=900, seed=3):
    r = np.random.default_rng(seed)
    for _ in range(n): ell(c, r.random() * W, r.random() * ymax, *(2 * [0.8 + 2 * r.random()])); setc(c, (255, 250, 226), 0.3 + 0.7 * r.random()); c.fill()
def clouds(c, y0, y1, n=6, seed=1, col=(255, 255, 255), a=0.75, s=1.0):
    r = np.random.default_rng(seed)
    for i in range(n):
        x, y, w = r.random() * W, y0 + (y1 - y0) * r.random(), (150 + 170 * r.random()) * s
        for k in range(9):
            u = k / 8 - 0.5; q = w * (0.34 - 0.5 * u * u) * (0.8 + 0.4 * r.random()); cx, cy = x + u * w * 1.7, y - q * 0.35
            c.set_source(rg(cx, cy, q * 1.2, (0, col, a), (0.65, col, a * 0.7), (1, col, 0))); c.rectangle(cx - q * 1.3, cy - q * 1.3, q * 2.6, q * 1.3 + q * .55); c.fill()
def ridge(c, y, amp, col, seed=1, n=9, snow=False, haze=None, sharp=False):
    r = np.random.default_rng(seed); xs = np.linspace(-60, W + 60, n); ys = [y - amp * (0.25 + 0.75 * r.random()) * (1 if i % 2 else 0.45) for i in range(n)]
    pts = list(zip(xs, ys)); (poly if sharp else smooth)(c, pts, False); c.line_to(W + 60, H); c.line_to(-60, H); c.close_path()
    c.set_source(lg(0, y - amp, 0, y + amp * .9, (0, mix(col, (255, 255, 255), 0.12)), (1, haze or tuple(v * 0.8 for v in col)))); c.fill()
    if sharp:
        for i in range(1, n - 1):
            if ys[i] < ys[i - 1] and ys[i] < ys[i + 1]:
                poly(c, [pts[i], (pts[i + 1][0], pts[i + 1][1]), (pts[i][0] + 20, y + 40)]); setc(c, (0, 0, 0), 0.14); c.fill()
                if snow:
                    x, yy = pts[i]; q = amp * .3; dl = (xs[i] - xs[i-1]) / max(1, ys[i-1] - yy); dr = (xs[i+1] - xs[i]) / max(1, ys[i+1] - yy)
                    poly(c, [(x, yy), (x + dr * q, yy + q), (x + dr * q * .4, yy + q * .75), (x, yy + q * 1.15), (x - dl * q * .5, yy + q * .8), (x - dl * q, yy + q)]); setc(c, (250, 252, 255), .95); c.fill()
def ground(c, y, c1, c2, seed=2, tuft=None, stones=0, bump=18):
    r = np.random.default_rng(seed); pts = [(x, y + bump * math.sin(x * 0.006 + seed) + bump * .4 * math.sin(x * .017)) for x in range(-40, W + 80, 60)]
    smooth(c, pts, False); c.line_to(W + 60, H); c.line_to(-60, H); c.close_path(); c.set_source(lg(0, y, 0, H, (0, c1), (1, c2))); c.fill()
    for _ in range(26):  # yumuşak ışık/gölge lekeleri
        x, yy = r.random() * W, y + 30 + (H - y) * r.random(); q = (yy - y) / (H - y); ell(c, x, yy, 130 + 200 * q, 12 + 30 * q); setc(c, (0, 0, 0) if r.random() < .5 else (255, 240, 200), 0.05); c.fill()
    for _ in range(stones):
        x, yy = r.random() * W, y + 30 + (H - y) * r.random() ** 1.3; q = 5 + 26 * (yy - y) / (H - y); ell(c, x, yy, q, q * .6); fs(c, (150, 140, 124), lw=2)
    if tuft:
        for _ in range(220):
            x, yy = r.random() * W, y + 20 + (H - y) * r.random() ** 1.2; q = 8 + 34 * (yy - y) / (H - y)
            for k in (-1, 0, 1): c.move_to(x + k * q * .2, yy); c.curve_to(x + k * q * .2, yy - q * .5, x + k * q * .5, yy - q * .8, x + k * q * .7, yy - q); setc(c, tuft, .8, .8 + .3 * r.random()); c.set_line_width(max(1.5, q * .1)); c.stroke()
def trees(c, y, n=14, seed=4, col=(60, 96, 60), s=1.0, pine=False, x0=0, x1=W):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.random() * .8) / n; h = (90 + 80 * r.random()) * s; q = tuple(v * (0.85 + .3 * r.random()) for v in col)
        poly(c, [(x - 5 * s, y), (x + 5 * s, y), (x + 3 * s, y - h * .5), (x - 3 * s, y - h * .5)]); fs(c, (84, 62, 44), lw=0)
        if pine:
            for k in range(3): yy = y - h * (.2 + k * .26); w = h * (.32 - k * .07); poly(c, [(x - w, yy), (x, yy - h * .42), (x + w, yy)]); c.set_source(shade(q, x - w, x + w)); c.fill()
        else:
            for dx, dy, k in ((-.22, -.5, .26), (.22, -.52, .26), (0, -.74, .32)): ell(c, x + dx * h, y + dy * h, k * h, k * h * .9); c.set_source(shade(q, x + dx * h - k * h, x + dx * h + k * h)); c.fill()
def water(c, y, y2, c1, c2):
    c.rectangle(0, y, W, y2 - y); c.set_source(lg(0, y, 0, y2, (0, c1), (1, c2))); c.fill()
def ripples(c, t, y, y2, n=46, col=(235, 246, 250), a=0.35, seed=4, sp=22):
    r = np.random.default_rng(seed); c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        q = r.random() ** 1.4; yy = y + 6 + (y2 - y - 8) * q; L = 26 + 150 * q; x = (r.random() * (W + 300) + t * sp * (.4 + q)) % (W + 300) - 150
        c.move_to(x, yy); c.curve_to(x + L * .3, yy - 7 * q - 2, x + L * .7, yy - 7 * q - 2, x + L, yy); setc(c, col, a * (.4 + .6 * abs(math.sin(t * .8 + i)))); c.set_line_width(1.5 + 3.5 * q); c.stroke()

# ---------------- yapılar ----------------
def bricks(c, x, y, w, h, col, seed=1, sz=34):
    c.save(); c.rectangle(x, y, w, h); c.clip(); r = np.random.default_rng(seed); j = 0; yy = y
    while yy < y + h:
        xx = x - sz * (j % 2) * .7
        while xx < x + w:
            if r.random() < .45: c.rectangle(xx + 2, yy + 2, sz * 1.4 - 4, sz * .62 - 4); setc(c, (0, 0, 0) if r.random() < .55 else (255, 255, 255), .07 + .06 * r.random()); c.fill()
            xx += sz * 1.4
        yy += sz * .62; j += 1
    c.restore()
def tower(c, x, y, w, h, col=(196, 180, 150), roof=None, win=2, seed=1, lit=None):
    c.rectangle(x - w / 2, y - h, w, h); c.set_source(shade(col, x - w / 2, x + w / 2)); c.fill(); bricks(c, x - w / 2, y - h, w, h, col, seed)
    c.rectangle(x - w * .58, y - h - w * .1, w * 1.16, w * .16); fs(c, tuple(v * .92 for v in col), lw=2)
    if roof: poly(c, [(x - w * .66, y - h - w * .08), (x, y - h - w * 1.1), (x + w * .66, y - h - w * .08)]); c.set_source(shade(roof, x - w * .66, x + w * .66)); c.fill_preserve(); setc(c, roof, 1, .4); c.set_line_width(2.5); c.stroke()
    else:
        for k in range(4): c.rectangle(x - w * .58 + k * w * .32, y - h - w * .32, w * .19, w * .24); fs(c, tuple(v * .95 for v in col), lw=2)
    for k in range(win):
        yy = y - h * (.78 - .34 * k); q = w * .09; c.new_sub_path(); c.arc(x, yy, q, math.pi, 0); c.line_to(x + q, yy + q * 2.6); c.line_to(x - q, yy + q * 2.6); c.close_path(); setc(c, lit or (50, 40, 36)); c.fill()
def wall(c, x0, x1, y, h, col=(190, 174, 146), seed=2, gate=None):
    c.rectangle(x0, y - h, x1 - x0, h); c.set_source(lg(0, y - h, 0, y, (0, mix(col, (255, 255, 255), .12)), (1, tuple(v * .68 for v in col)))); c.fill(); bricks(c, x0, y - h, x1 - x0, h, col, seed)
    k = x0
    while k < x1 - 10: c.rectangle(k, y - h - 26, 26, 28); fs(c, tuple(v * .97 for v in col), lw=1.5); k += 46
    if gate: q = h * .3; c.new_sub_path(); c.arc(gate, y - q * 1.2, q, math.pi, 0); c.line_to(gate + q, y); c.line_to(gate - q, y); c.close_path(); fs(c, (74, 50, 34), lw=5)
def castle(c, x, y, s=1.0, col=(196, 180, 150), roof=None, seed=1, lit=None):
    tower(c, x, y - 60 * s, 190 * s, 420 * s, tuple(v * .9 for v in col), roof, 2, seed, lit)
    for dx in (-190, 190): tower(c, x + dx * s, y - 40 * s, 130 * s, 330 * s, tuple(v * .95 for v in col), roof, 2, seed + 1, lit)
    wall(c, x - 420 * s, x + 420 * s, y, 210 * s, col, seed + 2, x)
    for dx in (-420, 420): tower(c, x + dx * s, y, 150 * s, 300 * s, col, roof, 1, seed + 3, lit)
def tent(c, x, y, w, h, col=(180, 40, 40), trim=(226, 184, 84), lit=False):
    poly(c, [(x - w * .5, y), (x - w * .56, y - h * .52), (x + w * .56, y - h * .52), (x + w * .5, y)]); c.set_source(shade(col, x - w * .5, x + w * .55)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(3); c.stroke()
    for k in range(-3, 4): c.move_to(x + k * w * .16, y - h * .5); c.line_to(x + k * w * .145, y); setc(c, trim if k % 2 else (0, 0, 0), .55 if k % 2 else .18); c.set_line_width(w * .018); c.stroke()
    c.move_to(x - w * .6, y - h * .5); c.curve_to(x - w * .3, y - h * .62, x - w * .06, y - h * .85, x, y - h); c.curve_to(x + w * .06, y - h * .85, x + w * .3, y - h * .62, x + w * .6, y - h * .5); c.close_path(); c.set_source(shade(col, x - w * .6, x + w * .6)); c.fill_preserve(); setc(c, col, 1, .35); c.stroke()
    n = 9
    for k in range(n): q = w * 1.2 / n; xx = x - w * .6 + k * q; poly(c, [(xx, y - h * .51), (xx + q, y - h * .51), (xx + q / 2, y - h * .43)]); fs(c, trim, lw=1.5)
    poly(c, [(x - w * .13, y), (x - w * .02, y - h * .42), (x + w * .02, y - h * .42), (x + w * .13, y)]); fs(c, (255, 214, 130) if lit else (54, 24, 24), lw=2)
    if lit: glow(c, x, y - h * .2, w * .7, (255, 190, 100), .5)
    c.move_to(x, y - h); c.line_to(x, y - h * 1.12); setc(c, trim); c.set_line_width(5); c.stroke(); ell(c, x, y - h * 1.14, w * .022, w * .022); fs(c, trim, lw=1.5)
def houses(c, y, n=9, seed=3, s=1.0, wallc=((236, 220, 190), (222, 196, 160), (244, 236, 216)), roof=(176, 88, 58), x0=-30, x1=W, flat=False, lit=None, a=1.0):
    r = np.random.default_rng(seed); st = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * st; w = st * (.9 + .25 * r.random()); h = (110 + 120 * r.random()) * s; q = wallc[int(r.integers(0, len(wallc)))]
        c.rectangle(x, y - h, w, h); c.set_source(shade(q, x, x + w)); c.fill_preserve(); setc(c, q, .7, .4); c.set_line_width(2); c.stroke()
        if not flat: poly(c, [(x - 10 * s, y - h), (x + w * .2, y - h - 46 * s), (x + w * .8, y - h - 46 * s), (x + w + 10 * s, y - h)]); fs(c, roof, lw=2)
        else: c.rectangle(x - 3, y - h - 8 * s, w + 6, 12 * s); fs(c, tuple(v * .85 for v in q), lw=1.5)
        for k in range(int(w // (44 * s)) or 1):
            for m in range(int(h // (76 * s))): c.rectangle(x + 14 * s + k * 42 * s, y - h + 22 * s + m * 66 * s, 18 * s, 30 * s); setc(c, lit if lit and r.random() < .6 else (70, 56, 50)); c.fill()
def mosque(c, x, y, s=1.0, col=(214, 206, 196), dome=(120, 136, 150), minar=2, a=1.0):
    for k in range(minar):
        mx = x + (-1 if k % 2 == 0 else 1) * (190 + 60 * (k // 2)) * s; c.rectangle(mx - 11 * s, y - 440 * s, 22 * s, 440 * s); c.set_source(shade(col, mx - 11 * s, mx + 11 * s)); c.fill()
        for yy in (-330, -240): c.rectangle(mx - 18 * s, y + yy * s, 36 * s, 12 * s); fs(c, col, lw=1)
        poly(c, [(mx - 13 * s, y - 440 * s), (mx, y - 530 * s), (mx + 13 * s, y - 440 * s)]); fs(c, dome, lw=1)
    c.rectangle(x - 170 * s, y - 150 * s, 340 * s, 150 * s); c.set_source(shade(col, x - 170 * s, x + 170 * s)); c.fill()
    for dx, q in ((-110, 58), (110, 58), (0, 118)):
        yy = y - (150 if q < 100 else 186) * s; c.new_sub_path(); c.arc(x + dx * s, yy, q * s, math.pi, 0); c.close_path(); c.set_source(shade(dome, x + dx * s - q * s, x + dx * s + q * s)); c.fill()
        if q > 100: c.rectangle(x - 112 * s, y - 186 * s, 224 * s, 38 * s); c.set_source(shade(col, x - 112 * s, x + 112 * s)); c.fill()
        c.move_to(x + dx * s, yy - q * s); c.line_to(x + dx * s, yy - q * s - 26 * s); setc(c, (226, 184, 84)); c.set_line_width(4 * s); c.stroke()
    for k in range(5): q = 15 * s; xx = x + (k - 2) * 60 * s; c.new_sub_path(); c.arc(xx, y - 78 * s, q, math.pi, 0); c.line_to(xx + q, y - 20 * s); c.line_to(xx - q, y - 20 * s); c.close_path(); setc(c, (70, 66, 74)); c.fill()
def cannon(c, x, y, s=1.0, ang=-0.12, flip=False, col=(74, 76, 84), old=True):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    poly(c, [(-150, -8), (-20, -66), (20, -50), (-130, 10)]); fs(c, (112, 78, 48))
    c.save(); c.translate(0, -74); c.rotate(ang); poly(c, [(-80, -28), (150, -19), (150, 19), (-80, 28)]); c.set_source(lg(0, -28, 0, 28, (0, mix(col, (255, 255, 255), .4)), (.5, col), (1, tuple(v * .5 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(3); c.stroke()
    for xx in (-60, 20, 138): c.rectangle(xx, -30 + (xx + 80) * .03, 14, 60 - (xx + 80) * .06); fs(c, col, lw=2)
    ell(c, -86, 0, 15, 15); fs(c, col); c.restore()
    ell(c, 0, -46, 48, 48); fs(c, (128, 88, 52), lw=4); ell(c, 0, -46, 36, 36); fs(c, (90, 62, 40), lw=2)
    for k in range(8): q = k * math.pi / 4; c.move_to(0, -46); c.line_to(44 * math.cos(q), -46 + 44 * math.sin(q)); setc(c, (140, 98, 60)); c.set_line_width(7); c.stroke()
    ell(c, 0, -46, 11, 11); fs(c, (60, 50, 44)); c.restore()
def flagpole(c, x, y, h, t, kind="ott", s=1.0, a=1.0, flip=False, drop=0.0):
    """y = dip. kind: 'ott' (ay-yıldız) | renk | [üst, orta, alt] şerit."""
    c.save(); c.translate(x, y); c.move_to(0, 0); c.line_to(0, -h); setc(c, (96, 70, 46), a); c.set_line_width(9 * s); c.stroke(); ell(c, 0, -h - 6 * s, 8 * s, 8 * s); fs(c, (226, 184, 84), a, lw=1.5)
    w, fh = 190 * s, 124 * s; top = -h + 6 * s + drop * (h - fh - 10); N = 14; f = -1 if flip else 1; wv = lambda u: math.sin(t * 5 - u * 6) * 13 * s * u
    U = [(f * w * i / N, top + wv(i / N)) for i in range(N + 1)]; L = [(q[0], q[1] + fh) for q in U]
    base = (206, 26, 38) if kind == "ott" else (250, 250, 250) if kind == "jp" else kind[1] if kind[0] == "x" else (kind if isinstance(kind, tuple) else None)
    if base: poly(c, U + L[::-1]); setc(c, base, a); c.fill()
    else:
        for j, q in enumerate(kind): poly(c, [(p[0], p[1] + fh * j / len(kind)) for p in U] + [(p[0], p[1] + fh * (j + 1) / len(kind)) for p in U[::-1]]); setc(c, q, a); c.fill()
    if kind == "ott":
        cx, cy = f * w * .42, top + fh / 2 + wv(.42); r = fh * .27; c.save(); c.translate(cx, cy); c.scale(f, 1); ell(c, 0, 0, r, r); setc(c, (252, 252, 252), a); c.fill(); ell(c, r * .28, 0, r * .8, r * .8); setc(c, base, a); c.fill()
        poly(c, [(r * 1.05 + r * .42 * math.cos(math.pi + j * math.pi / 5) * (1 if j % 2 == 0 else .4), r * .42 * math.sin(math.pi + j * math.pi / 5) * (1 if j % 2 == 0 else .4)) for j in range(10)]); setc(c, (252, 252, 252), a); c.fill(); c.restore()
    if kind == "jp": ell(c, f * w * .5, top + fh / 2 + wv(.5), fh * .3, fh * .3); setc(c, (196, 20, 40), a); c.fill()
    if kind[0] == "x":
        i0, i1 = int(N * .4), int(N * .6); poly(c, U[i0:i1 + 1] + L[i0:i1 + 1][::-1]); setc(c, kind[2], a); c.fill(); poly(c, [(p[0], p[1] + fh * .38) for p in U] + [(p[0], p[1] + fh * .62) for p in U[::-1]]); c.fill()
    for i in range(N):
        k = math.cos(t * 5 - (i + .5) / N * 6); poly(c, [U[i], U[i + 1], L[i + 1], L[i]]); setc(c, (0, 0, 0) if k > 0 else (255, 255, 255), abs(k) * .16 * a); c.fill()
    c.restore()

# ---------------- insan ----------------
SKIN = (232, 188, 150)
def human(c, x, y, s=1.0, robe=(170, 40, 44), hat="turban", length=None, trim=(226, 184, 84), sash=(230, 214, 180), pants=(70, 58, 52), boots=(66, 44, 34), skin=SKIN,
          beard=None, stache=None, ra=20, re=20, la=-16, le=10, prop=None, flip=False, walk=None, cape=None, armor=False, buttons=False, look=1, mood=0, a=1.0, lean=0.0, ride=False, hatc=None, inner=None, blink=0.0, belt=False):
    """y = ayak. Yükseklik ~400*s. ra/la: sağ(ön)/sol(arka) kol açısı (0 = aşağı, 90 = ileri, 180 = yukarı), re/le dirsek bükümü.
    length: etek ucu (None = tunik). walk: faz (radyan) ya da None. mood: -1 kızgın, 0 düz, 1 gülümser, 2 korkmuş."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); c.rotate(lean)
    if a < 1: c.push_group()
    dk = tuple(v * .62 for v in robe); hem = -92 if length is None else -length; sw = math.sin(walk) if walk is not None else 0; up = abs(math.cos(walk)) * 6 if walk is not None else 0
    if not ride: ell(c, 0, 4, 78, 13); setc(c, (0, 0, 0), .24); c.fill()
    c.translate(0, -up)
    if cape: smooth(c, [(-40, -296), (-96, -150), (-112 - sw * 8, -40), (-30, -34), (40, -60), (44, -290)]); fs(c, cape)
    def arm(sx, sy, ang, bend, col, hand=True):
        q = math.radians(ang); ex, ey = sx + 60 * math.sin(q), sy + 60 * math.cos(q); q2 = math.radians(ang + bend); hx, hy = ex + 58 * math.sin(q2), ey + 58 * math.cos(q2)
        limb(c, [(sx, sy), (ex, ey), (ex + 40 * math.sin(q2), ey + 40 * math.cos(q2))], 30, col); ell(c, ex + 42 * math.sin(q2), ey + 42 * math.cos(q2), 17, 17); fs(c, trim if not armor else (150, 154, 164), lw=2)
        ell(c, hx, hy, 13, 13); fs(c, skin); return hx, hy, q2
    arm(-34, -276, la - sw * 26, le, dk)
    if not ride:
        for k in (-1, 1):
            q = k * sw * .42; fx, fy = 18 * k + 172 * math.sin(q), -10 - max(0, -k * math.cos(walk) if walk is not None else 0) * 20
            limb(c, [(17 * k, -176), (17 * k + 90 * math.sin(q) + 4, -92), (fx, fy - 26)], 34 if length is None else 28, tuple(v * (.8 if k < 0 else 1) for v in pants))
            smooth(c, [(fx - 17, fy - 44), (fx + 15, fy - 44), (fx + 17, fy - 14), (fx + 42, fy - 2), (fx + 40, fy + 10), (fx - 17, fy + 10)]); fs(c, boots)
    w = 58 if length is None else 58 + (length and (300 - length) * .0) + (92 - min(92, length)) * .32
    smooth(c, [(-46, -292), (0, -302), (46, -292), (50, -240), (40, -190), (w * .98, hem + 20), (w + sw * 6, hem), (0, hem + 10), (-w + sw * 6, hem), (-w * .98, hem + 20), (-40, -190), (-50, -240)]) if not ride else smooth(c, [(-44, -292), (0, -302), (44, -292), (48, -240), (40, -190), (54, -140), (0, -128), (-54, -140), (-40, -190), (-48, -240)])
    c.set_source(shade(robe, -58, 66)); c.fill_preserve(); setc(c, robe, 1, .3); c.set_line_width(3.2); c.stroke()
    if armor:
        smooth(c, [(-44, -290), (44, -290), (48, -240), (36, -194), (-36, -194), (-48, -240)]); c.set_source(lg(-50, 0, 52, 0, (0, (226, 230, 238)), (.4, (170, 176, 188)), (1, (92, 98, 112)))); c.fill_preserve(); setc(c, (50, 54, 64)); c.set_line_width(3); c.stroke()
        c.move_to(0, -288); c.line_to(0, -196); setc(c, (80, 86, 98)); c.set_line_width(3); c.stroke()
    else:
        if inner: poly(c, [(-13, -296), (13, -296), (10, -196), (-6, -196)]); fs(c, inner, lw=2)
        h2 = hem + 8 if not ride else -134
        c.move_to(5, -294 if not inner else -190); c.curve_to(8, -240, 2, -160, 6, h2); setc(c, trim); c.set_line_width(7 if not buttons else 3); c.stroke()
        if buttons:
            for k in range(6): ell(c, 13, -280 + k * 17, 4, 4); setc(c, trim); c.fill()
            for k in (-1, 1): smooth(c, [(k * 30, -300), (k * 58, -292), (k * 60, -280), (k * 32, -286)]); fs(c, trim, lw=2)
        elif length is not None and not ride: c.move_to(-w + 4, hem + 1); c.curve_to(-w * .4, hem + 14, w * .4, hem + 14, w - 4, hem + 1); setc(c, trim); c.set_line_width(8); c.stroke()
    if sash: smooth(c, [(-43, -206), (0, -200), (43, -206), (44, -180), (0, -173), (-44, -180)]); fs(c, sash if not belt else (70, 48, 34), lw=2.5)
    if belt: c.rectangle(-9, -203, 20, 24); fs(c, trim, lw=2)
    # baş
    c.rectangle(-12, -318, 24, 24); setc(c, skin, 1, .82); c.fill(); hx, hy = 2, -350
    ell(c, hx - 30, hy + 4, 8, 11); fs(c, skin, lw=2)
    smooth(c, [(hx - 32, hy - 22), (hx, hy - 42), (hx + 32, hy - 22), (hx + 33, hy + 6), (hx + 20, hy + 34), (hx, hy + 42), (hx - 20, hy + 34), (hx - 33, hy + 6)]); c.set_source(shade(skin, hx - 34, hx + 40)); c.fill_preserve(); setc(c, skin, 1, .36); c.set_line_width(2.8); c.stroke()
    if beard: smooth(c, [(hx - 33, hy - 2), (hx - 22, hy + 14), (hx + 2, hy + 10), (hx + 24, hy + 14), (hx + 33, hy - 2), (hx + 28, hy + 34), (hx + 6, hy + 62), (hx - 22, hy + 42)]); fs(c, beard, lw=2.5)
    for k in (-1, 1):
        ex = hx + 6 * look + k * 13; ey = hy - 4; r = 6 if mood != 2 else 8
        ell(c, ex, ey, r, max(1, r * 1.05 * (1 - blink))); setc(c, (250, 250, 246)); c.fill(); ell(c, ex + 1.8 * look, ey + 1, 3.6, max(.8, 4 * (1 - blink))); setc(c, (34, 24, 20)); c.fill()
        dy = {-1: 3.5 * k * -1, 2: 3 * k}.get(mood, 0); c.move_to(ex - 9, ey - 12 + (dy if k > 0 else -dy) * (1 if k > 0 else 1)); c.line_to(ex + 9, ey - 12 - (dy if k > 0 else -dy)); setc(c, beard or stache or (60, 42, 32)); c.set_line_width(4.4); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
    c.move_to(hx + 7 * look, hy - 2); c.curve_to(hx + 15 * look, hy + 8, hx + 13 * look, hy + 12, hx + 5 * look, hy + 12); setc(c, skin, 1, .55); c.set_line_width(3); c.stroke()
    if stache or beard: smooth(c, [(hx + 6 * look, hy + 15), (hx + 20, hy + 17), (hx + 27, hy + 12), (hx + 22, hy + 24), (hx + 6 * look, hy + 21), (hx - 12, hy + 24), (hx - 17, hy + 12), (hx - 8, hy + 17)]); setc(c, stache or tuple(v * .75 for v in beard)); c.fill()
    m = hy + 26; q = {1: 5, -1: -4, 2: 0}.get(mood, 1)
    if mood == 2: ell(c, hx + 6 * look, m + 1, 6, 7); setc(c, (90, 34, 34)); c.fill()
    else: c.move_to(hx - 5 + 5 * look, m); c.curve_to(hx + 5 * look, m + q, hx + 4 + 5 * look, m + q, hx + 11 + 3 * look, m); setc(c, (120, 56, 48)); c.set_line_width(3); c.stroke()
    _hat(c, hx, hy, hat, trim, hatc)
    # ön kol + eşya
    q = ra + sw * 26; sx, sy = 38, -276; r1 = math.radians(q); ex, ey = sx + 60 * math.sin(r1), sy + 60 * math.cos(r1); r2 = math.radians(q + re); px, py = ex + 58 * math.sin(r2), ey + 58 * math.cos(r2)
    if prop: _prop(c, prop, px, py, r2, trim)
    arm(sx, sy, q, re, robe if not armor else (176, 182, 194))
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()

def _hat(c, x, y, k, trim, hc=None):
    W_ = (248, 246, 238)
    if k == "sultan":  # selimi kavuk + sorguç
        c.move_to(x, y - 96); c.curve_to(x + 6, y - 140, x + 24, y - 150, x + 32, y - 138); setc(c, (40, 40, 48)); c.set_line_width(9); c.stroke()
        smooth(c, [(x - 40, y - 20), (x - 46, y - 62), (x - 28, y - 100), (x + 4, y - 110), (x + 34, y - 98), (x + 50, y - 60), (x + 42, y - 20), (x, y - 30)]); c.set_source(shade(W_, x - 50, x + 60)); c.fill_preserve(); setc(c, (120, 112, 100)); c.set_line_width(3); c.stroke()
        for i in range(3): c.move_to(x - 42 + i * 5, y - 34 - i * 22); c.curve_to(x - 10, y - 18 - i * 24, x + 20, y - 30 - i * 24, x + 44 - i * 4, y - 48 - i * 20); setc(c, (196, 186, 170)); c.set_line_width(3); c.stroke()
        ell(c, x + 4, y - 60, 11, 14); fs(c, trim, lw=2); ell(c, x + 4, y - 60, 5, 7); setc(c, (30, 120, 90)); c.fill(); ell(c, x + 4, y - 112, 12, 9); fs(c, hc or (180, 40, 40), lw=2)
    elif k == "turban":
        ell(c, x, y - 62, 20, 22); fs(c, hc or (180, 40, 40), lw=2); smooth(c, [(x - 40, y - 18), (x - 48, y - 40), (x - 26, y - 62), (x + 4, y - 66), (x + 34, y - 60), (x + 48, y - 40), (x + 40, y - 18), (x, y - 26)]); c.set_source(shade(W_, x - 50, x + 56)); c.fill_preserve(); setc(c, (120, 112, 100)); c.set_line_width(3); c.stroke()
        for i in range(3): c.move_to(x - 42 + 8 * i, y - 26 - i * 9); c.curve_to(x - 8, y - 14 - i * 10, x + 20, y - 26 - i * 9, x + 42 - i * 5, y - 42 - i * 6); setc(c, (196, 186, 170)); c.set_line_width(2.6); c.stroke()
    elif k == "bork":  # yeniçeri börkü
        smooth(c, [(x - 32, y - 30), (x - 34, y - 100), (x - 14, y - 122), (x + 16, y - 120), (x - 6, y - 70), (x - 60, y - 14), (x - 72, y - 24)]); fs(c, (238, 232, 216), lw=3)
        smooth(c, [(x - 34, y - 22), (x - 34, y - 96), (x, y - 122), (x + 32, y - 98), (x + 34, y - 22), (x, y - 30)]); c.set_source(shade((244, 240, 226), x - 36, x + 44)); c.fill_preserve(); setc(c, (130, 120, 104)); c.set_line_width(3); c.stroke()
        c.rectangle(x - 36, y - 38, 72, 17); fs(c, trim, lw=2); c.rectangle(x + 2, y - 74, 9, 40); fs(c, trim, lw=1.5)
    elif k == "helm":  # sipahi/memlük sivri miğfer
        smooth(c, [(x - 37, y - 16), (x - 36, y - 44), (x - 12, y - 80), (x, y - 112), (x + 12, y - 80), (x + 36, y - 44), (x + 37, y - 16)]); c.set_source(lg(x - 38, 0, x + 40, 0, (0, (230, 232, 238)), (.5, (166, 170, 182)), (1, (86, 90, 102)))); c.fill_preserve(); setc(c, (44, 46, 54)); c.set_line_width(3); c.stroke()
        c.rectangle(x - 38, y - 26, 76, 12); fs(c, trim, lw=2)
        for i in range(6): c.move_to(x - 36, y - 12 + i * 8); c.line_to(x - 22, y - 12 + i * 8); setc(c, (110, 114, 126)); c.set_line_width(5); c.stroke()
        if hc: poly(c, [(x, y - 112), (x - 46, y - 128), (x - 8, y - 96)]); fs(c, hc, lw=1.5)
    elif k == "knight":
        c.move_to(x, y - 48); c.curve_to(x - 20, y - 130, x - 74, y - 110, x - 82, y - 60); c.curve_to(x - 60, y - 84, x - 36, y - 80, x - 10, y - 40); c.close_path(); fs(c, hc or (190, 40, 50), lw=2.5)
        smooth(c, [(x - 38, y + 30), (x - 40, y - 24), (x - 22, y - 52), (x + 6, y - 58), (x + 32, y - 44), (x + 42, y - 8), (x + 34, y + 30), (x, y + 44)]); c.set_source(lg(x - 40, 0, x + 44, 0, (0, (232, 236, 244)), (.45, (172, 178, 192)), (1, (84, 90, 104)))); c.fill_preserve(); setc(c, (44, 48, 58)); c.set_line_width(3.2); c.stroke()
        c.rectangle(x - 6, y - 12, 46, 10); setc(c, (20, 20, 26)); c.fill()
        for i in range(5): ell(c, x + 6 + i * 7, y + 12 + (i % 2) * 8, 2.4, 2.4); setc(c, (30, 30, 38)); c.fill()
    elif k == "crown":
        smooth(c, [(x - 34, y + 8), (x - 40, y - 20), (x - 20, y - 46), (x + 18, y - 46), (x + 36, y - 22), (x + 30, y - 26), (x, y - 32), (x - 26, y - 14)]); fs(c, hc or (120, 80, 46), lw=2)
        poly(c, [(x - 34, y - 28), (x - 38, y - 74), (x - 18, y - 52), (x, y - 84), (x + 18, y - 52), (x + 38, y - 74), (x + 34, y - 28)]); c.set_source(shade((240, 196, 74), x - 38, x + 44)); c.fill_preserve(); setc(c, (110, 76, 20)); c.set_line_width(3); c.stroke()
        for i, q in enumerate(((180, 30, 40), (40, 90, 180), (180, 30, 40))): ell(c, x - 20 + i * 20, y - 38, 5, 5); setc(c, q); c.fill()
    elif k == "fez":
        poly(c, [(x - 34, y - 24), (x - 27, y - 78), (x + 27, y - 78), (x + 34, y - 24)]); c.set_source(shade(hc or (184, 28, 36), x - 34, x + 38)); c.fill_preserve(); setc(c, (70, 10, 14)); c.set_line_width(3); c.stroke(); c.move_to(x, y - 78); c.curve_to(x - 20, y - 84, x - 34, y - 70, x - 34, y - 40); setc(c, (24, 22, 26)); c.set_line_width(5); c.stroke()
    elif k == "kalpak":
        smooth(c, [(x - 38, y - 20), (x - 42, y - 56), (x - 30, y - 88), (x + 2, y - 92), (x + 32, y - 86), (x + 42, y - 54), (x + 38, y - 20), (x, y - 26)]); fs(c, hc or (58, 50, 48), lw=3); r = np.random.default_rng(2)
        for _ in range(40): xx, yy = x - 34 + 68 * r.random(), y - 84 + 58 * r.random(); c.new_sub_path(); c.arc(xx, yy, 4, 0, 3.6); setc(c, (120, 108, 104), .5); c.set_line_width(1.8); c.stroke()
    elif k == "kabalak":
        smooth(c, [(x - 40, y - 16), (x - 36, y - 48), (x - 10, y - 68), (x + 22, y - 62), (x + 40, y - 40), (x + 42, y - 18), (x, y - 26)]); fs(c, hc or (150, 132, 92), lw=3)
        for i in range(3): c.move_to(x - 38 + i * 6, y - 24 - i * 12); c.curve_to(x, y - 18 - i * 14, x + 20, y - 28 - i * 12, x + 40 - i * 6, y - 34 - i * 8); setc(c, (104, 90, 60)); c.set_line_width(2.6); c.stroke()
    elif k == "peak":  # siperlikli şapka (Rus/Yunan/denizci subay)
        smooth(c, [(x - 44, y - 40), (x - 30, y - 64), (x + 26, y - 66), (x + 46, y - 44), (x + 34, y - 26), (x - 34, y - 26)]); fs(c, hc or (60, 84, 60), lw=3); c.rectangle(x - 34, y - 34, 68, 13); fs(c, tuple(v * .6 for v in (hc or (60, 84, 60))), lw=2); smooth(c, [(x - 6, y - 22), (x + 40, y - 22), (x + 52, y - 12), (x + 4, y - 14)]); fs(c, (26, 24, 26), lw=1.5); ell(c, x + 8, y - 44, 6, 6); setc(c, trim); c.fill()
    elif k == "bonnet":  # 16. yy Avrupa beresi + tüy
        c.move_to(x + 20, y - 50); c.curve_to(x - 10, y - 110, x - 60, y - 96, x - 78, y - 62); c.curve_to(x - 50, y - 70, x - 24, y - 60, x + 10, y - 40); c.close_path(); fs(c, (246, 244, 236), lw=2)
        smooth(c, [(x - 48, y - 26), (x - 40, y - 52), (x, y - 64), (x + 42, y - 50), (x + 50, y - 26), (x, y - 20)]); fs(c, hc or (34, 32, 44), lw=3)
    elif k == "straw":  # Japon hasır şapka
        poly(c, [(x - 82, y - 14), (x, y - 72), (x + 82, y - 14)]); c.set_source(shade((222, 190, 120), x - 82, x + 90)); c.fill_preserve(); setc(c, (110, 84, 40)); c.set_line_width(3); c.stroke()
        for i in range(-3, 4): c.move_to(x, y - 70); c.line_to(x + i * 24, y - 15); setc(c, (160, 126, 66), .7); c.set_line_width(2); c.stroke()
    elif k == "fotr":  # geniş kenarlı keçe şapka
        smooth(c, [(x - 34, y - 28), (x - 30, y - 74), (x - 8, y - 84), (x + 4, y - 78), (x + 20, y - 84), (x + 34, y - 70), (x + 36, y - 28)]); fs(c, hc or (140, 104, 66), lw=3); c.rectangle(x - 34, y - 42, 70, 12); setc(c, (60, 42, 30)); c.fill()
        smooth(c, [(x - 74, y - 34), (x - 30, y - 34), (x + 34, y - 34), (x + 76, y - 36), (x + 60, y - 20), (x, y - 14), (x - 60, y - 18)]); fs(c, hc or (140, 104, 66), lw=3)
    elif k == "ortu":  # kadın başörtüsü (kuşaksız)
        smooth(c, [(x - 42, y + 74), (x - 46, y - 20), (x - 22, y - 52), (x + 14, y - 54), (x + 40, y - 28), (x + 36, y - 12), (x + 2, y - 26), (x - 26, y - 4), (x - 22, y + 40), (x - 2, y + 52), (x + 2, y + 84)]); fs(c, hc or (244, 238, 224), lw=3)
    elif k == "kefiye":
        smooth(c, [(x - 40, y + 60), (x - 44, y - 20), (x - 20, y - 50), (x + 14, y - 52), (x + 38, y - 28), (x + 34, y - 14), (x, y - 26), (x - 26, y - 6), (x - 24, y + 56)]); fs(c, hc or (244, 238, 224), lw=3); c.move_to(x - 40, y - 28); c.curve_to(x - 10, y - 44, x + 14, y - 44, x + 38, y - 28); setc(c, (30, 26, 24)); c.set_line_width(7); c.stroke()
    elif k == "hair": smooth(c, [(x - 34, y + 6), (x - 40, y - 24), (x - 20, y - 48), (x + 16, y - 50), (x + 38, y - 24), (x + 32, y - 14), (x + 10, y - 30), (x - 22, y - 16)]); fs(c, hc or (54, 38, 30), lw=2.5)
    elif k == "sailor": smooth(c, [(x - 40, y - 34), (x - 30, y - 56), (x + 28, y - 58), (x + 42, y - 36), (x, y - 28)]); fs(c, hc or (244, 244, 246), lw=3); c.rectangle(x - 34, y - 36, 68, 13); fs(c, (30, 40, 70), lw=2)

def _prop(c, k, x, y, q, trim):
    c.save(); c.translate(x, y); c.rotate(-q)
    if k == "sword": c.move_to(-6, 6); c.curve_to(30, 60, 44, 110, 26, 168); c.curve_to(28, 110, 10, 60, -14, 10); c.close_path(); fs(c, (222, 226, 236), lw=2.5); c.rectangle(-18, -2, 34, 9); fs(c, trim, lw=2)
    elif k == "lsword": poly(c, [(-7, 6), (7, 6), (5, 160), (0, 176), (-5, 160)]); fs(c, (222, 226, 236), lw=2.5); c.rectangle(-24, -2, 48, 9); fs(c, trim, lw=2)
    elif k == "sheath": c.rotate(math.pi / 2); smooth(c, [(-110, -8), (0, -12), (110, -30), (150, -26), (110, -12), (0, 8), (-110, 8)]); fs(c, (60, 40, 34), lw=2.5); c.rectangle(-116, -14, 30, 28); fs(c, trim, lw=2); c.rectangle(-150, -7, 36, 14); fs(c, (230, 226, 214), lw=2)
    elif k in ("spear", "lance"): c.rotate(q); L = 330 if k == "lance" else 250; c.rotate(math.radians(64) if k == "lance" else math.radians(4)); limb(c, [(0, 120), (0, -L)], 8, (120, 84, 50), lw=2); poly(c, [(-9, -L), (0, -L - 44), (9, -L)]); fs(c, (214, 218, 228), lw=2)
    elif k == "rifle": c.rotate(q - math.radians(14)); limb(c, [(0, 90), (0, 20)], 14, (112, 72, 42), lw=2); limb(c, [(0, 24), (0, -150)], 7, (70, 72, 80), lw=2); limb(c, [(0, -150), (0, -196)], 3, (210, 214, 222), lw=1)
    elif k == "aim": c.rotate(q); limb(c, [(-60, 6), (-6, 2)], 14, (112, 72, 42), lw=2); limb(c, [(-6, 0), (130, -8)], 7, (70, 72, 80), lw=2)
    elif k == "bow": c.rotate(q); c.move_to(-20, -96); c.curve_to(44, -60, 44, 60, -20, 96); setc(c, (90, 54, 30)); c.set_line_width(8); c.stroke(); c.move_to(-20, -96); c.line_to(-20, 96); setc(c, (240, 236, 220)); c.set_line_width(2); c.stroke()
    elif k == "paper": c.rotate(q); c.rectangle(-26, -50, 62, 78); fs(c, (246, 236, 206), lw=2.5); [(c.move_to(-16, -36 + i * 12), c.line_to(26, -36 + i * 12), setc(c, (90, 74, 60)), c.set_line_width(3), c.stroke()) for i in range(5)]
    elif k == "scope": c.rotate(q); poly(c, [(-24, -9), (70, -15), (70, 13), (-24, 9)]); fs(c, (176, 130, 60), lw=2.5)
    elif k == "torch": c.rotate(q); limb(c, [(0, 40), (0, -50)], 9, (110, 74, 44), lw=2); smooth(c, [(-14, -50), (-10, -86), (2, -112), (13, -84), (14, -50)]); fs(c, (255, 170, 60), lw=0); smooth(c, [(-7, -52), (0, -88), (7, -52)]); fs(c, (255, 236, 150), lw=0)
    elif k == "hammer": limb(c, [(0, -10), (0, 70)], 9, (120, 84, 50), lw=2); c.rectangle(-24, 66, 48, 26); fs(c, (100, 104, 114), lw=2.5)
    elif k == "shovel": c.rotate(.2); limb(c, [(0, -60), (0, 96)], 8, (130, 92, 56), lw=2); smooth(c, [(-20, 92), (20, 92), (18, 130), (0, 150), (-18, 130)]); fs(c, (130, 134, 144), lw=2.5)
    c.restore()

# ---------------- at ----------------
def horse(c, x, y, s=1.0, col=(120, 78, 48), t=0.0, gait=1.0, flip=False, cloth=(170, 40, 44), trim=(226, 184, 84), barding=False, rider=None, rear=0.0, head=0.0):
    """y = toynak. rider: human() anahtarları (ride=True olarak çizilir)."""
    w = t * 11 * (gait > 0); g = math.sin(w) * 9 * gait; mane = tuple(v * .45 for v in col); dk = tuple(v * .72 for v in col)
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); ell(c, 0, 4, 170, 16); setc(c, (0, 0, 0), .22); c.fill(); c.translate(0, g * .8); c.rotate(-rear - math.sin(w) * .035 * gait)
    def leg(px, py, ph, front, k):
        q = math.sin(w + ph) * .75 * gait; q2 = q + (-.55 if front else .5) * max(0, math.cos(w + ph)) * gait * (1.6 if front else -1) + (0 if front else .12)
        kx, ky = px + 64 * math.sin(q), py + 64 * math.cos(q); q2 = q - abs(math.cos(w + ph)) * .7 * gait * (1 if not front else .6)
        fx, fy = kx + 62 * math.sin(q2), ky + 62 * math.cos(q2); cc = col if k else dk
        limb(c, [(px, py), (kx, ky)], 30 if not front else 25, cc); limb(c, [(kx, ky), (fx, fy)], 16, cc); ell(c, fx + 3, fy + 5, 13, 9); fs(c, (40, 32, 30), lw=2)
    leg(78, -128, 1.0, True, 0); leg(-88, -130, 3.6, False, 0)
    c.move_to(-122, -188); c.curve_to(-180, -200 + g, -196, -130 - g * 2, -178, -70); c.curve_to(-160, -110, -150, -150, -114, -160); c.close_path(); fs(c, mane)
    smooth(c, [(-124, -190), (-70, -204), (0, -192), (70, -200), (112, -180), (120, -140), (90, -112), (20, -100), (-50, -104), (-104, -112), (-130, -150)]); c.set_source(lg(0, -204, 0, -100, (0, mix(col, (255, 255, 255), .2)), (.5, col), (1, dk))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(3.4); c.stroke()
    c.save(); c.translate(88, -172); c.rotate(head + math.sin(w + .6) * .06 * gait)
    smooth(c, [(-34, -12), (6, -78), (30, -116), (46, -128), (62, -116), (108, -78), (112, -62), (96, -54), (60, -72), (48, -54), (34, 14), (0, 36)]); c.set_source(lg(-30, 0, 70, 0, (0, mix(col, (255, 255, 255), .16)), (1, tuple(v * .8 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(3.4); c.stroke()
    poly(c, [(36, -120), (38, -146), (52, -122)]); fs(c, col, lw=2.5)
    smooth(c, [(40, -132), (18, -126), (-10, -84), (-46, -20), (-30, -10), (-2, -60), (26, -104)]); fs(c, mane, lw=2)
    ell(c, 66, -98, 5, 5); setc(c, (20, 14, 12)); c.fill(); ell(c, 102, -66, 3, 3); c.fill()
    c.move_to(84, -96); c.line_to(76, -62); c.move_to(80, -78); c.line_to(-24, -40); setc(c, (60, 34, 24)); c.set_line_width(5); c.stroke()
    if barding: smooth(c, [(-34, -10), (4, -78), (28, -112), (52, -60), (36, 20), (0, 42)]); fs(c, cloth, .92); 
    c.restore()
    if barding: smooth(c, [(-128, -196), (0, -200), (116, -190), (124, -120), (100, -70), (20, -84), (-60, -70), (-134, -90)]); fs(c, cloth, .95); c.move_to(-130, -92); c.curve_to(-60, -74, 40, -86, 102, -74); setc(c, trim); c.set_line_width(8); c.stroke()
    else: smooth(c, [(-46, -204), (34, -202), (44, -140), (30, -124), (-44, -126), (-54, -150)]); fs(c, cloth); c.move_to(-50, -140); c.line_to(40, -138); setc(c, trim); c.set_line_width(6); c.stroke()
    leg(94, -126, 2.0, True, 1); leg(-74, -130, 4.6, False, 1)
    if rider:
        r = dict(rider); r["ride"] = True; human(c, -6, -66 + 0, .92, **r); pc = r.get("pants", (70, 58, 52))
        limb(c, [(-4, -206), (36, -160), (26, -106)], 32, pc if not r.get("armor") else (160, 166, 178)); smooth(c, [(12, -112), (40, -112), (42, -92), (62, -84), (60, -72), (12, -74)]); fs(c, r.get("boots", (66, 44, 34)))
    c.restore()

# ---------------- hazır tipler ----------------
O_RED = (178, 34, 40)
P = {
 "yeniceri": dict(robe=(176, 40, 44), hat="bork", length=70, sash=(236, 200, 90), stache=(40, 30, 26), pants=(50, 74, 120)),
 "yenicer2": dict(robe=(46, 96, 130), hat="bork", length=70, sash=(210, 60, 50), stache=(60, 44, 34), pants=(150, 40, 44)),
 "sipahi": dict(robe=(150, 36, 40), hat="helm", length=80, sash=(236, 200, 90), stache=(40, 30, 26), hatc=(200, 40, 40)),
 "sovalye": dict(robe=(60, 80, 160), hat="knight", length=None, armor=True, sash=(80, 60, 44), pants=(150, 156, 170), boots=(110, 116, 130), hatc=(200, 44, 54)),
 "sovalye2": dict(robe=(170, 40, 50), hat="knight", length=None, armor=True, sash=(80, 60, 44), pants=(150, 156, 170), boots=(110, 116, 130), hatc=(240, 240, 240)),
 "memluk": dict(robe=(196, 150, 50), hat="helm", length=64, sash=(120, 40, 60), beard=(40, 30, 26), skin=(206, 158, 118), hatc=(230, 200, 80)),
 "ispanyol": dict(robe=(190, 160, 60), hat="bonnet", length=None, armor=True, sash=(150, 40, 40), pants=(160, 44, 44), beard=(70, 46, 34)),
 "nizam": dict(robe=(38, 52, 96), hat="fez", length=110, sash=None, buttons=True, belt=False, pants=(38, 52, 96), boots=(30, 26, 26), stache=(40, 30, 26)),
 "rus": dict(robe=(56, 84, 66), hat="peak", hatc=(60, 90, 70), length=100, sash=(70, 48, 34), buttons=True, pants=(60, 66, 74), boots=(30, 26, 26), stache=(120, 84, 50)),
 "mehmet": dict(robe=(158, 140, 100), hat="kabalak", length=110, sash=(80, 56, 38), pants=(150, 132, 94), boots=(70, 50, 38), stache=(44, 32, 26)),
 "kuvva": dict(robe=(132, 122, 92), hat="kalpak", length=110, sash=(80, 56, 38), buttons=True, pants=(120, 110, 84), boots=(50, 36, 28), stache=(50, 38, 30)),
 "yunan": dict(robe=(120, 128, 96), hat="peak", hatc=(120, 128, 96), length=110, sash=(80, 56, 38), pants=(110, 118, 90), boots=(50, 38, 30), stache=(40, 30, 26)),
 "bedevi": dict(robe=(214, 196, 160), hat="kefiye", length=34, sash=(120, 60, 40), beard=(40, 30, 26), skin=(190, 142, 104), trim=(150, 110, 60)),
}
def who(k, **kw): d = dict(P[k]); d.update(kw); return d

def crowd(S, kind, y0, y1, rows, n, s0, s1, t, vx=0.0, flip=False, walk=True, prop="spear", seed=1, ph=6, a=1.0, x0=-80, x1=W + 80, **kw):
    """Derinlikli kalabalık: önbelleğe alınmış yürüyüş fazları, alt-piksel konum."""
    r = np.random.default_rng(seed); kinds = kind if isinstance(kind, (list, tuple)) else [kind]
    for j in range(rows):
        u = j / max(1, rows - 1); y = y0 + (y1 - y0) * u; s = s0 + (s1 - s0) * u; m = max(1, int(round(n * s0 / s))) if n > 3 else n; span = x1 - x0
        for i in range(m):
            jx, jy, jp, ks = r.random(), r.random(), int(r.integers(0, ph)), kinds[int(r.integers(0, len(kinds)))]
            x = x0 + ((i + .5 + .3 * (jx - .5) + .5 * (j % 2)) / m * span + vx * s / s1 * t) % span
            f = (int(t * 9) + jp) % ph if walk else 0
            sp = sprite((ks, prop, f if walk else -1, tuple(sorted((q, str(v)) for q, v in kw.items()))), 700, 700, 330, 620, lambda c, f=f, ks=ks: human(c, 0, 0, 1.0, walk=f / ph * 2 * math.pi if walk else None, prop=prop, **{**dict(ra=34, re=70), **P[ks], **kw}))
            bob = 0 if walk else math.sin(t * 2 + jp) * 1.5 * s; stamp(S.c, sp, x, y + (jy - .5) * 16 * s + bob, s, flip, a)
def cavalry(S, kind, y0, y1, rows, n, s0, s1, t, vx=300.0, flip=False, prop="lance", cols=((120, 78, 48), (84, 60, 46), (196, 186, 170)), cloth=(170, 40, 44), barding=False, seed=2, ph=10, a=1.0, x0=-300, x1=W + 300, gait=1.0, wrap=True, **kw):
    r = np.random.default_rng(seed)
    for j in range(rows):
        u = j / max(1, rows - 1); y = y0 + (y1 - y0) * u; s = s0 + (s1 - s0) * u; span = x1 - x0
        for i in range(n):
            jx, jp, q = r.random(), int(r.integers(0, ph)), int(r.integers(0, len(cols))); b = (i + .5 + .4 * (jx - .5) + .5 * (j % 2)) / n * span + vx * s / s1 * t; x = x0 + (b % span if wrap else b)
            f = (int(t * 11 / (2 * math.pi) * ph) + jp) % ph if gait else 0
            sp = sprite((kind, prop, "at", f, q, barding, cloth, gait > 0), 900, 800, 400, 700, lambda c, f=f, q=q: horse(c, 0, 0, 1.0, cols[q], f / ph * 2 * math.pi / 11, gait, False, cloth, barding=barding, rider={**P[kind], "prop": prop, "ra": 60, "re": 40, **kw}))
            stamp(S.c, sp, x, y, s, flip, a)

# ---------------- efekt ----------------
def dust(c, pts, t, col=(222, 200, 160), a=0.4, s=1.0, sp=.5):
    for i, (x, y) in enumerate(pts):
        for k in range(4):
            u = (t * sp + i * .37 + k / 4) % 1; r = (40 + 130 * u) * s; xx, yy = x + math.sin(i * 7 + k) * 40 * s, y - 70 * u * s
            c.set_source(rg(xx, yy, r, (0, col, a * (1 - u)), (.6, col, a * .5 * (1 - u)), (1, col, 0))); c.rectangle(xx - r, yy - r, 2 * r, 2 * r); c.fill()
def smoke(c, x, y, t, t0=0, s=1.0, col=(226, 222, 214), n=9, rise=360, a=.6, drift=70, life=2.6):
    for k in range(n):
        q = t - t0 - k * life / n
        if q < 0: continue
        u = (q % life) / life; r = (26 + 120 * u) * s; xx, yy = x + drift * u * s + math.sin(k * 2.4 + u * 3) * 24 * s, y - rise * u * s
        c.set_source(rg(xx, yy, r, (0, col, a * (1 - u)), (.55, tuple(v * .92 for v in col), a * .75 * (1 - u)), (1, col, 0))); c.rectangle(xx - r, yy - r, 2 * r, 2 * r); c.fill()
def blast(c, x, y, t, t0, s=1.0):
    """Top ağzı / patlama: parlama + duman + kıvılcım."""
    q = t - t0
    if q < 0 or q > 2.2: return
    if q < .25: glow(c, x, y, 240 * s, (255, 220, 130), .95 * (1 - q / .25)); ell(c, x, y, 60 * s * (1 - q * 2), 46 * s * (1 - q * 2)); setc(c, (255, 246, 210)); c.fill()
    r_ = np.random.default_rng(int(x * 3 + y))
    for k in range(10):
        an, v = r_.random() * 6.28, 120 + 190 * r_.random(); u = q / 2.2; e = 1 - (1 - min(1, u * 1.3)) ** 3; xx, yy = x + math.cos(an) * v * e * s, y + math.sin(an) * v * .6 * e * s - 110 * u * s; r = (40 + 90 * e) * s
        c.set_source(rg(xx, yy, r, (0, (214, 206, 196), .6 * (1 - u)), (1, (160, 150, 142), 0))); c.rectangle(xx - r, yy - r, 2 * r, 2 * r); c.fill()
    for k in range(14):
        an, v = -math.pi * r_.random(), 200 + 420 * r_.random(); xx, yy = x + math.cos(an) * v * q * s, y + math.sin(an) * v * q * s + 520 * q * q * s
        if q < 1.1: ell(c, xx, yy, 5 * s, 5 * s); setc(c, (70, 54, 44) if k % 2 else (255, 180, 70), 1 - q / 1.1); c.fill()
def fire(c, x, y, s, t, seed=0, a=1.0):
    glow(c, x, y - 40 * s, 190 * s, (255, 150, 60), .5 * a)
    for (w, h, q) in ((46, 130, (226, 70, 30)), (32, 96, (250, 140, 40)), (18, 60, (255, 226, 120))):
        f = 1 + .16 * math.sin(t * 11 + seed) + .1 * math.sin(t * 17 + seed * 2); dx = math.sin(t * 7 + seed) * 12 * s
        c.move_to(x - w * s, y); c.curve_to(x - w * 1.1 * s, y - h * .5 * s, x - w * .2 * s + dx * .5, y - h * .6 * s, x + dx, y - h * f * s); c.curve_to(x + w * .3 * s + dx * .5, y - h * .6 * s, x + w * 1.1 * s, y - h * .4 * s, x + w * s, y); c.close_path(); setc(c, q, .92 * a); c.fill()
def arrows(c, t, t0, n=40, x0=900, y0=820, x1=200, y1=1350, seed=3, h=420, dur=.9, spread=420, loop=True, col=(60, 40, 28)):
    r = np.random.default_rng(seed)
    for i in range(n):
        q = (t - t0 - r.random() * 1.2) / dur; sx, ex, ey = (r.random() - .5) * spread, (r.random() - .5) * spread * 1.6, r.random() * 160
        if q < 0: continue
        q = q % 1.3 if loop else q
        if q > 1: continue
        X = lambda u: (x0 + sx + (x1 + ex - x0 - sx) * u, y0 + (y1 + ey - y0) * u - h * 4 * u * (1 - u)); p, p2 = X(q), X(min(1, q + .05)); d = math.hypot(p2[0] - p[0], p2[1] - p[1]) or 1; ux, uy = (p2[0] - p[0]) / d, (p2[1] - p[1]) / d
        c.move_to(p[0] - ux * 40, p[1] - uy * 40); c.line_to(*p); setc(c, col); c.set_line_width(4); c.stroke(); poly(c, [p, (p[0] - ux * 14 - uy * 7, p[1] - uy * 14 + ux * 7), (p[0] - ux * 14 + uy * 7, p[1] - uy * 14 - ux * 7)]); setc(c, (190, 194, 204)); c.fill()
def rain(c, t, n=190, a=.4, sl=.28, seed=5):
    r = np.random.default_rng(seed); c.set_line_width(2.4)
    for _ in range(n): v = 1300 + 700 * r.random(); y = (r.random() * H + t * v) % (H + 120) - 60; x = (r.random() * (W + 500) - t * v * sl) % (W + 500) - 100; c.move_to(x, y); c.line_to(x - 46 * sl, y + 46); setc(c, (206, 220, 236), a * (.4 + .6 * r.random())); c.stroke()
def snow(c, t, n=170, a=.85, seed=6):
    r = np.random.default_rng(seed)
    for _ in range(n): q = r.random(); y = (r.random() * H + t * (90 + 150 * q)) % (H + 20) - 10; x = (r.random() * W + math.sin(t + q * 9) * 26 - t * 30) % W; ell(c, x, y, 2 + 5 * q, 2 + 5 * q); setc(c, (255, 255, 255), a * (.4 + .6 * q)); c.fill()
def bolt(c, t, times):
    for t0 in times:
        q = (t - t0) / .4
        if 0 <= q < 1:
            setc(c, (220, 228, 255), .5 * (1 - q)); c.paint(); r = np.random.default_rng(int(t0 * 10)); x, y = 200 + 680 * r.random(), 180; c.move_to(x, y)
            for _ in range(9): x += (r.random() - .5) * 130; y += 85; c.line_to(x, y)
            setc(c, (255, 255, 255), 1 - q); c.set_line_width(8); c.stroke()
def parchment(c, x, y, w, h, u=1.0):
    h2 = h * u; c.rectangle(x - w / 2, y - h / 2, w, h2); c.set_source(lg(x - w / 2, 0, x + w / 2, 0, (0, (214, 186, 134)), (.12, (246, 230, 190)), (.88, (244, 226, 184)), (1, (206, 176, 122)))); c.fill()
    for yy in (y - h / 2, y - h / 2 + h2): c.rectangle(x - w / 2 - 26, yy - 20, w + 52, 40); fs(c, (190, 150, 92), lw=3); [(ell(c, x + k * (w / 2 + 30), yy, 16, 24), fs(c, (120, 76, 44), lw=3)) for k in (-1, 1)]
def vig(c, a=.45): c.set_source(rg(W / 2, H * .52, H * .62, (0, (0, 0, 0), 0), (.6, (0, 0, 0), 0), (1, (0, 0, 0), a))); c.paint()

# ---------------- deniz ve gemiler (y = su çizgisi) ----------------
def waves(c, t, y, col, amp=14, lam=230, sp=40, seed=0, a=1.0, crest=(226, 242, 248), h=None):
    """Hareketli dalga bandı: gemilerin önüne/arkasına katman."""
    X_ = range(-40, W + 80, 10); f = lambda x: y + amp * math.sin((x + t * sp) / lam * 6.283 + seed) + amp * .45 * math.sin((x - t * sp * .7) / lam * 11 + seed * 2)
    pts = [(x, f(x)) for x in X_]; poly(c, pts, False); y2 = H if h is None else y + h; c.line_to(W + 60, y2); c.line_to(-60, y2); c.close_path()
    c.set_source(lg(0, y - amp, 0, min(H, y + 380), (0, mix(col, (255, 255, 255), .18), a), (.25, col, a), (1, tuple(v * .55 for v in col), a))); c.fill()
    poly(c, pts, False); setc(c, crest, .75 * a); c.set_line_width(max(2, amp * .28)); c.stroke()
def _sail(c, pts, col, lines=4):
    smooth(c, pts); c.set_source(shade(col, min(p[0] for p in pts), max(p[0] for p in pts))); c.fill_preserve(); setc(c, col, 1, .4); c.set_line_width(2.6); c.stroke()
def _plank(c, pts, col, y0, y1, n=4, x0=-320, x1=330):
    smooth(c, pts); c.set_source(lg(0, y0, 0, y1, (0, mix(col, (255, 255, 255), .16)), (1, tuple(v * .55 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(3.4); c.stroke_preserve(); c.save(); c.clip()
    for i in range(1, n): yy = y0 + (y1 - y0) * i / n; c.move_to(x0, yy - 6); c.curve_to(-100, yy + 5, 100, yy + 5, x1, yy - 6); setc(c, (0, 0, 0), .2); c.set_line_width(2.5); c.stroke()
    c.restore()
def _begin(c, x, y, L, t, flip, tilt, a, sway=.018):
    s = L / 640.0; c.save(); c.translate(x, y + math.sin(t * 1.1 + x * .01) * 5 * s); c.scale(-s if flip else s, s); c.rotate(tilt + math.sin(t * .9 + x * .013) * sway)
    if a < 1: c.push_group()
def _end(c, a):
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def galley(c, x, y, L, t, hull=(132, 82, 46), sail=(240, 226, 190), stripe=(186, 40, 40), flag=(196, 34, 40), flip=False, tilt=0.0, a=1.0, burn=0.0, row=1.0, crew="bork"):
    _begin(c, x, y, L, t, flip, tilt, a)
    for mx, h, w in ((-70, 330, 250), (120, 270, 200)):
        limb(c, [(mx, -30), (mx, -h)], 11, (92, 62, 40), lw=2)
        limb(c, [(mx - w * .34, -h * .42), (mx + w * .5, -h * 1.08)], 7, (92, 62, 40), lw=2)
        P0, P1, P2 = (mx - w * .32, -h * .42), (mx + w * .48, -h * 1.06), (mx + w * .52, -78)
        _sail(c, [P0, ((P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2 - 4), P1, (mx + w * .66, -h * .55), P2, (mx + w * .08, -h * .24)], sail)
        c.save(); smooth(c, [P0, P1, (mx + w * .66, -h * .55), P2]); c.clip(); setc(c, stripe, .75); c.set_line_width(w * .11); [(c.move_to(mx - w * .3 + k * w * .3, -h * .3), c.line_to(mx + w * .1 + k * w * .3, -h * 1.1), c.stroke()) for k in range(3)]; c.restore()
    smooth(c, [(-316, -96), (-262, -112), (-196, -74), (-200, -30), (-290, -40)]); fs(c, (166, 44, 44)); c.move_to(-300, -96); c.curve_to(-270, -150, -210, -150, -196, -78); c.close_path(); fs(c, stripe)
    for k in range(9): ox = -170 + k * 46; ell(c, ox, -66, 11, 12); fs(c, SKIN, lw=2); (c.rectangle(ox - 10, -96, 20, 26) if crew == "bork" else c.rectangle(ox - 11, -84, 22, 13)); fs(c, (244, 240, 226) if crew == "bork" else (170, 176, 188), lw=2)
    _plank(c, [(-326, -56), (-200, -50), (0, -48), (220, -52), (300, -70), (372, -84), (310, -34), (250, 24), (-240, 26), (-306, -4)], hull, -60, 26)
    c.move_to(-316, -46); c.curve_to(-100, -36, 150, -38, 300, -58); setc(c, (232, 192, 90)); c.set_line_width(7); c.stroke()
    limb(c, [(300, -66), (400, -92)], 9, (120, 80, 46), lw=2)
    for k in range(15):
        ph = t * 2.6; ox = -210 + k * 30; q = .55 + .38 * math.sin(ph) * row; yy = 58 + 10 * math.cos(ph) * row; c.move_to(ox, -18); c.line_to(ox - 74 * q, yy); setc(c, (112, 76, 44)); c.set_line_width(5); c.stroke(); ell(c, ox - 74 * q, yy, 5, 13, .7); setc(c, (150, 104, 62)); c.fill()
    flagpole(c, -286, -108, 150, t, flag, .62, flip=True)
    if burn: [fire(c, fx, -46, .9 * burn * k, t, i) for i, (fx, k) in enumerate(((-130, 1.1), (30, 1.4), (180, .9)))]
    _end(c, a)
def nef(c, x, y, L, t, hull=(120, 78, 48), sail=(244, 236, 214), cross=(190, 36, 40), flag=("x", (250, 248, 240), (190, 30, 36)), flip=False, tilt=0.0, a=1.0, burn=0.0, torn=0.0, steam=False, sails=True):
    """Kare yelkenli (kalyon / fırkateyn). steam: baca (Ertuğrul)."""
    _begin(c, x, y, L, t, flip, tilt, a)
    if steam: c.rectangle(-22, -190, 40, 130); c.set_source(shade((60, 58, 62), -22, 20)); c.fill()
    for mx, h in ((-190, 330), (0, 430), (180, 350)):
        limb(c, [(mx, -40), (mx, -h)], 12, (92, 62, 40), lw=2)
        for yy, w in ((-h * .36, 170), (-h * .66, 136), (-h * .9, 92)):
            limb(c, [(mx - w * .55, yy - h * .1), (mx + w * .55, yy - h * .1)], 6, (92, 62, 40), lw=1.5)
            if sails:
                hh = h * .23; b = 24 * (1 - torn)
                x0, x1, y0, y1 = mx - w * .5, mx + w * .5, yy - h * .1, yy + hh - h * .1; ym = (y0 + y1) / 2
                c.move_to(x0, y0); c.line_to(x1, y0); c.curve_to(x1 + b * 1.6, ym - 10, x1 + b * 1.6, ym + 10, x1 + 4, y1); c.curve_to(x1 - w * .3, y1 - 14 - 50 * torn, x0 + w * .3, y1 - 14 - 50 * torn, x0 - 4, y1); c.curve_to(x0 + b * 1.3, ym + 10, x0 + b * 1.3, ym - 10, x0, y0); c.close_path()
                c.set_source(shade(sail, x0 - 10, x1 + 40)); c.fill_preserve(); setc(c, sail, 1, .4); c.set_line_width(2.6); c.stroke()
                if cross and mx == 0 and yy == -h * .66: setc(c, cross, .9); c.rectangle(mx + b * .4 - 9, yy - h * .08, 18, hh * .84); c.fill(); c.rectangle(mx + b * .4 - 40, yy + hh * .3 - h * .1, 80, 18); c.fill()
        for dx in (-70, 70): c.move_to(mx, -h); c.line_to(mx + dx, -56); setc(c, (50, 38, 30), .5); c.set_line_width(2); c.stroke()
    c.move_to(180, -340); c.line_to(400, -120); c.line_to(300, -84); setc(c, (50, 38, 30), .5); c.stroke()
    limb(c, [(290, -80), (420, -136)], 9, (92, 62, 40), lw=2)
    _plank(c, [(-318, -150), (-250, -140), (-210, -92), (0, -70), (190, -80), (262, -112), (340, -104), (306, -40), (252, 30), (-250, 32), (-306, -30)], hull, -140, 32, 6)
    for k in range(9): q = -220 + k * 52; c.rectangle(q, -40, 22, 20); fs(c, (40, 30, 28), lw=2)
    c.move_to(-306, -56); c.curve_to(-100, -44, 150, -48, 308, -66); setc(c, (236, 226, 200) if steam else (226, 184, 84)); c.set_line_width(8); c.stroke()
    for k in range(3): c.rectangle(-298 + k * 26, -120 + k * 3, 14, 20); setc(c, (255, 214, 120)); c.fill()
    flagpole(c, -300, -146, 160, t, flag, .7, flip=True)
    if burn: [fire(c, fx, -70, burn * k, t, i) for i, (fx, k) in enumerate(((-130, 1.2), (40, 1.5), (200, 1)))]
    if steam: smoke(c, 0, -190, t + 5, 0, .6, (120, 116, 114), drift=-160)
    _end(c, a)
def ironclad(c, x, y, L, t, col=(122, 130, 140), flag=("x", (248, 248, 248), (196, 30, 40)), flip=False, tilt=0.0, a=1.0, burn=0.0):
    _begin(c, x, y, L, t, flip, tilt, a, .008)
    for fx in (-50, 40): c.rectangle(fx - 22, -216, 44, 130); c.set_source(shade((92, 98, 106), fx - 22, fx + 24)); c.fill_preserve(); setc(c, (30, 32, 36)); c.set_line_width(2.5); c.stroke(); c.rectangle(fx - 25, -222, 50, 16); fs(c, (36, 36, 40), lw=1.5)
    for mx in (-130, 120): limb(c, [(mx, -80), (mx, -300)], 9, (84, 88, 96), lw=2); c.rectangle(mx - 28, -230, 56, 20); fs(c, col, lw=2); limb(c, [(mx - 40, -262), (mx + 40, -262)], 5, (84, 88, 96), lw=1.5)
    c.rectangle(-176, -128, 330, 60); c.set_source(shade(col, -176, 160)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(3); c.stroke()
    c.rectangle(74, -176, 90, 52); fs(c, mix(col, (255, 255, 255), .1)); [(c.rectangle(80 + k * 21, -162, 15, 14), setc(c, (255, 226, 150)), c.fill()) for k in range(4)]
    for sx, gx in ((1, 210), (-1, -232)):
        for dy in (0, 14): limb(c, [(gx, -96 + dy), (gx + sx * 118, -112 + dy)], 10, (88, 94, 102), lw=2)
        c.new_sub_path(); c.arc(gx, -70, 46, math.pi, 0); c.close_path(); c.set_source(shade(col, gx - 46, gx + 48)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(3); c.stroke()
    poly(c, [(-326, -72), (330, -80), (352, -60), (318, 34), (-300, 34), (-330, -20)]); c.set_source(lg(0, -80, 0, 34, (0, mix(col, (255, 255, 255), .2)), (.7, tuple(v * .7 for v in col)), (.72, (130, 44, 40)), (1, (80, 26, 26)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(3.5); c.stroke()
    for k in range(6): limb(c, [(-170 + k * 58, -40), (-140 + k * 58, -46)], 8, (70, 76, 84), lw=2)
    for k in range(16): ell(c, -290 + k * 38, -18, 5, 5); setc(c, (34, 38, 44)); c.fill()
    flagpole(c, -310, -72, 130, t, flag, .6, flip=True)
    for fx in (-50, 40): smoke(c, fx, -224, t + 5, 0, .7, (92, 90, 92), drift=-190)
    if burn: [fire(c, fx, -76, burn * k, t, i) for i, (fx, k) in enumerate(((-120, 1.1), (60, 1.5), (190, 1)))]
    _end(c, a)
def splash(c, x, y, q, s=1.0):
    if not 0 <= q <= 1.4: return
    u = q / 1.4; h = 340 * s * math.sin(min(1, u * 1.25) * math.pi * .8 + .15) * (1 - u * .4)
    for k in range(9): dx = (k - 4) * 17 * s * (1 + u); hh = h * (1 - abs(k - 4) * .17); c.move_to(x + dx - 13 * s, y); c.curve_to(x + dx - 9 * s, y - hh * .6, x + dx * 1.3, y - hh, x + dx * 1.5, y - hh); c.curve_to(x + dx * 1.3 + 8 * s, y - hh * .7, x + dx + 13 * s, y - hh * .3, x + dx + 15 * s, y); c.close_path(); setc(c, (240, 248, 252), .85 * (1 - u)); c.fill()
    ell(c, x, y, 130 * s * (.4 + u), 20 * s); setc(c, (240, 248, 252), .6 * (1 - u)); c.fill()
def rowboat(c, x, y, s, t, crew=("fez",), col=(136, 90, 52), robe=(38, 52, 96), flip=False, **kw):
    c.save(); c.translate(x, y + math.sin(t * 1.3) * 5 * s); c.scale(-s if flip else s, s); c.rotate(math.sin(t * 1.0) * .02)
    n = len(crew); c.save(); c.rectangle(-400, -600, 800, 610); c.clip()
    for i, h in enumerate(crew): human(c, (i - (n - 1) / 2) * 92, 96, .78, robe=robe if not isinstance(robe, list) else robe[i], hat=h, ra=60 + 24 * math.sin(t * 2.4), re=30, stache=(50, 36, 30), **kw)
    c.restore()
    for ox in (-60, 60): q = math.sin(t * 2.4); limb(c, [(ox + 40, -120), (ox - 90 - 40 * q, 60 + 14 * math.cos(t * 2.4))], 9, (150, 104, 62), lw=2)
    _plank(c, [(-210, -64), (-120, -40), (120, -40), (214, -70), (170, 20), (110, 44), (-110, 44), (-168, 20)], col, -60, 44, 4, -210, 214); c.restore()
def airliner(c, x, y, s, flip=False, ang=0.0, band=(206, 30, 44)):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); c.rotate(ang)
    poly(c, [(-300, -30), (-380, -190), (-316, -190), (-200, -40)]); fs(c, band)
    poly(c, [(-300, -14), (-400, -40), (-350, -44), (-240, -18)]); fs(c, (210, 214, 222))
    smooth(c, [(-370, -26), (-250, -52), (0, -58), (240, -56), (330, -36), (372, -2), (330, 24), (220, 38), (-120, 40), (-280, 12)]); c.set_source(lg(0, -58, 0, 40, (0, (255, 255, 255)), (.6, (238, 240, 246)), (1, (164, 170, 184)))); c.fill_preserve(); setc(c, (70, 76, 90)); c.set_line_width(3); c.stroke()
    c.move_to(-340, -14); c.curve_to(-100, -20, 200, -18, 362, -8); setc(c, band); c.set_line_width(9); c.stroke()
    for k in range(20): c.rectangle(-240 + k * 25, -38, 12, 14); setc(c, (60, 84, 120)); c.fill()
    poly(c, [(300, -44), (336, -30), (330, -20), (296, -24)]); setc(c, (50, 70, 104)); c.fill()
    for ex in (-30, 90): smooth(c, [(ex - 50, 44), (ex + 46, 40), (ex + 56, 56), (ex + 46, 76), (ex - 46, 72)]); fs(c, (196, 200, 210)); ell(c, ex + 50, 58, 8, 17); fs(c, (50, 54, 64), lw=2)
    poly(c, [(60, 14), (120, 18), (-90, 150), (-150, 150)]); c.set_source(lg(0, 14, 0, 150, (0, (222, 226, 234)), (1, (150, 156, 170)))); c.fill_preserve(); setc(c, (70, 76, 90)); c.set_line_width(3); c.stroke(); c.restore()
def loco(c, x, y, s, t, cars=2, flip=False, col=(48, 60, 58)):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    for k in range(cars):
        X0 = -330 - k * 330; c.rectangle(X0 - 145, -190, 290, 140); c.set_source(lg(0, -190, 0, -50, (0, (156, 104, 62)), (1, (96, 60, 38)))); c.fill_preserve(); setc(c, (44, 28, 20)); c.set_line_width(4); c.stroke(); c.rectangle(X0 - 156, -206, 312, 20); fs(c, (70, 60, 56), lw=2)
        for j in range(5): c.rectangle(X0 - 126 + j * 54, -168, 34, 44); fs(c, (250, 214, 140), lw=2.5)
        for j in (-90, 90): ell(c, X0 + j, -32, 32, 32); fs(c, (40, 40, 44)); ell(c, X0 + j, -32, 12, 12); fs(c, (150, 44, 40))
        c.rectangle(X0 + 145, -66, 40, 10); setc(c, (30, 30, 32)); c.fill()
    smooth(c, [(-60, -176), (150, -176), (178, -150), (178, -84), (150, -62), (-60, -62)]); c.set_source(lg(0, -176, 0, -62, (0, mix(col, (255, 255, 255), .4)), (.4, col), (1, (20, 26, 26)))); c.fill_preserve(); setc(c, (16, 20, 20)); c.set_line_width(4); c.stroke()
    c.rectangle(-160, -236, 110, 180); fs(c, col, lw=4); c.rectangle(-142, -212, 66, 58); fs(c, (250, 214, 140)); c.rectangle(-172, -250, 134, 20); fs(c, (130, 40, 38))
    c.rectangle(110, -240, 34, 68); fs(c, (30, 34, 34)); poly(c, [(100, -262), (154, -262), (144, -236), (110, -236)]); fs(c, (30, 34, 34)); ell(c, 40, -182, 22, 18); fs(c, (214, 166, 70)); ell(c, 182, -120, 14, 20); fs(c, (255, 236, 170))
    for j, r in ((-110, 46), (-10, 46), (90, 46), (160, 28)):
        ell(c, j, -r, r, r); fs(c, (150, 44, 40), lw=5); [(c.move_to(j, -r), c.line_to(j + r * .86 * math.cos(t * 6 + k * 1.047), -r + r * .86 * math.sin(t * 6 + k * 1.047)), setc(c, (60, 20, 20)), c.set_line_width(5), c.stroke()) for k in range(6)]
    limb(c, [(-110 + 24 * math.cos(t * 6), -46 + 24 * math.sin(t * 6)), (90 + 24 * math.cos(t * 6), -46 + 24 * math.sin(t * 6))], 8, (190, 194, 202), lw=2)
    smoke(c, 127, -262, t + 5, 0, .8, (214, 210, 206), drift=-260); c.restore()
def rails(c, y, col=(96, 74, 56)):
    for k in range(-1, 30): c.rectangle(k * 42, y - 4, 26, 14); setc(c, col); c.fill()
    c.rectangle(0, y - 10, W, 7); setc(c, (150, 154, 162)); c.fill()
def shell(c, x, y, s, ang=0.0, col=(150, 120, 60)):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); smooth(c, [(-40, 70), (-40, -30), (-24, -84), (0, -112), (24, -84), (40, -30), (40, 70), (0, 74)]); c.set_source(lg(-40, 0, 42, 0, (0, mix(col, (255, 255, 255), .5)), (.4, col), (1, tuple(v * .4 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(4); c.stroke(); c.rectangle(-42, 40, 84, 12); fs(c, (190, 120, 60), lw=2); c.restore()
def crate(c, x, y, w, h, col=(150, 104, 62), band=(226, 184, 84)):
    c.rectangle(x - w / 2, y - h, w, h); c.set_source(shade(col, x - w / 2, x + w / 2)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(3.5); c.stroke()
    for k in (.18, .82): c.rectangle(x - w / 2 + k * w - 9, y - h, 18, h); fs(c, band, lw=2)
    c.rectangle(x - 13, y - h * .62, 26, 30); fs(c, band, lw=2)

# ---------------- mekânlar ----------------
def hall(c, wall_=(176, 60, 56), trim=(226, 184, 84), floor=(120, 74, 52), rug=(150, 34, 44), win=((120, 180, 220), (240, 226, 190)), y=1230, throne=None):
    c.rectangle(0, 0, W, y); c.set_source(lg(0, 0, 0, y, (0, tuple(v * .55 for v in wall_)), (1, wall_))); c.fill()
    for k in range(14):
        for j in range(9): q = 78; xx, yy = k * q + (j % 2) * q / 2, 330 + j * 96; poly(c, [(xx, yy - 22), (xx + 16, yy), (xx, yy + 22), (xx - 16, yy)]); setc(c, trim, .16); c.fill()
    for wx in (150, 540, 930):
        if throne and wx == 540: continue
        w = 104; c.new_sub_path(); c.move_to(wx - w, 980); c.line_to(wx - w, 640); c.curve_to(wx - w, 520, wx - 30, 500, wx, 450); c.curve_to(wx + 30, 500, wx + w, 520, wx + w, 640); c.line_to(wx + w, 980); c.close_path(); c.set_source(lg(0, 450, 0, 980, (0, win[0]), (1, win[1]))); c.fill_preserve(); setc(c, trim); c.set_line_width(14); c.stroke()
        for k in (-34, 34): c.move_to(wx + k, 560); c.line_to(wx + k, 980); setc(c, trim, .7); c.set_line_width(5); c.stroke()
        for k in range(3): c.move_to(wx - w, 660 + k * 100); c.line_to(wx + w, 660 + k * 100); c.stroke()
    for k in (345, 735): c.rectangle(k - 24, 300, 48, y - 300); c.set_source(shade((226, 214, 190), k - 24, k + 26)); c.fill(); c.rectangle(k - 38, 420, 76, 34); fs(c, trim); c.rectangle(k - 38, y - 36, 76, 36); fs(c, trim)
    c.rectangle(0, y - 14, W, 16); setc(c, trim); c.fill(); c.rectangle(0, y, W, H - y); c.set_source(lg(0, y, 0, H, (0, floor), (1, tuple(v * .5 for v in floor)))); c.fill()
    if rug: poly(c, [(220, y + 30), (860, y + 30), (1130, H), (-50, H)]); fs(c, rug, lw=0); poly(c, [(250, y + 50), (830, y + 50), (1060, H), (20, H)]); setc(c, trim); c.set_line_width(9); c.stroke(); [(poly(c, [(540, y + 90 + j * 130), (600 + j * 14, y + 140 + j * 130), (540, y + 190 + j * 130), (480 - j * 14, y + 140 + j * 130)]), setc(c, trim, .7), c.fill()) for j in range(4)]
    if throne:
        smooth(c, [(350, y + 30), (350, 900), (400, 720), (540, 640), (680, 720), (730, 900), (730, y + 30)]); c.set_source(shade(throne, 350, 740)); c.fill_preserve(); setc(c, trim); c.set_line_width(14); c.stroke()
        smooth(c, [(400, y), (400, 920), (440, 780), (540, 720), (640, 780), (680, 920), (680, y)]); fs(c, tuple(v * .7 for v in throne), lw=0); ell(c, 540, 640, 26, 26); fs(c, trim); c.rectangle(330, y - 40, 420, 80); fs(c, tuple(v * .85 for v in throne), lw=4)
def tentin(c, col=(150, 44, 46), trim=(226, 184, 84), y=1240, night=True):
    c.rectangle(0, 0, W, H); setc(c, tuple(v * .5 for v in col)); c.fill()
    for k in range(12): x0 = k * 98 - 40; poly(c, [(540, 120), (x0, y), (x0 + 98, y)]); c.set_source(lg(0, 120, 0, y, (0, tuple(v * (.45 if k % 2 else .3) for v in col)), (1, tuple(v * (1 if k % 2 else .78) for v in col)))); c.fill()
    for k in range(22): poly(c, [(k * 50, 560), (k * 50 + 50, 560), (k * 50 + 25, 610)]); fs(c, trim, lw=1.5)
    c.rectangle(0, 546, W, 16); setc(c, trim); c.fill()
    poly(c, [(440, y), (500, 720), (580, 720), (640, y)]); c.set_source(lg(0, 720, 0, y, (0, (30, 40, 90) if night else (150, 196, 226)), (1, (110, 80, 110) if night else (240, 224, 180)))); c.fill_preserve(); setc(c, trim); c.set_line_width(8); c.stroke()
    c.rectangle(0, y, W, H - y); c.set_source(lg(0, y, 0, H, (0, (130, 80, 56)), (1, (66, 38, 30)))); c.fill(); poly(c, [(120, y + 50), (960, y + 50), (1120, H), (-40, H)]); fs(c, (124, 32, 44), lw=0); poly(c, [(160, y + 74), (920, y + 74), (1060, H), (20, H)]); setc(c, trim); c.set_line_width(8); c.stroke()
    for x in (190, 890): c.move_to(x, 560); c.line_to(x, 700); setc(c, trim); c.set_line_width(4); c.stroke(); glow(c, x, 740, 260, (255, 200, 110), .7); smooth(c, [(x - 26, 706), (x + 26, 706), (x + 34, 750), (x, 790), (x - 34, 750)]); fs(c, (255, 214, 130))
def table(c, x, y, w, h=120, col=(128, 82, 50), cloth=(238, 222, 178), plan=True):
    for k in (-.42, .42): c.rectangle(x + k * w - 12, y - h, 24, h); fs(c, tuple(v * .8 for v in col))
    poly(c, [(x - w * .5, y - h + 20), (x - w * .42, y - h - 54), (x + w * .42, y - h - 54), (x + w * .5, y - h + 20)]); fs(c, col)
    if plan:
        poly(c, [(x - w * .4, y - h + 8), (x - w * .34, y - h - 42), (x + w * .34, y - h - 42), (x + w * .4, y - h + 8)]); fs(c, cloth, lw=2)
        c.move_to(x - w * .3, y - h - 6); c.curve_to(x - w * .1, y - h - 40, x + w * .1, y - h + 6, x + w * .3, y - h - 26); setc(c, (60, 120, 170)); c.set_line_width(6); c.stroke()
        for k, q in ((-.18, (190, 40, 44)), (.02, (190, 40, 44)), (.2, (50, 80, 150))): c.rectangle(x + k * w - 14, y - h - 28, 28, 12); fs(c, q, lw=1.5)

# ---------------- sahne üreticileri ----------------
class Tags:
    def __init__(self): self.q = []
def _post(S, im):
    for f in S.post: f(im)
    return im
_TG = {}
def _tag(S, x, y, s, col=(150, 30, 30), size=30, a=1.0):
    """Etiket: önbellekli bitmap, alt-piksel kaydırma (harita kayarken titremez)."""
    if a <= 0: return
    key = (s, tuple(int(v) for v in col), size)
    if key not in _TG:
        w, h, _ = T.text_size(T.font("sans_b", size), s); w, h = int(w) + 48, int(h) + 48; im = Image.new("RGBA", (w, h), key[1] + (0,)); T.tag(im, (w / 2, h / 2), s, bg=key[1], size=size); _TG[key] = np.array(im)
    B_ = _TG[key]; h, w = B_.shape[:2]; x0, y0 = x - w / 2, y - h / 2; ix, iy = math.floor(x0), math.floor(y0)
    def f(im):
        q = cv2.warpAffine(B_, np.array([[1, 0, x0 - ix], [0, 1, y0 - iy]], np.float32), (w + 1, h + 1)); q[..., 3] = (q[..., 3] * clamp(a)).astype(np.uint8); p = Image.fromarray(q); dx, dy = max(0, -ix), max(0, -iy)
        if dx < w and dy < h and ix < W and iy < H: im.alpha_composite(p, (max(0, ix), max(0, iy)), (dx, dy))
    S.post.append(f)
def _txt(S, x, y, s, size=60, col=(255, 248, 232), a=1.0, k="serif_b", st=(20, 16, 12)):
    def f(im):
        if a <= 0: return
        from PIL import ImageDraw
        lay = Image.new("RGBA", im.size); ImageDraw.Draw(lay).text((x, y), s, font=T.font(k, size), fill=tuple(int(v) for v in col) + (int(255 * clamp(a)),), anchor="mm", stroke_width=(max(3, size // 18) if st else 0), stroke_fill=(st or (0, 0, 0)) + (int(220 * clamp(a)),)); im.alpha_composite(lay)
    S.post.append(f)
Sc.tag = _tag; Sc.txt = _txt
def sc(key, bgf, draw=None, z=(1.0, 1.07), at=(540, 1100), pan=(0, 0), tag=None, tc=(150, 30, 30), card=None, flash=None, cy=520):
    """draw(S, c, q, u): q = sahne içi saniye, u = 0..1. card=(büyük, küçük)."""
    def f(t, a, b):
        q, u = t - a, prog(t, a, b); S = Sc(bg(key, bgf)); S.post = []
        if draw: draw(S, S.c, q, u)
        im = S.pil(z[0] + (z[1] - z[0]) * u, at[0], at[1], pan[0] * (u - .5), pan[1] * (u - .5))
        _post(S, im); e = ease(prog(q, .1, .5))
        if card: T.year_card(im, W / 2, cy, card[0], card[1], e)
        if tag: T.tag(im, (W / 2, 400 if not card else cy + 210), tag, bg=tc, size=36, a=e)
        return im
    return f
def mp(M, k0, k1, draw, tag=None, tc=(150, 30, 30), card=None, cy=520):
    """Harita sahnesi. k = (boylam, enlem, genişlik°). draw(S, c, P, q, u)."""
    def f(t, a, b):
        q, u = t - a, prog(t, a, b); cam = T.lerp_cam(M, [(a, *k0), (b, *k1)], t); S = Sc(cv2.cvtColor(cam.render(), cv2.COLOR_RGB2BGRA)); S.post = []
        draw(S, S.c, lambda lo, la: tuple(cam.p((lo, la))), q, u); im = _post(S, S.pil()); e = ease(prog(q, .1, .5))
        if card: T.year_card(im, W / 2, cy, card[0], card[1], e)
        if tag: T.tag(im, (W / 2, 400 if not card else cy + 210), tag, bg=tc, size=36, a=e)
        return im
    return f
def arrow(c, pts, u, col=(200, 36, 40), w=26, a=.95):
    """Harita oku: yumuşak eğri, gölgeli, uca doğru kalınlaşır."""
    if u <= 0: return
    P_ = []; n = len(pts); g = lambda i: pts[max(0, min(n - 1, i))]
    for i in range(n - 1):
        for k in range(24):
            v = k / 24; p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2); P_.append(tuple(.5 * (2 * p1[j] + (p2[j] - p0[j]) * v + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * v * v + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * v ** 3) for j in (0, 1)))
    P_.append(tuple(pts[-1])); m = max(2, int(len(P_) * clamp(u))); Q_ = P_[:m]
    d = lambda i: (lambda q: (q[0] / (math.hypot(*q) or 1), q[1] / (math.hypot(*q) or 1)))((Q_[min(m - 1, i + 2)][0] - Q_[max(0, i - 2)][0], Q_[min(m - 1, i + 2)][1] - Q_[max(0, i - 2)][1]))
    Lf, Rt = [], []
    for i in range(m): dx, dy = d(i); ww = w * (.25 + .25 * i / len(P_)); Lf.append((Q_[i][0] - dy * ww, Q_[i][1] + dx * ww)); Rt.append((Q_[i][0] + dy * ww, Q_[i][1] - dx * ww))
    dx, dy = d(m - 1); e = Q_[-1]; tip = (e[0] + dx * w * 1.7, e[1] + dy * w * 1.7); hd = [(e[0] - dy * w, e[1] + dx * w), tip, (e[0] + dy * w, e[1] - dx * w)]
    for o, q, al in ((8, (10, 10, 20), .35), (0, col, a)): poly(c, [(x + o * .6, y + o) for x, y in Lf + hd + Rt[::-1]]); setc(c, q, al * a); c.fill() if o else (c.fill_preserve(), setc(c, (255, 250, 236), .85), c.set_line_width(3), c.stroke())
def dot(c, p, q=1.0, col=(200, 36, 40), r=15, pulse=0.0):
    if q <= 0: return
    if pulse: v = (pulse * .8) % 1; ell(c, *p, r * (1 + 2.6 * v), r * (1 + 2.6 * v)); setc(c, col, .7 * (1 - v)); c.set_line_width(5); c.stroke()
    r *= ease(q); ell(c, p[0], p[1] + 4, r + 5, r + 5); setc(c, (0, 0, 0), .3); c.fill(); ell(c, *p, r + 5, r + 5); setc(c, (255, 250, 236)); c.fill(); ell(c, *p, r, r); setc(c, col); c.fill()
def on(q, t0, d=.35): return ease(prog(q, t0, t0 + d))
def rnd(n, seed=1): return np.random.default_rng(seed).random((n, 4))
def shield(c, x, y, s, fn):
    c.save(); c.translate(x, y); c.scale(s, s); smooth(c, [(-90, -110), (0, -122), (90, -110), (92, 0), (56, 84), (0, 130), (-56, 84), (-92, 0)]); c.save(); c.clip(); fn(c); c.restore(); smooth(c, [(-90, -110), (0, -122), (90, -110), (92, 0), (56, 84), (0, 130), (-56, 84), (-92, 0)]); setc(c, (240, 206, 110)); c.set_line_width(12); c.stroke(); c.restore()

def land(skyc, hills=(), g=((140, 160, 84), (90, 110, 56)), y=1120, sunp=None, moonp=None, cl=0, clc=(255, 255, 255), tre=None, tuft=None, stones=0, star=False, extra=None, front=None):
    """Arka plan üretici: hills=[(y, yükseklik, renk, seed, sivri?, kar?)]."""
    def f(c):
        sky(c, *skyc, y1=y)
        if star: stars(c)
        if sunp: sun(c, *sunp)
        if moonp: moon(c, *moonp)
        if cl: clouds(c, 380, 680, cl, int(y) % 9 + cl, clc)
        for i, h in enumerate(hills): ridge(c, h[0], h[1], h[2], h[3] if len(h) > 3 else i + 2, sharp=len(h) > 4 and h[4], snow=len(h) > 5 and h[5])
        if extra: extra(c)
        if tre: trees(c, y + 14, **tre)
        ground(c, y, *g, tuft=tuft, stones=stones)
        if front: front(c)
    return f
def seabg(skyc, w=((70, 150, 170), (20, 70, 96)), hz=880, sunp=None, moonp=None, cl=4, clc=(255, 255, 255), star=False, extra=None):
    def f(c):
        sky(c, *skyc, y1=hz)
        if star: stars(c, ymax=hz - 60)
        if sunp: sun(c, *sunp)
        if moonp: moon(c, *moonp)
        if cl: clouds(c, 400, 650, cl, cl + 3, clc)
        if extra: extra(c)
        water(c, hz, H, *w)
    return f
def stakes(c, y, n=16, s=1.0, lean=-.5, col=(150, 106, 66), x0=-40, x1=W + 40, seed=3):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5 * r.random()) / n; h = (150 + 50 * r.random()) * s; q = lean + .16 * (r.random() - .5); ex, ey = x + h * math.sin(q), y - h * math.cos(q); w = 13 * s; nx, ny = math.cos(q) * w, math.sin(q) * w; tx, ty = ex + 34 * s * math.sin(q), ey - 34 * s * math.cos(q)
        poly(c, [(x - nx, y - ny), (ex - nx, ey - ny), (tx, ty), (ex + nx, ey + ny), (x + nx, y + ny)]); c.set_source(shade(col, x - 14 * s, x + h * .3)); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(3); c.stroke()
        ell(c, x, y + 4, 26 * s, 9 * s); setc(c, (70, 50, 34), .5); c.fill()
def coins(c, x, y, n, s=1.0, seed=1, col=(240, 196, 74)):
    r = np.random.default_rng(seed)
    for i in range(n): u = i / max(1, n); xx = x + (r.random() - .5) * 260 * s * (1 - u * .8); yy = y - u * 110 * s; ell(c, xx, yy, 24 * s, 12 * s); fs(c, mix(col, (255, 250, 200), r.random() * .4), lw=2)
def speech(S, x, y, lines, q, t0=0.1, size=50, tail=(0, 90), col=(255, 252, 240), ink=(40, 28, 24)):
    """Konuşma balonu (PIL metin)."""
    e = on(q, t0)
    if e <= 0: return
    c = S.c; f = T.font("sans_b", size); w = max(T.text_size(f, l)[0] for l in lines) + 70; h = len(lines) * size * 1.25 + 46
    c.save(); c.translate(x, y); c.scale(.7 + .3 * e, .7 + .3 * e); r = 34
    for o, q_, a in ((8, (0, 0, 0), .25), (0, col, 1)):
        c.new_sub_path(); c.arc(w / 2 - r + o, -h / 2 + r + o, r, -1.571, 0); c.arc(w / 2 - r + o, h / 2 - r + o, r, 0, 1.571); c.line_to(tail[0] * .4 + 26 + o, h / 2 + o); c.line_to(tail[0] + o, h / 2 + tail[1] + o); c.line_to(tail[0] * .4 - 26 + o, h / 2 + o); c.arc(-w / 2 + r + o, h / 2 - r + o, r, 1.571, 3.142); c.arc(-w / 2 + r + o, -h / 2 + r + o, r, 3.142, 4.712); c.close_path(); setc(c, q_, a * e); c.fill_preserve() if not o else c.fill()
    setc(c, ink, e); c.set_line_width(4); c.stroke(); c.restore()
    for i, l in enumerate(lines): S.txt(x, y - (len(lines) - 1) * size * .625 + i * size * 1.25, l, size, ink, e, "sans_b", None)
def fallen(c, x, y, s, k, flip=False, **kw):
    """Yere düşmüş figür (kansız)."""
    c.save(); c.translate(x, y); c.scale(-1 if flip else 1, 1); c.rotate(-1.5); human(c, 0, 0, s, **{**who(k), "blink": 1.0, "ra": 120, **kw}); c.restore()
RED, BLUE, GREEN, GOLD, DARK = (170, 34, 40), (40, 72, 140), (30, 110, 80), (166, 116, 26), (52, 46, 62)
DAY = ((86, 146, 206), (190, 216, 222), (250, 230, 184)); DAWN = ((70, 90, 150), (214, 140, 130), (255, 206, 140)); DUSK = ((60, 44, 96), (200, 86, 84), (255, 180, 100)); NIGHT = ((12, 18, 52), (38, 48, 100), (92, 86, 130)); STORM = ((38, 46, 62), (84, 98, 114), (140, 148, 150)); WINTER = ((130, 156, 184), (196, 210, 222), (232, 236, 238))
def camel(c, x, y, s, t=0.0, flip=False, load=(150, 40, 50), col=(204, 164, 106)):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); ell(c, 0, 4, 130, 12); setc(c, (0, 0, 0), .2); c.fill()
    for k, lx in enumerate((-78, 62, -58, 82)):
        q = math.sin(t * 4 + k * 1.7) * .26; limb(c, [(lx, -150), (lx + 74 * math.sin(q), -76), (lx + 130 * math.sin(q * .9), -4)], 17, tuple(v * (.75 if k < 2 else 1) for v in col))
    smooth(c, [(-110, -190), (-60, -214), (-20, -274), (30, -214), (90, -204), (116, -170), (80, -130), (-70, -130), (-116, -150)]); c.set_source(shade(col, -110, 130)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(3.4); c.stroke()
    smooth(c, [(84, -196), (126, -176), (160, -262), (190, -268), (226, -252), (220, -236), (184, -236), (160, -160), (104, -130)]); fs(c, col); ell(c, 190, -256, 4, 4); setc(c, (20, 14, 12)); c.fill()
    smooth(c, [(-74, -214), (-20, -280), (44, -214), (50, -130), (-80, -130)]); fs(c, load); c.rectangle(-84, -190, 60, 60); fs(c, (160, 116, 70)); c.rectangle(0, -190, 56, 60); fs(c, (176, 130, 80)); c.restore()
def coastgun(c, x, y, s, q=9.0, flip=False, col=(104, 112, 120), ang=-.22):
    """Kıyı topu; q = atıştan sonraki saniye (geri tepme)."""
    rc = 70 * max(0, 1 - q / .7) if q >= 0 else 0
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); ell(c, 0, 0, 230, 34); fs(c, (90, 92, 96)); poly(c, [(-150, -10), (-90, -150), (90, -150), (170, -10)]); c.set_source(shade(col, -150, 180)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(4); c.stroke()
    c.save(); c.translate(0, -180); c.rotate(ang); c.translate(-rc, 0); poly(c, [(-190, -54), (60, -44), (440, -26), (440, 26), (60, 44), (-190, 54)]); c.set_source(lg(0, -54, 0, 54, (0, mix(col, (255, 255, 255), .5)), (.45, col), (1, tuple(v * .42 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(4); c.stroke()
    for xx in (-170, -20, 60, 420): c.rectangle(xx, -52 + (xx + 190) * .04, 18, 104 - (xx + 190) * .08); fs(c, col, lw=2)
    c.restore(); ell(c, 0, -172, 40, 40); fs(c, tuple(v * .8 for v in col), lw=4); ell(c, -96, -60, 44, 44); setc(c, (60, 62, 68)); c.set_line_width(9); c.stroke(); c.restore()
def locusts(c, t, n=150, seed=8, a=1.0):
    r = np.random.default_rng(seed)
    for i in range(n):
        s = .5 + 1.6 * r.random() ** 2; x = (r.random() * (W + 200) + t * (160 + 200 * r.random())) % (W + 200) - 100; y = 330 + r.random() * 1150 + math.sin(t * 3 + i) * 18; w = math.sin(t * 40 + i)
        c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-.2); ell(c, 0, 0, 13, 4); setc(c, (126, 116, 44), a); c.fill(); ell(c, 11, -2, 5, 4); setc(c, (90, 76, 30), a); c.fill(); poly(c, [(2, -2), (-14, -12 * w - 6), (-18, -4)]); setc(c, (230, 220, 160), .75 * a); c.fill(); c.move_to(-3, 2); c.line_to(-10, -8); c.line_to(-16, 5); setc(c, (90, 76, 30), a); c.set_line_width(2); c.stroke(); c.restore()
def news(S, x, y, w, h, title, head, q, ang=0.0, sub=None, img=None, t0=0.0):
    """Gazete sayfası; başlık düz metin."""
    e = on(q, t0, .4); c = S.c
    if e <= 0: return
    c.save(); c.translate(x, y + 200 * (1 - e)); c.rectangle(-w / 2 + 12, -h / 2 + 14, w, h); setc(c, (0, 0, 0), .3 * e); c.fill(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source(lg(-w / 2, 0, w / 2, 0, (0, (246, 238, 216)), (1, (226, 212, 180)))); c.fill_preserve(); setc(c, (120, 100, 74)); c.set_line_width(3); c.stroke()
    for yy in (-h * .36, -h * .17): c.move_to(-w * .45, yy); c.line_to(w * .45, yy); setc(c, (50, 42, 36)); c.set_line_width(3); c.stroke()
    y0 = h * .3 if img else -h * .12
    for k in range(3):
        for j in range(int((h * .46 - y0) / 18)): c.move_to(-w * .45 + k * w * .31, y0 + j * 18); c.line_to(-w * .45 + k * w * .31 + w * (.27 if j % 5 != 4 else .17), y0 + j * 18); setc(c, (90, 78, 66), .65); c.set_line_width(4); c.stroke()
    if img: c.save(); c.rectangle(-w * .45, -h * .14, w * .9, h * .4); setc(c, (206, 194, 164)); c.fill_preserve(); c.clip(); img(c); c.restore()
    c.restore(); yy = y + 200 * (1 - e); S.txt(x, yy - h * .43, title, int(w * .085), (40, 32, 28), e, "serif_b", None); S.txt(x, yy - h * .265, head, int(w * .062), (40, 32, 28), e, "sans_b", None)
def ring(c, x, y, r, u, col=(200, 36, 40), w=14): c.new_sub_path(); c.arc(x, y, r, -1.57, -1.57 + 6.283 * clamp(u)); setc(c, col, .95); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def trench(c, y, col=(136, 104, 66), dep=130):
    pts = [(x, y + 10 * math.sin(x * .02)) for x in range(-40, W + 80, 40)]
    smooth(c, pts, False); c.line_to(W + 60, y + dep); c.line_to(-60, y + dep); c.close_path(); c.set_source(lg(0, y, 0, y + dep, (0, col), (1, tuple(v * .4 for v in col)))); c.fill()
    r = np.random.default_rng(4)
    for i in range(16): x = i * 72 - 20 + 12 * r.random(); smooth(c, [(x - 44, y + 8), (x - 34, y - 20), (x + 34, y - 20), (x + 44, y + 8), (x + 34, y + 20), (x - 34, y + 20)]); fs(c, (190, 166, 116), lw=2.5)
def bigbell(c, x, y, s, t, ph=0.0):
    c.save(); c.translate(x, y); c.rotate(.42 * math.sin(t * 4 + ph)); c.scale(s, s); ell(c, 0, 128, 16, 18); fs(c, (90, 66, 30)); smooth(c, [(-20, 0), (20, 0), (46, 40), (56, 96), (84, 122), (-84, 122), (-56, 96), (-46, 40)]); c.set_source(shade((206, 154, 62), -80, 90)); c.fill_preserve(); setc(c, (80, 54, 16)); c.set_line_width(4); c.stroke(); c.restore()
def rocks(c, x, y, s, seed=2, col=(74, 76, 88)):
    r = np.random.default_rng(seed)
    for i in range(6): xx = x + (i - 2.5) * 84 * s; h = (120 + 190 * r.random()) * s; w = (80 + 40 * r.random()) * s; p = [(xx - w, y + 60 * s), (xx - w * .6, y - h * .5), (xx - w * .1, y - h), (xx + w * .4, y - h * .62), (xx + w, y + 60 * s)]; poly(c, p); c.set_source(shade(col, xx - w, xx + w)); c.fill_preserve(); setc(c, col, 1, .4); c.set_line_width(3); c.stroke()
def goal(c, x, y, s):
    c.set_line_width(2)
    for k in range(9): c.move_to(x + k * 30 * s, y); c.line_to(x + k * 30 * s, y - 150 * s); setc(c, (240, 240, 240), .6); c.stroke()
    for k in range(6): c.move_to(x, y - k * 28 * s); c.line_to(x + 240 * s, y - k * 28 * s); c.stroke()
    limb(c, [(x, y), (x, y - 156 * s), (x + 240 * s, y - 156 * s), (x + 240 * s, y)], 9 * s, (244, 242, 234), lw=2)
def ball(c, x, y, r, ang=0):
    ell(c, x, y, r, r); c.set_source(shade((176, 112, 60), x - r, x + r)); c.fill_preserve(); setc(c, (70, 40, 20)); c.set_line_width(3); c.stroke()
    for k in range(3): c.save(); c.translate(x, y); c.rotate(ang + k * 1.047); ell(c, 0, 0, r, r * .3); c.restore(); setc(c, (70, 40, 20)); c.set_line_width(2.5); c.stroke()
def teaglass(c, x, y, s, t):
    ell(c, x, y, 120 * s, 26 * s); fs(c, (244, 238, 226)); ell(c, x, y - 4 * s, 78 * s, 15 * s); fs(c, (200, 60, 60), lw=2)
    p = [(x - 46 * s, y - 170 * s), (x - 34 * s, y - 100 * s), (x - 52 * s, y - 40 * s), (x - 30 * s, y - 6 * s), (x + 30 * s, y - 6 * s), (x + 52 * s, y - 40 * s), (x + 34 * s, y - 100 * s), (x + 46 * s, y - 170 * s)]
    smooth(c, p); c.set_source(shade((190, 66, 26), x - 60 * s, x + 60 * s)); c.fill_preserve(); setc(c, (255, 244, 230), .9); c.set_line_width(5 * s); c.stroke(); ell(c, x, y - 166 * s, 44 * s, 10 * s); setc(c, (226, 120, 60)); c.fill(); smoke(c, x, y - 180 * s, t + 5, 0, .4 * s, (255, 255, 255), a=.35, drift=30)

# ---------------- 3D klip (clips3d/<ad>.mp4, .github/workflows/3d.yml) ----------------
_CAP = {}
def clip(ad, bas=0.0, tag=None, tc=RED, card=None, cy=520):
    """Hazır 3D klibi bölüm sahnesi yapar: cuts=[(0, clip("malazgirt_deneme"))]. bas = klibin kaçıncı saniyesinden."""
    import os
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "clips3d", ad + ".mp4")
    def f(t, a, b):
        if ad not in _CAP:
            c = cv2.VideoCapture(yol); assert c.isOpened(), yol; _CAP[ad] = [c, -1, None, int(c.get(7))]
        q = _CAP[ad]; n = min(q[3] - 1, max(0, round((bas + t - a) * 30)))
        if n != q[1]:
            if n != q[1] + 1: q[0].set(cv2.CAP_PROP_POS_FRAMES, n)
            q[2] = cv2.cvtColor(q[0].read()[1], cv2.COLOR_BGR2RGB); q[1] = n
        im = Image.fromarray(q[2]).convert("RGBA"); e = ease(prog(t - a, .1, .5))
        if card: T.year_card(im, W / 2, cy, card[0], card[1], e)
        if tag: T.tag(im, (W / 2, 400 if not card else cy + 210), tag, bg=tc, size=36, a=e)
        return im
    return f
